"""Add the isolated encrypted pre-revenue business-lead boundary.

Revision ID: 0006_business_leads
Revises: 0005_support_audit_boundary
Create Date: 2026-07-22
"""

from __future__ import annotations

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = "0006_business_leads"
down_revision: str | Sequence[str] | None = "0005_support_audit_boundary"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

RUNTIME_ROLE = "stayza_app"


def upgrade() -> None:
    op.create_table(
        "business_leads",
        sa.Column(
            "id",
            postgresql.UUID(as_uuid=True),
            server_default=sa.text("gen_random_uuid()"),
            nullable=False,
        ),
        sa.Column("lead_type", sa.Text(), nullable=False),
        sa.Column("purpose", sa.Text(), nullable=False),
        sa.Column("consent_version", sa.Text(), nullable=False),
        sa.Column("consented_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("retained_until", sa.DateTime(timezone=True), nullable=False),
        sa.Column("encrypted_payload", sa.LargeBinary(), nullable=True),
        sa.Column("encryption_key_id", sa.Text(), nullable=True),
        sa.Column("contact_lookup_hash", sa.LargeBinary(), nullable=True),
        sa.Column("deduplication_hash", sa.LargeBinary(), nullable=True),
        sa.Column("status", sa.Text(), server_default=sa.text("'new'"), nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("deleted_by_user_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("deletion_reason", sa.Text(), nullable=True),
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
            "lead_type IN ('demo', 'founding_hotel')", name="ck_business_leads_lead_type_valid"
        ),
        sa.CheckConstraint(
            "purpose IN ('guided_demo_request', 'founding_hotel_discovery')",
            name="ck_business_leads_purpose_valid",
        ),
        sa.CheckConstraint(
            "(lead_type = 'demo' AND purpose = 'guided_demo_request') OR "
            "(lead_type = 'founding_hotel' AND purpose = 'founding_hotel_discovery')",
            name="ck_business_leads_lead_type_purpose_match",
        ),
        sa.CheckConstraint(
            "consent_version = 'stayza-business-contact-v1'",
            name="ck_business_leads_consent_version_valid",
        ),
        sa.CheckConstraint("status IN ('new', 'deleted')", name="ck_business_leads_status_valid"),
        sa.CheckConstraint(
            "octet_length(contact_lookup_hash) = 32",
            name="ck_business_leads_contact_hash_length",
        ),
        sa.CheckConstraint(
            "octet_length(deduplication_hash) = 32",
            name="ck_business_leads_dedup_hash_length",
        ),
        sa.CheckConstraint(
            "retained_until > consented_at",
            name="ck_business_leads_retention_after_consent",
        ),
        sa.CheckConstraint(
            "(status = 'new' AND encrypted_payload IS NOT NULL AND deleted_at IS NULL "
            "AND encryption_key_id IS NOT NULL AND contact_lookup_hash IS NOT NULL "
            "AND deduplication_hash IS NOT NULL AND deleted_by_user_id IS NULL "
            "AND deletion_reason IS NULL) OR "
            "(status = 'deleted' AND encrypted_payload IS NULL AND deleted_at IS NOT NULL "
            "AND encryption_key_id IS NULL AND contact_lookup_hash IS NULL "
            "AND deduplication_hash IS NULL AND deleted_by_user_id IS NOT NULL "
            "AND deletion_reason IS NOT NULL)",
            name="ck_business_leads_deletion_state_valid",
        ),
        sa.PrimaryKeyConstraint("id", name="pk_business_leads"),
        sa.UniqueConstraint(
            "deduplication_hash",
            name="uq_business_leads_deduplication_hash",
        ),
        schema="public",
    )
    op.create_index(
        "ix_business_leads_contact_created",
        "business_leads",
        ["contact_lookup_hash", "created_at"],
        schema="public",
    )
    op.create_index(
        "ix_business_leads_retention",
        "business_leads",
        ["status", "retained_until"],
        schema="public",
    )

    op.create_table(
        "business_lead_submissions",
        sa.Column(
            "id",
            postgresql.UUID(as_uuid=True),
            server_default=sa.text("gen_random_uuid()"),
            nullable=False,
        ),
        sa.Column("lead_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("idempotency_key_hash", sa.LargeBinary(), nullable=False),
        sa.Column("request_fingerprint", sa.LargeBinary(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.CheckConstraint(
            "octet_length(idempotency_key_hash) = 32",
            name="ck_business_lead_submissions_idempotency_hash_length",
        ),
        sa.CheckConstraint(
            "octet_length(request_fingerprint) = 32",
            name="ck_business_lead_submissions_request_fingerprint_length",
        ),
        sa.ForeignKeyConstraint(
            ["lead_id"],
            ["public.business_leads.id"],
            name="fk_business_lead_submissions_lead_id_business_leads",
            ondelete="RESTRICT",
        ),
        sa.PrimaryKeyConstraint("id", name="pk_business_lead_submissions"),
        sa.UniqueConstraint(
            "idempotency_key_hash",
            name="uq_business_lead_submissions_idempotency_hash",
        ),
        schema="public",
    )
    op.create_index(
        "ix_business_lead_submissions_lead_created",
        "business_lead_submissions",
        ["lead_id", "created_at"],
        schema="public",
    )

    op.create_table(
        "business_lead_admin_events",
        sa.Column(
            "id",
            postgresql.UUID(as_uuid=True),
            server_default=sa.text("gen_random_uuid()"),
            nullable=False,
        ),
        sa.Column("lead_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("actor_user_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("action", sa.Text(), nullable=False),
        sa.Column("reason", sa.Text(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.CheckConstraint(
            "action IN ('exported', 'deleted')",
            name="ck_business_lead_admin_events_action_valid",
        ),
        sa.ForeignKeyConstraint(
            ["lead_id"],
            ["public.business_leads.id"],
            name="fk_business_lead_admin_events_lead_id_business_leads",
            ondelete="RESTRICT",
        ),
        sa.PrimaryKeyConstraint("id", name="pk_business_lead_admin_events"),
        schema="public",
    )
    op.create_index(
        "ix_business_lead_admin_events_lead_created",
        "business_lead_admin_events",
        ["lead_id", "created_at"],
        schema="public",
    )
    op.create_index(
        "ix_business_lead_admin_events_actor_created",
        "business_lead_admin_events",
        ["actor_user_id", "created_at"],
        schema="public",
    )

    op.execute(
        sa.text(
            """
            CREATE FUNCTION public.is_business_lead_admin(p_user_id uuid)
            RETURNS boolean
            LANGUAGE sql
            STABLE
            SECURITY DEFINER
            SET search_path = pg_catalog, public
            AS $function$
                SELECT p_user_id IS NOT NULL AND EXISTS (
                    SELECT 1
                    FROM public.memberships AS membership
                    JOIN public.membership_roles AS membership_role
                      ON membership_role.membership_id = membership.id
                     AND membership_role.organization_id = membership.organization_id
                    JOIN public.roles AS role ON role.id = membership_role.role_id
                    JOIN public.role_permissions AS role_permission
                      ON role_permission.role_id = role.id
                    JOIN public.permissions AS permission
                      ON permission.id = role_permission.permission_id
                    WHERE membership.user_id = p_user_id
                      AND membership.status = 'active'
                      AND role.is_internal IS TRUE
                      AND permission.code = 'platform.user_admin'
                )
            $function$
            """
        )
    )
    op.execute(
        sa.text(
            """
            CREATE FUNCTION public.prevent_business_lead_admin_event_mutation()
            RETURNS trigger
            LANGUAGE plpgsql
            SET search_path = pg_catalog, public
            AS $function$
            BEGIN
                RAISE EXCEPTION 'business lead admin events are append-only'
                    USING ERRCODE = '42501';
            END;
            $function$
            """
        )
    )
    op.execute(
        sa.text(
            """
            CREATE TRIGGER business_lead_admin_events_append_only
            BEFORE UPDATE OR DELETE ON public.business_lead_admin_events
            FOR EACH ROW EXECUTE FUNCTION public.prevent_business_lead_admin_event_mutation()
            """
        )
    )
    op.execute(
        sa.text(
            "REVOKE ALL ON FUNCTION public.prevent_business_lead_admin_event_mutation() FROM PUBLIC"
        )
    )
    op.execute(sa.text("REVOKE ALL ON FUNCTION public.is_business_lead_admin(uuid) FROM PUBLIC"))
    op.execute(
        sa.text(f"GRANT EXECUTE ON FUNCTION public.is_business_lead_admin(uuid) TO {RUNTIME_ROLE}")
    )
    for table, privileges in (
        ("business_leads", "SELECT, INSERT, UPDATE"),
        ("business_lead_submissions", "SELECT, INSERT, DELETE"),
        ("business_lead_admin_events", "SELECT, INSERT"),
    ):
        op.execute(sa.text(f"REVOKE ALL ON TABLE public.{table} FROM PUBLIC"))
        op.execute(sa.text(f"GRANT {privileges} ON TABLE public.{table} TO {RUNTIME_ROLE}"))


def downgrade() -> None:
    op.execute(
        sa.text(
            "DROP TRIGGER IF EXISTS business_lead_admin_events_append_only "
            "ON public.business_lead_admin_events"
        )
    )
    op.execute(
        sa.text("DROP FUNCTION IF EXISTS public.prevent_business_lead_admin_event_mutation()")
    )
    op.execute(sa.text("DROP FUNCTION IF EXISTS public.is_business_lead_admin(uuid)"))
    op.drop_index(
        "ix_business_lead_admin_events_actor_created",
        table_name="business_lead_admin_events",
        schema="public",
    )
    op.drop_index(
        "ix_business_lead_admin_events_lead_created",
        table_name="business_lead_admin_events",
        schema="public",
    )
    op.drop_table("business_lead_admin_events", schema="public")
    op.drop_index(
        "ix_business_lead_submissions_lead_created",
        table_name="business_lead_submissions",
        schema="public",
    )
    op.drop_table("business_lead_submissions", schema="public")
    op.drop_index(
        "ix_business_leads_retention",
        table_name="business_leads",
        schema="public",
    )
    op.drop_index(
        "ix_business_leads_contact_created",
        table_name="business_leads",
        schema="public",
    )
    op.drop_table("business_leads", schema="public")
