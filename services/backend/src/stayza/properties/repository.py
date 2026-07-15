from __future__ import annotations

import uuid
from datetime import datetime

from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from stayza.properties.models import Property


class PropertyRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def property(
        self,
        *,
        organization_id: uuid.UUID,
        property_id: uuid.UUID,
        for_update: bool = False,
    ) -> Property | None:
        statement = select(Property).where(
            Property.organization_id == organization_id,
            Property.id == property_id,
        )
        if for_update:
            statement = statement.with_for_update()
        return (await self._session.execute(statement)).scalar_one_or_none()

    async def properties(
        self,
        *,
        organization_id: uuid.UUID,
        after: uuid.UUID | None,
        limit: int,
        allowed_property_ids: frozenset[uuid.UUID] | None,
    ) -> list[Property]:
        statement = select(Property).where(Property.organization_id == organization_id)
        if after is not None:
            statement = statement.where(Property.id > after)
        if allowed_property_ids is not None:
            if not allowed_property_ids:
                return []
            statement = statement.where(Property.id.in_(allowed_property_ids))
        return list(
            (await self._session.execute(statement.order_by(Property.id).limit(limit))).scalars()
        )

    async def add(self, property_record: Property) -> Property:
        self._session.add(property_record)
        await self._session.flush()
        return property_record

    async def update_property(
        self,
        *,
        organization_id: uuid.UUID,
        property_id: uuid.UUID,
        expected_version: int,
        changes: dict[str, object],
        now: datetime,
    ) -> Property | None:
        return (
            await self._session.execute(
                update(Property)
                .where(
                    Property.organization_id == organization_id,
                    Property.id == property_id,
                    Property.version == expected_version,
                )
                .values(**changes, version=Property.version + 1, updated_at=now)
                .returning(Property)
            )
        ).scalar_one_or_none()
