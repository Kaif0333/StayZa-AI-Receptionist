from __future__ import annotations

import uuid

import pytest
from sqlalchemy import text
from sqlalchemy.ext.asyncio import async_sessionmaker
from stayza.config import get_migration_settings, get_settings
from stayza.infrastructure.database import create_database_engine
from stayza.infrastructure.tenant_context import TenantContext, apply_tenant_context
from stayza.properties.repository import PropertyRepository
from stayza.tenancy.permissions import DEFAULT_ROLE_PERMISSIONS, PermissionCode, RoleCode
from stayza.tenancy.repository import TenancyRepository


@pytest.mark.integration
@pytest.mark.asyncio
async def test_database_role_permission_catalog_matches_approved_defaults() -> None:
    engine = create_database_engine(get_settings().database_url)
    try:
        async with engine.begin() as connection:
            permission_rows = (
                await connection.execute(text("SELECT code FROM permissions ORDER BY code"))
            ).scalars()
            assert set(permission_rows) == {permission.value for permission in PermissionCode}

            role_rows = (
                await connection.execute(text("SELECT code, is_internal FROM roles ORDER BY code"))
            ).all()
            assert {code: internal for code, internal in role_rows} == {
                RoleCode.ORG_OWNER.value: False,
                RoleCode.PROPERTY_MANAGER.value: False,
                RoleCode.FRONT_DESK_AGENT.value: False,
                RoleCode.STAYZA_SUPPORT.value: True,
                RoleCode.STAYZA_ADMIN.value: True,
            }

            mappings = (
                await connection.execute(
                    text(
                        "SELECT roles.code, permissions.code FROM role_permissions "
                        "JOIN roles ON roles.id = role_permissions.role_id "
                        "JOIN permissions ON permissions.id = role_permissions.permission_id"
                    )
                )
            ).all()
            actual: dict[RoleCode, set[PermissionCode]] = {role: set() for role in RoleCode}
            for role_code, permission_code in mappings:
                actual[RoleCode(role_code)].add(PermissionCode(permission_code))
            assert actual == {
                role: set(permissions) for role, permissions in DEFAULT_ROLE_PERMISSIONS.items()
            }
    finally:
        await engine.dispose()


@pytest.mark.integration
@pytest.mark.asyncio
async def test_runtime_membership_resolvers_are_narrow_and_identity_bound() -> None:
    settings = get_settings()
    owner_engine = create_database_engine(get_migration_settings().migration_database_url)
    app_engine = create_database_engine(settings.database_url)
    user_id = uuid.uuid4()
    other_user_id = uuid.uuid4()
    organization_id = uuid.uuid4()
    membership_id = uuid.uuid4()
    try:
        async with owner_engine.begin() as connection:
            for current_user in (user_id, other_user_id):
                await connection.execute(
                    text(
                        "INSERT INTO users (id, email_canonical, password_hash, status) "
                        "VALUES (:id, :email, 'test', 'active')"
                    ),
                    {"id": current_user, "email": f"resolver-{current_user}@example.test"},
                )
            await connection.execute(
                text(
                    "INSERT INTO organizations "
                    "(id, legal_name, display_name, slug, status, created_by_user_id) "
                    "VALUES (:id, 'Resolver', 'Resolver', :slug, 'active', :user_id)"
                ),
                {
                    "id": organization_id,
                    "slug": f"resolver-{organization_id}",
                    "user_id": user_id,
                },
            )
            await connection.execute(
                text(
                    "INSERT INTO memberships (id, organization_id, user_id, status) "
                    "VALUES (:id, :organization_id, :user_id, 'active')"
                ),
                {
                    "id": membership_id,
                    "organization_id": organization_id,
                    "user_id": user_id,
                },
            )

        async with app_engine.begin() as connection:
            await apply_tenant_context(connection, TenantContext(user_id=user_id, audience="app"))
            resolved = (
                await connection.execute(
                    text("SELECT public.active_membership_id(:organization_id)"),
                    {"organization_id": organization_id},
                )
            ).scalar_one()
            assert resolved == membership_id
            rows = (
                await connection.execute(
                    text(
                        "SELECT organization_id, membership_id "
                        "FROM public.active_organization_memberships(NULL, 50)"
                    )
                )
            ).all()
            assert [tuple(row) for row in rows] == [(organization_id, membership_id)]

        async with app_engine.begin() as connection:
            await apply_tenant_context(
                connection,
                TenantContext(user_id=other_user_id, audience="app"),
            )
            assert (
                await connection.execute(
                    text("SELECT public.active_membership_id(:organization_id)"),
                    {"organization_id": organization_id},
                )
            ).scalar_one() is None

        async with owner_engine.connect() as connection:
            functions = (
                await connection.execute(
                    text(
                        "SELECT proname, prosecdef, proconfig, "
                        "has_function_privilege('public', pg_proc.oid, 'EXECUTE') "
                        "AS public_execute, "
                        "has_function_privilege('stayza_app', pg_proc.oid, 'EXECUTE') "
                        "AS app_execute "
                        "FROM pg_proc JOIN pg_namespace ON pg_namespace.oid = pronamespace "
                        "WHERE nspname = 'public' AND proname = ANY(:names)"
                    ),
                    {
                        "names": [
                            "active_membership_id",
                            "active_membership_organization_id",
                            "active_organization_memberships",
                            "active_property_organization_id",
                            "pending_membership_invitation_id",
                            "pending_membership_invitation_identity",
                        ]
                    },
                )
            ).all()
            assert {row[0] for row in functions} == {
                "active_membership_id",
                "active_membership_organization_id",
                "active_organization_memberships",
                "active_property_organization_id",
                "pending_membership_invitation_id",
                "pending_membership_invitation_identity",
            }
            for _name, security_definer, configuration, public_execute, app_execute in functions:
                assert security_definer is True
                assert configuration == ["search_path=pg_catalog, public"]
                assert public_execute is False
                assert app_execute is True
    finally:
        async with owner_engine.begin() as connection:
            await connection.execute(
                text("DELETE FROM memberships WHERE organization_id = :organization_id"),
                {"organization_id": organization_id},
            )
            await connection.execute(
                text("DELETE FROM organizations WHERE id = :organization_id"),
                {"organization_id": organization_id},
            )
            await connection.execute(
                text("DELETE FROM users WHERE id = ANY(:ids)"),
                {"ids": [user_id, other_user_id]},
            )
        await app_engine.dispose()
        await owner_engine.dispose()


@pytest.mark.integration
@pytest.mark.asyncio
async def test_direct_repository_queries_keep_relationship_and_bulk_scope() -> None:
    settings = get_settings()
    owner_engine = create_database_engine(get_migration_settings().migration_database_url)
    app_engine = create_database_engine(settings.database_url)
    session_factory = async_sessionmaker(app_engine, expire_on_commit=False)
    user_id = uuid.uuid4()
    organization_a = uuid.uuid4()
    organization_b = uuid.uuid4()
    membership_a = uuid.uuid4()
    membership_b = uuid.uuid4()
    property_a = uuid.uuid4()
    property_b = uuid.uuid4()
    try:
        async with owner_engine.begin() as connection:
            await connection.execute(
                text(
                    "INSERT INTO users (id, email_canonical, password_hash, status) "
                    "VALUES (:id, :email, 'test', 'active')"
                ),
                {"id": user_id, "email": f"repository-{user_id}@example.test"},
            )
            for organization_id, membership_id, property_id, suffix in (
                (organization_a, membership_a, property_a, "a"),
                (organization_b, membership_b, property_b, "b"),
            ):
                await connection.execute(
                    text(
                        "INSERT INTO organizations "
                        "(id, legal_name, display_name, slug, status, created_by_user_id) "
                        "VALUES (:id, :name, :name, :slug, 'active', :user_id)"
                    ),
                    {
                        "id": organization_id,
                        "name": f"Repository {suffix}",
                        "slug": f"repository-{suffix}-{organization_id}",
                        "user_id": user_id,
                    },
                )
                await connection.execute(
                    text(
                        "INSERT INTO memberships (id, organization_id, user_id, status) "
                        "VALUES (:id, :organization_id, :user_id, 'active')"
                    ),
                    {
                        "id": membership_id,
                        "organization_id": organization_id,
                        "user_id": user_id,
                    },
                )
                await connection.execute(
                    text(
                        "INSERT INTO properties "
                        "(id, organization_id, code, name, status) "
                        "VALUES (:id, :organization_id, :code, :name, 'active')"
                    ),
                    {
                        "id": property_id,
                        "organization_id": organization_id,
                        "code": suffix.upper(),
                        "name": f"Property {suffix}",
                    },
                )

        async with session_factory() as session, session.begin():
            await apply_tenant_context(
                session,
                TenantContext(
                    user_id=user_id,
                    organization_id=organization_a,
                    audience="app",
                ),
            )
            properties = PropertyRepository(session)
            tenancy = TenancyRepository(session)
            assert (
                await properties.property(
                    organization_id=organization_a,
                    property_id=property_a,
                )
            ) is not None
            assert (
                await properties.property(
                    organization_id=organization_b,
                    property_id=property_b,
                )
            ) is None
            assert {
                record.id
                for record in await properties.properties(
                    organization_id=organization_a,
                    after=None,
                    limit=50,
                    allowed_property_ids=None,
                )
            } == {property_a}
            assert (
                await tenancy.membership(
                    organization_id=organization_b,
                    membership_id=membership_b,
                )
            ) is None
    finally:
        async with owner_engine.begin() as connection:
            await connection.execute(
                text("DELETE FROM properties WHERE organization_id = ANY(:ids)"),
                {"ids": [organization_a, organization_b]},
            )
            await connection.execute(
                text("DELETE FROM memberships WHERE organization_id = ANY(:ids)"),
                {"ids": [organization_a, organization_b]},
            )
            await connection.execute(
                text("DELETE FROM organizations WHERE id = ANY(:ids)"),
                {"ids": [organization_a, organization_b]},
            )
            await connection.execute(text("DELETE FROM users WHERE id = :id"), {"id": user_id})
        await app_engine.dispose()
        await owner_engine.dispose()
