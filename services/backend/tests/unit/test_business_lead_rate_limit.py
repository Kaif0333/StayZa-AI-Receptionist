from __future__ import annotations

from typing import Any

import pytest
from redis.exceptions import RedisError
from stayza.leads.rate_limit import (
    LeadRateLimitExceeded,
    LeadRateLimitUnavailable,
    RedisLeadRateLimiter,
)


class CapturingRedis:
    def __init__(self, result: list[int] | Exception) -> None:
        self.result = result
        self.calls: list[tuple[Any, ...]] = []

    async def eval(self, *arguments: Any) -> list[int]:
        self.calls.append(arguments)
        if isinstance(self.result, Exception):
            raise self.result
        return self.result


@pytest.mark.unit
@pytest.mark.asyncio
async def test_lead_rate_limit_uses_only_pseudonymous_ip_and_contact_keys() -> None:
    redis = CapturingRedis([1, 60])
    limiter = RedisLeadRateLimiter(
        redis,  # type: ignore[arg-type]
        pepper="lead-rate-pepper-with-at-least-32-bytes",
        ip_limit=5,
        contact_limit=3,
        window_seconds=60,
        monthly_cap=100,
    )

    await limiter.enforce(ip_address="203.0.113.42", contact="owner@example.in")

    rendered = repr(redis.calls)
    assert "203.0.113.42" not in rendered
    assert "owner@example.in" not in rendered
    assert "stayza:leads:ip:" in rendered
    assert "stayza:leads:contact:" in rendered
    assert "stayza:leads:monthly:" in rendered


@pytest.mark.unit
@pytest.mark.asyncio
async def test_lead_rate_limit_blocks_and_fails_closed_when_redis_is_unavailable() -> None:
    blocked = RedisLeadRateLimiter(
        CapturingRedis([0, 19]),  # type: ignore[arg-type]
        pepper="lead-rate-pepper-with-at-least-32-bytes",
        ip_limit=5,
        contact_limit=3,
        window_seconds=60,
        monthly_cap=100,
    )
    with pytest.raises(LeadRateLimitExceeded) as captured:
        await blocked.enforce(ip_address="203.0.113.42", contact="owner@example.in")
    assert captured.value.retry_after == 19

    unavailable = RedisLeadRateLimiter(
        CapturingRedis(RedisError("unavailable")),  # type: ignore[arg-type]
        pepper="lead-rate-pepper-with-at-least-32-bytes",
        ip_limit=5,
        contact_limit=3,
        window_seconds=60,
        monthly_cap=100,
    )
    with pytest.raises(LeadRateLimitUnavailable):
        await unavailable.enforce(ip_address="203.0.113.42", contact="owner@example.in")
