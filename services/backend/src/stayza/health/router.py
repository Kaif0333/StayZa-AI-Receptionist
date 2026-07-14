from __future__ import annotations

from typing import cast

from fastapi import APIRouter, Request, Response, status

from stayza.config import Settings
from stayza.health.models import CheckStatus, ReadinessStatus
from stayza.health.service import HealthService
from stayza.infrastructure.database import DatabaseProbe
from stayza.infrastructure.redis import RedisProbe
from stayza.providers.models import ProviderHealth
from stayza.providers.registry import ALL_PROVIDERS

router = APIRouter(prefix="/health", tags=["health"])


@router.get("/live")
async def live(request: Request) -> dict[str, str]:
    settings = cast(Settings, request.app.state.settings)
    return {
        "service": "stayza-backend",
        "status": "live",
        "version": settings.app_version,
    }


@router.get("/ready", response_model=ReadinessStatus)
async def ready(request: Request, response: Response) -> ReadinessStatus:
    health = cast(HealthService, request.app.state.health)
    result = await health.readiness()
    if result.status == "not_ready":
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return result


@router.get("/database", response_model=CheckStatus)
async def database(request: Request, response: Response) -> CheckStatus:
    probe = cast(DatabaseProbe, request.app.state.database_probe)
    result = await probe.check()
    if result.status == "down":
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return result


@router.get("/redis", response_model=CheckStatus)
async def redis(request: Request, response: Response) -> CheckStatus:
    probe = cast(RedisProbe, request.app.state.redis_probe)
    result = await probe.check()
    if result.status == "down":
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return result


@router.get("/providers", response_model=ProviderHealth)
async def providers(request: Request) -> ProviderHealth:
    settings = cast(Settings, request.app.state.settings)
    return ProviderHealth(
        mode=settings.provider_mode,
        status="up",
        providers=list(ALL_PROVIDERS),
    )
