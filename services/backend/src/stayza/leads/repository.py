from __future__ import annotations

import uuid
from datetime import datetime
from typing import cast

from sqlalchemy import delete, select, text
from sqlalchemy.ext.asyncio import AsyncSession

from stayza.leads.models import BusinessLead, BusinessLeadAdminEvent, BusinessLeadSubmissionRecord


class BusinessLeadRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def lock_hashes(self, *digests: bytes) -> None:
        """Serialize idempotency and dedup decisions inside the current transaction."""

        lock_keys = sorted(
            {int.from_bytes(digest[:8], byteorder="big", signed=True) for digest in digests}
        )
        for lock_key in lock_keys:
            await self._session.execute(
                text("SELECT pg_advisory_xact_lock(:lock_key)"),
                {"lock_key": lock_key},
            )

    async def submission_by_idempotency(
        self,
        idempotency_key_hash: bytes,
    ) -> BusinessLeadSubmissionRecord | None:
        return cast(
            BusinessLeadSubmissionRecord | None,
            await self._session.scalar(
                select(BusinessLeadSubmissionRecord).where(
                    BusinessLeadSubmissionRecord.idempotency_key_hash == idempotency_key_hash
                )
            ),
        )

    async def lead_by_deduplication(self, deduplication_hash: bytes) -> BusinessLead | None:
        return cast(
            BusinessLead | None,
            await self._session.scalar(
                select(BusinessLead).where(BusinessLead.deduplication_hash == deduplication_hash)
            ),
        )

    async def add_lead(self, lead: BusinessLead) -> None:
        self._session.add(lead)
        await self._session.flush()

    async def add_submission(self, submission: BusinessLeadSubmissionRecord) -> None:
        self._session.add(submission)
        await self._session.flush()

    async def delete_submissions(self, lead_id: uuid.UUID) -> None:
        await self._session.execute(
            delete(BusinessLeadSubmissionRecord).where(
                BusinessLeadSubmissionRecord.lead_id == lead_id
            )
        )

    async def expired_leads(self, *, now: datetime, limit: int) -> list[BusinessLead]:
        rows = await self._session.scalars(
            select(BusinessLead)
            .where(BusinessLead.status == "new", BusinessLead.retained_until <= now)
            .order_by(BusinessLead.retained_until, BusinessLead.id)
            .limit(limit)
            .with_for_update(skip_locked=True)
        )
        return list(rows)

    async def is_business_lead_admin(self, user_id: uuid.UUID) -> bool:
        return bool(
            await self._session.scalar(
                text("SELECT public.is_business_lead_admin(:user_id)"),
                {"user_id": user_id},
            )
        )

    async def lead(self, lead_id: uuid.UUID, *, for_update: bool = False) -> BusinessLead | None:
        query = select(BusinessLead).where(BusinessLead.id == lead_id)
        if for_update:
            query = query.with_for_update()
        return cast(BusinessLead | None, await self._session.scalar(query))

    async def add_admin_event(self, event: BusinessLeadAdminEvent) -> None:
        self._session.add(event)
        await self._session.flush()
