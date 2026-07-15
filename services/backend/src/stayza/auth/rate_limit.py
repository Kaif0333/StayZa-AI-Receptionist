from __future__ import annotations

import base64
import hashlib
import hmac
from dataclasses import dataclass

from redis.asyncio import Redis
from redis.exceptions import RedisError

_ENFORCE_SCRIPT = """
local blocked_ttl = redis.call('ttl', KEYS[1])
if blocked_ttl > 0 then
  return {0, blocked_ttl}
end
local current = redis.call('incr', KEYS[2])
if current == 1 then
  redis.call('expire', KEYS[2], ARGV[2])
end
local window_ttl = redis.call('ttl', KEYS[2])
if current > tonumber(ARGV[1]) then
  return {0, math.max(window_ttl, 1)}
end
return {1, math.max(window_ttl, 1)}
"""

_FAILURE_SCRIPT = """
local failures = redis.call('incr', KEYS[1])
if failures == 1 then
  redis.call('expire', KEYS[1], ARGV[1])
end
local delay = 0
if failures >= 3 then
  delay = math.min(2 ^ (failures - 3), tonumber(ARGV[2]))
  redis.call('set', KEYS[2], '1', 'EX', delay)
end
return delay
"""


class AuthRateLimitError(RuntimeError):
    def __init__(self, retry_after: int) -> None:
        super().__init__("Authentication request is rate limited")
        self.retry_after = max(1, retry_after)


class AuthRateLimitUnavailable(RuntimeError):
    pass


def fingerprint_dimension(purpose: str, value: str, pepper: str) -> str:
    if not purpose or not value or len(pepper.encode("utf-8")) < 32:
        raise ValueError("Rate-limit fingerprint input is invalid")
    message = f"{len(purpose)}!{purpose}!{len(value)}!{value}".encode()
    digest = hmac.new(pepper.encode(), message, hashlib.sha256).digest()
    return base64.urlsafe_b64encode(digest).rstrip(b"=").decode("ascii")


@dataclass(frozen=True, slots=True)
class RateLimitDimensions:
    identifier: str
    ip_address: str


class RedisAuthRateLimiter:
    def __init__(
        self,
        redis: Redis,
        *,
        pepper: str,
        request_limit: int,
        window_seconds: int,
        failure_window_seconds: int,
        max_backoff_seconds: int,
    ) -> None:
        self._redis = redis
        self._pepper = pepper
        self._request_limit = request_limit
        self._window_seconds = window_seconds
        self._failure_window_seconds = failure_window_seconds
        self._max_backoff_seconds = max_backoff_seconds

    async def enforce(self, operation: str, dimensions: RateLimitDimensions) -> None:
        try:
            for dimension_name, raw_value in (
                ("identifier", dimensions.identifier),
                ("ip", dimensions.ip_address),
            ):
                fingerprint = fingerprint_dimension(
                    f"{operation}-{dimension_name}", raw_value, self._pepper
                )
                allowed, retry_after = await self._redis.eval(
                    _ENFORCE_SCRIPT,
                    2,
                    f"stayza:auth:backoff:{operation}:{dimension_name}:{fingerprint}",
                    f"stayza:auth:window:{operation}:{dimension_name}:{fingerprint}",
                    self._request_limit,
                    self._window_seconds,
                )
                if int(allowed) != 1:
                    raise AuthRateLimitError(int(retry_after))
        except AuthRateLimitError:
            raise
        except (RedisError, TypeError, ValueError) as error:
            raise AuthRateLimitUnavailable from error

    async def record_failure(self, operation: str, identifier: str) -> int:
        fingerprint = fingerprint_dimension(f"{operation}-identifier", identifier, self._pepper)
        try:
            delay = await self._redis.eval(
                _FAILURE_SCRIPT,
                2,
                f"stayza:auth:failures:{operation}:{fingerprint}",
                f"stayza:auth:backoff:{operation}:identifier:{fingerprint}",
                self._failure_window_seconds,
                self._max_backoff_seconds,
            )
            return int(delay)
        except (RedisError, TypeError, ValueError) as error:
            raise AuthRateLimitUnavailable from error

    async def clear_failures(self, operation: str, identifier: str) -> None:
        fingerprint = fingerprint_dimension(f"{operation}-identifier", identifier, self._pepper)
        try:
            await self._redis.delete(
                f"stayza:auth:failures:{operation}:{fingerprint}",
                f"stayza:auth:backoff:{operation}:identifier:{fingerprint}",
            )
        except RedisError as error:
            raise AuthRateLimitUnavailable from error
