from __future__ import annotations

from dataclasses import dataclass
from typing import Annotated, cast

from fastapi import Depends, Request

from stayza.auth.csrf import browser_source_is_allowed
from stayza.common.errors import CSRF_INVALID, APIError
from stayza.common.request_context import request_id_from_scope, trace_id_from_scope
from stayza.config import Settings


@dataclass(frozen=True, slots=True)
class RequestIdentifiers:
    request_id: str
    trace_id: str


def active_settings(request: Request) -> Settings:
    return cast(Settings, request.app.state.settings)


def request_identifiers(request: Request) -> RequestIdentifiers:
    return RequestIdentifiers(
        request_id=request_id_from_scope(request.scope),
        trace_id=trace_id_from_scope(request.scope),
    )


def require_allowed_browser_source(
    request: Request,
    settings: Annotated[Settings, Depends(active_settings)],
) -> None:
    if not browser_source_is_allowed(request.headers, settings):
        raise APIError(CSRF_INVALID)


SettingsDependency = Annotated[Settings, Depends(active_settings)]
BrowserSourceDependency = Annotated[None, Depends(require_allowed_browser_source)]
