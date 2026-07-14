from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from stayza.config import Settings, get_settings
from stayza.health.router import router as health_router
from stayza.health.service import HealthService
from stayza.infrastructure.database import DatabaseProbe, create_database_engine
from stayza.infrastructure.redis import RedisProbe, create_redis_client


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

    app = FastAPI(title="StayZa API", version=active.app_version, lifespan=lifespan)
    database_probe = DatabaseProbe(database_engine)
    redis_probe = RedisProbe(redis_client)
    app.state.settings = active
    app.state.database_probe = database_probe
    app.state.redis_probe = redis_probe
    app.state.health = HealthService(database_probe, redis_probe)
    app.include_router(health_router)
    return app


app = create_app()
