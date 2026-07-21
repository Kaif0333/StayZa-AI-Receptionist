from __future__ import annotations

from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from stayza.leads.models import BusinessLead
from stayza.leads.schemas import LeadSubmissionCreate


class LeadService:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create_lead(self, payload: LeadSubmissionCreate) -> BusinessLead:
        # Check for existing duplicate lead within 24 hours to prevent spam
        stmt = (
            select(BusinessLead)
            .where(
                BusinessLead.email == payload.email,
                BusinessLead.lead_source == payload.lead_source,
            )
            .order_by(BusinessLead.created_at.desc())
            .limit(1)
        )
        result = await self.session.execute(stmt)
        existing = result.scalar_one_or_none()

        if existing:
            now = datetime.now(UTC)
            delta = now - existing.created_at.replace(tzinfo=UTC)
            if delta.total_seconds() < 86400:
                # Return existing lead to keep form submission idempotent without re-saving
                return existing

        lead = BusinessLead(
            hotel_name=payload.hotel_name,
            contact_name=payload.contact_name,
            email=payload.email,
            phone=payload.phone,
            city=payload.city,
            property_type=payload.property_type,
            room_count=payload.room_count,
            current_pms=payload.current_pms,
            consent_given=payload.consent_given,
            consent_timestamp=datetime.now(UTC),
            lead_source=payload.lead_source,
            status="new",
            notes=payload.notes,
        )

        self.session.add(lead)
        await self.session.flush()
        return lead
