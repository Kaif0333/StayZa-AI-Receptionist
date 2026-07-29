from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends, Request, status

from stayza.analytics.schemas import PublicAnalyticsAccepted, PublicAnalyticsEvent
from stayza.analytics.service import (
    PublicAnalyticsClientContext,
    PublicAnalyticsService,
)
from stayza.api.dependencies import DatabaseSessionDependency, SettingsDependency
from stayza.auth.csrf import browser_source_is_allowed
from stayza.common.errors import CSRF_INVALID, REQUEST_REJECTED, APIError

router = APIRouter(tags=["public-analytics"])


def analytics_service(
    request: Request,
    session: DatabaseSessionDependency,
    settings: SettingsDependency,
) -> PublicAnalyticsService:
    return PublicAnalyticsService(
        session=session,
        settings=settings,
        rate_limiter=getattr(request.app.state, "public_analytics_rate_limiter", None),
    )


PublicAnalyticsServiceDependency = Annotated[PublicAnalyticsService, Depends(analytics_service)]


def require_public_analytics_boundary(
    request: Request,
    settings: SettingsDependency,
) -> None:
    host_values = request.headers.getlist("host")
    if (
        len(host_values) != 1
        or host_values[0].strip().lower() not in settings.public_analytics_allowed_hosts
    ):
        raise APIError(REQUEST_REJECTED)
    if not browser_source_is_allowed(request.headers, settings):
        raise APIError(CSRF_INVALID)


PublicAnalyticsBoundaryDependency = Annotated[
    None,
    Depends(require_public_analytics_boundary),
]


@router.post(
    "/public/analytics",
    response_model=PublicAnalyticsAccepted,
    status_code=status.HTTP_202_ACCEPTED,
)
async def record_public_analytics_event(
    body: PublicAnalyticsEvent,
    request: Request,
    _boundary: PublicAnalyticsBoundaryDependency,
    service: PublicAnalyticsServiceDependency,
) -> PublicAnalyticsAccepted:
    return await service.record(
        body,
        client=PublicAnalyticsClientContext(
            ip_address=request.client.host if request.client is not None else "unknown-ip"
        ),
    )
