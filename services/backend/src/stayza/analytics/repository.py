from __future__ import annotations

from datetime import date

from sqlalchemy import delete, func
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession

from stayza.analytics.models import PublicMarketingMetric


class PublicAnalyticsRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def increment(self, *, metric_day: date, event_name: str, route_path: str) -> None:
        statement = insert(PublicMarketingMetric).values(
            metric_day=metric_day,
            event_name=event_name,
            route_path=route_path,
            event_count=1,
        )
        await self._session.execute(
            statement.on_conflict_do_update(
                index_elements=[
                    PublicMarketingMetric.metric_day,
                    PublicMarketingMetric.event_name,
                    PublicMarketingMetric.route_path,
                ],
                set_={
                    "event_count": PublicMarketingMetric.event_count + 1,
                    "updated_at": func.now(),
                },
            )
        )

    async def purge_before(self, cutoff_day: date) -> None:
        await self._session.execute(
            delete(PublicMarketingMetric).where(PublicMarketingMetric.metric_day < cutoff_day)
        )
