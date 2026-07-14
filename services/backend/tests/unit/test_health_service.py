from __future__ import annotations

import pytest
from stayza.health.models import CheckStatus
from stayza.health.service import HealthService


class FakeProbe:
    def __init__(self, name: str, healthy: bool) -> None:
        self.name = name
        self.healthy = healthy

    async def check(self) -> CheckStatus:
        return CheckStatus(
            name=self.name,
            status="up" if self.healthy else "down",
            latency_ms=1,
        )


@pytest.mark.unit
@pytest.mark.asyncio
async def test_readiness_is_ready_when_required_dependencies_are_up() -> None:
    service = HealthService(FakeProbe("database", True), FakeProbe("redis", True))
    result = await service.readiness()
    assert result.status == "ready"
    assert [check.name for check in result.checks] == ["database", "redis"]


@pytest.mark.unit
@pytest.mark.asyncio
async def test_readiness_is_not_ready_when_a_dependency_is_down() -> None:
    service = HealthService(FakeProbe("database", True), FakeProbe("redis", False))
    result = await service.readiness()
    assert result.status == "not_ready"
