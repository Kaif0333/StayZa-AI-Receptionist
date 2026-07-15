from __future__ import annotations

import asyncio

from pydantic_settings import BaseSettings, SettingsConfigDict
from redis.asyncio import Redis
from stayza.config import get_settings
from stayza.infrastructure.database import assert_local_redis_target

AUTH_KEY_PATTERN = "stayza:auth:*"


class LocalEnvironment(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_env: str = "local"


async def clear_local_auth_state() -> int:
    if LocalEnvironment().app_env != "local":
        raise RuntimeError("Local authentication state cleanup is permitted only in APP_ENV=local")

    settings = get_settings()
    assert_local_redis_target(app_env=settings.app_env, redis_url=settings.redis_url)
    redis = Redis.from_url(settings.redis_url, decode_responses=False)
    deleted = 0
    try:
        keys = [key async for key in redis.scan_iter(match=AUTH_KEY_PATTERN, count=100)]
        if keys:
            deleted = int(await redis.delete(*keys))
    finally:
        await redis.aclose()
    return deleted


if __name__ == "__main__":
    deleted_count = asyncio.run(clear_local_auth_state())
    print(f"Cleared {deleted_count} synthetic local authentication state entries.")
