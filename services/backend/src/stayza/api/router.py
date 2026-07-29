from __future__ import annotations

import secrets
from typing import Any

from fastapi import APIRouter, Response

from stayza.analytics.router import router as analytics_router
from stayza.api.dependencies import BrowserSourceDependency, SettingsDependency
from stayza.audit.router import router as audit_router
from stayza.auth.csrf import CsrfTokenPayload, create_csrf_token, set_csrf_cookies
from stayza.auth.router import router as auth_router
from stayza.common.errors import ErrorEnvelope
from stayza.leads.router import router as leads_router
from stayza.properties.router import router as properties_router
from stayza.support.router import router as support_router
from stayza.tenancy.router import router as tenancy_router

COMMON_ERROR_RESPONSES: dict[int | str, dict[str, Any]] = {
    status_code: {"model": ErrorEnvelope}
    for status_code in (400, 401, 403, 404, 405, 409, 422, 429, 500, 503)
}

router = APIRouter(
    prefix="/api/v1",
    tags=["api-v1"],
    responses=COMMON_ERROR_RESPONSES,
)
router.include_router(auth_router)
router.include_router(tenancy_router)
router.include_router(properties_router)
router.include_router(support_router)
router.include_router(audit_router)
router.include_router(leads_router)
router.include_router(analytics_router)


@router.get("")
async def api_root() -> dict[str, str]:
    return {"service": "stayza-backend", "version": "v1"}


@router.get("/security/csrf", response_model=CsrfTokenPayload)
async def csrf_token(
    response: Response,
    settings: SettingsDependency,
    _browser_source: BrowserSourceDependency,
) -> CsrfTokenPayload:
    binding = secrets.token_urlsafe(32)
    token = create_csrf_token(binding, settings.csrf_signing_key)
    set_csrf_cookies(response, settings, binding, token)
    return CsrfTokenPayload(csrf_token=token, expires_in=settings.csrf_token_ttl_seconds)
