from __future__ import annotations

import uuid
from datetime import datetime

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    LargeBinary,
    Text,
    UniqueConstraint,
    text,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from stayza.infrastructure.models import Base, TimestampMixin, UUIDPrimaryKeyMixin


class BusinessLead(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "business_leads"
    __table_args__ = (
        CheckConstraint("lead_type IN ('demo', 'founding_hotel')", name="lead_type_valid"),
        CheckConstraint(
            "purpose IN ('guided_demo_request', 'founding_hotel_discovery')",
            name="purpose_valid",
        ),
        CheckConstraint(
            "(lead_type = 'demo' AND purpose = 'guided_demo_request') OR "
            "(lead_type = 'founding_hotel' AND purpose = 'founding_hotel_discovery')",
            name="lead_type_purpose_match",
        ),
        CheckConstraint(
            "consent_version = 'stayza-business-contact-v1'",
            name="consent_version_valid",
        ),
        CheckConstraint("status IN ('new', 'deleted')", name="status_valid"),
        CheckConstraint("octet_length(contact_lookup_hash) = 32", name="contact_hash_length"),
        CheckConstraint("octet_length(deduplication_hash) = 32", name="dedup_hash_length"),
        CheckConstraint("retained_until > consented_at", name="retention_after_consent"),
        CheckConstraint(
            "(status = 'new' AND encrypted_payload IS NOT NULL AND deleted_at IS NULL "
            "AND encryption_key_id IS NOT NULL AND contact_lookup_hash IS NOT NULL "
            "AND deduplication_hash IS NOT NULL AND deleted_by_user_id IS NULL "
            "AND deletion_reason IS NULL) OR "
            "(status = 'deleted' AND encrypted_payload IS NULL AND deleted_at IS NOT NULL "
            "AND encryption_key_id IS NULL AND contact_lookup_hash IS NULL "
            "AND deduplication_hash IS NULL AND deleted_by_user_id IS NOT NULL "
            "AND deletion_reason IS NOT NULL)",
            name="deletion_state_valid",
        ),
        UniqueConstraint("deduplication_hash", name="uq_business_leads_deduplication_hash"),
        Index("ix_business_leads_contact_created", "contact_lookup_hash", "created_at"),
        Index("ix_business_leads_retention", "status", "retained_until"),
    )

    lead_type: Mapped[str] = mapped_column(Text, nullable=False)
    purpose: Mapped[str] = mapped_column(Text, nullable=False)
    consent_version: Mapped[str] = mapped_column(Text, nullable=False)
    consented_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    retained_until: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    encrypted_payload: Mapped[bytes | None] = mapped_column(LargeBinary)
    encryption_key_id: Mapped[str | None] = mapped_column(Text)
    contact_lookup_hash: Mapped[bytes | None] = mapped_column(LargeBinary)
    deduplication_hash: Mapped[bytes | None] = mapped_column(LargeBinary)
    status: Mapped[str] = mapped_column(Text, nullable=False, server_default=text("'new'"))
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    deleted_by_user_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True))
    deletion_reason: Mapped[str | None] = mapped_column(Text)


class BusinessLeadSubmissionRecord(UUIDPrimaryKeyMixin, Base):
    __tablename__ = "business_lead_submissions"
    __table_args__ = (
        CheckConstraint("octet_length(idempotency_key_hash) = 32", name="idempotency_hash_length"),
        CheckConstraint(
            "octet_length(request_fingerprint) = 32", name="request_fingerprint_length"
        ),
        UniqueConstraint(
            "idempotency_key_hash",
            name="uq_business_lead_submissions_idempotency_hash",
        ),
        Index("ix_business_lead_submissions_lead_created", "lead_id", "created_at"),
    )

    lead_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("business_leads.id", ondelete="RESTRICT"),
        nullable=False,
    )
    idempotency_key_hash: Mapped[bytes] = mapped_column(LargeBinary, nullable=False)
    request_fingerprint: Mapped[bytes] = mapped_column(LargeBinary, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=text("now()")
    )


class BusinessLeadAdminEvent(UUIDPrimaryKeyMixin, Base):
    __tablename__ = "business_lead_admin_events"
    __table_args__ = (
        CheckConstraint("action IN ('exported', 'deleted')", name="action_valid"),
        Index("ix_business_lead_admin_events_lead_created", "lead_id", "created_at"),
        Index("ix_business_lead_admin_events_actor_created", "actor_user_id", "created_at"),
    )

    lead_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("business_leads.id", ondelete="RESTRICT"),
        nullable=False,
    )
    actor_user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), nullable=False)
    action: Mapped[str] = mapped_column(Text, nullable=False)
    reason: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=text("now()")
    )
