from __future__ import annotations

from datetime import UTC, datetime

from redis.asyncio import Redis
from redis.exceptions import RedisError

from stayza.auth.rate_limit import fingerprint_dimension

_ENFORCE_SCRIPT = """
local hourly = tonumber(redis.call('get', KEYS[1]) or '0')
local monthly = tonumber(redis.call('get', KEYS[2]) or '0')
if hourly >= tonumber(ARGV[1]) or monthly >= tonumber(ARGV[2]) then
  local ttl = math.max(redis.call('ttl', KEYS[1]), redis.call('ttl', KEYS[2]), 1)
  return {0, ttl}
end
local hourly_count = redis.call('incr', KEYS[1])
if hourly_count == 1 then redis.call('expire', KEYS[1], tonumber(ARGV[3])) end
local monthly_count = redis.call('incr', KEYS[2])
if monthly_count == 1 then redis.call('expire', KEYS[2], 3456000) end
return {1, math.max(redis.call('ttl', KEYS[1]), 1)}
"""


class PublicAnalyticsRateLimitExceeded(RuntimeError):
    def __init__(self, retry_after: int) -> None:
        super().__init__("Public analytics event is rate limited")
        self.retry_after = max(1, retry_after)


class PublicAnalyticsRateLimitUnavailable(RuntimeError):
    pass


class RedisPublicAnalyticsRateLimiter:
    def __init__(
        self,
        redis: Redis,
        *,
        pepper: str,
        request_limit: int,
        window_seconds: int,
        monthly_cap: int,
    ) -> None:
        if len(pepper.encode("utf-8")) < 32:
            raise ValueError("Analytics rate-limit pepper must contain at least 32 bytes")
        if min(request_limit, window_seconds, monthly_cap) < 1:
            raise ValueError("Analytics rate-limit values must be positive")
        self._redis = redis
        self._pepper = pepper
        self._request_limit = request_limit
        self._window_seconds = window_seconds
        self._monthly_cap = monthly_cap

    async def enforce(self, *, ip_address: str) -> None:
        fingerprint = fingerprint_dimension("public-analytics-ip", ip_address, self._pepper)
        month = datetime.now(UTC).strftime("%Y-%m")
        try:
            allowed, retry_after = await self._redis.eval(
                _ENFORCE_SCRIPT,
                2,
                f"stayza:analytics:ip:{fingerprint}",
                f"stayza:analytics:monthly:{month}",
                self._request_limit,
                self._monthly_cap,
                self._window_seconds,
            )
            if int(allowed) != 1:
                raise PublicAnalyticsRateLimitExceeded(int(retry_after))
        except PublicAnalyticsRateLimitExceeded:
            raise
        except (RedisError, TypeError, ValueError) as error:
            raise PublicAnalyticsRateLimitUnavailable from error
