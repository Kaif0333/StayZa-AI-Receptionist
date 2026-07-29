from __future__ import annotations

import httpx
import pytest
from stayza.main import create_app


@pytest.mark.integration
@pytest.mark.asyncio
async def test_readiness_reports_real_database_and_redis() -> None:
    application = create_app()
    transport = httpx.ASGITransport(app=application, raise_app_exceptions=False)
    try:
        async with httpx.AsyncClient(
            transport=transport,
            base_url="http://test",
        ) as client:
            response = await client.get("/health/ready")
    finally:
        await application.state.redis_client.aclose()
        await application.state.database_engine.dispose()

    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "ready"
    assert {item["name"]: item["status"] for item in payload["checks"]} == {
        "database": "up",
        "redis": "up",
    }
