from __future__ import annotations

from starlette.types import ASGIApp, Message, Receive, Scope, Send

from stayza.common.errors import REQUEST_REJECTED, error_response
from stayza.common.request_context import request_id_from_scope
from stayza.config import Settings


class PublicLeadBodyLimitMiddleware:
    def __init__(self, app: ASGIApp, settings: Settings) -> None:
        self.app = app
        self.maximum_by_path = {
            "/api/v1/public/leads": settings.public_lead_max_body_bytes,
            "/api/v1/public/analytics": settings.public_analytics_max_body_bytes,
        }

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if (
            scope["type"] != "http"
            or scope.get("method") != "POST"
            or scope.get("path") not in self.maximum_by_path
        ):
            await self.app(scope, receive, send)
            return

        maximum = self.maximum_by_path[str(scope.get("path"))]
        headers = {
            key.decode("latin-1").lower(): value.decode("latin-1")
            for key, value in scope.get("headers", [])
        }
        raw_length = headers.get("content-length")
        try:
            declared_length = int(raw_length) if raw_length is not None else None
        except ValueError:
            declared_length = -1
        if declared_length is not None and (declared_length < 0 or declared_length > maximum):
            response = error_response(REQUEST_REJECTED, request_id_from_scope(scope))
            await response(scope, receive, send)
            return

        buffered = bytearray()
        disconnected = False
        while True:
            message = await receive()
            if message["type"] == "http.disconnect":
                disconnected = True
                break
            if message["type"] != "http.request":
                continue
            buffered.extend(message.get("body", b""))
            if len(buffered) > maximum:
                response = error_response(REQUEST_REJECTED, request_id_from_scope(scope))
                await response(scope, receive, send)
                return
            if not message.get("more_body", False):
                break
        if disconnected:
            return

        replayed = False

        async def replay_receive() -> Message:
            nonlocal replayed
            if not replayed:
                replayed = True
                return {"type": "http.request", "body": bytes(buffered), "more_body": False}
            return {"type": "http.request", "body": b"", "more_body": False}

        await self.app(scope, replay_receive, send)
