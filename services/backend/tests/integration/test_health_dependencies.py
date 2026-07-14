from __future__ import annotations

import httpx
import pytest


@pytest.mark.integration
@pytest.mark.asyncio
async def test_readiness_reports_real_database_and_redis() -> None:
    async with httpx.AsyncClient(base_url="http://localhost:8000") as client:
        response = await client.get("/health/ready")
    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "ready"
    assert {item["name"]: item["status"] for item in payload["checks"]} == {
        "database": "up",
        "redis": "up",
    }
