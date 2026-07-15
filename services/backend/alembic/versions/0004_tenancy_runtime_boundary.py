"""Add narrow tenancy resolution and invitation idempotency boundaries.

Revision ID: 0004_tenancy_runtime_boundary
Revises: 0003_internal_identity_boundary
Create Date: 2026-07-15

"""

from __future__ import annotations

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0004_tenancy_runtime_boundary"
down_revision: str | Sequence[str] | None = "0003_internal_identity_boundary"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

RUNTIME_ROLE = "stayza_app"


def _create_membership_resolvers() -> None:
    op.execute(
        sa.text(
            """
            CREATE FUNCTION public.active_membership_id(p_organization_id uuid)
            RETURNS uuid
            LANGUAGE plpgsql
            SECURITY DEFINER
            STABLE
            SET search_path = pg_catalog, public
            AS $function$
            DECLARE
                context_user_id uuid;
                membership_id uuid;
            BEGIN
                context_user_id := NULLIF(current_setting('app.user_id', true), '')::uuid;
                IF context_user_id IS NULL
                   OR current_setting('app.audience', true) IS DISTINCT FROM 'app' THEN
                    RETURN NULL;
                END IF;

                SELECT memberships.id INTO membership_id
                FROM public.memberships
                WHERE memberships.organization_id = p_organization_id
                  AND memberships.user_id = context_user_id
                  AND memberships.status = 'active';
                RETURN membership_id;
            END;
            $function$
            """
        )
    )
    op.execute(
        sa.text(
            """
            CREATE FUNCTION public.active_organization_memberships(
                p_after uuid,
                p_limit integer
            ) RETURNS TABLE(organization_id uuid, membership_id uuid)
            LANGUAGE plpgsql
            SECURITY DEFINER
            STABLE
            SET search_path = pg_catalog, public
            AS $function$
            DECLARE
                context_user_id uuid;
            BEGIN
                context_user_id := NULLIF(current_setting('app.user_id', true), '')::uuid;
                IF context_user_id IS NULL
                   OR current_setting('app.audience', true) IS DISTINCT FROM 'app' THEN
                    RETURN;
                END IF;

                RETURN QUERY
                SELECT memberships.organization_id, memberships.id
                FROM public.memberships
                WHERE memberships.user_id = context_user_id
                  AND memberships.status = 'active'
                  AND (p_after IS NULL OR memberships.organization_id > p_after)
                ORDER BY memberships.organization_id
                LIMIT GREATEST(1, LEAST(p_limit, 100));
            END;
            $function$
            """
        )
    )
    op.execute(
        sa.text(
            """
            CREATE FUNCTION public.active_property_organization_id(p_property_id uuid)
            RETURNS uuid
            LANGUAGE sql
            SECURITY DEFINER
            STABLE
            SET search_path = pg_catalog, public
            AS $function$
                SELECT properties.organization_id
                FROM public.properties
                JOIN public.memberships
                  ON memberships.organization_id = properties.organization_id
                WHERE properties.id = p_property_id
                  AND memberships.user_id =
                      NULLIF(current_setting('app.user_id', true), '')::uuid
                  AND memberships.status = 'active'
                  AND current_setting('app.audience', true) = 'app'
            $function$
            """
        )
    )
    op.execute(
        sa.text(
            """
            CREATE FUNCTION public.active_membership_organization_id(p_membership_id uuid)
            RETURNS uuid
            LANGUAGE sql
            SECURITY DEFINER
            STABLE
            SET search_path = pg_catalog, public
            AS $function$
                SELECT target.organization_id
                FROM public.memberships AS target
                JOIN public.memberships AS actor
                  ON actor.organization_id = target.organization_id
                WHERE target.id = p_membership_id
                  AND actor.user_id = NULLIF(current_setting('app.user_id', true), '')::uuid
                  AND actor.status = 'active'
                  AND current_setting('app.audience', true) = 'app'
            $function$
            """
        )
    )
    op.execute(
        sa.text(
            """
            CREATE FUNCTION public.pending_membership_invitation_id(
                p_organization_id uuid,
                p_token_hash bytea
            ) RETURNS uuid
            LANGUAGE sql
            SECURITY DEFINER
            STABLE
            SET search_path = pg_catalog, public
            AS $function$
                SELECT membership_invitations.id
                FROM public.membership_invitations
                WHERE membership_invitations.organization_id = p_organization_id
                  AND membership_invitations.token_hash = p_token_hash
                  AND membership_invitations.status = 'pending'
                  AND membership_invitations.expires_at > statement_timestamp()
            $function$
            """
        )
    )
    op.execute(
        sa.text(
            """
            CREATE FUNCTION public.pending_membership_invitation_identity(
                p_organization_id uuid,
                p_token_hash bytea
            ) RETURNS TABLE(
                invitation_id uuid,
                email_canonical text,
                phone_canonical text
            )
            LANGUAGE sql
            SECURITY DEFINER
            STABLE
            SET search_path = pg_catalog, public
            AS $function$
                SELECT membership_invitations.id,
                       membership_invitations.email_canonical,
                       membership_invitations.phone_canonical
                FROM public.membership_invitations
                WHERE membership_invitations.organization_id = p_organization_id
                  AND membership_invitations.token_hash = p_token_hash
                  AND membership_invitations.status = 'pending'
                  AND membership_invitations.expires_at > statement_timestamp()
            $function$
            """
        )
    )
    op.execute(sa.text("REVOKE ALL ON FUNCTION public.active_membership_id(uuid) FROM PUBLIC"))
    op.execute(
        sa.text(
            "REVOKE ALL ON FUNCTION public.active_organization_memberships(uuid, integer) "
            "FROM PUBLIC"
        )
    )
    op.execute(
        sa.text("REVOKE ALL ON FUNCTION public.active_property_organization_id(uuid) FROM PUBLIC")
    )
    op.execute(
        sa.text("REVOKE ALL ON FUNCTION public.active_membership_organization_id(uuid) FROM PUBLIC")
    )
    op.execute(
        sa.text(
            "REVOKE ALL ON FUNCTION public.pending_membership_invitation_id(uuid, bytea) "
            "FROM PUBLIC"
        )
    )
    op.execute(
        sa.text(
            "REVOKE ALL ON FUNCTION public.pending_membership_invitation_identity(uuid, bytea) "
            "FROM PUBLIC"
        )
    )
    op.execute(
        sa.text(f"GRANT EXECUTE ON FUNCTION public.active_membership_id(uuid) TO {RUNTIME_ROLE}")
    )
    op.execute(
        sa.text(
            "GRANT EXECUTE ON FUNCTION "
            f"public.active_organization_memberships(uuid, integer) TO {RUNTIME_ROLE}"
        )
    )
    op.execute(
        sa.text(
            "GRANT EXECUTE ON FUNCTION "
            f"public.active_property_organization_id(uuid) TO {RUNTIME_ROLE}"
        )
    )
    op.execute(
        sa.text(
            "GRANT EXECUTE ON FUNCTION "
            f"public.active_membership_organization_id(uuid) TO {RUNTIME_ROLE}"
        )
    )
    op.execute(
        sa.text(
            "GRANT EXECUTE ON FUNCTION "
            f"public.pending_membership_invitation_id(uuid, bytea) TO {RUNTIME_ROLE}"
        )
    )
    op.execute(
        sa.text(
            "GRANT EXECUTE ON FUNCTION "
            f"public.pending_membership_invitation_identity(uuid, bytea) TO {RUNTIME_ROLE}"
        )
    )


def upgrade() -> None:
    op.add_column(
        "membership_invitations",
        sa.Column("idempotency_key_hash", sa.LargeBinary(), nullable=True),
        schema="public",
    )
    op.add_column(
        "membership_invitations",
        sa.Column("request_fingerprint", sa.LargeBinary(), nullable=True),
        schema="public",
    )
    op.create_check_constraint(
        "ck_membership_invitations_exactly_one_identifier",
        "membership_invitations",
        "num_nonnulls(email_canonical, phone_canonical) = 1",
        schema="public",
    )
    op.create_unique_constraint(
        "uq_membership_invitations_org_idempotency",
        "membership_invitations",
        ["organization_id", "idempotency_key_hash"],
        schema="public",
    )
    op.create_index(
        "uq_membership_invitations_pending_email",
        "membership_invitations",
        ["organization_id", "email_canonical"],
        unique=True,
        schema="public",
        postgresql_where=sa.text("status = 'pending' AND email_canonical IS NOT NULL"),
    )
    op.create_index(
        "uq_membership_invitations_pending_phone",
        "membership_invitations",
        ["organization_id", "phone_canonical"],
        unique=True,
        schema="public",
        postgresql_where=sa.text("status = 'pending' AND phone_canonical IS NOT NULL"),
    )
    op.execute(
        sa.text(
            "INSERT INTO public.role_permissions (role_id, permission_id) "
            "SELECT roles.id, permissions.id FROM public.roles CROSS JOIN public.permissions "
            "WHERE roles.code = 'PROPERTY_MANAGER' "
            "AND permissions.code = 'team.assign_roles' "
            "ON CONFLICT DO NOTHING"
        )
    )
    _create_membership_resolvers()


def downgrade() -> None:
    op.execute(
        sa.text(
            "DROP FUNCTION IF EXISTS public.pending_membership_invitation_identity(uuid, bytea)"
        )
    )
    op.execute(
        sa.text("DROP FUNCTION IF EXISTS public.pending_membership_invitation_id(uuid, bytea)")
    )
    op.execute(
        sa.text("DROP FUNCTION IF EXISTS public.active_organization_memberships(uuid, integer)")
    )
    op.execute(sa.text("DROP FUNCTION IF EXISTS public.active_membership_organization_id(uuid)"))
    op.execute(sa.text("DROP FUNCTION IF EXISTS public.active_property_organization_id(uuid)"))
    op.execute(sa.text("DROP FUNCTION IF EXISTS public.active_membership_id(uuid)"))
    op.execute(
        sa.text(
            "DELETE FROM public.role_permissions USING public.roles, public.permissions "
            "WHERE role_permissions.role_id = roles.id "
            "AND role_permissions.permission_id = permissions.id "
            "AND roles.code = 'PROPERTY_MANAGER' "
            "AND permissions.code = 'team.assign_roles'"
        )
    )
    op.drop_index(
        "uq_membership_invitations_pending_phone",
        table_name="membership_invitations",
        schema="public",
    )
    op.drop_index(
        "uq_membership_invitations_pending_email",
        table_name="membership_invitations",
        schema="public",
    )
    op.drop_constraint(
        "uq_membership_invitations_org_idempotency",
        "membership_invitations",
        type_="unique",
        schema="public",
    )
    op.drop_constraint(
        "ck_membership_invitations_exactly_one_identifier",
        "membership_invitations",
        type_="check",
        schema="public",
    )
    op.drop_column("membership_invitations", "request_fingerprint", schema="public")
    op.drop_column("membership_invitations", "idempotency_key_hash", schema="public")
