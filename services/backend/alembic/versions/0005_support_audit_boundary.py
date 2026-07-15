"""Add support-grant resolution and immutable audit boundaries.

Revision ID: 0005_support_audit_boundary
Revises: 0004_tenancy_runtime_boundary
Create Date: 2026-07-15
"""

from __future__ import annotations

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0005_support_audit_boundary"
down_revision: str | Sequence[str] | None = "0004_tenancy_runtime_boundary"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

RUNTIME_ROLE = "stayza_app"


def upgrade() -> None:
    op.add_column(
        "support_access_grants",
        sa.Column("idempotency_key_hash", sa.LargeBinary(), nullable=True),
        schema="public",
    )
    op.add_column(
        "support_access_grants",
        sa.Column("request_fingerprint", sa.LargeBinary(), nullable=True),
        schema="public",
    )
    op.execute(
        sa.text(
            "UPDATE public.support_access_grants SET "
            "idempotency_key_hash = uuid_send(id) || uuid_send(id), "
            "request_fingerprint = uuid_send(id) || uuid_send(id)"
        )
    )
    op.alter_column(
        "support_access_grants", "idempotency_key_hash", nullable=False, schema="public"
    )
    op.alter_column("support_access_grants", "request_fingerprint", nullable=False, schema="public")
    op.create_unique_constraint(
        "uq_support_grants_org_idempotency",
        "support_access_grants",
        ["organization_id", "idempotency_key_hash"],
        schema="public",
    )

    op.execute(
        sa.text(
            """
            CREATE FUNCTION public.is_support_access_identity(p_user_id uuid)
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
                    JOIN public.role_permissions AS role_permission
                      ON role_permission.role_id = membership_role.role_id
                    JOIN public.permissions AS permission
                      ON permission.id = role_permission.permission_id
                    JOIN public.roles AS role ON role.id = membership_role.role_id
                    WHERE membership.user_id = p_user_id
                      AND membership.status = 'active'
                      AND role.is_internal IS TRUE
                      AND permission.code = 'platform.support_access'
                )
            $function$
            """
        )
    )
    op.execute(
        sa.text(
            """
            CREATE FUNCTION public.tenant_support_grant_organization_id(p_grant_id uuid)
            RETURNS uuid
            LANGUAGE sql
            STABLE
            SECURITY DEFINER
            SET search_path = pg_catalog, public
            AS $function$
                SELECT grant_record.organization_id
                FROM public.support_access_grants AS grant_record
                JOIN public.memberships AS membership
                  ON membership.organization_id = grant_record.organization_id
                JOIN public.membership_roles AS membership_role
                  ON membership_role.membership_id = membership.id
                 AND membership_role.organization_id = membership.organization_id
                JOIN public.role_permissions AS role_permission
                  ON role_permission.role_id = membership_role.role_id
                JOIN public.permissions AS permission
                  ON permission.id = role_permission.permission_id
                WHERE grant_record.id = p_grant_id
                  AND membership.user_id =
                      NULLIF(current_setting('app.user_id', true), '')::uuid
                  AND membership.status = 'active'
                  AND permission.code = 'support.revoke_access'
                  AND (
                      membership_role.property_id IS NULL
                      OR membership_role.property_id = grant_record.property_id
                  )
                LIMIT 1
            $function$
            """
        )
    )
    op.execute(
        sa.text(
            """
            CREATE FUNCTION public.support_grant_candidate_scope(
                p_grant_id uuid,
                p_support_user_id uuid
            ) RETURNS TABLE (
                organization_id uuid,
                property_id uuid,
                status text,
                starts_at timestamptz,
                expires_at timestamptz
            )
            LANGUAGE sql
            STABLE
            SECURITY DEFINER
            SET search_path = pg_catalog, public
            AS $function$
                SELECT
                    grant_record.organization_id,
                    grant_record.property_id,
                    grant_record.status,
                    grant_record.starts_at,
                    grant_record.expires_at
                FROM public.support_access_grants AS grant_record
                WHERE grant_record.id = p_grant_id
                  AND grant_record.support_user_id = p_support_user_id
                  AND public.is_support_access_identity(p_support_user_id)
                LIMIT 1
            $function$
            """
        )
    )
    op.execute(
        sa.text(
            """
            CREATE FUNCTION public.prevent_audit_event_mutation()
            RETURNS trigger
            LANGUAGE plpgsql
            SET search_path = pg_catalog, public
            AS $function$
            BEGIN
                RAISE EXCEPTION 'audit events are append-only' USING ERRCODE = '42501';
            END;
            $function$
            """
        )
    )
    op.execute(
        sa.text(
            """
            CREATE TRIGGER audit_events_append_only
            BEFORE UPDATE OR DELETE ON public.audit_events
            FOR EACH ROW EXECUTE FUNCTION public.prevent_audit_event_mutation()
            """
        )
    )

    for signature in (
        "public.is_support_access_identity(uuid)",
        "public.tenant_support_grant_organization_id(uuid)",
        "public.support_grant_candidate_scope(uuid, uuid)",
    ):
        op.execute(sa.text(f"REVOKE ALL ON FUNCTION {signature} FROM PUBLIC"))
        op.execute(sa.text(f"GRANT EXECUTE ON FUNCTION {signature} TO {RUNTIME_ROLE}"))
    op.execute(sa.text("REVOKE ALL ON FUNCTION public.prevent_audit_event_mutation() FROM PUBLIC"))


def downgrade() -> None:
    op.execute(sa.text("DROP TRIGGER IF EXISTS audit_events_append_only ON public.audit_events"))
    op.execute(sa.text("DROP FUNCTION IF EXISTS public.prevent_audit_event_mutation()"))
    op.execute(sa.text("DROP FUNCTION IF EXISTS public.support_grant_candidate_scope(uuid, uuid)"))
    op.execute(sa.text("DROP FUNCTION IF EXISTS public.tenant_support_grant_organization_id(uuid)"))
    op.execute(sa.text("DROP FUNCTION IF EXISTS public.is_support_access_identity(uuid)"))
    op.drop_constraint(
        "uq_support_grants_org_idempotency",
        "support_access_grants",
        schema="public",
        type_="unique",
    )
    op.drop_column("support_access_grants", "request_fingerprint", schema="public")
    op.drop_column("support_access_grants", "idempotency_key_hash", schema="public")
