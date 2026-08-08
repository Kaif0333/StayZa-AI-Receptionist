from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace
from typing import cast
from unittest.mock import AsyncMock

import pytest
from pydantic import SecretStr, ValidationError
from sqlalchemy.ext.asyncio import AsyncEngine
from sqlalchemy.pool import NullPool
from stayza.config import (
    MigrationSettings,
    Settings,
    validate_database_connection_configuration,
    validate_nonlocal_redis_configuration,
)
from stayza.infrastructure import database

CA_PATH = "/run/secrets/stayza-postgres-ca.crt"
MIGRATION_DATABASE_URL = (
    "postgresql+asyncpg://stayza_migration:migration-test-secret@"
    "db.projectref.supabase.co:5432/postgres"
)
SUPABASE_RUNTIME_DATABASE_URL = (
    "postgresql+asyncpg://stayza_app.projectref:runtime-test-secret@"
    "aws-0-ap-south-1.pooler.supabase.com:5432/postgres"
)


def validate_nonlocal_database_configuration(
    *,
    database_provider: str = "supabase",
    runtime_connection_mode: str = "session_pooler",
    database_url: str = SUPABASE_RUNTIME_DATABASE_URL,
    migration_database_url: str = MIGRATION_DATABASE_URL,
    database_tls_ca_path: Path | None = Path(CA_PATH),
) -> None:
    validate_database_connection_configuration(
        app_env="staging",
        database_provider=database_provider,
        runtime_connection_mode=runtime_connection_mode,
        database_url=database_url,
        migration_database_url=migration_database_url,
        database_tls_ca_path=database_tls_ca_path,
        database_project_reference="projectref",
    )


@pytest.mark.unit
def test_managed_database_configuration_accepts_separate_verified_tls_connections() -> None:
    validate_nonlocal_database_configuration()


@pytest.mark.unit
def test_nonlocal_redis_configuration_accepts_authenticated_tls_endpoint() -> None:
    validate_nonlocal_redis_configuration(
        app_env="production",
        redis_url="rediss://default:dedicated-test-password@cache.stayza.example.com:6379/0",
    )


@pytest.mark.unit
@pytest.mark.parametrize(
    "redis_url",
    (
        "redis://default:dedicated-test-password@cache.stayza.example.com:6379/0",
        "rediss://default:dedicated-test-password@localhost:6379/0",
        "rediss://default:dedicated-test-password@cache.localhost.:6379/0",
        "rediss://default:dedicated-test-password@0.0.0.0:6379/0",
        "rediss://default:dedicated-test-password@[::]:6379/0",
        "rediss://cache.stayza.example.com:6379/0",
        "rediss://default:stayza-local-redis-only@cache.stayza.example.com:6379/0",
        "rediss://default:stayza%2Dlocal%2Dredis%2Donly@cache.stayza.example.com:6379/0",
        "rediss://default:dedicated-test-password@cache.stayza.example.com:6379/1",
        "rediss://default:dedicated-test-password@cache.stayza.example.com:6379/0?ssl_cert_reqs=none",
    ),
)
def test_nonlocal_redis_configuration_rejects_local_insecure_or_ambiguous_targets(
    redis_url: str,
) -> None:
    with pytest.raises(ValueError, match="Non-local Redis") as error:
        validate_nonlocal_redis_configuration(app_env="production", redis_url=redis_url)

    assert redis_url not in str(error.value)
    assert "dedicated-test-password" not in str(error.value)


@pytest.mark.unit
def test_settings_validation_never_renders_database_credentials() -> None:
    with pytest.raises(ValidationError, match="TLS options") as error:
        Settings(
            app_env="staging",
            public_marketing_url="https://stayza.example.com",
            public_hotel_url="https://app.stayza.example.com",
            public_admin_url="https://admin.stayza.example.com",
            public_api_url="https://api.stayza.example.com",
            browser_cookie_site_domain="stayza.example.com",
            cors_allowed_origins=(
                "https://stayza.example.com",
                "https://app.stayza.example.com",
                "https://admin.stayza.example.com",
            ),
            csrf_signing_key="staging-csrf-signing-key-with-at-least-32-bytes",
            password_pepper=SecretStr("staging-password-pepper-with-at-least-32-bytes"),
            verification_token_pepper=SecretStr(
                "staging-verification-pepper-with-at-least-32-bytes"
            ),
            session_token_pepper=SecretStr("staging-session-pepper-with-at-least-32-bytes"),
            rate_limit_pepper=SecretStr("staging-rate-limit-pepper-with-at-least-32-bytes"),
            mfa_recovery_pepper=SecretStr("staging-mfa-recovery-pepper-with-at-least-32-bytes"),
            mfa_challenge_pepper=SecretStr("staging-mfa-challenge-pepper-with-at-least-32-bytes"),
            mfa_active_key_id="staging-mfa-key",
            mfa_key_paths={"staging-mfa-key": Path("/secrets/staging-mfa.key")},
            jwt_active_key_id="staging-jwt-key",
            jwt_private_key_path=Path("/secrets/staging-jwt-private.pem"),
            jwt_public_keys={"staging-jwt-key": Path("/secrets/staging-jwt-public.pem")},
            database_provider="supabase",
            database_runtime_connection_mode="session_pooler",
            database_tls_ca_path=Path(CA_PATH),
            database_project_reference="projectref",
            database_url=(
                "postgresql+asyncpg://stayza_app.projectref:do-not-render-runtime-secret@"
                "aws-0-ap-south-1.pooler.supabase.com:5432/postgres?sslmode=require"
            ),
        )

    assert "do-not-render-runtime-secret" not in str(error.value)

    with pytest.raises(ValidationError, match="TLS options") as migration_error:
        MigrationSettings(
            app_env="staging",
            database_provider="supabase",
            database_tls_ca_path=Path(CA_PATH),
            database_project_reference="projectref",
            migration_database_url=f"{MIGRATION_DATABASE_URL}?sslmode=require",
        )

    assert "migration-test-secret" not in str(migration_error.value)


@pytest.mark.unit
@pytest.mark.parametrize(
    ("database_provider", "runtime_connection_mode", "message"),
    (
        ("local", "session_pooler", "managed PostgreSQL provider"),
        ("supabase", "direct", "pooled runtime database connection"),
    ),
)
def test_nonlocal_database_configuration_requires_managed_pooled_runtime_access(
    database_provider: str,
    runtime_connection_mode: str,
    message: str,
) -> None:
    with pytest.raises(ValueError, match=message):
        validate_nonlocal_database_configuration(
            database_provider=database_provider,
            runtime_connection_mode=runtime_connection_mode,
        )


@pytest.mark.unit
@pytest.mark.parametrize(
    ("field", "value", "message"),
    (
        (
            "database_url",
            "postgresql+asyncpg://stayza_app.projectref:runtime-test-secret@"
            "aws-0-ap-south-1.pooler.supabase.com:5432/postgres?sslmode=require",
            "TLS options",
        ),
        (
            "database_url",
            "postgresql+asyncpg://stayza_app.projectref:runtime-test-secret@"
            "aws-0-ap-south-1.pooler.supabase.com:5432/postgres?host=attacker.example",
            "authority overrides",
        ),
        (
            "migration_database_url",
            "postgresql+asyncpg://stayza_migration:migration-test-secret@localhost:5432/postgres",
            "remote host",
        ),
        (
            "migration_database_url",
            "postgresql+asyncpg://stayza_migration:migration-test-secret@db.localhost.:5432/postgres",
            "remote host",
        ),
        (
            "migration_database_url",
            "postgresql+asyncpg://stayza_migration:migration-test-secret@0.0.0.0:5432/postgres",
            "remote host",
        ),
        (
            "migration_database_url",
            "postgresql+asyncpg://stayza_migration:migration-test-secret@[::]:5432/postgres",
            "remote host",
        ),
        (
            "database_url",
            "postgresql+asyncpg://stayza_app.projectref:stayza%2Dlocal%2Dapp%2Donly@"
            "aws-0-ap-south-1.pooler.supabase.com:5432/postgres",
            "dedicated credentials",
        ),
        (
            "migration_database_url",
            "postgresql+asyncpg://stayza_migration:stayza%2Dlocal%2Dpostgres%2Donly@"
            "db.projectref.supabase.co:5432/postgres",
            "dedicated credentials",
        ),
    ),
)
def test_nonlocal_database_configuration_rejects_weak_or_ambiguous_targets(
    field: str,
    value: str,
    message: str,
) -> None:
    with pytest.raises(ValueError, match=message) as error:
        if field == "database_url":
            validate_nonlocal_database_configuration(database_url=value)
        else:
            assert field == "migration_database_url"
            validate_nonlocal_database_configuration(migration_database_url=value)

    assert "runtime-test-secret" not in str(error.value)
    assert "migration-test-secret" not in str(error.value)


@pytest.mark.unit
@pytest.mark.parametrize("ca_path", (None, Path("relative/ca.crt")))
def test_nonlocal_database_configuration_requires_an_absolute_ca_root(
    ca_path: Path | None,
) -> None:
    with pytest.raises(ValueError, match="CA root"):
        validate_nonlocal_database_configuration(database_tls_ca_path=ca_path)


@pytest.mark.unit
@pytest.mark.parametrize(
    ("database_url", "message"),
    (
        (
            "postgresql+asyncpg://postgres.projectref:runtime-test-secret@"
            "aws-0-ap-south-1.pooler.supabase.com:5432/postgres",
            "stayza_app",
        ),
        (
            "postgresql+asyncpg://stayza_app.otherproject:runtime-test-secret@"
            "aws-0-ap-south-1.pooler.supabase.com:5432/postgres",
            "project reference",
        ),
        (
            "postgresql+asyncpg://stayza_app:runtime-test-secret@"
            "aws-0-ap-south-1.pooler.supabase.com:5432/postgres",
            "project-reference",
        ),
    ),
)
def test_supabase_runtime_configuration_rejects_wrong_role_or_project(
    database_url: str,
    message: str,
) -> None:
    with pytest.raises(ValueError, match=message):
        validate_nonlocal_database_configuration(database_url=database_url)


@pytest.mark.unit
@pytest.mark.parametrize(
    ("runtime_connection_mode", "port"),
    (("session_pooler", 6543), ("transaction_pooler", 5432)),
)
def test_supabase_runtime_configuration_binds_pool_mode_to_port(
    runtime_connection_mode: str,
    port: int,
) -> None:
    database_url = SUPABASE_RUNTIME_DATABASE_URL.replace(":5432/", f":{port}/")
    if runtime_connection_mode == "transaction_pooler":
        database_url = f"{database_url}?prepared_statement_cache_size=0"
    with pytest.raises(ValueError, match="must use port"):
        validate_nonlocal_database_configuration(
            runtime_connection_mode=runtime_connection_mode,
            database_url=database_url,
        )


@pytest.mark.unit
def test_managed_database_configuration_requires_distinct_secrets() -> None:
    with pytest.raises(ValueError, match="separate database secrets"):
        validate_nonlocal_database_configuration(
            database_url=(
                "postgresql+asyncpg://stayza_app.projectref:shared-test-secret@"
                "aws-0-ap-south-1.pooler.supabase.com:5432/postgres"
            ),
            migration_database_url=(
                "postgresql+asyncpg://stayza_migration:shared-test-secret@"
                "db.projectref.supabase.co:5432/postgres"
            ),
        )


@pytest.mark.unit
def test_managed_database_configuration_requires_separate_role_and_endpoint() -> None:
    same_role_migration_url = MIGRATION_DATABASE_URL.replace("stayza_migration", "stayza_app")
    with pytest.raises(ValueError, match="separate database roles"):
        validate_nonlocal_database_configuration(
            database_provider="managed_postgresql",
            database_url=SUPABASE_RUNTIME_DATABASE_URL.replace(
                "stayza_app.projectref", "stayza_app"
            ),
            migration_database_url=same_role_migration_url,
        )

    same_endpoint_migration_url = MIGRATION_DATABASE_URL.replace(
        "db.projectref.supabase.co:5432",
        "aws-0-ap-south-1.pooler.supabase.com:5432",
    )
    with pytest.raises(ValueError, match="separate database endpoints"):
        validate_nonlocal_database_configuration(
            database_provider="managed_postgresql",
            database_url=SUPABASE_RUNTIME_DATABASE_URL.replace(
                "stayza_app.projectref", "stayza_app"
            ),
            migration_database_url=same_endpoint_migration_url,
        )


@pytest.mark.unit
def test_managed_database_preflight_requires_the_same_database_name() -> None:
    with pytest.raises(ValueError, match="same database"):
        validate_nonlocal_database_configuration(
            migration_database_url=MIGRATION_DATABASE_URL.replace("/postgres", "/otherdb")
        )


@pytest.mark.unit
def test_runtime_and_migration_settings_do_not_expose_each_others_secrets() -> None:
    runtime = Settings()
    migration = MigrationSettings()

    assert not hasattr(runtime, "migration_database_url")
    assert not hasattr(migration, "database_url")
    assert not hasattr(migration, "jwt_private_key_path")
    assert not hasattr(migration, "auth_email_resend_api_key")


@pytest.mark.unit
def test_supabase_transaction_pooler_requires_sqlalchemy_cache_to_be_disabled() -> None:
    with pytest.raises(ValueError, match="prepared-statement cache"):
        validate_nonlocal_database_configuration(
            runtime_connection_mode="transaction_pooler",
            database_url=SUPABASE_RUNTIME_DATABASE_URL.replace(":5432/", ":6543/"),
        )

    validate_nonlocal_database_configuration(
        runtime_connection_mode="transaction_pooler",
        database_url=(
            f"{SUPABASE_RUNTIME_DATABASE_URL.replace(':5432/', ':6543/')}"
            "?prepared_statement_cache_size=0"
        ),
    )


@pytest.mark.unit
def test_transaction_pooler_engine_is_connectionless_and_disables_asyncpg_cache(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    captured: dict[str, object] = {}
    sentinel = object()

    def capture_engine(url: str, **options: object) -> object:
        captured["url"] = url
        captured.update(options)
        return sentinel

    monkeypatch.setattr(database, "create_async_engine", capture_engine)
    tls_context = object()
    monkeypatch.setattr(database, "create_verified_tls_context", lambda _path: tls_context)

    engine = database.create_database_engine(
        f"{SUPABASE_RUNTIME_DATABASE_URL}?prepared_statement_cache_size=0",
        connection_mode="transaction_pooler",
        tls_ca_path=Path(CA_PATH),
    )

    assert engine is sentinel
    assert captured["poolclass"] is NullPool
    assert captured["connect_args"] == {"ssl": tls_context, "statement_cache_size": 0}
    assert captured["pool_pre_ping"] is True
    assert captured["hide_parameters"] is True


@pytest.mark.unit
def test_verified_database_tls_fails_closed_without_a_valid_ca(tmp_path: Path) -> None:
    missing_ca = tmp_path / "missing-postgres-ca.crt"

    with pytest.raises(RuntimeError, match="valid CA certificate") as error:
        database.create_verified_tls_context(missing_ca)

    assert str(missing_ca) not in str(error.value)


class AsyncConnectionContext:
    def __init__(self, connection: object) -> None:
        self.connection = connection

    async def __aenter__(self) -> object:
        return self.connection

    async def __aexit__(self, *_args: object) -> None:
        return None


def runtime_role_engine(*, role: tuple[object, ...] | None) -> AsyncEngine:
    result = SimpleNamespace(one_or_none=lambda: role)
    connection = SimpleNamespace(execute=AsyncMock(return_value=result))
    return cast(
        AsyncEngine,
        SimpleNamespace(connect=lambda: AsyncConnectionContext(connection)),
    )


@pytest.mark.unit
@pytest.mark.asyncio
async def test_runtime_role_assertion_accepts_only_the_non_bypass_application_role() -> None:
    await database.assert_runtime_database_role(
        runtime_role_engine(
            role=(
                "stayza_app",
                True,
                True,
                False,
                False,
                False,
                False,
                False,
                False,
                True,
                True,
                True,
            ),
        )
    )


@pytest.mark.unit
@pytest.mark.asyncio
@pytest.mark.parametrize(
    "role",
    (
        None,
        ("postgres", True, True, True, True, True, True, True, True, False, False, False),
        ("stayza_app", False, True, False, False, False, False, False, False, True, True, True),
        ("stayza_app", True, False, False, False, False, False, False, False, True, True, True),
        ("stayza_app", True, True, False, False, False, False, False, True, True, True, True),
        ("stayza_app", True, True, False, False, False, False, False, False, False, True, True),
        ("stayza_app", True, True, False, False, False, False, False, False, True, False, True),
        ("stayza_app", True, True, False, False, False, False, False, False, True, True, False),
    ),
)
async def test_runtime_role_assertion_rejects_owner_or_bypass_capabilities(
    role: tuple[object, ...] | None,
) -> None:
    with pytest.raises(RuntimeError, match="NOBYPASSRLS"):
        await database.assert_runtime_database_role(runtime_role_engine(role=role))


@pytest.mark.unit
@pytest.mark.asyncio
async def test_runtime_role_assertion_redacts_connection_failures() -> None:
    connection = SimpleNamespace(
        execute=AsyncMock(side_effect=RuntimeError("postgresql://user:secret@host/database"))
    )
    engine = cast(
        AsyncEngine,
        SimpleNamespace(connect=lambda: AsyncConnectionContext(connection)),
    )

    with pytest.raises(RuntimeError, match="NOBYPASSRLS") as error:
        await database.assert_runtime_database_role(engine)

    assert "secret" not in str(error.value)


@pytest.mark.unit
def test_managed_role_bootstrap_has_no_committed_secret_and_sets_required_flags() -> None:
    script = (
        Path(__file__).parents[4] / "scripts/postgres/bootstrap-managed-app-role.sql"
    ).read_text(encoding="utf-8")

    assert "STAYZA_APP_DATABASE_PASSWORD" not in script
    assert "PASSWORD %L" not in script
    assert "\\password stayza_app" in script
    assert "STAYZA_EXPECTED_DATABASE" in script
    assert "STAYZA_EXPECTED_MIGRATION_ROLE" in script
    assert "stayza_target_ok" in script
    assert "stayza-local-app-only" not in script
    assert "NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT NOREPLICATION NOBYPASSRLS" in script
    assert "pg_auth_members" in script
    assert "member = runtime_role_oid OR roleid = runtime_role_oid" in script
    assert "REVOKE stayza_app FROM %I" in script
    assert "REVOKE CREATE ON DATABASE" in script
    assert "REVOKE TEMPORARY ON DATABASE" in script
    assert "REVOKE CREATE ON SCHEMA" in script
    assert "REVOKE TRUNCATE, REFERENCES, TRIGGER ON ALL TABLES" in script
    assert "NOT LIKE 'pg_%'" not in script
    assert script.count("namespace.nspname !~ '^pg_'") == 2
    assert "pg_shdepend AS ownership" in script
    assert "ownership.refclassid = 'pg_authid'::regclass" in script
    assert "ownership.refobjid = runtime_role_oid" in script
    assert "ownership.deptype = 'o'" in script
    assert "must not own database objects" in script
    assert "GRANT CONNECT ON DATABASE" in script
    assert "current_database()" in script
    assert "BEGIN;" in script
    assert "COMMIT;" in script


@pytest.mark.unit
def test_runtime_role_attestation_uses_an_exact_system_schema_prefix() -> None:
    query = database.RUNTIME_DATABASE_ROLE_ATTESTATION_SQL

    assert "NOT LIKE 'pg_%'" not in query
    assert query.count("namespace.nspname !~ '^pg_'") == 9
    assert "allowed_relation_privileges" in query
    assert "allowed_routine_privileges" in query
    assert "('role_permissions', ARRAY['SELECT']::text[])" in query
    assert "has_table_privilege" in query
    assert "has_function_privilege" in query
    assert "'TEMPORARY'" in query
    assert "privilege.grantee = 0" in query
