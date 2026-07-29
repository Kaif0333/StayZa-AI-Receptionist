from __future__ import annotations

import uuid
from datetime import datetime

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    LargeBinary,
    Text,
    UniqueConstraint,
    text,
)
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column

from stayza.infrastructure.models import Base, TimestampMixin, UUIDPrimaryKeyMixin, VersionMixin


class User(UUIDPrimaryKeyMixin, TimestampMixin, VersionMixin, Base):
    __tablename__ = "users"
    __table_args__ = (
        CheckConstraint(
            "email_canonical IS NOT NULL OR phone_canonical IS NOT NULL",
            name="identifier_required",
        ),
        CheckConstraint(
            "status IN ('pending_verification', 'active', 'disabled')",
            name="status_valid",
        ),
        UniqueConstraint("email_canonical", name="uq_users_email_canonical"),
        UniqueConstraint("phone_canonical", name="uq_users_phone_canonical"),
    )

    email_canonical: Mapped[str | None] = mapped_column(Text)
    phone_canonical: Mapped[str | None] = mapped_column(Text)
    password_hash: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[str] = mapped_column(
        Text, nullable=False, server_default=text("'pending_verification'")
    )
    email_verified_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    phone_verified_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    password_changed_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=text("now()")
    )
    disabled_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class Session(UUIDPrimaryKeyMixin, TimestampMixin, VersionMixin, Base):
    __tablename__ = "sessions"
    __table_args__ = (
        CheckConstraint("audience IN ('app', 'admin')", name="audience_valid"),
        CheckConstraint(
            "status IN ('active', 'revoked', 'compromised', 'expired')",
            name="status_valid",
        ),
        CheckConstraint("mfa_level IN ('none', 'totp', 'recovery')", name="mfa_level_valid"),
        UniqueConstraint("refresh_token_hash", name="uq_sessions_refresh_token_hash"),
        Index("ix_sessions_user_status", "user_id", "status"),
        Index("ix_sessions_family_id", "family_id"),
        Index("ix_sessions_expiry", "idle_expires_at", "absolute_expires_at"),
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
    )
    family_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), nullable=False)
    refresh_token_hash: Mapped[bytes] = mapped_column(LargeBinary, nullable=False)
    audience: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[str] = mapped_column(Text, nullable=False, server_default=text("'active'"))
    mfa_level: Mapped[str] = mapped_column(Text, nullable=False, server_default=text("'none'"))
    rotation_counter: Mapped[int] = mapped_column(nullable=False, server_default=text("0"))
    last_seen_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=text("now()")
    )
    idle_expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    absolute_expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    revoked_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    revoked_reason: Mapped[str | None] = mapped_column(Text)
    ip_hash: Mapped[str | None] = mapped_column(Text)
    user_agent_hash: Mapped[str | None] = mapped_column(Text)


class MfaMethod(UUIDPrimaryKeyMixin, TimestampMixin, VersionMixin, Base):
    __tablename__ = "mfa_methods"
    __table_args__ = (
        CheckConstraint("method_type = 'totp'", name="method_type_valid"),
        UniqueConstraint("user_id", "method_type", name="uq_mfa_methods_user_type"),
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
    )
    method_type: Mapped[str] = mapped_column(Text, nullable=False, server_default=text("'totp'"))
    encrypted_secret: Mapped[bytes] = mapped_column(LargeBinary, nullable=False)
    recovery_code_hashes: Mapped[list[str]] = mapped_column(
        JSONB, nullable=False, server_default=text("'[]'::jsonb")
    )
    confirmed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    last_used_step: Mapped[int | None]
    disabled_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class VerificationToken(UUIDPrimaryKeyMixin, Base):
    __tablename__ = "verification_tokens"
    __table_args__ = (
        CheckConstraint("identifier_kind IN ('email', 'phone')", name="identifier_kind_valid"),
        UniqueConstraint("token_hash", name="uq_verification_tokens_token_hash"),
        Index(
            "ix_verification_tokens_user_kind_active",
            "user_id",
            "identifier_kind",
            "created_at",
            postgresql_where=text("consumed_at IS NULL"),
        ),
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
    )
    organization_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("organizations.id", ondelete="RESTRICT"),
        nullable=False,
    )
    identifier_kind: Mapped[str] = mapped_column(Text, nullable=False)
    token_hash: Mapped[bytes] = mapped_column(LargeBinary, nullable=False)
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    consumed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=text("now()")
    )


class AuthVerificationOutbox(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "auth_verification_outbox"
    __table_args__ = (
        CheckConstraint(
            "identifier_kind IN ('email', 'phone')",
            name="identifier_kind_valid",
        ),
        CheckConstraint(
            "status IN ('pending', 'processing', 'delivered', 'superseded', 'dead_letter')",
            name="status_valid",
        ),
        CheckConstraint("attempt_count >= 0", name="attempt_count_nonnegative"),
        CheckConstraint(
            "(status = 'delivered' AND delivered_at IS NOT NULL) "
            "OR (status <> 'delivered' AND delivered_at IS NULL)",
            name="delivery_timestamp_matches_status",
        ),
        CheckConstraint(
            "octet_length(encrypted_payload) > 0",
            name="encrypted_payload_nonempty",
        ),
        CheckConstraint(
            "encryption_key_id ~ '^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$'",
            name="encryption_key_id_valid",
        ),
        CheckConstraint(
            "last_error_code IS NULL OR last_error_code IN "
            "('attempts_exhausted', 'invalid_payload', 'provider_error', "
            "'provider_unavailable', 'token_inactive')",
            name="last_error_code_valid",
        ),
        UniqueConstraint(
            "verification_token_id",
            name="uq_auth_verification_outbox_verification_token",
        ),
        Index(
            "ix_auth_verification_outbox_claim",
            "status",
            "available_at",
            "created_at",
        ),
    )

    verification_token_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey(
            "verification_tokens.id",
            ondelete="RESTRICT",
            name="fk_auth_verification_outbox_token",
        ),
        nullable=False,
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
    )
    organization_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("organizations.id", ondelete="RESTRICT"),
        nullable=False,
    )
    identifier_kind: Mapped[str] = mapped_column(Text, nullable=False)
    encrypted_payload: Mapped[bytes] = mapped_column(LargeBinary, nullable=False)
    encryption_key_id: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[str] = mapped_column(
        Text,
        nullable=False,
        server_default=text("'pending'"),
    )
    attempt_count: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        server_default=text("0"),
    )
    available_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=text("now()"),
    )
    lease_expires_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    delivered_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    last_error_code: Mapped[str | None] = mapped_column(Text)


class AuthVerificationResendCommand(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "auth_verification_resend_commands"
    __table_args__ = (
        CheckConstraint(
            "status IN ('pending', 'processing', 'completed', 'dead_letter')",
            name="status_valid",
        ),
        CheckConstraint("attempt_count >= 0", name="attempt_count_nonnegative"),
        CheckConstraint(
            "octet_length(encrypted_payload) BETWEEN 1 AND 2048",
            name="encrypted_payload_bounded",
        ),
        CheckConstraint(
            "encryption_key_id ~ '^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$'",
            name="encryption_key_id_valid",
        ),
        CheckConstraint("expires_at > created_at", name="expiry_after_creation"),
        CheckConstraint(
            "(status = 'processing' AND lease_expires_at IS NOT NULL) "
            "OR (status <> 'processing' AND lease_expires_at IS NULL)",
            name="lease_matches_status",
        ),
        CheckConstraint(
            "(status IN ('completed', 'dead_letter') AND finished_at IS NOT NULL) "
            "OR (status NOT IN ('completed', 'dead_letter') AND finished_at IS NULL)",
            name="finished_timestamp_matches_status",
        ),
        CheckConstraint(
            "last_error_code IS NULL OR last_error_code IN "
            "('attempts_exhausted', 'expired', 'invalid_payload', 'processing_error')",
            name="last_error_code_valid",
        ),
        Index(
            "ix_auth_verification_resend_commands_claim",
            "status",
            "available_at",
            "created_at",
        ),
        Index(
            "ix_auth_verification_resend_commands_cleanup",
            "finished_at",
            "expires_at",
        ),
    )

    encrypted_payload: Mapped[bytes] = mapped_column(LargeBinary, nullable=False)
    encryption_key_id: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[str] = mapped_column(
        Text,
        nullable=False,
        server_default=text("'pending'"),
    )
    attempt_count: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        server_default=text("0"),
    )
    available_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=text("now()"),
    )
    lease_expires_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    finished_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    last_error_code: Mapped[str | None] = mapped_column(Text)


class PasswordResetToken(UUIDPrimaryKeyMixin, Base):
    __tablename__ = "password_reset_tokens"
    __table_args__ = (UniqueConstraint("token_hash", name="uq_password_reset_tokens_token_hash"),)

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
    )
    token_hash: Mapped[bytes] = mapped_column(LargeBinary, nullable=False)
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    consumed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=text("now()")
    )
