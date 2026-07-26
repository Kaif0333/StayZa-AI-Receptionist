from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime, timedelta

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from stayza.analytics.rate_limit import (
    PublicAnalyticsRateLimitExceeded,
    PublicAnalyticsRateLimitUnavailable,
    RedisPublicAnalyticsRateLimiter,
)
from stayza.analytics.repository import PublicAnalyticsRepository
from stayza.analytics.schemas import PublicAnalyticsAccepted, PublicAnalyticsEvent
from stayza.common.errors import PROVIDER_UNAVAILABLE, RATE_LIMITED, APIError
from stayza.config import Settings


@dataclass(frozen=True, slots=True)
class PublicAnalyticsClientContext:
    ip_address: str


class PublicAnalyticsService:
    def __init__(
        self,
        *,
        session: AsyncSession,
        settings: Settings,
        rate_limiter: RedisPublicAnalyticsRateLimiter | None,
    ) -> None:
        self._session = session
        self._settings = settings
        self._rate_limiter = rate_limiter
        self._repository = PublicAnalyticsRepository(session)

    async def record(
        self,
        event: PublicAnalyticsEvent,
        *,
        client: PublicAnalyticsClientContext,
    ) -> PublicAnalyticsAccepted:
        retention_days = self._settings.public_analytics_retention_days
        if (
            not self._settings.public_analytics_ready
            or retention_days is None
            or self._rate_limiter is None
        ):
            raise APIError(PROVIDER_UNAVAILABLE)
        try:
            await self._rate_limiter.enforce(ip_address=client.ip_address)
        except PublicAnalyticsRateLimitExceeded as error:
            raise APIError(
                RATE_LIMITED,
                headers={"Retry-After": str(error.retry_after)},
            ) from error
        except PublicAnalyticsRateLimitUnavailable as error:
            raise APIError(PROVIDER_UNAVAILABLE) from error

        today = datetime.now(UTC).date()
        try:
            async with self._session.begin():
                await self._repository.increment(
                    metric_day=today,
                    event_name=event.event_name,
                    route_path=event.route_path,
                )
                await self._repository.purge_before(today - timedelta(days=retention_days))
        except SQLAlchemyError as error:
            raise APIError(PROVIDER_UNAVAILABLE) from error
        return PublicAnalyticsAccepted()
