from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware
from starlette.types import ASGIApp

from stayza.api.router import router as api_router
from stayza.auth.csrf import CSRFMiddleware
from stayza.common.errors import SafeExceptionBoundaryMiddleware, install_exception_handlers
from stayza.common.request_context import RequestContextMiddleware
from stayza.common.security_headers import SecurityHeadersMiddleware
from stayza.config import Settings, get_settings
from stayza.health.router import router as health_router
from stayza.health.service import HealthService
from stayza.infrastructure.database import DatabaseProbe, create_database_engine
from stayza.infrastructure.redis import RedisProbe, create_redis_client


class StayZaFastAPI(FastAPI):
    stayza_settings: Settings

    def build_middleware_stack(self) -> ASGIApp:
        stack = super().build_middleware_stack()
        stack = CSRFMiddleware(stack, self.stayza_settings)
        stack = SafeExceptionBoundaryMiddleware(stack)
        stack = CORSMiddleware(
            stack,
            allow_origins=list(self.stayza_settings.cors_allowed_origins),
            allow_credentials=True,
            allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
            allow_headers=[
                "Accept",
                "Content-Type",
                "Idempotency-Key",
                "X-CSRF-Token",
                "X-Request-ID",
                "X-Trace-ID",
            ],
            expose_headers=["X-Request-ID", "X-Trace-ID"],
            max_age=600,
        )
        stack = SecurityHeadersMiddleware(stack, self.stayza_settings)
        return RequestContextMiddleware(stack)


def create_app(settings: Settings | None = None) -> FastAPI:
    active = settings or get_settings()
    database_engine = create_database_engine(active.database_url)
    redis_client = create_redis_client(active.redis_url)

    @asynccontextmanager
    async def lifespan(_application: FastAPI) -> AsyncIterator[None]:
        try:
            yield
        finally:
            try:
                await redis_client.aclose()
            finally:
                await database_engine.dispose()

    app = StayZaFastAPI(
        title="StayZa API",
        version=active.app_version,
        lifespan=lifespan,
        debug=False,
        docs_url="/docs" if not active.secure_cookies else None,
        redoc_url=None,
        openapi_url="/openapi.json" if not active.secure_cookies else None,
    )
    app.stayza_settings = active
    install_exception_handlers(app)
    database_probe = DatabaseProbe(database_engine)
    redis_probe = RedisProbe(redis_client)
    app.state.settings = active
    app.state.database_probe = database_probe
    app.state.redis_probe = redis_probe
    app.state.health = HealthService(database_probe, redis_probe)
    app.include_router(api_router)
    app.include_router(health_router)
    return app


app = create_app()
