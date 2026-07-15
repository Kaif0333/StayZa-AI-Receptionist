from __future__ import annotations

from ipaddress import ip_address
from time import perf_counter
from typing import Literal
from urllib.parse import urlsplit

from sqlalchemy import text
from sqlalchemy.engine import make_url
from sqlalchemy.exc import ArgumentError
from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine

from stayza.health.models import CheckStatus

LOCAL_MIGRATION_TARGET_ERROR = (
    "Destructive migration checks require APP_ENV=local and a postgresql+asyncpg "
    "stayza_local database on a loopback host using the stayza_local role."
)
LOCAL_AUTH_TOOLING_TARGET_ERROR = (
    "Local authentication tooling requires APP_ENV=local, loopback stayza_local PostgreSQL "
    "targets on port 5432 with approved roles, and Redis database 0 on loopback port 6379."
)


def _is_loopback_host(host: str | None) -> bool:
    if host is None:
        return False
    normalized = host.rstrip(".").lower()
    if normalized == "localhost":
        return True
    try:
        return ip_address(normalized).is_loopback
    except ValueError:
        return False


def _assert_local_database_target(
    *,
    app_env: str,
    database_url: str,
    expected_username: str,
    error_message: str,
) -> None:
    try:
        target = make_url(database_url)
    except (ArgumentError, TypeError, ValueError):
        raise RuntimeError(error_message) from None

    if not (
        app_env == "local"
        and target.drivername == "postgresql+asyncpg"
        and target.username == expected_username
        and target.database == "stayza_local"
        and target.port == 5432
        and not target.query
        and _is_loopback_host(target.host)
    ):
        raise RuntimeError(error_message)


def assert_local_migration_target(*, app_env: str, database_url: str) -> None:
    _assert_local_database_target(
        app_env=app_env,
        database_url=database_url,
        expected_username="stayza_local",
        error_message=LOCAL_MIGRATION_TARGET_ERROR,
    )


def assert_local_runtime_database_target(*, app_env: str, database_url: str) -> None:
    _assert_local_database_target(
        app_env=app_env,
        database_url=database_url,
        expected_username="stayza_app",
        error_message=LOCAL_AUTH_TOOLING_TARGET_ERROR,
    )


def assert_local_redis_target(*, app_env: str, redis_url: str) -> None:
    try:
        target = urlsplit(redis_url)
        target_port = target.port
    except (TypeError, ValueError):
        raise RuntimeError(LOCAL_AUTH_TOOLING_TARGET_ERROR) from None

    if not (
        app_env == "local"
        and target.scheme == "redis"
        and target.username in {None, ""}
        and target.password not in {None, ""}
        and _is_loopback_host(target.hostname)
        and target_port == 6379
        and target.path == "/0"
        and not target.query
        and not target.fragment
    ):
        raise RuntimeError(LOCAL_AUTH_TOOLING_TARGET_ERROR)


def assert_local_auth_tooling_targets(
    *,
    app_env: str,
    migration_database_url: str,
    database_url: str,
    redis_url: str,
) -> None:
    _assert_local_database_target(
        app_env=app_env,
        database_url=migration_database_url,
        expected_username="stayza_local",
        error_message=LOCAL_AUTH_TOOLING_TARGET_ERROR,
    )
    assert_local_runtime_database_target(app_env=app_env, database_url=database_url)
    assert_local_redis_target(app_env=app_env, redis_url=redis_url)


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
    return create_async_engine(url, pool_pre_ping=True, hide_parameters=True)
