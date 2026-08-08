from __future__ import annotations

import uuid

import pytest
from sqlalchemy import text
from sqlalchemy.exc import DBAPIError
from stayza.config import get_migration_settings, get_settings
from stayza.infrastructure.database import create_database_engine
from stayza.infrastructure.tenant_context import TenantContext, apply_tenant_context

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


@pytest.mark.integration
@pytest.mark.asyncio
async def test_runtime_role_cannot_bypass_forced_rls() -> None:
    owner_engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with owner_engine.connect() as connection:
            role = (
                await connection.execute(
                    text(
                        "SELECT rolsuper, rolcreatedb, rolcreaterole, rolinherit, "
                        "rolreplication, rolbypassrls, "
                        "NOT EXISTS (SELECT 1 FROM pg_auth_members "
                        "WHERE member = pg_roles.oid) "
                        "FROM pg_roles WHERE rolname = 'stayza_app'"
                    )
                )
            ).one()
            assert tuple(role) == (False, False, False, False, False, False, True)

            policies = (
                await connection.execute(
                    text(
                        "SELECT relname, relrowsecurity, relforcerowsecurity "
                        "FROM pg_class JOIN pg_namespace ON pg_namespace.oid = relnamespace "
                        "WHERE nspname = 'public' AND relname = ANY(:tables)"
                    ),
                    {"tables": list(TENANT_TABLES)},
                )
            ).all()
            assert {row[0]: (row[1], row[2]) for row in policies} == {
                table_name: (True, True) for table_name in TENANT_TABLES
            }
    finally:
        await owner_engine.dispose()


@pytest.mark.integration
@pytest.mark.asyncio
async def test_runtime_role_has_only_approved_global_privileges() -> None:
    app_engine = create_database_engine(get_settings().database_url)
    try:
        async with app_engine.begin() as connection:
            assert (await connection.execute(text("SELECT count(*) FROM roles"))).scalar_one() == 5

        with pytest.raises(DBAPIError):
            async with app_engine.begin() as connection:
                await connection.execute(
                    text(
                        "INSERT INTO roles (code, display_name, description, is_internal) "
                        "VALUES ('DENIED', 'Denied', 'Denied', false)"
                    )
                )

        with pytest.raises(DBAPIError):
            async with app_engine.begin() as connection:
                await connection.execute(text("CREATE TABLE runtime_denied (id integer)"))

        with pytest.raises(DBAPIError):
            async with app_engine.begin() as connection:
                await connection.execute(text("SELECT * FROM dev_seed.scenarios"))
    finally:
        await app_engine.dispose()


@pytest.mark.integration
@pytest.mark.asyncio
async def test_runtime_role_isolates_organizations_and_properties() -> None:
    settings = get_settings()
    owner_engine = create_database_engine(get_migration_settings().migration_database_url)
    app_engine = create_database_engine(settings.database_url)
    user_id = uuid.uuid4()
    organization_a = uuid.uuid4()
    organization_b = uuid.uuid4()
    property_a = uuid.uuid4()
    property_a_other = uuid.uuid4()
    property_b = uuid.uuid4()

    try:
        async with owner_engine.begin() as connection:
            await connection.execute(
                text(
                    "INSERT INTO users (id, email_canonical, password_hash, status) "
                    "VALUES (:id, :email, :password_hash, 'active')"
                ),
                {"id": user_id, "email": f"rls-{user_id}@example.test", "password_hash": "test"},
            )
            for organization_id, slug in (
                (organization_a, f"tenant-a-{organization_a}"),
                (organization_b, f"tenant-b-{organization_b}"),
            ):
                await connection.execute(
                    text(
                        "INSERT INTO organizations "
                        "(id, legal_name, display_name, slug, status, created_by_user_id) "
                        "VALUES (:id, :name, :name, :slug, 'active', :user_id)"
                    ),
                    {
                        "id": organization_id,
                        "name": slug,
                        "slug": slug,
                        "user_id": user_id,
                    },
                )
            for property_id, organization_id, code in (
                (property_a, organization_a, "A"),
                (property_a_other, organization_a, "A2"),
                (property_b, organization_b, "B"),
            ):
                await connection.execute(
                    text(
                        "INSERT INTO properties (id, organization_id, code, name, status) "
                        "VALUES (:id, :organization_id, :code, :name, 'active')"
                    ),
                    {
                        "id": property_id,
                        "organization_id": organization_id,
                        "code": code,
                        "name": f"Property {code}",
                    },
                )

        async with app_engine.begin() as connection:
            assert (await connection.execute(text("SELECT id FROM organizations"))).all() == []

        async with app_engine.begin() as connection:
            await apply_tenant_context(
                connection,
                TenantContext(user_id=user_id, organization_id=organization_a, audience="app"),
            )
            organizations = (
                await connection.execute(text("SELECT id FROM organizations"))
            ).scalars()
            assert list(organizations) == [organization_a]
            properties = (await connection.execute(text("SELECT id FROM properties"))).scalars()
            assert set(properties) == {property_a, property_a_other}
            hidden = await connection.execute(
                text("SELECT id FROM organizations WHERE id = :id"), {"id": organization_b}
            )
            assert hidden.first() is None

        async with app_engine.begin() as connection:
            await apply_tenant_context(
                connection,
                TenantContext(
                    user_id=user_id,
                    organization_id=organization_a,
                    property_id=property_a,
                    audience="app",
                ),
            )
            properties = (await connection.execute(text("SELECT id FROM properties"))).scalars()
            assert list(properties) == [property_a]

        async with app_engine.begin() as connection:
            assert (await connection.execute(text("SELECT id FROM organizations"))).all() == []

        with pytest.raises(DBAPIError):
            async with app_engine.begin() as connection:
                await apply_tenant_context(
                    connection,
                    TenantContext(user_id=user_id, organization_id=organization_a, audience="app"),
                )
                await connection.execute(text("SET LOCAL row_security = off"))
                await connection.execute(text("SELECT id FROM organizations"))

        with pytest.raises(DBAPIError):
            async with app_engine.begin() as connection:
                await apply_tenant_context(
                    connection,
                    TenantContext(user_id=user_id, organization_id=organization_a, audience="app"),
                )
                await connection.execute(
                    text(
                        "INSERT INTO properties (organization_id, code, name, status) "
                        "VALUES (:organization_id, 'DENIED', 'Denied', 'active')"
                    ),
                    {"organization_id": organization_b},
                )
    finally:
        async with owner_engine.begin() as connection:
            await connection.execute(
                text("DELETE FROM properties WHERE organization_id = ANY(:ids)"),
                {"ids": [organization_a, organization_b]},
            )
            await connection.execute(
                text("DELETE FROM organizations WHERE id = ANY(:ids)"),
                {"ids": [organization_a, organization_b]},
            )
            await connection.execute(text("DELETE FROM users WHERE id = :id"), {"id": user_id})
        await app_engine.dispose()
        await owner_engine.dispose()


@pytest.mark.integration
@pytest.mark.asyncio
async def test_audit_events_are_function_appended_and_immutable_to_runtime() -> None:
    settings = get_settings()
    owner_engine = create_database_engine(get_migration_settings().migration_database_url)
    app_engine = create_database_engine(settings.database_url)
    user_id = uuid.uuid4()
    organization_id = uuid.uuid4()

    try:
        async with owner_engine.begin() as connection:
            await connection.execute(
                text(
                    "INSERT INTO users (id, email_canonical, password_hash, status) "
                    "VALUES (:id, :email, 'test', 'active')"
                ),
                {"id": user_id, "email": f"audit-{user_id}@example.test"},
            )
            await connection.execute(
                text(
                    "INSERT INTO organizations "
                    "(id, legal_name, display_name, slug, status, created_by_user_id) "
                    "VALUES (:id, 'Audit Tenant', 'Audit Tenant', :slug, 'active', :user_id)"
                ),
                {"id": organization_id, "slug": f"audit-{organization_id}", "user_id": user_id},
            )

        async with app_engine.begin() as connection:
            await apply_tenant_context(
                connection,
                TenantContext(user_id=user_id, organization_id=organization_id, audience="app"),
            )
            event_id = (
                await connection.execute(
                    text(
                        "SELECT append_audit_event("
                        ":organization_id, NULL, 'user', :user_id, 'tenant.access_denied', "
                        "'organization', :organization_id, 'denied', 'cross_tenant')"
                    ),
                    {"organization_id": organization_id, "user_id": user_id},
                )
            ).scalar_one()
            assert (
                await connection.execute(
                    text("SELECT outcome FROM audit_events WHERE id = :id"), {"id": event_id}
                )
            ).scalar_one() == "denied"

        with pytest.raises(DBAPIError):
            async with app_engine.begin() as connection:
                await apply_tenant_context(
                    connection,
                    TenantContext(user_id=user_id, organization_id=organization_id, audience="app"),
                )
                await connection.execute(
                    text("UPDATE audit_events SET outcome = 'success' WHERE id = :id"),
                    {"id": event_id},
                )
    finally:
        async with owner_engine.begin() as connection:
            # Audit rows reject UPDATE/DELETE even for the migration owner. Test-only
            # teardown uses privileged TRUNCATE, which does not fire row triggers.
            await connection.execute(text("TRUNCATE TABLE audit_events"))
            await connection.execute(
                text("DELETE FROM organizations WHERE id = :id"),
                {"id": organization_id},
            )
            await connection.execute(text("DELETE FROM users WHERE id = :id"), {"id": user_id})
        await app_engine.dispose()
        await owner_engine.dispose()
