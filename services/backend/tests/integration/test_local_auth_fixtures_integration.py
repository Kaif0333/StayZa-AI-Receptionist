from __future__ import annotations

import asyncio
import json
import os
import stat
import subprocess
import sys
import uuid
from collections.abc import Mapping
from datetime import UTC, datetime
from pathlib import Path
from typing import cast

import pytest
from redis.asyncio import Redis
from sqlalchemy import text
from stayza.config import get_migration_settings, get_settings
from stayza.infrastructure.database import create_database_engine
from stayza.support.policy import GrantWindowState, evaluate_grant_window

ROOT = Path(__file__).resolve().parents[4]
FIXTURE_SCRIPT = ROOT / "services/backend/scripts/create_local_auth_fixtures.py"
CLEAR_AUTH_STATE_SCRIPT = ROOT / "services/backend/scripts/clear_local_auth_state.py"
FIXTURE_FILE = ROOT / ".runtime/auth/local-auth-fixtures.json"
ACCOUNT_KEYS = ("owner", "manager", "agent", "support", "admin")
GRANT_KEYS = ("active", "expired", "future", "revoked")


def run_fixture_script() -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(FIXTURE_SCRIPT)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


def run_clear_auth_state_script() -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(CLEAR_AUTH_STATE_SCRIPT)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


def load_fixture() -> dict[str, object]:
    return cast(dict[str, object], json.loads(FIXTURE_FILE.read_text(encoding="utf-8")))


@pytest.mark.integration
@pytest.mark.asyncio
async def test_local_auth_state_cleanup_is_local_and_namespace_scoped() -> None:
    redis = Redis.from_url(get_settings().redis_url, decode_responses=False)
    suffix = uuid.uuid4().hex
    auth_key = f"stayza:auth:validation:{suffix}"
    unrelated_key = f"stayza:validation:{suffix}"
    try:
        await redis.set(auth_key, b"synthetic-auth-state")
        await redis.set(unrelated_key, b"preserve-me")

        result = await asyncio.to_thread(run_clear_auth_state_script)

        assert result.returncode == 0
        assert auth_key not in result.stdout
        assert unrelated_key not in result.stdout
        assert await redis.get(auth_key) is None
        assert await redis.get(unrelated_key) == b"preserve-me"
    finally:
        await redis.delete(auth_key, unrelated_key)
        await redis.aclose()


@pytest.mark.integration
@pytest.mark.asyncio
async def test_local_auth_fixture_is_idempotent_restricted_and_secret_safe() -> None:
    first = await asyncio.to_thread(run_fixture_script)
    second = await asyncio.to_thread(run_fixture_script)
    assert first.returncode == second.returncode == 0
    assert FIXTURE_FILE.is_file()
    if os.name == "nt":
        acl = await asyncio.to_thread(
            subprocess.run,
            ["icacls", str(FIXTURE_FILE)],
            capture_output=True,
            text=True,
            check=False,
        )
        assert acl.returncode == 0
        assert "Everyone:" not in acl.stdout
        assert "BUILTIN\\Users:" not in acl.stdout
    else:
        assert stat.S_IMODE(FIXTURE_FILE.stat().st_mode) == 0o600

    payload = load_fixture()
    assert payload["schema_version"] == 1
    assert payload["synthetic"] is True
    accounts = cast(Mapping[str, Mapping[str, object]], payload["accounts"])
    grants = cast(Mapping[str, Mapping[str, object]], payload["support_grants"])
    assert tuple(accounts) == ACCOUNT_KEYS
    assert tuple(grants) == GRANT_KEYS

    output = first.stdout + first.stderr + second.stdout + second.stderr
    assert str(FIXTURE_FILE.relative_to(ROOT)) in output
    for account in accounts.values():
        assert str(account["email"]) not in output
        assert str(account["password"]) not in output
        secret = account.get("totp_manual_entry_key")
        if secret is not None:
            assert str(secret) not in output
        for recovery_code in cast(list[str], account.get("recovery_codes", [])):
            assert recovery_code not in output


@pytest.mark.integration
@pytest.mark.asyncio
async def test_local_auth_fixture_matches_roles_property_scopes_and_grant_states() -> None:
    result = await asyncio.to_thread(run_fixture_script)
    assert result.returncode == 0, result.stderr
    payload = load_fixture()
    accounts = cast(Mapping[str, Mapping[str, object]], payload["accounts"])
    properties = cast(Mapping[str, Mapping[str, object]], payload["properties"])
    grants = cast(Mapping[str, Mapping[str, object]], payload["support_grants"])

    expected_roles = {
        "owner": ("ORG_OWNER", None),
        "manager": ("PROPERTY_MANAGER", properties["primary"]["id"]),
        "agent": ("FRONT_DESK_AGENT", properties["primary"]["id"]),
        "support": ("STAYZA_SUPPORT", None),
        "admin": ("STAYZA_ADMIN", None),
    }
    engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with engine.connect() as connection:
            for account_key, (role_code, property_id) in expected_roles.items():
                account = accounts[account_key]
                row = (
                    (
                        await connection.execute(
                            text(
                                "SELECT users.status, users.email_verified_at, roles.code, "
                                "membership_roles.property_id "
                                "FROM users JOIN memberships ON memberships.user_id = users.id "
                                "JOIN membership_roles ON "
                                "membership_roles.membership_id = memberships.id "
                                "JOIN roles ON roles.id = membership_roles.role_id "
                                "WHERE users.id = :user_id"
                            ),
                            {"user_id": uuid.UUID(str(account["id"]))},
                        )
                    )
                    .mappings()
                    .one()
                )
                assert row["status"] == "active"
                assert row["email_verified_at"] is not None
                assert row["code"] == role_code
                assert (str(row["property_id"]) if row["property_id"] else None) == property_id

            permission_codes = {
                row[0]
                for row in (
                    await connection.execute(
                        text(
                            "SELECT permissions.code FROM support_grant_permissions "
                            "JOIN permissions ON permissions.id = "
                            "support_grant_permissions.permission_id "
                            "WHERE support_grant_permissions.grant_id = :grant_id"
                        ),
                        {"grant_id": uuid.UUID(str(grants["active"]["id"]))},
                    )
                ).all()
            }
            assert permission_codes == {"property.view", "audit.view"}

            for expected_state, grant in grants.items():
                row = (
                    (
                        await connection.execute(
                            text(
                                "SELECT status, starts_at, expires_at FROM support_access_grants "
                                "WHERE id = :grant_id"
                            ),
                            {"grant_id": uuid.UUID(str(grant["id"]))},
                        )
                    )
                    .mappings()
                    .one()
                )
                state = evaluate_grant_window(
                    status=str(row["status"]),
                    starts_at=cast(datetime, row["starts_at"]),
                    expires_at=cast(datetime, row["expires_at"]),
                    now=datetime.now(UTC),
                )
                assert state is GrantWindowState(expected_state)
    finally:
        await engine.dispose()
