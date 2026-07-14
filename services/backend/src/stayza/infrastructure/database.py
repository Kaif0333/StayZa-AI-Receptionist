from __future__ import annotations

from time import perf_counter
from typing import Literal

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine

from stayza.health.models import CheckStatus


class DatabaseProbe:
    name = "database"

    def __init__(self, engine: AsyncEngine) -> None:
        self._engine = engine

    async def check(self) -> CheckStatus:
        started = perf_counter()
        status: Literal["up", "down"]
        try:
            async with self._engine.connect() as connection:
                await connection.execute(text("SELECT 1"))
            status = "up"
        except Exception:
            status = "down"
        latency = max(0, round((perf_counter() - started) * 1000))
        return CheckStatus(name=self.name, status=status, latency_ms=latency)


def create_database_engine(url: str) -> AsyncEngine:
    return create_async_engine(url, pool_pre_ping=True)
