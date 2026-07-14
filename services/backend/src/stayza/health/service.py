from __future__ import annotations

import asyncio
from typing import Protocol

from stayza.health.models import CheckStatus, ReadinessStatus


class HealthProbe(Protocol):
    name: str

    async def check(self) -> CheckStatus:
        raise NotImplementedError


class HealthService:
    def __init__(self, database: HealthProbe, redis: HealthProbe) -> None:
        self._database = database
        self._redis = redis

    async def readiness(self) -> ReadinessStatus:
        checks = list(await asyncio.gather(self._database.check(), self._redis.check()))
        ready = all(check.status == "up" for check in checks)
        return ReadinessStatus(
            status="ready" if ready else "not_ready",
            checks=checks,
        )
