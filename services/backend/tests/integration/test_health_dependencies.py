from __future__ import annotations

import httpx
import pytest
from sqlalchemy import text
from stayza.config import get_migration_settings, get_settings
from stayza.infrastructure.database import (
    assert_runtime_database_role,
    create_database_engine,
)
from stayza.main import create_app


@pytest.mark.integration
@pytest.mark.asyncio
async def test_readiness_reports_real_database_and_redis() -> None:
    application = create_app()
    transport = httpx.ASGITransport(app=application, raise_app_exceptions=False)
    try:
        async with httpx.AsyncClient(
            transport=transport,
            base_url="http://test",
        ) as client:
            response = await client.get("/health/ready")
    finally:
        await application.state.redis_client.aclose()
        await application.state.database_engine.dispose()

    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "ready"
    assert {item["name"]: item["status"] for item in payload["checks"]} == {
        "database": "up",
        "redis": "up",
    }


@pytest.mark.integration
@pytest.mark.asyncio
async def test_runtime_role_attestation_rejects_owned_catalog_objects() -> None:
    migration_engine = create_database_engine(get_migration_settings().migration_database_url)
    runtime_engine = create_database_engine(get_settings().database_url)
    probe_type = "stayza_runtime_role_ownership_probe"
    try:
        async with migration_engine.begin() as connection:
            await connection.execute(text(f"DROP TYPE IF EXISTS public.{probe_type}"))

        await assert_runtime_database_role(runtime_engine)

        async with migration_engine.begin() as connection:
            await connection.execute(text(f"CREATE TYPE public.{probe_type} AS ENUM ('probe')"))
            await connection.execute(text(f"ALTER TYPE public.{probe_type} OWNER TO stayza_app"))

        with pytest.raises(RuntimeError, match="NOBYPASSRLS"):
            await assert_runtime_database_role(runtime_engine)
    finally:
        async with migration_engine.begin() as connection:
            await connection.execute(text(f"DROP TYPE IF EXISTS public.{probe_type}"))
        await assert_runtime_database_role(runtime_engine)
        await runtime_engine.dispose()
        await migration_engine.dispose()


@pytest.mark.integration
@pytest.mark.asyncio
async def test_runtime_role_attestation_rejects_destructive_or_grantable_acl_drift() -> None:
    migration_engine = create_database_engine(get_migration_settings().migration_database_url)
    runtime_engine = create_database_engine(get_settings().database_url)
    public_acl_probe_schema = "pgfoo_attestation_probe"
    private_acl_probe_schema = "private_attestation_probe"
    supports_maintain = False
    try:
        async with migration_engine.begin() as connection:
            supports_maintain = (
                await connection.scalar(
                    text("SELECT current_setting('server_version_num')::integer")
                )
            ) >= 170000
            await connection.execute(
                text(f"DROP SCHEMA IF EXISTS {public_acl_probe_schema} CASCADE")
            )
            await connection.execute(
                text(f"DROP SCHEMA IF EXISTS {private_acl_probe_schema} CASCADE")
            )
            await connection.execute(
                text("REVOKE GRANT OPTION FOR SELECT ON public.users FROM stayza_app CASCADE")
            )
            await connection.execute(text("REVOKE TRUNCATE ON public.users FROM stayza_app"))
            await connection.execute(
                text("REVOKE INSERT ON public.role_permissions FROM stayza_app")
            )
            await connection.execute(text("REVOKE INSERT ON public.role_permissions FROM PUBLIC"))
            if supports_maintain:
                await connection.execute(
                    text("REVOKE MAINTAIN ON public.alembic_version FROM PUBLIC")
                )
            await connection.execute(text("REVOKE TEMPORARY ON DATABASE stayza_local FROM PUBLIC"))

        await assert_runtime_database_role(runtime_engine)

        async with migration_engine.begin() as connection:
            await connection.execute(text("GRANT TRUNCATE ON public.users TO stayza_app"))

        with pytest.raises(RuntimeError, match="NOBYPASSRLS"):
            await assert_runtime_database_role(runtime_engine)

        async with migration_engine.begin() as connection:
            await connection.execute(text("REVOKE TRUNCATE ON public.users FROM stayza_app"))

        await assert_runtime_database_role(runtime_engine)

        async with migration_engine.begin() as connection:
            await connection.execute(
                text("GRANT SELECT ON public.users TO stayza_app WITH GRANT OPTION")
            )

        with pytest.raises(RuntimeError, match="NOBYPASSRLS"):
            await assert_runtime_database_role(runtime_engine)

        async with migration_engine.begin() as connection:
            await connection.execute(
                text("REVOKE GRANT OPTION FOR SELECT ON public.users FROM stayza_app CASCADE")
            )

        await assert_runtime_database_role(runtime_engine)

        async with migration_engine.begin() as connection:
            await connection.execute(text(f"CREATE SCHEMA {public_acl_probe_schema}"))
            await connection.execute(
                text(f"CREATE TABLE {public_acl_probe_schema}.probe (id integer)")
            )
            await connection.execute(
                text(f"GRANT TRUNCATE ON {public_acl_probe_schema}.probe TO PUBLIC")
            )

        with pytest.raises(RuntimeError, match="NOBYPASSRLS"):
            await assert_runtime_database_role(runtime_engine)

        async with migration_engine.begin() as connection:
            await connection.execute(
                text(f"DROP SCHEMA IF EXISTS {public_acl_probe_schema} CASCADE")
            )

        await assert_runtime_database_role(runtime_engine)

        async with migration_engine.begin() as connection:
            await connection.execute(text("GRANT INSERT ON public.role_permissions TO stayza_app"))

        with pytest.raises(RuntimeError, match="NOBYPASSRLS"):
            await assert_runtime_database_role(runtime_engine)

        async with migration_engine.begin() as connection:
            await connection.execute(
                text("REVOKE INSERT ON public.role_permissions FROM stayza_app")
            )

        await assert_runtime_database_role(runtime_engine)

        async with migration_engine.begin() as connection:
            await connection.execute(text("GRANT INSERT ON public.role_permissions TO PUBLIC"))

        with pytest.raises(RuntimeError, match="NOBYPASSRLS"):
            await assert_runtime_database_role(runtime_engine)

        async with migration_engine.begin() as connection:
            await connection.execute(text("REVOKE INSERT ON public.role_permissions FROM PUBLIC"))

        await assert_runtime_database_role(runtime_engine)

        if supports_maintain:
            async with migration_engine.begin() as connection:
                await connection.execute(text("GRANT MAINTAIN ON public.alembic_version TO PUBLIC"))

            with pytest.raises(RuntimeError, match="NOBYPASSRLS"):
                await assert_runtime_database_role(runtime_engine)

            async with migration_engine.begin() as connection:
                await connection.execute(
                    text("REVOKE MAINTAIN ON public.alembic_version FROM PUBLIC")
                )

            await assert_runtime_database_role(runtime_engine)

        async with migration_engine.begin() as connection:
            await connection.execute(text(f"CREATE SCHEMA {private_acl_probe_schema}"))
            await connection.execute(
                text(f"CREATE TABLE {private_acl_probe_schema}.secret (id integer)")
            )
            await connection.execute(
                text(f"GRANT USAGE ON SCHEMA {private_acl_probe_schema} TO PUBLIC")
            )
            await connection.execute(
                text(f"GRANT SELECT ON {private_acl_probe_schema}.secret TO PUBLIC")
            )

        with pytest.raises(RuntimeError, match="NOBYPASSRLS"):
            await assert_runtime_database_role(runtime_engine)

        async with migration_engine.begin() as connection:
            await connection.execute(
                text(f"DROP SCHEMA IF EXISTS {private_acl_probe_schema} CASCADE")
            )

        await assert_runtime_database_role(runtime_engine)

        async with migration_engine.begin() as connection:
            await connection.execute(text("GRANT TEMPORARY ON DATABASE stayza_local TO PUBLIC"))

        with pytest.raises(RuntimeError, match="NOBYPASSRLS"):
            await assert_runtime_database_role(runtime_engine)
    finally:
        async with migration_engine.begin() as connection:
            await connection.execute(
                text("REVOKE GRANT OPTION FOR SELECT ON public.users FROM stayza_app CASCADE")
            )
            await connection.execute(text("REVOKE TRUNCATE ON public.users FROM stayza_app"))
            await connection.execute(
                text("REVOKE INSERT ON public.role_permissions FROM stayza_app")
            )
            await connection.execute(text("REVOKE INSERT ON public.role_permissions FROM PUBLIC"))
            if supports_maintain:
                await connection.execute(
                    text("REVOKE MAINTAIN ON public.alembic_version FROM PUBLIC")
                )
            await connection.execute(text("REVOKE TEMPORARY ON DATABASE stayza_local FROM PUBLIC"))
            await connection.execute(
                text(f"DROP SCHEMA IF EXISTS {public_acl_probe_schema} CASCADE")
            )
            await connection.execute(
                text(f"DROP SCHEMA IF EXISTS {private_acl_probe_schema} CASCADE")
            )
        await assert_runtime_database_role(runtime_engine)
        await runtime_engine.dispose()
        await migration_engine.dispose()
