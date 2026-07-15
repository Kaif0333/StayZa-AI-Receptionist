from __future__ import annotations

import hashlib
import logging
from collections.abc import Mapping
from dataclasses import dataclass

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from starlette.exceptions import HTTPException as StarletteHTTPException
from starlette.types import ASGIApp, Message, Receive, Scope, Send

from stayza.common.request_context import request_id_from_scope, trace_id_from_scope

logger = logging.getLogger("stayza.api.errors")


class FieldError(BaseModel):
    code: str
    field: str
    message: str


class ErrorBody(BaseModel):
    code: str
    message: str
    field_errors: list[FieldError]
    retryable: bool
    support_reference: str


class ErrorEnvelope(BaseModel):
    error: ErrorBody


@dataclass(frozen=True, slots=True)
class ErrorSpec:
    code: str
    status_code: int
    message: str
    retryable: bool = False


AUTHENTICATION_REQUIRED = ErrorSpec("AUTHENTICATION_REQUIRED", 401, "Sign in to continue.")
AUTH_INVALID_CREDENTIALS = ErrorSpec(
    "AUTH_INVALID_CREDENTIALS", 401, "Email/phone or password is incorrect."
)
AUTH_VERIFICATION_INVALID = ErrorSpec(
    "AUTH_VERIFICATION_INVALID",
    400,
    "This verification link is invalid or expired.",
)
AUTH_SESSION_EXPIRED = ErrorSpec(
    "AUTH_SESSION_EXPIRED", 401, "Your session has expired. Sign in again."
)
AUTH_SESSION_REVOKED = ErrorSpec(
    "AUTH_SESSION_REVOKED", 401, "This session is no longer active. Sign in again."
)
AUTH_REFRESH_REUSE_DETECTED = ErrorSpec(
    "AUTH_REFRESH_REUSE_DETECTED", 401, "This session is no longer active. Sign in again."
)
AUTH_RATE_LIMITED = ErrorSpec(
    "AUTH_RATE_LIMITED", 429, "Too many attempts. Try again shortly.", True
)
AUTH_RECOVERY_INVALID = ErrorSpec(
    "AUTH_RECOVERY_INVALID", 400, "This password reset link is invalid or expired."
)
AUTH_MFA_REQUIRED = ErrorSpec("AUTH_MFA_REQUIRED", 401, "Complete verification to continue.", True)
CSRF_INVALID = ErrorSpec("CSRF_INVALID", 403, "Refresh the page and try again.")
FORBIDDEN = ErrorSpec("FORBIDDEN", 403, "You do not have permission for this action.")
PERMISSION_DENIED = ErrorSpec(
    "PERMISSION_DENIED", 403, "You do not have permission for this action."
)
RESOURCE_NOT_FOUND = ErrorSpec("RESOURCE_NOT_FOUND", 404, "The requested item was not found.")
TENANT_CONTEXT_REQUIRED = ErrorSpec(
    "TENANT_CONTEXT_REQUIRED", 400, "Choose an organization or property and try again."
)
METHOD_NOT_ALLOWED = ErrorSpec("METHOD_NOT_ALLOWED", 405, "This request method is not allowed.")
VALIDATION_ERROR = ErrorSpec("VALIDATION_ERROR", 422, "Correct the highlighted fields.")
REQUEST_REJECTED = ErrorSpec("REQUEST_REJECTED", 400, "The request could not be accepted.")
RESOURCE_CHANGED = ErrorSpec(
    "RESOURCE_CHANGED", 409, "This information changed. Refresh and try again.", True
)
VERSION_CONFLICT = ErrorSpec(
    "VERSION_CONFLICT", 409, "This information changed. Refresh and try again.", True
)
SUPPORT_GRANT_REQUIRED = ErrorSpec(
    "SUPPORT_GRANT_REQUIRED", 403, "An active support grant is required for this action."
)
SUPPORT_GRANT_EXPIRED = ErrorSpec(
    "SUPPORT_GRANT_EXPIRED", 403, "This support grant has expired. Request a new grant."
)
IDEMPOTENCY_CONFLICT = ErrorSpec(
    "IDEMPOTENCY_CONFLICT", 409, "This request key was already used for another action."
)
RATE_LIMITED = ErrorSpec("RATE_LIMITED", 429, "Too many requests. Try again shortly.", True)
PROVIDER_UNAVAILABLE = ErrorSpec(
    "PROVIDER_TEMPORARILY_UNAVAILABLE", 503, "The service is temporarily unavailable.", True
)
INTERNAL_ERROR = ErrorSpec(
    "INTERNAL_ERROR",
    500,
    "Something went wrong. Use the support reference if you contact us.",
)

IMPLEMENTED_ERROR_SPECS: tuple[ErrorSpec, ...] = (
    AUTHENTICATION_REQUIRED,
    AUTH_INVALID_CREDENTIALS,
    AUTH_VERIFICATION_INVALID,
    AUTH_SESSION_EXPIRED,
    AUTH_SESSION_REVOKED,
    AUTH_REFRESH_REUSE_DETECTED,
    AUTH_RATE_LIMITED,
    AUTH_RECOVERY_INVALID,
    AUTH_MFA_REQUIRED,
    CSRF_INVALID,
    FORBIDDEN,
    PERMISSION_DENIED,
    RESOURCE_NOT_FOUND,
    TENANT_CONTEXT_REQUIRED,
    METHOD_NOT_ALLOWED,
    VALIDATION_ERROR,
    REQUEST_REJECTED,
    RESOURCE_CHANGED,
    VERSION_CONFLICT,
    SUPPORT_GRANT_REQUIRED,
    SUPPORT_GRANT_EXPIRED,
    IDEMPOTENCY_CONFLICT,
    RATE_LIMITED,
    PROVIDER_UNAVAILABLE,
    INTERNAL_ERROR,
)

_HTTP_ERROR_SPECS = {
    400: REQUEST_REJECTED,
    401: AUTHENTICATION_REQUIRED,
    403: FORBIDDEN,
    404: RESOURCE_NOT_FOUND,
    405: METHOD_NOT_ALLOWED,
    409: RESOURCE_CHANGED,
    429: RATE_LIMITED,
    503: PROVIDER_UNAVAILABLE,
}
_SAFE_HTTP_HEADERS = {"allow", "retry-after", "www-authenticate"}


class APIError(Exception):
    def __init__(
        self,
        spec: ErrorSpec,
        *,
        field_errors: list[FieldError] | None = None,
        headers: dict[str, str] | None = None,
    ) -> None:
        super().__init__(spec.code)
        self.spec = spec
        self.field_errors = field_errors or []
        self.headers = headers or {}


def _support_reference(request_id: str) -> str:
    digest = hashlib.blake2s(request_id.encode("utf-8"), digest_size=5).hexdigest().upper()
    return f"SZ-{digest}"


def error_response(
    spec: ErrorSpec,
    request_id: str,
    *,
    field_errors: list[FieldError] | None = None,
    headers: dict[str, str] | None = None,
) -> JSONResponse:
    envelope = ErrorEnvelope(
        error=ErrorBody(
            code=spec.code,
            message=spec.message,
            field_errors=field_errors or [],
            retryable=spec.retryable,
            support_reference=_support_reference(request_id),
        )
    )
    return JSONResponse(
        status_code=spec.status_code,
        content=envelope.model_dump(mode="json"),
        headers=headers,
    )


def _field_errors(exception: RequestValidationError) -> list[FieldError]:
    normalized: list[FieldError] = []
    for item in exception.errors():
        location = ".".join(str(part) for part in item.get("loc", ())) or "request"
        code = str(item.get("type", "invalid"))
        message = "This field is required." if code == "missing" else "Enter a valid value."
        normalized.append(FieldError(code=code, field=location, message=message))
    return normalized


def _safe_http_headers(headers: Mapping[str, str] | None) -> dict[str, str]:
    if headers is None:
        return {}
    return {key: value for key, value in headers.items() if key.lower() in _SAFE_HTTP_HEADERS}


def _log_unhandled(scope: Scope, exception: Exception) -> None:
    state = scope.setdefault("state", {})
    if state.get("exception_logged") is True:
        return
    state["exception_logged"] = True
    logger.error(
        "Unhandled request failure exception_type=%s request_id=%s trace_id=%s",
        type(exception).__name__,
        request_id_from_scope(scope),
        trace_id_from_scope(scope),
    )


def install_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(APIError)
    async def handle_api_error(request: Request, exception: APIError) -> JSONResponse:
        return error_response(
            exception.spec,
            request_id_from_scope(request.scope),
            field_errors=exception.field_errors,
            headers=exception.headers,
        )

    @app.exception_handler(RequestValidationError)
    async def handle_validation_error(
        request: Request, exception: RequestValidationError
    ) -> JSONResponse:
        return error_response(
            VALIDATION_ERROR,
            request_id_from_scope(request.scope),
            field_errors=_field_errors(exception),
        )

    @app.exception_handler(StarletteHTTPException)
    async def handle_http_error(
        request: Request, exception: StarletteHTTPException
    ) -> JSONResponse:
        spec = _HTTP_ERROR_SPECS.get(exception.status_code)
        if spec is None:
            spec = REQUEST_REJECTED if exception.status_code < 500 else INTERNAL_ERROR
        return error_response(
            spec,
            request_id_from_scope(request.scope),
            headers=_safe_http_headers(exception.headers),
        )

    @app.exception_handler(Exception)
    async def handle_unhandled_error(request: Request, exception: Exception) -> JSONResponse:
        _log_unhandled(request.scope, exception)
        return error_response(INTERNAL_ERROR, request_id_from_scope(request.scope))


class SafeExceptionBoundaryMiddleware:
    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        response_started = False

        async def tracked_send(message: Message) -> None:
            nonlocal response_started
            if message["type"] == "http.response.start":
                response_started = True
            await send(message)

        try:
            await self.app(scope, receive, tracked_send)
        except Exception as exception:
            if scope["type"] != "http":
                raise
            _log_unhandled(scope, exception)
            if not response_started:
                response = error_response(INTERNAL_ERROR, request_id_from_scope(scope))
                await response(scope, receive, send)
