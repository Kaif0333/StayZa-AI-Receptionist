from __future__ import annotations

import pytest
from sqlalchemy.exc import StatementError
from stayza.infrastructure import database
from stayza.infrastructure.database import (
    assert_local_auth_tooling_targets,
    assert_local_migration_target,
    assert_local_redis_target,
    assert_local_runtime_database_target,
)


@pytest.mark.unit
@pytest.mark.parametrize(
    ("app_env", "database_url"),
    (
        (
            "test",
            "postgresql+asyncpg://stayza_local:password@localhost:5432/stayza_local",
        ),
        (
            "local",
            "postgresql+asyncpg://stayza_local:password@database.example:5432/stayza_local",
        ),
        (
            "local",
            "postgresql+asyncpg://stayza_local:password@localhost:5432/stayza_production",
        ),
        (
            "local",
            "postgresql+asyncpg://stayza_app:password@localhost:5432/stayza_local",
        ),
        (
            "local",
            "postgresql+asyncpg://stayza_local:password@localhost:5432/stayza_local?host=remote",
        ),
    ),
)
def test_local_migration_target_guard_rejects_unsafe_targets(
    app_env: str,
    database_url: str,
) -> None:
    with pytest.raises(RuntimeError, match="Destructive migration checks require") as error:
        assert_local_migration_target(app_env=app_env, database_url=database_url)

    assert database_url not in str(error.value)
    assert "password" not in str(error.value)


@pytest.mark.unit
@pytest.mark.parametrize("host", ("localhost", "127.0.0.1", "127.7.8.9", "[::1]"))
def test_local_migration_target_guard_accepts_explicit_loopback_targets(host: str) -> None:
    assert_local_migration_target(
        app_env="local",
        database_url=(f"postgresql+asyncpg://stayza_local:password@{host}:5432/stayza_local"),
    )


@pytest.mark.unit
@pytest.mark.parametrize(
    "database_url",
    (
        "postgresql+asyncpg://stayza_local:password@localhost:5432/stayza_local",
        "postgresql+asyncpg://stayza_app:password@database.example:5432/stayza_local",
        "postgresql+asyncpg://stayza_app:password@localhost:5432/stayza_production",
        "postgresql+asyncpg://stayza_app:password@localhost:5433/stayza_local",
        "postgresql+asyncpg://stayza_app:password@localhost:5432/stayza_local?host=remote",
    ),
)
def test_local_runtime_database_guard_rejects_unsafe_targets(database_url: str) -> None:
    with pytest.raises(RuntimeError, match="Local authentication tooling requires") as error:
        assert_local_runtime_database_target(
            app_env="local",
            database_url=database_url,
        )

    assert database_url not in str(error.value)
    assert "password" not in str(error.value)


@pytest.mark.unit
def test_local_runtime_database_guard_accepts_exact_local_target() -> None:
    assert_local_runtime_database_target(
        app_env="local",
        database_url="postgresql+asyncpg://stayza_app:password@127.0.0.1:5432/stayza_local",
    )


@pytest.mark.unit
@pytest.mark.parametrize(
    "redis_url",
    (
        "redis://:password@database.example:6379/0",
        "redis://:password@localhost:6380/0",
        "redis://:password@localhost:6379/1",
        "redis://:password@localhost:6379/0?db=0",
        "rediss://:password@localhost:6379/0",
        "redis://other:password@localhost:6379/0",
    ),
)
def test_local_redis_guard_rejects_unsafe_targets(redis_url: str) -> None:
    with pytest.raises(RuntimeError, match="Local authentication tooling requires") as error:
        assert_local_redis_target(app_env="local", redis_url=redis_url)

    assert redis_url not in str(error.value)
    assert "password" not in str(error.value)


@pytest.mark.unit
@pytest.mark.parametrize("host", ("localhost", "127.0.0.1", "127.9.8.7", "[::1]"))
def test_local_redis_guard_accepts_exact_loopback_target(host: str) -> None:
    assert_local_redis_target(
        app_env="local",
        redis_url=f"redis://:password@{host}:6379/0",
    )


@pytest.mark.unit
def test_auth_tooling_guard_checks_all_three_dependency_targets() -> None:
    safe = {
        "app_env": "local",
        "migration_database_url": (
            "postgresql+asyncpg://stayza_local:password@localhost:5432/stayza_local"
        ),
        "database_url": ("postgresql+asyncpg://stayza_app:password@localhost:5432/stayza_local"),
        "redis_url": "redis://:password@localhost:6379/0",
    }
    assert_local_auth_tooling_targets(**safe)

    for field, unsafe_value in (
        (
            "migration_database_url",
            "postgresql+asyncpg://stayza_local:secret@localhost:5433/stayza_local",
        ),
        (
            "database_url",
            "postgresql+asyncpg://stayza_app:secret@localhost:5433/stayza_local",
        ),
        ("redis_url", "redis://:secret@localhost:6380/0"),
    ):
        values = {**safe, field: unsafe_value}
        with pytest.raises(RuntimeError, match="requires") as error:
            assert_local_auth_tooling_targets(**values)
        assert unsafe_value not in str(error.value)
        assert "secret" not in str(error.value)


@pytest.mark.unit
def test_database_engine_hides_fixture_secrets_in_forced_statement_errors() -> None:
    engine = database.create_database_engine(
        "postgresql+asyncpg://stayza_local:password@localhost:5432/stayza_local"
    )
    sensitive_parameters = {
        "password_hash": "$argon2id$fixture-password-hash",
        "encrypted_secret": "fixture-encrypted-mfa-secret",
        "recovery_code_hashes": '["fixture-recovery-code-hash"]',
    }
    try:
        forced_error = StatementError(
            "forced fixture write failure",
            "INSERT INTO users VALUES (:password_hash, :encrypted_secret, :recovery_code_hashes)",
            sensitive_parameters,
            RuntimeError("forced database failure"),
            hide_parameters=engine.sync_engine.hide_parameters,
        )
        rendered_error = str(forced_error)

        for sensitive_value in sensitive_parameters.values():
            assert sensitive_value not in rendered_error
        assert "SQL parameters hidden" in rendered_error
    finally:
        engine.sync_engine.dispose()
