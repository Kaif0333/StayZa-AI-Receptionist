from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest
from sqlalchemy import text
from stayza.config import get_migration_settings
from stayza.infrastructure.database import create_database_engine

ROOT = Path(__file__).resolve().parents[4]
LEAD_TABLES = {
    "business_leads",
    "business_lead_submissions",
    "business_lead_admin_events",
}


def run_alembic(*arguments: str) -> None:
    subprocess.run(
        [sys.executable, "-m", "alembic", *arguments],
        cwd=ROOT,
        check=True,
    )


async def lead_boundary_state() -> tuple[set[str], bool, bool, bool, bool]:
    engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with engine.connect() as connection:
            tables = {
                table
                for table in LEAD_TABLES
                if await connection.scalar(
                    text("SELECT to_regclass(:table_name)"),
                    {"table_name": f"public.{table}"},
                )
                is not None
            }
            function_exists = (
                await connection.scalar(
                    text("SELECT to_regprocedure('public.is_business_lead_admin(uuid)')")
                )
                is not None
            )
            trigger_exists = bool(
                await connection.scalar(
                    text(
                        "SELECT EXISTS (SELECT 1 FROM pg_trigger "
                        "WHERE tgname = 'business_lead_admin_events_append_only' "
                        "AND NOT tgisinternal)"
                    )
                )
            )
            if not function_exists:
                return tables, False, trigger_exists, False, False
            runtime_execute = bool(
                await connection.scalar(
                    text(
                        "SELECT has_function_privilege('stayza_app', "
                        "'public.is_business_lead_admin(uuid)', 'EXECUTE')"
                    )
                )
            )
            public_execute = bool(
                await connection.scalar(
                    text(
                        "SELECT EXISTS (SELECT 1 FROM pg_proc, "
                        "LATERAL aclexplode(pg_proc.proacl) AS acl "
                        "WHERE pg_proc.oid = "
                        "'public.is_business_lead_admin(uuid)'::regprocedure "
                        "AND acl.grantee = 0 AND acl.privilege_type = 'EXECUTE')"
                    )
                )
            )
            return tables, function_exists, trigger_exists, runtime_execute, public_execute
    finally:
        await engine.dispose()


async def analytics_boundary_state() -> tuple[bool, bool, bool]:
    engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with engine.connect() as connection:
            exists = (
                await connection.scalar(
                    text("SELECT to_regclass('public.public_marketing_metrics')")
                )
                is not None
            )
            if not exists:
                return False, False, False
            runtime_access = bool(
                await connection.scalar(
                    text(
                        "SELECT has_table_privilege("
                        "'stayza_app', 'public.public_marketing_metrics', "
                        "'SELECT,INSERT,UPDATE,DELETE')"
                    )
                )
            )
            public_access = bool(
                await connection.scalar(
                    text(
                        "SELECT EXISTS ("
                        "SELECT 1 FROM pg_class "
                        "JOIN pg_namespace ON pg_namespace.oid = pg_class.relnamespace, "
                        "LATERAL aclexplode(pg_class.relacl) AS acl "
                        "WHERE pg_namespace.nspname = 'public' "
                        "AND pg_class.relname = 'public_marketing_metrics' "
                        "AND acl.grantee = 0 AND acl.privilege_type = 'SELECT')"
                    )
                )
            )
            return exists, runtime_access, public_access
    finally:
        await engine.dispose()


@pytest.mark.integration
@pytest.mark.asyncio
async def test_business_lead_migration_is_reversible_and_least_privileged() -> None:
    run_alembic("upgrade", "head")
    try:
        assert await lead_boundary_state() == (LEAD_TABLES, True, True, True, False)
        assert await analytics_boundary_state() == (True, True, False)
        run_alembic("downgrade", "0005_support_audit_boundary")
        assert await lead_boundary_state() == (set(), False, False, False, False)
        assert await analytics_boundary_state() == (False, False, False)
        run_alembic("upgrade", "head")
        assert await lead_boundary_state() == (LEAD_TABLES, True, True, True, False)
        assert await analytics_boundary_state() == (True, True, False)
    finally:
        run_alembic("upgrade", "head")
