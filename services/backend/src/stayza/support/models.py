from __future__ import annotations

import uuid
from datetime import datetime

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    ForeignKeyConstraint,
    Index,
    Text,
    UniqueConstraint,
    text,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from stayza.infrastructure.models import Base, TimestampMixin, UUIDPrimaryKeyMixin, VersionMixin


class SupportAccessGrant(UUIDPrimaryKeyMixin, TimestampMixin, VersionMixin, Base):
    __tablename__ = "support_access_grants"
    __table_args__ = (
        CheckConstraint("status IN ('active', 'revoked')", name="status_valid"),
        CheckConstraint("expires_at > starts_at", name="expiry_after_start"),
        ForeignKeyConstraint(
            ["property_id", "organization_id"],
            ["properties.id", "properties.organization_id"],
            name="fk_support_access_grants_property_org",
            ondelete="RESTRICT",
        ),
        UniqueConstraint("id", "organization_id", name="uq_support_access_grants_id_org"),
        UniqueConstraint(
            "organization_id",
            "idempotency_key_hash",
            name="uq_support_grants_org_idempotency",
        ),
        Index(
            "ix_support_grants_org_support_expiry",
            "organization_id",
            "support_user_id",
            "status",
            "expires_at",
        ),
    )

    organization_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("organizations.id", ondelete="RESTRICT"),
        nullable=False,
    )
    property_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True))
    support_user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
    )
    reason: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[str] = mapped_column(Text, nullable=False, server_default=text("'active'"))
    starts_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    created_by_user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
    )
    revoked_by_user_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="RESTRICT")
    )
    revoked_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    revoked_reason: Mapped[str | None] = mapped_column(Text)
    idempotency_key_hash: Mapped[bytes] = mapped_column(nullable=False)
    request_fingerprint: Mapped[bytes] = mapped_column(nullable=False)


class SupportGrantPermission(Base):
    __tablename__ = "support_grant_permissions"
    __table_args__ = (
        ForeignKeyConstraint(
            ["grant_id", "organization_id"],
            ["support_access_grants.id", "support_access_grants.organization_id"],
            name="fk_support_grant_permissions_grant_org",
            ondelete="RESTRICT",
        ),
        ForeignKeyConstraint(
            ["property_id", "organization_id"],
            ["properties.id", "properties.organization_id"],
            name="fk_support_grant_permissions_property_org",
            ondelete="RESTRICT",
        ),
    )

    grant_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True)
    permission_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("permissions.id", ondelete="RESTRICT"),
        primary_key=True,
    )
    organization_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), nullable=False)
    property_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True))
