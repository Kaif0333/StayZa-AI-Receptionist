"""Create authentication, tenancy, RBAC, support, and audit foundations.

Revision ID: 0002_auth_tenancy_rbac
Revises: 0001_platform_metadata
Create Date: 2026-07-14

"""

from __future__ import annotations

import uuid
from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = "0002_auth_tenancy_rbac"
down_revision: str | Sequence[str] | None = "0001_platform_metadata"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

RUNTIME_ROLE = "stayza_app"
TENANT_TABLES = (
    "organizations",
    "properties",
    "memberships",
    "membership_roles",
    "membership_invitations",
    "support_access_grants",
    "support_grant_permissions",
    "audit_events",
)

PERMISSIONS = (
    ("organization.view", "View organization settings", "read"),
    ("organization.edit", "Edit organization settings", "sensitive"),
    ("property.view", "View assigned property settings", "read"),
    ("property.create", "Create a property", "sensitive"),
    ("property.edit", "Edit assigned property settings", "write"),
    ("team.view", "View organization members", "read"),
    ("team.invite", "Invite organization members", "sensitive"),
    ("team.assign_roles", "Assign approved membership roles", "sensitive"),
    ("team.suspend", "Suspend or revoke memberships", "sensitive"),
    ("session.view_own", "View own sessions", "read"),
    ("session.revoke_own", "Revoke own sessions", "write"),
    ("session.manage_organization", "Manage organization sessions", "sensitive"),
    ("audit.view", "View tenant audit events", "read"),
    ("support.grant_access", "Grant time-bounded support access", "sensitive"),
    ("support.revoke_access", "Revoke support access", "sensitive"),
    ("platform.user_admin", "Administer internal StayZa identities", "sensitive"),
    ("platform.security_audit", "Review platform security events", "sensitive"),
    ("platform.support_access", "Use an approved support grant", "sensitive"),
)

ROLES = (
    ("ORG_OWNER", "Organization owner", "Hotel organization owner", False),
    ("PROPERTY_MANAGER", "Property manager", "Assigned-property manager", False),
    ("FRONT_DESK_AGENT", "Front desk agent", "Assigned-property staff member", False),
    ("STAYZA_SUPPORT", "StayZa support", "Internal support identity", True),
    ("STAYZA_ADMIN", "StayZa administrator", "Internal platform administrator", True),
)

ROLE_PERMISSIONS = {
    "ORG_OWNER": (
        "organization.view",
        "organization.edit",
        "property.view",
        "property.create",
        "property.edit",
        "team.view",
        "team.invite",
        "team.assign_roles",
        "team.suspend",
        "session.view_own",
        "session.revoke_own",
        "session.manage_organization",
        "audit.view",
        "support.grant_access",
        "support.revoke_access",
    ),
    "PROPERTY_MANAGER": (
        "organization.view",
        "property.view",
        "property.edit",
        "team.view",
        "team.invite",
        "session.view_own",
        "session.revoke_own",
        "audit.view",
    ),
    "FRONT_DESK_AGENT": (
        "property.view",
        "session.view_own",
        "session.revoke_own",
    ),
    "STAYZA_SUPPORT": ("platform.support_access",),
    "STAYZA_ADMIN": (
        "platform.user_admin",
        "platform.security_audit",
        "platform.support_access",
    ),
}


def _catalog_id(kind: str, code: str) -> uuid.UUID:
    return uuid.uuid5(uuid.NAMESPACE_URL, f"https://stayza.example/catalog/{kind}/{code}")


def _seed_catalogs() -> None:
    permissions = sa.table(
        "permissions",
        sa.column("id", sa.UUID()),
        sa.column("code", sa.Text()),
        sa.column("description", sa.Text()),
        sa.column("risk_level", sa.Text()),
        schema="public",
    )
    roles = sa.table(
        "roles",
        sa.column("id", sa.UUID()),
        sa.column("code", sa.Text()),
        sa.column("display_name", sa.Text()),
        sa.column("description", sa.Text()),
        sa.column("is_internal", sa.Boolean()),
        schema="public",
    )
    role_permissions = sa.table(
        "role_permissions",
        sa.column("role_id", sa.UUID()),
        sa.column("permission_id", sa.UUID()),
        schema="public",
    )

    op.bulk_insert(
        permissions,
        [
            {
                "id": _catalog_id("permission", code),
                "code": code,
                "description": description,
                "risk_level": risk_level,
            }
            for code, description, risk_level in PERMISSIONS
        ],
    )
    op.bulk_insert(
        roles,
        [
            {
                "id": _catalog_id("role", code),
                "code": code,
                "display_name": display_name,
                "description": description,
                "is_internal": is_internal,
            }
            for code, display_name, description, is_internal in ROLES
        ],
    )
    op.bulk_insert(
        role_permissions,
        [
            {
                "role_id": _catalog_id("role", role_code),
                "permission_id": _catalog_id("permission", permission_code),
            }
            for role_code, permission_codes in ROLE_PERMISSIONS.items()
            for permission_code in permission_codes
        ],
    )


def _set_rls(command: str, *, table: str) -> None:
    if command not in {"ENABLE ROW LEVEL SECURITY", "FORCE ROW LEVEL SECURITY"}:
        raise ValueError(f"Unsupported RLS command: {command}")
    if table not in TENANT_TABLES:
        raise ValueError(f"Unsupported tenant table: {table}")
    op.execute(sa.text(f'ALTER TABLE public."{table}" {command}'))


def _create_tenant_policy(table: str, expression: str) -> None:
    if table not in TENANT_TABLES:
        raise ValueError(f"Unsupported tenant table: {table}")
    op.execute(
        sa.text(
            f'CREATE POLICY tenant_isolation ON public."{table}" '
            f"USING ({expression}) WITH CHECK ({expression})"
        )
    )


def _configure_rls() -> None:
    current_organization = "NULLIF(current_setting('app.organization_id', true), '')::uuid"
    current_property = "NULLIF(current_setting('app.property_id', true), '')::uuid"
    organization_expression = f"id = {current_organization}"
    organization_scoped = f"organization_id = {current_organization}"
    property_scoped = (
        f"{organization_scoped} AND "
        f"({current_property} IS NULL OR property_id IS NULL OR property_id = {current_property})"
    )

    for table in TENANT_TABLES:
        _set_rls("ENABLE ROW LEVEL SECURITY", table=table)
        _set_rls("FORCE ROW LEVEL SECURITY", table=table)

    _create_tenant_policy("organizations", organization_expression)
    _create_tenant_policy(
        "properties",
        f"{organization_scoped} AND ({current_property} IS NULL OR id = {current_property})",
    )
    _create_tenant_policy("memberships", organization_scoped)
    _create_tenant_policy("membership_roles", property_scoped)
    _create_tenant_policy("membership_invitations", organization_scoped)
    _create_tenant_policy("support_access_grants", property_scoped)
    _create_tenant_policy("support_grant_permissions", property_scoped)
    _create_tenant_policy("audit_events", property_scoped)


def _create_indexes() -> None:
    op.create_index("ix_sessions_user_status", "sessions", ["user_id", "status"], schema="public")
    op.create_index("ix_sessions_family_id", "sessions", ["family_id"], schema="public")
    op.create_index(
        "ix_sessions_expiry",
        "sessions",
        ["idle_expires_at", "absolute_expires_at"],
        schema="public",
    )
    op.create_index(
        "ix_properties_org_status",
        "properties",
        ["organization_id", "status"],
        schema="public",
    )
    op.create_index(
        "ix_memberships_org_status",
        "memberships",
        ["organization_id", "status"],
        schema="public",
    )
    op.create_index(
        "ix_membership_roles_membership_property",
        "membership_roles",
        ["membership_id", "property_id"],
        schema="public",
    )
    op.execute(
        sa.text(
            "CREATE UNIQUE INDEX uq_membership_roles_scope "
            "ON public.membership_roles (membership_id, role_id, property_id) NULLS NOT DISTINCT"
        )
    )
    op.create_index(
        "ix_membership_invitations_org_status",
        "membership_invitations",
        ["organization_id", "status", "expires_at"],
        schema="public",
    )
    op.create_index(
        "ix_support_grants_org_support_expiry",
        "support_access_grants",
        ["organization_id", "support_user_id", "status", "expires_at"],
        schema="public",
    )
    op.create_index(
        "ix_audit_events_org_occurred",
        "audit_events",
        ["organization_id", sa.text("occurred_at DESC")],
        schema="public",
    )
    op.create_index(
        "ix_audit_events_resource",
        "audit_events",
        ["organization_id", "resource_type", "resource_id"],
        schema="public",
    )


def _create_audit_function() -> None:
    op.execute(
        sa.text(
            """
            CREATE FUNCTION public.append_audit_event(
                p_organization_id uuid,
                p_property_id uuid,
                p_actor_type text,
                p_actor_id uuid,
                p_action text,
                p_resource_type text,
                p_resource_id uuid,
                p_outcome text,
                p_reason_code text,
                p_before_state jsonb DEFAULT NULL,
                p_after_state jsonb DEFAULT NULL,
                p_ip_hash text DEFAULT NULL,
                p_user_agent text DEFAULT NULL,
                p_request_id text DEFAULT NULL,
                p_trace_id text DEFAULT NULL
            ) RETURNS uuid
            LANGUAGE plpgsql
            SECURITY DEFINER
            SET search_path = pg_catalog, public
            AS $function$
            DECLARE
                event_id uuid;
                context_organization_id uuid;
                context_property_id uuid;
                context_user_id uuid;
            BEGIN
                context_organization_id :=
                    NULLIF(current_setting('app.organization_id', true), '')::uuid;
                context_property_id :=
                    NULLIF(current_setting('app.property_id', true), '')::uuid;
                context_user_id := NULLIF(current_setting('app.user_id', true), '')::uuid;

                IF p_organization_id IS DISTINCT FROM context_organization_id THEN
                    RAISE EXCEPTION 'audit organization context mismatch'
                        USING ERRCODE = '42501';
                END IF;
                IF context_property_id IS NOT NULL
                   AND p_property_id IS DISTINCT FROM context_property_id THEN
                    RAISE EXCEPTION 'audit property context mismatch'
                        USING ERRCODE = '42501';
                END IF;
                IF p_actor_type IN ('user', 'support', 'admin')
                   AND p_actor_id IS DISTINCT FROM context_user_id THEN
                    RAISE EXCEPTION 'audit actor context mismatch'
                        USING ERRCODE = '42501';
                END IF;

                INSERT INTO public.audit_events (
                    organization_id,
                    property_id,
                    actor_type,
                    actor_id,
                    action,
                    resource_type,
                    resource_id,
                    outcome,
                    reason_code,
                    before_state,
                    after_state,
                    ip_hash,
                    user_agent,
                    request_id,
                    trace_id
                ) VALUES (
                    p_organization_id,
                    p_property_id,
                    p_actor_type,
                    p_actor_id,
                    p_action,
                    p_resource_type,
                    p_resource_id,
                    p_outcome,
                    p_reason_code,
                    p_before_state,
                    p_after_state,
                    p_ip_hash,
                    p_user_agent,
                    p_request_id,
                    p_trace_id
                ) RETURNING id INTO event_id;

                RETURN event_id;
            END;
            $function$
            """
        )
    )
    op.execute(sa.text("REVOKE ALL ON FUNCTION public.append_audit_event FROM PUBLIC"))
    op.execute(sa.text(f"GRANT EXECUTE ON FUNCTION public.append_audit_event TO {RUNTIME_ROLE}"))


def _grant_runtime_privileges() -> None:
    op.execute(
        sa.text(
            """
            DO $block$
            BEGIN
                IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'stayza_app') THEN
                    RAISE EXCEPTION 'stayza_app must be provisioned before migration 0002';
                END IF;
            END;
            $block$
            """
        )
    )
    op.execute(sa.text("REVOKE CREATE ON SCHEMA public FROM PUBLIC"))
    op.execute(sa.text(f"GRANT USAGE ON SCHEMA public TO {RUNTIME_ROLE}"))
    op.execute(sa.text(f"GRANT SELECT ON public.platform_metadata TO {RUNTIME_ROLE}"))
    op.execute(
        sa.text(
            f"GRANT SELECT ON public.roles, public.permissions, public.role_permissions "
            f"TO {RUNTIME_ROLE}"
        )
    )
    op.execute(
        sa.text(
            f"GRANT SELECT, INSERT, UPDATE ON "
            "public.users, public.sessions, public.mfa_methods, "
            "public.verification_tokens, public.password_reset_tokens "
            f"TO {RUNTIME_ROLE}"
        )
    )
    op.execute(
        sa.text(
            f"GRANT SELECT, INSERT, UPDATE ON "
            "public.organizations, public.properties, public.memberships, "
            "public.membership_invitations, public.support_access_grants "
            f"TO {RUNTIME_ROLE}"
        )
    )
    op.execute(
        sa.text(
            f"GRANT SELECT, INSERT, DELETE ON "
            "public.membership_roles, public.support_grant_permissions "
            f"TO {RUNTIME_ROLE}"
        )
    )
    op.execute(sa.text(f"GRANT SELECT ON public.audit_events TO {RUNTIME_ROLE}"))


def upgrade() -> None:
    """Upgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table(
        "permissions",
        sa.Column("code", sa.Text(), nullable=False),
        sa.Column("description", sa.Text(), nullable=False),
        sa.Column("risk_level", sa.Text(), nullable=False),
        sa.Column("id", sa.UUID(), server_default=sa.text("gen_random_uuid()"), nullable=False),
        sa.CheckConstraint(
            "risk_level IN ('read', 'write', 'sensitive')",
            name=op.f("ck_permissions_risk_level_valid"),
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_permissions")),
        sa.UniqueConstraint("code", name="uq_permissions_code"),
        schema="public",
    )
    op.create_table(
        "roles",
        sa.Column("code", sa.Text(), nullable=False),
        sa.Column("display_name", sa.Text(), nullable=False),
        sa.Column("description", sa.Text(), nullable=False),
        sa.Column("is_internal", sa.Boolean(), server_default=sa.text("false"), nullable=False),
        sa.Column("id", sa.UUID(), server_default=sa.text("gen_random_uuid()"), nullable=False),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_roles")),
        sa.UniqueConstraint("code", name="uq_roles_code"),
        schema="public",
    )
    op.create_table(
        "users",
        sa.Column("email_canonical", sa.Text(), nullable=True),
        sa.Column("phone_canonical", sa.Text(), nullable=True),
        sa.Column("password_hash", sa.Text(), nullable=False),
        sa.Column(
            "status", sa.Text(), server_default=sa.text("'pending_verification'"), nullable=False
        ),
        sa.Column("email_verified_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("phone_verified_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column(
            "password_changed_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column("disabled_at", sa.DateTime(timezone=True), nullable=True),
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
        sa.Column("version", sa.Integer(), server_default=sa.text("1"), nullable=False),
        sa.CheckConstraint(
            "status IN ('pending_verification', 'active', 'disabled')",
            name=op.f("ck_users_status_valid"),
        ),
        sa.CheckConstraint(
            "email_canonical IS NOT NULL OR phone_canonical IS NOT NULL",
            name=op.f("ck_users_identifier_required"),
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_users")),
        sa.UniqueConstraint("email_canonical", name="uq_users_email_canonical"),
        sa.UniqueConstraint("phone_canonical", name="uq_users_phone_canonical"),
        schema="public",
    )
    op.create_table(
        "mfa_methods",
        sa.Column("user_id", sa.UUID(), nullable=False),
        sa.Column("method_type", sa.Text(), server_default=sa.text("'totp'"), nullable=False),
        sa.Column("encrypted_secret", sa.LargeBinary(), nullable=False),
        sa.Column(
            "recovery_code_hashes",
            postgresql.JSONB(astext_type=sa.Text()),
            server_default=sa.text("'[]'::jsonb"),
            nullable=False,
        ),
        sa.Column("confirmed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("last_used_step", sa.Integer(), nullable=True),
        sa.Column("disabled_at", sa.DateTime(timezone=True), nullable=True),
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
        sa.Column("version", sa.Integer(), server_default=sa.text("1"), nullable=False),
        sa.CheckConstraint("method_type = 'totp'", name=op.f("ck_mfa_methods_method_type_valid")),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["public.users.id"],
            name=op.f("fk_mfa_methods_user_id_users"),
            ondelete="RESTRICT",
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_mfa_methods")),
        sa.UniqueConstraint("user_id", "method_type", name="uq_mfa_methods_user_type"),
        schema="public",
    )
    op.create_table(
        "organizations",
        sa.Column("legal_name", sa.Text(), nullable=False),
        sa.Column("display_name", sa.Text(), nullable=False),
        sa.Column("slug", sa.Text(), nullable=False),
        sa.Column(
            "status", sa.Text(), server_default=sa.text("'pending_verification'"), nullable=False
        ),
        sa.Column("default_locale", sa.Text(), server_default=sa.text("'en-IN'"), nullable=False),
        sa.Column("timezone", sa.Text(), server_default=sa.text("'Asia/Kolkata'"), nullable=False),
        sa.Column("currency", sa.Text(), server_default=sa.text("'INR'"), nullable=False),
        sa.Column("created_by_user_id", sa.UUID(), nullable=False),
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
        sa.Column("version", sa.Integer(), server_default=sa.text("1"), nullable=False),
        sa.CheckConstraint(
            "status IN ('pending_verification', 'active', 'suspended')",
            name=op.f("ck_organizations_status_valid"),
        ),
        sa.ForeignKeyConstraint(
            ["created_by_user_id"],
            ["public.users.id"],
            name=op.f("fk_organizations_created_by_user_id_users"),
            ondelete="RESTRICT",
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_organizations")),
        sa.UniqueConstraint("slug", name="uq_organizations_slug"),
        schema="public",
    )
    op.create_table(
        "password_reset_tokens",
        sa.Column("user_id", sa.UUID(), nullable=False),
        sa.Column("token_hash", sa.LargeBinary(), nullable=False),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("consumed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column("id", sa.UUID(), server_default=sa.text("gen_random_uuid()"), nullable=False),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["public.users.id"],
            name=op.f("fk_password_reset_tokens_user_id_users"),
            ondelete="RESTRICT",
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_password_reset_tokens")),
        sa.UniqueConstraint("token_hash", name="uq_password_reset_tokens_token_hash"),
        schema="public",
    )
    op.create_table(
        "role_permissions",
        sa.Column("role_id", sa.UUID(), nullable=False),
        sa.Column("permission_id", sa.UUID(), nullable=False),
        sa.ForeignKeyConstraint(
            ["permission_id"],
            ["public.permissions.id"],
            name=op.f("fk_role_permissions_permission_id_permissions"),
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["role_id"],
            ["public.roles.id"],
            name=op.f("fk_role_permissions_role_id_roles"),
            ondelete="RESTRICT",
        ),
        sa.PrimaryKeyConstraint("role_id", "permission_id", name=op.f("pk_role_permissions")),
        schema="public",
    )
    op.create_table(
        "sessions",
        sa.Column("user_id", sa.UUID(), nullable=False),
        sa.Column("family_id", sa.UUID(), nullable=False),
        sa.Column("refresh_token_hash", sa.LargeBinary(), nullable=False),
        sa.Column("audience", sa.Text(), nullable=False),
        sa.Column("status", sa.Text(), server_default=sa.text("'active'"), nullable=False),
        sa.Column("mfa_level", sa.Text(), server_default=sa.text("'none'"), nullable=False),
        sa.Column("rotation_counter", sa.Integer(), server_default=sa.text("0"), nullable=False),
        sa.Column(
            "last_seen_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column("idle_expires_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("absolute_expires_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("revoked_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("revoked_reason", sa.Text(), nullable=True),
        sa.Column("ip_hash", sa.Text(), nullable=True),
        sa.Column("user_agent_hash", sa.Text(), nullable=True),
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
        sa.Column("version", sa.Integer(), server_default=sa.text("1"), nullable=False),
        sa.CheckConstraint("audience IN ('app', 'admin')", name=op.f("ck_sessions_audience_valid")),
        sa.CheckConstraint(
            "mfa_level IN ('none', 'totp', 'recovery')", name=op.f("ck_sessions_mfa_level_valid")
        ),
        sa.CheckConstraint(
            "status IN ('active', 'revoked', 'compromised', 'expired')",
            name=op.f("ck_sessions_status_valid"),
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["public.users.id"],
            name=op.f("fk_sessions_user_id_users"),
            ondelete="RESTRICT",
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_sessions")),
        sa.UniqueConstraint("refresh_token_hash", name="uq_sessions_refresh_token_hash"),
        schema="public",
    )
    op.create_table(
        "verification_tokens",
        sa.Column("user_id", sa.UUID(), nullable=False),
        sa.Column("identifier_kind", sa.Text(), nullable=False),
        sa.Column("token_hash", sa.LargeBinary(), nullable=False),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("consumed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column("id", sa.UUID(), server_default=sa.text("gen_random_uuid()"), nullable=False),
        sa.CheckConstraint(
            "identifier_kind IN ('email', 'phone')",
            name=op.f("ck_verification_tokens_identifier_kind_valid"),
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["public.users.id"],
            name=op.f("fk_verification_tokens_user_id_users"),
            ondelete="RESTRICT",
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_verification_tokens")),
        sa.UniqueConstraint("token_hash", name="uq_verification_tokens_token_hash"),
        schema="public",
    )
    op.create_table(
        "membership_invitations",
        sa.Column("organization_id", sa.UUID(), nullable=False),
        sa.Column("email_canonical", sa.Text(), nullable=True),
        sa.Column("phone_canonical", sa.Text(), nullable=True),
        sa.Column("token_hash", sa.LargeBinary(), nullable=False),
        sa.Column(
            "requested_roles",
            postgresql.JSONB(astext_type=sa.Text()),
            server_default=sa.text("'[]'::jsonb"),
            nullable=False,
        ),
        sa.Column("status", sa.Text(), server_default=sa.text("'pending'"), nullable=False),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("accepted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_by_user_id", sa.UUID(), nullable=False),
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
        sa.Column("version", sa.Integer(), server_default=sa.text("1"), nullable=False),
        sa.CheckConstraint(
            "status IN ('pending', 'accepted', 'expired', 'revoked')",
            name=op.f("ck_membership_invitations_status_valid"),
        ),
        sa.CheckConstraint(
            "email_canonical IS NOT NULL OR phone_canonical IS NOT NULL",
            name=op.f("ck_membership_invitations_identifier_required"),
        ),
        sa.ForeignKeyConstraint(
            ["created_by_user_id"],
            ["public.users.id"],
            name=op.f("fk_membership_invitations_created_by_user_id_users"),
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["organization_id"],
            ["public.organizations.id"],
            name=op.f("fk_membership_invitations_organization_id_organizations"),
            ondelete="RESTRICT",
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_membership_invitations")),
        sa.UniqueConstraint("token_hash", name="uq_membership_invitations_token_hash"),
        schema="public",
    )
    op.create_table(
        "memberships",
        sa.Column("organization_id", sa.UUID(), nullable=False),
        sa.Column("user_id", sa.UUID(), nullable=False),
        sa.Column("status", sa.Text(), nullable=False),
        sa.Column("invited_by_user_id", sa.UUID(), nullable=True),
        sa.Column("joined_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("suspended_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("revoked_at", sa.DateTime(timezone=True), nullable=True),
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
        sa.Column("version", sa.Integer(), server_default=sa.text("1"), nullable=False),
        sa.CheckConstraint(
            "status IN ('pending_verification', 'invited', 'active', 'suspended', 'revoked')",
            name=op.f("ck_memberships_status_valid"),
        ),
        sa.ForeignKeyConstraint(
            ["invited_by_user_id"],
            ["public.users.id"],
            name=op.f("fk_memberships_invited_by_user_id_users"),
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["organization_id"],
            ["public.organizations.id"],
            name=op.f("fk_memberships_organization_id_organizations"),
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["public.users.id"],
            name=op.f("fk_memberships_user_id_users"),
            ondelete="RESTRICT",
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_memberships")),
        sa.UniqueConstraint("id", "organization_id", name="uq_memberships_id_org"),
        sa.UniqueConstraint("organization_id", "user_id", name="uq_memberships_org_user"),
        schema="public",
    )
    op.create_table(
        "properties",
        sa.Column("organization_id", sa.UUID(), nullable=False),
        sa.Column("code", sa.Text(), nullable=False),
        sa.Column("name", sa.Text(), nullable=False),
        sa.Column("status", sa.Text(), server_default=sa.text("'active'"), nullable=False),
        sa.Column("timezone", sa.Text(), server_default=sa.text("'Asia/Kolkata'"), nullable=False),
        sa.Column("currency", sa.Text(), server_default=sa.text("'INR'"), nullable=False),
        sa.Column(
            "address",
            postgresql.JSONB(astext_type=sa.Text()),
            server_default=sa.text("'{}'::jsonb"),
            nullable=False,
        ),
        sa.Column(
            "contact",
            postgresql.JSONB(astext_type=sa.Text()),
            server_default=sa.text("'{}'::jsonb"),
            nullable=False,
        ),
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
        sa.Column("version", sa.Integer(), server_default=sa.text("1"), nullable=False),
        sa.CheckConstraint(
            "status IN ('active', 'suspended', 'archived')", name=op.f("ck_properties_status_valid")
        ),
        sa.ForeignKeyConstraint(
            ["organization_id"],
            ["public.organizations.id"],
            name=op.f("fk_properties_organization_id_organizations"),
            ondelete="RESTRICT",
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_properties")),
        sa.UniqueConstraint("id", "organization_id", name="uq_properties_id_org"),
        sa.UniqueConstraint("organization_id", "code", name="uq_properties_org_code"),
        schema="public",
    )
    op.create_table(
        "audit_events",
        sa.Column("organization_id", sa.UUID(), nullable=True),
        sa.Column("property_id", sa.UUID(), nullable=True),
        sa.Column("actor_type", sa.Text(), nullable=False),
        sa.Column("actor_id", sa.UUID(), nullable=True),
        sa.Column("action", sa.Text(), nullable=False),
        sa.Column("resource_type", sa.Text(), nullable=False),
        sa.Column("resource_id", sa.UUID(), nullable=True),
        sa.Column("outcome", sa.Text(), nullable=False),
        sa.Column("reason_code", sa.Text(), nullable=True),
        sa.Column("before_state", postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.Column("after_state", postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.Column("ip_hash", sa.Text(), nullable=True),
        sa.Column("user_agent", sa.Text(), nullable=True),
        sa.Column("request_id", sa.Text(), nullable=True),
        sa.Column("trace_id", sa.Text(), nullable=True),
        sa.Column(
            "occurred_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column("id", sa.UUID(), server_default=sa.text("gen_random_uuid()"), nullable=False),
        sa.CheckConstraint(
            "actor_type IN ('anonymous', 'user', 'support', 'admin', 'service', 'system')",
            name=op.f("ck_audit_events_actor_type_valid"),
        ),
        sa.CheckConstraint(
            "outcome IN ('success', 'denied', 'failure')",
            name=op.f("ck_audit_events_outcome_valid"),
        ),
        sa.CheckConstraint(
            "property_id IS NULL OR organization_id IS NOT NULL",
            name=op.f("ck_audit_events_property_requires_organization"),
        ),
        sa.ForeignKeyConstraint(
            ["organization_id"],
            ["public.organizations.id"],
            name=op.f("fk_audit_events_organization_id_organizations"),
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["property_id", "organization_id"],
            ["public.properties.id", "public.properties.organization_id"],
            name="fk_audit_events_property_org",
            ondelete="RESTRICT",
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_audit_events")),
        schema="public",
    )
    op.create_table(
        "membership_roles",
        sa.Column("organization_id", sa.UUID(), nullable=False),
        sa.Column("membership_id", sa.UUID(), nullable=False),
        sa.Column("role_id", sa.UUID(), nullable=False),
        sa.Column("property_id", sa.UUID(), nullable=True),
        sa.Column("assigned_by_user_id", sa.UUID(), nullable=False),
        sa.Column(
            "assigned_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column("id", sa.UUID(), server_default=sa.text("gen_random_uuid()"), nullable=False),
        sa.ForeignKeyConstraint(
            ["assigned_by_user_id"],
            ["public.users.id"],
            name=op.f("fk_membership_roles_assigned_by_user_id_users"),
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["membership_id", "organization_id"],
            ["public.memberships.id", "public.memberships.organization_id"],
            name="fk_membership_roles_membership_org",
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["property_id", "organization_id"],
            ["public.properties.id", "public.properties.organization_id"],
            name="fk_membership_roles_property_org",
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["role_id"],
            ["public.roles.id"],
            name=op.f("fk_membership_roles_role_id_roles"),
            ondelete="RESTRICT",
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_membership_roles")),
        schema="public",
    )
    op.create_table(
        "support_access_grants",
        sa.Column("organization_id", sa.UUID(), nullable=False),
        sa.Column("property_id", sa.UUID(), nullable=True),
        sa.Column("support_user_id", sa.UUID(), nullable=False),
        sa.Column("reason", sa.Text(), nullable=False),
        sa.Column("status", sa.Text(), server_default=sa.text("'active'"), nullable=False),
        sa.Column("starts_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("created_by_user_id", sa.UUID(), nullable=False),
        sa.Column("revoked_by_user_id", sa.UUID(), nullable=True),
        sa.Column("revoked_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("revoked_reason", sa.Text(), nullable=True),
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
        sa.Column("version", sa.Integer(), server_default=sa.text("1"), nullable=False),
        sa.CheckConstraint(
            "status IN ('active', 'revoked')", name=op.f("ck_support_access_grants_status_valid")
        ),
        sa.CheckConstraint(
            "expires_at > starts_at", name=op.f("ck_support_access_grants_expiry_after_start")
        ),
        sa.ForeignKeyConstraint(
            ["created_by_user_id"],
            ["public.users.id"],
            name=op.f("fk_support_access_grants_created_by_user_id_users"),
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["organization_id"],
            ["public.organizations.id"],
            name=op.f("fk_support_access_grants_organization_id_organizations"),
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["property_id", "organization_id"],
            ["public.properties.id", "public.properties.organization_id"],
            name="fk_support_access_grants_property_org",
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["revoked_by_user_id"],
            ["public.users.id"],
            name=op.f("fk_support_access_grants_revoked_by_user_id_users"),
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["support_user_id"],
            ["public.users.id"],
            name=op.f("fk_support_access_grants_support_user_id_users"),
            ondelete="RESTRICT",
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_support_access_grants")),
        sa.UniqueConstraint("id", "organization_id", name="uq_support_access_grants_id_org"),
        schema="public",
    )
    op.create_table(
        "support_grant_permissions",
        sa.Column("grant_id", sa.UUID(), nullable=False),
        sa.Column("permission_id", sa.UUID(), nullable=False),
        sa.Column("organization_id", sa.UUID(), nullable=False),
        sa.Column("property_id", sa.UUID(), nullable=True),
        sa.ForeignKeyConstraint(
            ["grant_id", "organization_id"],
            ["public.support_access_grants.id", "public.support_access_grants.organization_id"],
            name="fk_support_grant_permissions_grant_org",
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["permission_id"],
            ["public.permissions.id"],
            name=op.f("fk_support_grant_permissions_permission_id_permissions"),
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["property_id", "organization_id"],
            ["public.properties.id", "public.properties.organization_id"],
            name="fk_support_grant_permissions_property_org",
            ondelete="RESTRICT",
        ),
        sa.PrimaryKeyConstraint(
            "grant_id", "permission_id", name=op.f("pk_support_grant_permissions")
        ),
        schema="public",
    )
    _seed_catalogs()
    _create_indexes()
    _configure_rls()
    _grant_runtime_privileges()
    _create_audit_function()
    # ### end Alembic commands ###


def downgrade() -> None:
    """Downgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.execute(sa.text("DROP FUNCTION IF EXISTS public.append_audit_event"))
    op.execute(sa.text("REVOKE SELECT ON public.platform_metadata FROM stayza_app"))
    op.drop_table("support_grant_permissions", schema="public")
    op.drop_table("support_access_grants", schema="public")
    op.drop_table("membership_roles", schema="public")
    op.drop_table("audit_events", schema="public")
    op.drop_table("properties", schema="public")
    op.drop_table("memberships", schema="public")
    op.drop_table("membership_invitations", schema="public")
    op.drop_table("verification_tokens", schema="public")
    op.drop_table("sessions", schema="public")
    op.drop_table("role_permissions", schema="public")
    op.drop_table("password_reset_tokens", schema="public")
    op.drop_table("organizations", schema="public")
    op.drop_table("mfa_methods", schema="public")
    op.drop_table("users", schema="public")
    op.drop_table("roles", schema="public")
    op.drop_table("permissions", schema="public")
    # ### end Alembic commands ###
