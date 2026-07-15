from __future__ import annotations

import uuid
from datetime import datetime

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    ForeignKey,
    ForeignKeyConstraint,
    Index,
    LargeBinary,
    Text,
    UniqueConstraint,
    text,
)
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column

from stayza.infrastructure.models import Base, TimestampMixin, UUIDPrimaryKeyMixin, VersionMixin


class Organization(UUIDPrimaryKeyMixin, TimestampMixin, VersionMixin, Base):
    __tablename__ = "organizations"
    __table_args__ = (
        CheckConstraint(
            "status IN ('pending_verification', 'active', 'suspended')",
            name="status_valid",
        ),
        UniqueConstraint("slug", name="uq_organizations_slug"),
    )

    legal_name: Mapped[str] = mapped_column(Text, nullable=False)
    display_name: Mapped[str] = mapped_column(Text, nullable=False)
    slug: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[str] = mapped_column(
        Text, nullable=False, server_default=text("'pending_verification'")
    )
    default_locale: Mapped[str] = mapped_column(
        Text, nullable=False, server_default=text("'en-IN'")
    )
    timezone: Mapped[str] = mapped_column(
        Text, nullable=False, server_default=text("'Asia/Kolkata'")
    )
    currency: Mapped[str] = mapped_column(Text, nullable=False, server_default=text("'INR'"))
    created_by_user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
    )


class Membership(UUIDPrimaryKeyMixin, TimestampMixin, VersionMixin, Base):
    __tablename__ = "memberships"
    __table_args__ = (
        CheckConstraint(
            "status IN ('pending_verification', 'invited', 'active', 'suspended', 'revoked')",
            name="status_valid",
        ),
        UniqueConstraint("organization_id", "user_id", name="uq_memberships_org_user"),
        UniqueConstraint("id", "organization_id", name="uq_memberships_id_org"),
        Index("ix_memberships_org_status", "organization_id", "status"),
    )

    organization_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("organizations.id", ondelete="RESTRICT"),
        nullable=False,
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
    )
    status: Mapped[str] = mapped_column(Text, nullable=False)
    invited_by_user_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="RESTRICT")
    )
    joined_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    suspended_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    revoked_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class Role(UUIDPrimaryKeyMixin, Base):
    __tablename__ = "roles"
    __table_args__ = (UniqueConstraint("code", name="uq_roles_code"),)

    code: Mapped[str] = mapped_column(Text, nullable=False)
    display_name: Mapped[str] = mapped_column(Text, nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    is_internal: Mapped[bool] = mapped_column(Boolean, nullable=False, server_default=text("false"))


class Permission(UUIDPrimaryKeyMixin, Base):
    __tablename__ = "permissions"
    __table_args__ = (
        CheckConstraint("risk_level IN ('read', 'write', 'sensitive')", name="risk_level_valid"),
        UniqueConstraint("code", name="uq_permissions_code"),
    )

    code: Mapped[str] = mapped_column(Text, nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    risk_level: Mapped[str] = mapped_column(Text, nullable=False)


class RolePermission(Base):
    __tablename__ = "role_permissions"

    role_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("roles.id", ondelete="RESTRICT"),
        primary_key=True,
    )
    permission_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("permissions.id", ondelete="RESTRICT"),
        primary_key=True,
    )


class MembershipRole(UUIDPrimaryKeyMixin, Base):
    __tablename__ = "membership_roles"
    __table_args__ = (
        ForeignKeyConstraint(
            ["membership_id", "organization_id"],
            ["memberships.id", "memberships.organization_id"],
            name="fk_membership_roles_membership_org",
            ondelete="RESTRICT",
        ),
        ForeignKeyConstraint(
            ["property_id", "organization_id"],
            ["properties.id", "properties.organization_id"],
            name="fk_membership_roles_property_org",
            ondelete="RESTRICT",
        ),
        Index("ix_membership_roles_membership_property", "membership_id", "property_id"),
        Index(
            "uq_membership_roles_scope",
            "membership_id",
            "role_id",
            "property_id",
            unique=True,
            postgresql_nulls_not_distinct=True,
        ),
    )

    organization_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), nullable=False)
    membership_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), nullable=False)
    role_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("roles.id", ondelete="RESTRICT"), nullable=False
    )
    property_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True))
    assigned_by_user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
    )
    assigned_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=text("now()")
    )


class MembershipInvitation(UUIDPrimaryKeyMixin, TimestampMixin, VersionMixin, Base):
    __tablename__ = "membership_invitations"
    __table_args__ = (
        CheckConstraint(
            "email_canonical IS NOT NULL OR phone_canonical IS NOT NULL",
            name="identifier_required",
        ),
        CheckConstraint(
            "num_nonnulls(email_canonical, phone_canonical) = 1",
            name="exactly_one_identifier",
        ),
        CheckConstraint(
            "status IN ('pending', 'accepted', 'expired', 'revoked')",
            name="status_valid",
        ),
        UniqueConstraint("token_hash", name="uq_membership_invitations_token_hash"),
        UniqueConstraint(
            "organization_id",
            "idempotency_key_hash",
            name="uq_membership_invitations_org_idempotency",
        ),
        Index(
            "ix_membership_invitations_org_status",
            "organization_id",
            "status",
            "expires_at",
        ),
        Index(
            "uq_membership_invitations_pending_email",
            "organization_id",
            "email_canonical",
            unique=True,
            postgresql_where=text("status = 'pending' AND email_canonical IS NOT NULL"),
        ),
        Index(
            "uq_membership_invitations_pending_phone",
            "organization_id",
            "phone_canonical",
            unique=True,
            postgresql_where=text("status = 'pending' AND phone_canonical IS NOT NULL"),
        ),
    )

    organization_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("organizations.id", ondelete="RESTRICT"),
        nullable=False,
    )
    email_canonical: Mapped[str | None] = mapped_column(Text)
    phone_canonical: Mapped[str | None] = mapped_column(Text)
    token_hash: Mapped[bytes] = mapped_column(LargeBinary, nullable=False)
    idempotency_key_hash: Mapped[bytes | None] = mapped_column(LargeBinary)
    request_fingerprint: Mapped[bytes | None] = mapped_column(LargeBinary)
    requested_roles: Mapped[list[dict[str, object]]] = mapped_column(
        JSONB, nullable=False, server_default=text("'[]'::jsonb")
    )
    status: Mapped[str] = mapped_column(Text, nullable=False, server_default=text("'pending'"))
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    accepted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_by_user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
    )
