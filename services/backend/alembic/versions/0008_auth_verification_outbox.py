"""Add encrypted transactional delivery for account verification.

Revision ID: 0008_auth_verification_outbox
Revises: 0007_public_analytics
Create Date: 2026-07-28
"""

from __future__ import annotations

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0008_auth_verification_outbox"
down_revision: str | Sequence[str] | None = "0007_public_analytics"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

RUNTIME_ROLE = "stayza_app"


def upgrade() -> None:
    op.add_column(
        "verification_tokens",
        sa.Column("organization_id", sa.UUID(), nullable=True),
        schema="public",
    )
    op.execute(
        sa.text(
            """
            UPDATE public.verification_tokens AS token
            SET organization_id = (
                SELECT organization.id
                FROM public.organizations AS organization
                WHERE organization.created_by_user_id = token.user_id
                ORDER BY organization.created_at, organization.id
                LIMIT 1
            )
            """
        )
    )
    op.execute(
        sa.text(
            """
            DO $block$
            BEGIN
                IF EXISTS (
                    SELECT 1
                    FROM public.verification_tokens
                    WHERE organization_id IS NULL
                ) THEN
                    RAISE EXCEPTION
                        'verification token organization backfill is incomplete';
                END IF;
            END;
            $block$
            """
        )
    )
    op.alter_column(
        "verification_tokens",
        "organization_id",
        nullable=False,
        schema="public",
    )
    op.create_foreign_key(
        "fk_verification_tokens_organization_id_organizations",
        "verification_tokens",
        "organizations",
        ["organization_id"],
        ["id"],
        source_schema="public",
        referent_schema="public",
        ondelete="RESTRICT",
    )
    op.create_index(
        "ix_verification_tokens_user_kind_active",
        "verification_tokens",
        ["user_id", "identifier_kind", "created_at"],
        unique=False,
        schema="public",
        postgresql_where=sa.text("consumed_at IS NULL"),
    )

    op.create_table(
        "auth_verification_outbox",
        sa.Column("verification_token_id", sa.UUID(), nullable=False),
        sa.Column("user_id", sa.UUID(), nullable=False),
        sa.Column("organization_id", sa.UUID(), nullable=False),
        sa.Column("identifier_kind", sa.Text(), nullable=False),
        sa.Column("encrypted_payload", sa.LargeBinary(), nullable=False),
        sa.Column("encryption_key_id", sa.Text(), nullable=False),
        sa.Column(
            "status",
            sa.Text(),
            server_default=sa.text("'pending'"),
            nullable=False,
        ),
        sa.Column(
            "attempt_count",
            sa.Integer(),
            server_default=sa.text("0"),
            nullable=False,
        ),
        sa.Column(
            "available_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column("lease_expires_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("delivered_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("last_error_code", sa.Text(), nullable=True),
        sa.Column(
            "id",
            sa.UUID(),
            server_default=sa.text("gen_random_uuid()"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.CheckConstraint(
            "identifier_kind IN ('email', 'phone')",
            name="ck_auth_verification_outbox_identifier_kind_valid",
        ),
        sa.CheckConstraint(
            "status IN ('pending', 'processing', 'delivered', 'superseded', 'dead_letter')",
            name="ck_auth_verification_outbox_status_valid",
        ),
        sa.CheckConstraint(
            "attempt_count >= 0",
            name="ck_auth_verification_outbox_attempt_count_nonnegative",
        ),
        sa.CheckConstraint(
            "(status = 'delivered' AND delivered_at IS NOT NULL) "
            "OR (status <> 'delivered' AND delivered_at IS NULL)",
            name="ck_auth_verification_outbox_delivery_timestamp_matches_status",
        ),
        sa.CheckConstraint(
            "octet_length(encrypted_payload) > 0",
            name="ck_auth_verification_outbox_encrypted_payload_nonempty",
        ),
        sa.CheckConstraint(
            "encryption_key_id ~ '^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$'",
            name="ck_auth_verification_outbox_encryption_key_id_valid",
        ),
        sa.CheckConstraint(
            "last_error_code IS NULL OR last_error_code IN "
            "('attempts_exhausted', 'invalid_payload', 'provider_error', "
            "'provider_unavailable', 'token_inactive')",
            name="ck_auth_verification_outbox_last_error_code_valid",
        ),
        sa.ForeignKeyConstraint(
            ["organization_id"],
            ["public.organizations.id"],
            name="fk_auth_verification_outbox_organization_id_organizations",
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["public.users.id"],
            name="fk_auth_verification_outbox_user_id_users",
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["verification_token_id"],
            ["public.verification_tokens.id"],
            name="fk_auth_verification_outbox_token",
            ondelete="RESTRICT",
        ),
        sa.PrimaryKeyConstraint("id", name="pk_auth_verification_outbox"),
        sa.UniqueConstraint(
            "verification_token_id",
            name="uq_auth_verification_outbox_verification_token",
        ),
        schema="public",
    )
    op.create_index(
        "ix_auth_verification_outbox_claim",
        "auth_verification_outbox",
        ["status", "available_at", "created_at"],
        schema="public",
    )
    op.execute(sa.text("REVOKE ALL ON TABLE public.auth_verification_outbox FROM PUBLIC"))
    op.execute(
        sa.text(
            f"GRANT SELECT, INSERT, UPDATE "
            f"ON TABLE public.auth_verification_outbox TO {RUNTIME_ROLE}"
        )
    )

    op.create_table(
        "auth_verification_resend_commands",
        sa.Column("encrypted_payload", sa.LargeBinary(), nullable=False),
        sa.Column("encryption_key_id", sa.Text(), nullable=False),
        sa.Column("status", sa.Text(), server_default=sa.text("'pending'"), nullable=False),
        sa.Column("attempt_count", sa.Integer(), server_default=sa.text("0"), nullable=False),
        sa.Column(
            "available_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column("lease_expires_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("finished_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("last_error_code", sa.Text(), nullable=True),
        sa.Column("id", sa.UUID(), server_default=sa.text("gen_random_uuid()"), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.CheckConstraint(
            "status IN ('pending', 'processing', 'completed', 'dead_letter')",
            name="ck_auth_verification_resend_commands_status_valid",
        ),
        sa.CheckConstraint(
            "attempt_count >= 0",
            name="ck_auth_verification_resend_commands_attempt_count_nonnegative",
        ),
        sa.CheckConstraint(
            "octet_length(encrypted_payload) BETWEEN 1 AND 2048",
            name="ck_auth_verification_resend_commands_encrypted_payload_bounded",
        ),
        sa.CheckConstraint(
            "encryption_key_id ~ '^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$'",
            name="ck_auth_verification_resend_commands_encryption_key_id_valid",
        ),
        sa.CheckConstraint(
            "expires_at > created_at",
            name="ck_auth_verification_resend_commands_expiry_after_creation",
        ),
        sa.CheckConstraint(
            "(status = 'processing' AND lease_expires_at IS NOT NULL) "
            "OR (status <> 'processing' AND lease_expires_at IS NULL)",
            name="ck_auth_verification_resend_commands_lease_matches_status",
        ),
        sa.CheckConstraint(
            "(status IN ('completed', 'dead_letter') AND finished_at IS NOT NULL) "
            "OR (status NOT IN ('completed', 'dead_letter') AND finished_at IS NULL)",
            name="ck_auth_verification_resend_commands_finished_timestamp_matches_status",
        ),
        sa.CheckConstraint(
            "last_error_code IS NULL OR last_error_code IN "
            "('attempts_exhausted', 'expired', 'invalid_payload', 'processing_error')",
            name="ck_auth_verification_resend_commands_last_error_code_valid",
        ),
        sa.PrimaryKeyConstraint("id", name="pk_auth_verification_resend_commands"),
        schema="public",
    )
    op.create_index(
        "ix_auth_verification_resend_commands_claim",
        "auth_verification_resend_commands",
        ["status", "available_at", "created_at"],
        schema="public",
    )
    op.create_index(
        "ix_auth_verification_resend_commands_cleanup",
        "auth_verification_resend_commands",
        ["finished_at", "expires_at"],
        schema="public",
    )
    op.execute(sa.text("REVOKE ALL ON TABLE public.auth_verification_resend_commands FROM PUBLIC"))
    op.execute(
        sa.text(
            f"GRANT SELECT, INSERT, UPDATE, DELETE "
            f"ON TABLE public.auth_verification_resend_commands TO {RUNTIME_ROLE}"
        )
    )


def downgrade() -> None:
    # The revision was still uncommitted while this table was added; tolerate a
    # developer database that had already applied the earlier draft.
    op.execute(sa.text("DROP TABLE IF EXISTS public.auth_verification_resend_commands"))
    op.drop_index(
        "ix_auth_verification_outbox_claim",
        table_name="auth_verification_outbox",
        schema="public",
    )
    op.drop_table("auth_verification_outbox", schema="public")
    op.drop_index(
        "ix_verification_tokens_user_kind_active",
        table_name="verification_tokens",
        schema="public",
    )
    op.drop_constraint(
        "fk_verification_tokens_organization_id_organizations",
        "verification_tokens",
        schema="public",
        type_="foreignkey",
    )
    op.drop_column("verification_tokens", "organization_id", schema="public")
