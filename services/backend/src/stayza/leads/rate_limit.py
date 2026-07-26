from __future__ import annotations

from datetime import UTC, datetime

from redis.asyncio import Redis
from redis.exceptions import RedisError

from stayza.auth.rate_limit import fingerprint_dimension

_ENFORCE_SCRIPT = """
local key_count = 3
for index = 1, key_count do
  local current = tonumber(redis.call('get', KEYS[index]) or '0')
  local limit = tonumber(ARGV[index])
  if current >= limit then
    local ttl = redis.call('ttl', KEYS[index])
    return {0, math.max(ttl, 1)}
  end
end
local response_ttl = tonumber(ARGV[4])
for index = 1, key_count do
  local current = redis.call('incr', KEYS[index])
  if current == 1 then
    local ttl = index == 3 and tonumber(ARGV[5]) or tonumber(ARGV[4])
    redis.call('expire', KEYS[index], ttl)
  end
  response_ttl = math.min(response_ttl, math.max(redis.call('ttl', KEYS[index]), 1))
end
return {1, response_ttl}
"""


class LeadRateLimitExceeded(RuntimeError):
    def __init__(self, retry_after: int) -> None:
        super().__init__("Business-lead request is rate limited")
        self.retry_after = max(1, retry_after)


class LeadRateLimitUnavailable(RuntimeError):
    pass


class RedisLeadRateLimiter:
    def __init__(
        self,
        redis: Redis,
        *,
        pepper: str,
        ip_limit: int,
        contact_limit: int,
        window_seconds: int,
        monthly_cap: int,
    ) -> None:
        if len(pepper.encode("utf-8")) < 32:
            raise ValueError("Lead rate-limit pepper must contain at least 32 bytes")
        if min(ip_limit, contact_limit, window_seconds, monthly_cap) < 1:
            raise ValueError("Lead rate-limit values must be positive")
        self._redis = redis
        self._pepper = pepper
        self._ip_limit = ip_limit
        self._contact_limit = contact_limit
        self._window_seconds = window_seconds
        self._monthly_cap = monthly_cap

    async def enforce(self, *, ip_address: str, contact: str) -> None:
        ip_fingerprint = fingerprint_dimension("business-lead-ip", ip_address, self._pepper)
        contact_fingerprint = fingerprint_dimension("business-lead-contact", contact, self._pepper)
        month = datetime.now(UTC).strftime("%Y-%m")
        try:
            allowed, retry_after = await self._redis.eval(
                _ENFORCE_SCRIPT,
                3,
                f"stayza:leads:ip:{ip_fingerprint}",
                f"stayza:leads:contact:{contact_fingerprint}",
                f"stayza:leads:monthly:{month}",
                self._ip_limit,
                self._contact_limit,
                self._monthly_cap,
                self._window_seconds,
                3456000,
            )
            if int(allowed) != 1:
                raise LeadRateLimitExceeded(int(retry_after))
        except LeadRateLimitExceeded:
            raise
        except (RedisError, TypeError, ValueError) as error:
            raise LeadRateLimitUnavailable from error
