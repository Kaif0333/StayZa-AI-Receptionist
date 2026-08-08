from __future__ import annotations

import httpx
import pytest
import stayza.main as main_module
from stayza.main import create_app


class FakeEngine:
    def __init__(self) -> None:
        self.disposed = False

    async def dispose(self) -> None:
        self.disposed = True


class FakeRedisClient:
    def __init__(self) -> None:
        self.closed = False

    async def aclose(self) -> None:
        self.closed = True


@pytest.mark.unit
@pytest.mark.asyncio
async def test_liveness_has_stable_safe_payload() -> None:
    transport = httpx.ASGITransport(app=create_app())
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/health/live")
    assert response.status_code == 200
    assert response.json() == {
        "service": "stayza-backend",
        "status": "live",
        "version": "0.0.0",
    }


@pytest.mark.unit
@pytest.mark.asyncio
async def test_application_lifespan_closes_dependency_clients(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    engine = FakeEngine()
    redis_client = FakeRedisClient()
    monkeypatch.setattr(
        main_module,
        "create_database_engine",
        lambda _url, **_options: engine,
    )
    monkeypatch.setattr(main_module, "create_redis_client", lambda _url: redis_client)

    application = create_app()
    async with application.router.lifespan_context(application):
        pass

    assert engine.disposed is True
    assert redis_client.closed is True
