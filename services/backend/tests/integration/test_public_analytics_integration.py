from __future__ import annotations

import secrets
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import cast

import httpx
import pytest
from pydantic import SecretStr
from sqlalchemy import text
from stayza.config import Settings, get_migration_settings, get_settings
from stayza.infrastructure.database import create_database_engine
from stayza.main import create_app

ORIGIN = "http://localhost:3000"


def enabled_settings(
    *,
    request_limit: int = 60,
    redis_url: str | None = None,
) -> Settings:
    defaults = get_settings()
    return Settings(
        app_env="test",
        redis_url=redis_url or defaults.redis_url,
        rate_limit_pepper=SecretStr(f"analytics-test-{secrets.token_urlsafe(32)}"),
        public_analytics_enabled=True,
        public_analytics_operational_ready=True,
        public_analytics_allowed_hosts=("test",),
        public_analytics_rate_limit_requests=request_limit,
        public_analytics_rate_limit_window_seconds=60,
        public_analytics_monthly_event_cap=1000,
        public_analytics_retention_days=30,
    )


async def clear_metrics() -> None:
    engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with engine.begin() as connection:
            await connection.execute(text("DELETE FROM public.public_marketing_metrics"))
    finally:
        await engine.dispose()


async def csrf(client: httpx.AsyncClient) -> str:
    response = await client.get("/api/v1/security/csrf", headers={"Origin": ORIGIN})
    assert response.status_code == 200
    return cast(str, response.json()["csrf_token"])


def event(**overrides: object) -> dict[str, object]:
    payload: dict[str, object] = {
        "event_name": "page_view",
        "route_path": "/pricing",
        "consent_given": True,
        "consent_version": "stayza-public-analytics-v1",
    }
    payload.update(overrides)
    return payload


@pytest.mark.integration
@pytest.mark.asyncio
async def test_public_analytics_stores_only_bounded_aggregates_and_purges_retention(
    tmp_path: Path,
) -> None:
    del tmp_path
    await clear_metrics()
    engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with engine.begin() as connection:
            await connection.execute(
                text(
                    "INSERT INTO public.public_marketing_metrics "
                    "(metric_day, event_name, route_path, event_count) "
                    "VALUES (:metric_day, 'page_view', '/', 4)"
                ),
                {"metric_day": datetime.now(UTC).date() - timedelta(days=31)},
            )
    finally:
        await engine.dispose()

    application = create_app(enabled_settings())
    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=application),
        base_url="http://test",
    ) as client:
        token = await csrf(client)
        headers = {"Origin": ORIGIN, "X-CSRF-Token": token}
        first = await client.post(
            "/api/v1/public/analytics",
            headers=headers,
            json=event(),
        )
        second = await client.post(
            "/api/v1/public/analytics",
            headers=headers,
            json=event(),
        )
        another = await client.post(
            "/api/v1/public/analytics",
            headers=headers,
            json=event(event_name="primary_cta"),
        )

    assert first.status_code == second.status_code == another.status_code == 202
    engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with engine.connect() as connection:
            rows = (
                await connection.execute(
                    text(
                        "SELECT event_name, route_path, event_count "
                        "FROM public.public_marketing_metrics ORDER BY event_name"
                    )
                )
            ).mappings()
            assert [dict(row) for row in rows] == [
                {"event_name": "page_view", "route_path": "/pricing", "event_count": 2},
                {"event_name": "primary_cta", "route_path": "/pricing", "event_count": 1},
            ]
            columns = {
                str(value)
                for value in (
                    await connection.scalars(
                        text(
                            "SELECT column_name FROM information_schema.columns "
                            "WHERE table_schema = 'public' "
                            "AND table_name = 'public_marketing_metrics'"
                        )
                    )
                )
            }
            assert not columns.intersection(
                {
                    "ip_address",
                    "user_agent",
                    "visitor_id",
                    "referrer",
                    "query_string",
                    "form_content",
                }
            )
    finally:
        await engine.dispose()


@pytest.mark.integration
@pytest.mark.asyncio
async def test_public_analytics_fails_closed_for_consent_boundary_rate_and_outage() -> None:
    await clear_metrics()
    application = create_app(enabled_settings(request_limit=1))
    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=application),
        base_url="http://test",
    ) as client:
        token = await csrf(client)
        headers = {"Origin": ORIGIN, "X-CSRF-Token": token}
        invalid_path = await client.post(
            "/api/v1/public/analytics",
            headers=headers,
            json=event(route_path="/login"),
        )
        denied_consent = await client.post(
            "/api/v1/public/analytics",
            headers=headers,
            json=event(consent_given=False),
        )
        accepted = await client.post(
            "/api/v1/public/analytics",
            headers=headers,
            json=event(),
        )
        rate_limited = await client.post(
            "/api/v1/public/analytics",
            headers=headers,
            json=event(event_name="primary_cta"),
        )
        oversized = await client.post(
            "/api/v1/public/analytics",
            headers=headers | {"Content-Type": "application/json"},
            content=b"{" + b"x" * 2048 + b"}",
        )

    assert invalid_path.status_code == denied_consent.status_code == 422
    assert accepted.status_code == 202
    assert rate_limited.status_code == 429
    assert oversized.status_code == 400
    assert oversized.json()["error"]["code"] == "REQUEST_REJECTED"

    outage = create_app(enabled_settings(redis_url="redis://:unused@127.0.0.1:1/0"))
    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=outage),
        base_url="http://test",
    ) as client:
        token = await csrf(client)
        response = await client.post(
            "/api/v1/public/analytics",
            headers={"Origin": ORIGIN, "X-CSRF-Token": token},
            json=event(),
        )
    assert response.status_code == 503
    assert response.json()["error"]["code"] == "PROVIDER_TEMPORARILY_UNAVAILABLE"
