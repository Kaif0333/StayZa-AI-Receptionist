from __future__ import annotations

from time import perf_counter
from typing import Literal

from redis.asyncio import Redis

from stayza.health.models import CheckStatus


class RedisProbe:
    name = "redis"

    def __init__(self, client: Redis) -> None:
        self._client = client

    async def check(self) -> CheckStatus:
        started = perf_counter()
        status: Literal["up", "down"]
        try:
            await self._client.ping()
            status = "up"
        except Exception:
            status = "down"
        latency = max(0, round((perf_counter() - started) * 1000))
        return CheckStatus(name=self.name, status=status, latency_ms=latency)


def create_redis_client(url: str) -> Redis:
    return Redis.from_url(url, decode_responses=True)
