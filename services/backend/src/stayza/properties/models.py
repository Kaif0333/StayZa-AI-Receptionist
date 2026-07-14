from __future__ import annotations

import uuid

from sqlalchemy import CheckConstraint, ForeignKey, Index, Text, UniqueConstraint, text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column

from stayza.infrastructure.models import Base, TimestampMixin, UUIDPrimaryKeyMixin, VersionMixin


class Property(UUIDPrimaryKeyMixin, TimestampMixin, VersionMixin, Base):
    __tablename__ = "properties"
    __table_args__ = (
        CheckConstraint("status IN ('active', 'suspended', 'archived')", name="status_valid"),
        UniqueConstraint("organization_id", "code", name="uq_properties_org_code"),
        UniqueConstraint("id", "organization_id", name="uq_properties_id_org"),
        Index("ix_properties_org_status", "organization_id", "status"),
    )

    organization_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("organizations.id", ondelete="RESTRICT"),
        nullable=False,
    )
    code: Mapped[str] = mapped_column(Text, nullable=False)
    name: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[str] = mapped_column(Text, nullable=False, server_default=text("'active'"))
    timezone: Mapped[str] = mapped_column(
        Text, nullable=False, server_default=text("'Asia/Kolkata'")
    )
    currency: Mapped[str] = mapped_column(Text, nullable=False, server_default=text("'INR'"))
    address: Mapped[dict[str, object]] = mapped_column(
        JSONB, nullable=False, server_default=text("'{}'::jsonb")
    )
    contact: Mapped[dict[str, object]] = mapped_column(
        JSONB, nullable=False, server_default=text("'{}'::jsonb")
    )
