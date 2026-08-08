from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest
from sqlalchemy import text
from stayza.config import get_migration_settings
from stayza.infrastructure.database import (
    assert_local_migration_target,
    create_database_engine,
)

ROOT = Path(__file__).resolve().parents[4]
MILESTONE_ONE_TABLES = (
    "audit_events",
    "auth_verification_outbox",
    "auth_verification_resend_commands",
    "membership_invitations",
    "membership_roles",
    "memberships",
    "mfa_methods",
    "organizations",
    "password_reset_tokens",
    "permissions",
    "properties",
    "role_permissions",
    "roles",
    "sessions",
    "support_access_grants",
    "support_grant_permissions",
    "users",
    "verification_tokens",
)
EXPECTED_CATALOG_COUNTS = (18, 5, 31)


def run_alembic(*arguments: str) -> None:
    if arguments and arguments[0] == "downgrade":
        settings = get_migration_settings()
        assert_local_migration_target(
            app_env=settings.app_env,
            database_url=settings.migration_database_url,
        )
    subprocess.run(
        [sys.executable, "-m", "alembic", *arguments],
        cwd=ROOT,
        check=True,
    )


@pytest.mark.unit
def test_migration_downgrade_refuses_an_unsafe_target_before_alembic(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("APP_ENV", "test")
    monkeypatch.setenv(
        "MIGRATION_DATABASE_URL",
        "postgresql+asyncpg://stayza_local:secret@database.example:5432/stayza_local",
    )
    get_migration_settings.cache_clear()
    alembic_invoked = False

    def unexpected_alembic_call(*_args: object, **_kwargs: object) -> None:
        nonlocal alembic_invoked
        alembic_invoked = True

    monkeypatch.setattr(subprocess, "run", unexpected_alembic_call)
    try:
        with pytest.raises(RuntimeError, match="Destructive migration checks require"):
            run_alembic("downgrade", "0001_platform_metadata")
        assert alembic_invoked is False
    finally:
        get_migration_settings.cache_clear()


async def schema_state() -> tuple[bool, set[str], tuple[int, int, int] | None]:
    engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with engine.connect() as connection:
            platform_table_exists = (
                await connection.execute(text("SELECT to_regclass('public.platform_metadata')"))
            ).scalar_one() is not None
            existing_tables = {
                table_name
                for table_name in MILESTONE_ONE_TABLES
                if (
                    await connection.execute(
                        text("SELECT to_regclass(:qualified_name)"),
                        {"qualified_name": f"public.{table_name}"},
                    )
                ).scalar_one()
                is not None
            }
            if "permissions" not in existing_tables:
                return platform_table_exists, existing_tables, None
            counts = (
                (await connection.execute(text("SELECT count(*) FROM permissions"))).scalar_one(),
                (await connection.execute(text("SELECT count(*) FROM roles"))).scalar_one(),
                (
                    await connection.execute(text("SELECT count(*) FROM role_permissions"))
                ).scalar_one(),
            )
            return platform_table_exists, existing_tables, counts
    finally:
        await engine.dispose()


async def internal_identity_boundary_state() -> tuple[bool, bool, bool, bool]:
    engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with engine.connect() as connection:
            function_exists = (
                await connection.scalar(
                    text("SELECT to_regprocedure('public.is_internal_identity(uuid)')")
                )
                is not None
            )
            if not function_exists:
                return False, False, False, False
            security_definer = bool(
                await connection.scalar(
                    text(
                        "SELECT prosecdef FROM pg_proc "
                        "WHERE oid = 'public.is_internal_identity(uuid)'::regprocedure"
                    )
                )
            )
            runtime_can_execute = bool(
                await connection.scalar(
                    text(
                        "SELECT has_function_privilege("
                        "'stayza_app', 'public.is_internal_identity(uuid)', 'EXECUTE')"
                    )
                )
            )
            public_can_execute = bool(
                await connection.scalar(
                    text(
                        "SELECT EXISTS (SELECT 1 FROM pg_proc, "
                        "LATERAL aclexplode(pg_proc.proacl) AS acl "
                        "WHERE pg_proc.oid = "
                        "'public.is_internal_identity(uuid)'::regprocedure "
                        "AND acl.grantee = 0 AND acl.privilege_type = 'EXECUTE')"
                    )
                )
            )
            return function_exists, security_definer, runtime_can_execute, public_can_execute
    finally:
        await engine.dispose()


async def support_audit_boundary_state() -> tuple[bool, bool, bool, bool]:
    engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with engine.connect() as connection:
            function_exists = (
                await connection.scalar(
                    text(
                        "SELECT to_regprocedure('public.support_grant_candidate_scope(uuid,uuid)')"
                    )
                )
                is not None
            )
            trigger_exists = bool(
                await connection.scalar(
                    text(
                        "SELECT EXISTS (SELECT 1 FROM pg_trigger "
                        "WHERE tgname = 'audit_events_append_only' AND NOT tgisinternal)"
                    )
                )
            )
            if not function_exists:
                return False, trigger_exists, False, False
            runtime_can_execute = bool(
                await connection.scalar(
                    text(
                        "SELECT has_function_privilege('stayza_app', "
                        "'public.support_grant_candidate_scope(uuid,uuid)', 'EXECUTE')"
                    )
                )
            )
            public_can_execute = bool(
                await connection.scalar(
                    text(
                        "SELECT EXISTS (SELECT 1 FROM pg_proc, "
                        "LATERAL aclexplode(pg_proc.proacl) AS acl "
                        "WHERE pg_proc.oid = "
                        "'public.support_grant_candidate_scope(uuid,uuid)'::regprocedure "
                        "AND acl.grantee = 0 AND acl.privilege_type = 'EXECUTE')"
                    )
                )
            )
            return function_exists, trigger_exists, runtime_can_execute, public_can_execute
    finally:
        await engine.dispose()


@pytest.mark.integration
@pytest.mark.asyncio
async def test_migration_downgrades_reapplies_and_keeps_catalogs_idempotent() -> None:
    run_alembic("upgrade", "head")
    try:
        before = await schema_state()
        assert before == (True, set(MILESTONE_ONE_TABLES), EXPECTED_CATALOG_COUNTS)
        assert await internal_identity_boundary_state() == (True, True, True, False)
        assert await support_audit_boundary_state() == (True, True, True, False)

        run_alembic("downgrade", "0001_platform_metadata")
        downgraded = await schema_state()
        assert downgraded == (True, set(), None)
        assert await internal_identity_boundary_state() == (False, False, False, False)
        assert await support_audit_boundary_state() == (False, False, False, False)

        run_alembic("upgrade", "head")
        reapplied = await schema_state()
        assert reapplied == before
        assert await internal_identity_boundary_state() == (True, True, True, False)
        assert await support_audit_boundary_state() == (True, True, True, False)

        run_alembic("upgrade", "head")
        assert await schema_state() == before
    finally:
        run_alembic("upgrade", "head")
