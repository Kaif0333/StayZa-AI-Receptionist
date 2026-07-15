"""Add the narrow internal-identity authentication boundary.

Revision ID: 0003_internal_identity_boundary
Revises: 0002_auth_tenancy_rbac
Create Date: 2026-07-15

"""

from __future__ import annotations

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0003_internal_identity_boundary"
down_revision: str | Sequence[str] | None = "0002_auth_tenancy_rbac"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

RUNTIME_ROLE = "stayza_app"


def upgrade() -> None:
    """Expose only the boolean needed before tenant selection during admin login."""

    op.execute(
        sa.text(
            """
            CREATE FUNCTION public.is_internal_identity(p_user_id uuid)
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
                    JOIN public.roles AS role
                      ON role.id = membership_role.role_id
                    WHERE membership.user_id = p_user_id
                      AND membership.status = 'active'
                      AND role.is_internal IS TRUE
                )
            $function$
            """
        )
    )
    op.execute(sa.text("REVOKE ALL ON FUNCTION public.is_internal_identity(uuid) FROM PUBLIC"))
    op.execute(
        sa.text(f"GRANT EXECUTE ON FUNCTION public.is_internal_identity(uuid) TO {RUNTIME_ROLE}")
    )


def downgrade() -> None:
    """Remove the pre-tenant internal identity boundary."""

    op.execute(sa.text("DROP FUNCTION IF EXISTS public.is_internal_identity(uuid)"))
