from __future__ import annotations

import contextvars
import re
import uuid

from starlette.datastructures import Headers, MutableHeaders
from starlette.types import ASGIApp, Message, Receive, Scope, Send

REQUEST_ID_HEADER = "X-Request-ID"
TRACE_ID_HEADER = "X-Trace-ID"
_REQUEST_ID_PATTERN = re.compile(r"^req_[A-Za-z0-9_-]{8,64}$")
_TRACE_ID_PATTERN = re.compile(r"^trace_[A-Fa-f0-9]{32}$")

request_id_context: contextvars.ContextVar[str] = contextvars.ContextVar("request_id")
trace_id_context: contextvars.ContextVar[str] = contextvars.ContextVar("trace_id")


def request_id_from_scope(scope: Scope) -> str:
    return str(scope.get("state", {}).get("request_id", "req_unavailable"))


def trace_id_from_scope(scope: Scope) -> str:
    return str(scope.get("state", {}).get("trace_id", "trace_unavailable"))


def _identifier_or_new(value: str | None, pattern: re.Pattern[str], prefix: str) -> str:
    if value is not None and pattern.fullmatch(value):
        return value
    return f"{prefix}_{uuid.uuid4().hex}"


class RequestContextMiddleware:
    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        request_headers = Headers(scope=scope)
        request_id = _identifier_or_new(
            request_headers.get(REQUEST_ID_HEADER), _REQUEST_ID_PATTERN, "req"
        )
        trace_id = _identifier_or_new(
            request_headers.get(TRACE_ID_HEADER), _TRACE_ID_PATTERN, "trace"
        )
        state = scope.setdefault("state", {})
        state["request_id"] = request_id
        state["trace_id"] = trace_id
        request_token = request_id_context.set(request_id)
        trace_token = trace_id_context.set(trace_id)

        async def send_with_context(message: Message) -> None:
            if message["type"] == "http.response.start":
                headers = MutableHeaders(scope=message)
                headers[REQUEST_ID_HEADER] = request_id
                headers[TRACE_ID_HEADER] = trace_id
            await send(message)

        try:
            await self.app(scope, receive, send_with_context)
        finally:
            request_id_context.reset(request_token)
            trace_id_context.reset(trace_token)
