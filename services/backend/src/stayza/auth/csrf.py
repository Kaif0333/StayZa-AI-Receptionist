from __future__ import annotations

import base64
import hashlib
import hmac
import secrets
from datetime import UTC, datetime, timedelta
from urllib.parse import urlsplit

from pydantic import BaseModel
from starlette.datastructures import Headers
from starlette.requests import Request
from starlette.responses import Response
from starlette.types import ASGIApp, Receive, Scope, Send

from stayza.common.errors import CSRF_INVALID, error_response
from stayza.common.request_context import request_id_from_scope
from stayza.config import Settings

SAFE_METHODS = frozenset({"GET", "HEAD", "OPTIONS"})


class CsrfTokenPayload(BaseModel):
    csrf_token: str
    expires_in: int


def _signature(binding: str, issued_at: int, nonce: str, signing_key: str) -> str:
    message = f"{len(binding)}!{binding}!{issued_at}!{len(nonce)}!{nonce}".encode()
    digest = hmac.new(signing_key.encode("utf-8"), message, hashlib.sha256).digest()
    return base64.urlsafe_b64encode(digest).rstrip(b"=").decode("ascii")


def create_csrf_token(binding: str, signing_key: str, *, now: datetime | None = None) -> str:
    issued_at = int((now or datetime.now(UTC)).timestamp())
    nonce = secrets.token_urlsafe(32)
    signature = _signature(binding, issued_at, nonce, signing_key)
    return f"v1.{issued_at}.{nonce}.{signature}"


def validate_csrf_token(
    token: str,
    binding: str,
    signing_key: str,
    *,
    max_age: timedelta,
    now: datetime | None = None,
) -> bool:
    if len(token) > 512:
        return False
    try:
        version, raw_issued_at, nonce, supplied_signature = token.split(".")
        issued_at = int(raw_issued_at)
    except (ValueError, TypeError):
        return False
    if version != "v1" or len(nonce) < 32:
        return False
    age_seconds = int((now or datetime.now(UTC)).timestamp()) - issued_at
    if age_seconds < -30 or age_seconds > int(max_age.total_seconds()):
        return False
    expected_signature = _signature(binding, issued_at, nonce, signing_key)
    return hmac.compare_digest(supplied_signature, expected_signature)


def browser_source_origin(headers: Headers) -> str | None:
    raw_origin = headers.get("origin")
    if raw_origin is not None:
        if raw_origin == "null":
            return None
        parsed = urlsplit(raw_origin)
        if parsed.path or parsed.query or parsed.fragment:
            return None
    else:
        raw_referer = headers.get("referer")
        if raw_referer is None:
            return None
        parsed = urlsplit(raw_referer)
    if (
        parsed.scheme not in {"http", "https"}
        or parsed.hostname is None
        or parsed.username is not None
        or parsed.password is not None
    ):
        return None
    return f"{parsed.scheme.lower()}://{parsed.netloc.lower()}"


def browser_source_is_allowed(headers: Headers, settings: Settings) -> bool:
    return browser_source_origin(headers) in settings.cors_allowed_origins


def set_csrf_cookies(response: Response, settings: Settings, binding: str, token: str) -> None:
    response.set_cookie(
        settings.csrf_binding_cookie_name,
        binding,
        max_age=settings.csrf_token_ttl_seconds,
        path="/",
        secure=settings.secure_cookies,
        httponly=True,
        samesite="lax",
    )
    response.set_cookie(
        settings.csrf_cookie_name,
        token,
        max_age=settings.csrf_token_ttl_seconds,
        path="/",
        secure=settings.secure_cookies,
        httponly=False,
        samesite="lax",
    )


class CSRFMiddleware:
    def __init__(self, app: ASGIApp, settings: Settings) -> None:
        self.app = app
        self.settings = settings

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if (
            scope["type"] != "http"
            or scope.get("method") in SAFE_METHODS
            or not str(scope.get("path", "")).startswith("/api/v1")
        ):
            await self.app(scope, receive, send)
            return

        request = Request(scope, receive=receive)
        binding = request.cookies.get(self.settings.csrf_binding_cookie_name)
        cookie_token = request.cookies.get(self.settings.csrf_cookie_name)
        header_token = request.headers.get("x-csrf-token")
        valid = (
            browser_source_is_allowed(request.headers, self.settings)
            and binding is not None
            and cookie_token is not None
            and header_token is not None
            and hmac.compare_digest(cookie_token, header_token)
            and validate_csrf_token(
                header_token,
                binding,
                self.settings.csrf_signing_key,
                max_age=timedelta(seconds=self.settings.csrf_token_ttl_seconds),
            )
        )
        if not valid:
            response = error_response(CSRF_INVALID, request_id_from_scope(scope))
            await response(scope, receive, send)
            return
        await self.app(scope, receive, send)
