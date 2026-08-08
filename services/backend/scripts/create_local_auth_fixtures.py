from __future__ import annotations

import asyncio
import getpass
import hashlib
import json
import os
import secrets
import subprocess
import uuid
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncConnection
from stayza.auth.mfa import (
    MfaCipher,
    generate_recovery_codes,
    generate_totp_secret,
    hash_recovery_code,
)
from stayza.auth.passwords import PasswordManager, validate_password
from stayza.config import get_migration_settings, get_settings
from stayza.infrastructure.database import assert_local_migration_target, create_database_engine

ROOT = Path(__file__).resolve().parents[3]
FIXTURE_PATH = ROOT / ".runtime/auth/local-auth-fixtures.json"
LEGACY_ADMIN_FIXTURE_PATH = ROOT / ".runtime/auth/local-admin-fixture.json"
FIXTURE_NAMESPACE = uuid.uuid5(uuid.NAMESPACE_URL, "https://stayza.example/local-fixtures")

PRIMARY_ORGANIZATION_ID = uuid.uuid5(FIXTURE_NAMESPACE, "hotel-organization-primary")
INTERNAL_ORGANIZATION_ID = uuid.uuid5(FIXTURE_NAMESPACE, "internal-organization")
PRIMARY_PROPERTY_ID = uuid.uuid5(FIXTURE_NAMESPACE, "hotel-property-primary")
SECONDARY_PROPERTY_ID = uuid.uuid5(FIXTURE_NAMESPACE, "hotel-property-secondary")

ACCOUNT_ORDER = ("owner", "manager", "agent", "support", "admin")
ACCOUNT_EMAILS = {
    "owner": "synthetic-owner@local.stayza.example.com",
    "manager": "synthetic-manager@local.stayza.example.com",
    "agent": "synthetic-agent@local.stayza.example.com",
    "support": "synthetic-support@internal.stayza.example.com",
    "admin": "synthetic-admin@internal.stayza.example.com",
}
ACCOUNT_ROLES = {
    "owner": "ORG_OWNER",
    "manager": "PROPERTY_MANAGER",
    "agent": "FRONT_DESK_AGENT",
    "support": "STAYZA_SUPPORT",
    "admin": "STAYZA_ADMIN",
}
INTERNAL_ACCOUNTS = frozenset({"support", "admin"})
GRANT_ORDER = ("active", "expired", "future", "revoked")
GRANT_PERMISSIONS = ("property.view", "audit.view")


def fixture_id(kind: str, key: str) -> uuid.UUID:
    return uuid.uuid5(FIXTURE_NAMESPACE, f"{kind}-{key}")


def account_id(account_key: str) -> uuid.UUID:
    if account_key == "admin":
        return uuid.uuid5(FIXTURE_NAMESPACE, "internal-admin-user")
    identity_kind = "internal" if account_key in INTERNAL_ACCOUNTS else "hotel"
    return fixture_id(identity_kind, f"{account_key}-user")


def membership_id(account_key: str) -> uuid.UUID:
    if account_key == "admin":
        return uuid.uuid5(FIXTURE_NAMESPACE, "internal-admin-membership")
    return fixture_id("membership", account_key)


def role_assignment_id(account_key: str) -> uuid.UUID:
    if account_key == "admin":
        return uuid.uuid5(FIXTURE_NAMESPACE, "internal-admin-role-assignment")
    return fixture_id("role-assignment", account_key)


def mfa_method_id(account_key: str) -> uuid.UUID:
    if account_key == "admin":
        return uuid.uuid5(FIXTURE_NAMESPACE, "internal-admin-mfa")
    return fixture_id("mfa-method", account_key)


class SeedEnvironment(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_env: str = "local"


@dataclass(frozen=True, slots=True)
class AccountFixture:
    id: uuid.UUID
    email: str
    password: str
    audience: str
    totp_manual_entry_key: str | None = None
    recovery_codes: tuple[str, ...] = ()

    def as_json(self) -> dict[str, object]:
        payload: dict[str, object] = {
            "id": str(self.id),
            "email": self.email,
            "password": self.password,
            "audience": self.audience,
        }
        if self.totp_manual_entry_key is not None:
            payload["totp_manual_entry_key"] = self.totp_manual_entry_key
            payload["recovery_codes"] = list(self.recovery_codes)
        return payload


def _new_account(account_key: str) -> AccountFixture:
    internal = account_key in INTERNAL_ACCOUNTS
    return AccountFixture(
        id=account_id(account_key),
        email=ACCOUNT_EMAILS[account_key],
        password=f"Local-{account_key}-{secrets.token_urlsafe(24)}",
        audience="admin" if internal else "app",
        totp_manual_entry_key=generate_totp_secret() if internal else None,
        recovery_codes=tuple(generate_recovery_codes()) if internal else (),
    )


def _account_from_payload(account_key: str, payload: object) -> AccountFixture:
    if not isinstance(payload, dict):
        raise RuntimeError(f"Local {account_key} fixture is malformed")
    expected_id = account_id(account_key)
    email = payload.get("email")
    password = payload.get("password")
    audience = payload.get("audience")
    secret = payload.get("totp_manual_entry_key")
    recovery_codes = payload.get("recovery_codes", [])
    if not (
        payload.get("id") == str(expected_id)
        and email == ACCOUNT_EMAILS[account_key]
        and isinstance(password, str)
        and audience == ("admin" if account_key in INTERNAL_ACCOUNTS else "app")
        and isinstance(recovery_codes, list)
        and all(isinstance(code, str) for code in recovery_codes)
    ):
        raise RuntimeError(f"Local {account_key} fixture is malformed")
    if account_key in INTERNAL_ACCOUNTS and not (isinstance(secret, str) and recovery_codes):
        raise RuntimeError(f"Local {account_key} MFA fixture is malformed")
    if account_key not in INTERNAL_ACCOUNTS and secret is not None:
        raise RuntimeError(f"Local {account_key} fixture unexpectedly contains MFA material")
    return AccountFixture(
        id=expected_id,
        email=email,
        password=password,
        audience=audience,
        totp_manual_entry_key=secret if isinstance(secret, str) else None,
        recovery_codes=tuple(recovery_codes),
    )


def _legacy_admin() -> AccountFixture | None:
    if not LEGACY_ADMIN_FIXTURE_PATH.exists():
        return None
    payload = json.loads(LEGACY_ADMIN_FIXTURE_PATH.read_text(encoding="utf-8"))
    if payload.get("synthetic") is not True:
        raise RuntimeError("Legacy local admin fixture must be explicitly synthetic")
    migrated = {
        "id": str(uuid.uuid5(FIXTURE_NAMESPACE, "internal-admin-user")),
        "email": payload.get("email"),
        "password": payload.get("password"),
        "audience": "admin",
        "totp_manual_entry_key": payload.get("totp_manual_entry_key"),
        "recovery_codes": payload.get("recovery_codes"),
    }
    return _account_from_payload("admin", migrated)


def load_or_create_accounts() -> dict[str, AccountFixture]:
    if FIXTURE_PATH.exists():
        payload = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))
        if payload.get("schema_version") != 1 or payload.get("synthetic") is not True:
            raise RuntimeError("Local authentication fixture contract is invalid")
        account_payloads = payload.get("accounts")
        if not isinstance(account_payloads, dict) or tuple(account_payloads) != ACCOUNT_ORDER:
            raise RuntimeError("Local authentication fixture account order is invalid")
        return {
            account_key: _account_from_payload(account_key, account_payloads[account_key])
            for account_key in ACCOUNT_ORDER
        }

    legacy_admin = _legacy_admin()
    return {
        account_key: (
            legacy_admin
            if account_key == "admin" and legacy_admin is not None
            else _new_account(account_key)
        )
        for account_key in ACCOUNT_ORDER
    }


def _grant_windows(now: datetime) -> dict[str, tuple[str, datetime, datetime, datetime | None]]:
    return {
        "active": ("active", now - timedelta(hours=1), now + timedelta(hours=23), None),
        "expired": ("active", now - timedelta(hours=48), now - timedelta(hours=24), None),
        "future": ("active", now + timedelta(hours=24), now + timedelta(hours=48), None),
        "revoked": ("revoked", now - timedelta(hours=1), now + timedelta(hours=23), now),
    }


def fixture_payload(
    accounts: dict[str, AccountFixture],
    *,
    grant_windows: dict[str, tuple[str, datetime, datetime, datetime | None]],
) -> dict[str, object]:
    return {
        "schema_version": 1,
        "synthetic": True,
        "accounts": {account_key: accounts[account_key].as_json() for account_key in ACCOUNT_ORDER},
        "organizations": {
            "primary": {
                "id": str(PRIMARY_ORGANIZATION_ID),
                "display_name": "Ocean View Synthetic Hotel",
            },
            "internal": {
                "id": str(INTERNAL_ORGANIZATION_ID),
                "display_name": "Synthetic StayZa Internal",
            },
        },
        "properties": {
            "primary": {
                "id": str(PRIMARY_PROPERTY_ID),
                "organization_id": str(PRIMARY_ORGANIZATION_ID),
                "name": "Ocean View North Wing",
            },
            "secondary": {
                "id": str(SECONDARY_PROPERTY_ID),
                "organization_id": str(PRIMARY_ORGANIZATION_ID),
                "name": "Ocean View South Wing",
            },
        },
        "support_grants": {
            state: {
                "id": str(fixture_id("support-grant", state)),
                "state": state,
                "organization_id": str(PRIMARY_ORGANIZATION_ID),
                "property_id": str(PRIMARY_PROPERTY_ID),
                "starts_at": window[1].isoformat(),
                "expires_at": window[2].isoformat(),
            }
            for state, window in grant_windows.items()
        },
    }


def _write_fixture(payload: dict[str, object]) -> None:
    FIXTURE_PATH.parent.mkdir(parents=True, exist_ok=True)
    temporary_path = FIXTURE_PATH.with_suffix(".tmp")
    file_descriptor = os.open(temporary_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(file_descriptor, "w", encoding="utf-8") as fixture_file:
        json.dump(payload, fixture_file, indent=2)
        fixture_file.write("\n")
    os.replace(temporary_path, FIXTURE_PATH)
    if os.name == "nt":
        identity = getpass.getuser()
        system_root = Path(os.environ.get("SystemRoot", "C:\\Windows"))
        icacls = system_root / "System32" / "icacls.exe"
        result = subprocess.run(  # noqa: S603 - fixed executable and argument array
            [
                str(icacls),
                str(FIXTURE_PATH),
                "/inheritance:r",
                "/grant:r",
                f"{identity}:(F)",
                "/grant:r",
                "SYSTEM:(F)",
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode != 0:
            raise RuntimeError("Unable to restrict the local authentication fixture ACL")
    else:
        os.chmod(FIXTURE_PATH, 0o600)
    if LEGACY_ADMIN_FIXTURE_PATH.exists():
        LEGACY_ADMIN_FIXTURE_PATH.unlink()


async def _upsert_user(
    connection: AsyncConnection,
    account: AccountFixture,
    *,
    password_hash: str,
) -> None:
    await connection.execute(
        text(
            "INSERT INTO users "
            "(id, email_canonical, password_hash, status, email_verified_at) "
            "VALUES (:user_id, :email, :password_hash, 'active', now()) "
            "ON CONFLICT (id) DO UPDATE SET "
            "email_canonical = EXCLUDED.email_canonical, password_hash = EXCLUDED.password_hash, "
            "status = 'active', email_verified_at = COALESCE(users.email_verified_at, now()), "
            "disabled_at = NULL, updated_at = now(), version = users.version + 1"
        ),
        {"user_id": account.id, "email": account.email, "password_hash": password_hash},
    )


async def _upsert_organization(
    connection: AsyncConnection,
    *,
    organization_id: uuid.UUID,
    legal_name: str,
    display_name: str,
    slug: str,
    created_by_user_id: uuid.UUID,
) -> None:
    await connection.execute(
        text(
            "INSERT INTO organizations "
            "(id, legal_name, display_name, slug, status, created_by_user_id) "
            "VALUES (:id, :legal_name, :display_name, :slug, 'active', :created_by) "
            "ON CONFLICT (id) DO UPDATE SET legal_name = EXCLUDED.legal_name, "
            "display_name = EXCLUDED.display_name, status = 'active', updated_at = now(), "
            "version = organizations.version + 1"
        ),
        {
            "id": organization_id,
            "legal_name": legal_name,
            "display_name": display_name,
            "slug": slug,
            "created_by": created_by_user_id,
        },
    )


async def _upsert_property(
    connection: AsyncConnection,
    *,
    property_id: uuid.UUID,
    code: str,
    name: str,
) -> None:
    await connection.execute(
        text(
            "INSERT INTO properties (id, organization_id, code, name, status) "
            "VALUES (:id, :organization_id, :code, :name, 'active') "
            "ON CONFLICT (id) DO UPDATE SET code = EXCLUDED.code, name = EXCLUDED.name, "
            "status = 'active', updated_at = now(), version = properties.version + 1"
        ),
        {
            "id": property_id,
            "organization_id": PRIMARY_ORGANIZATION_ID,
            "code": code,
            "name": name,
        },
    )


async def _upsert_membership_and_role(
    connection: AsyncConnection,
    *,
    account_key: str,
    account: AccountFixture,
) -> None:
    organization_id = (
        INTERNAL_ORGANIZATION_ID if account_key in INTERNAL_ACCOUNTS else PRIMARY_ORGANIZATION_ID
    )
    property_id = PRIMARY_PROPERTY_ID if account_key in {"manager", "agent"} else None
    local_membership_id = membership_id(account_key)
    assignment_id = role_assignment_id(account_key)
    role_id = await connection.scalar(
        text("SELECT id FROM roles WHERE code = :role_code"),
        {"role_code": ACCOUNT_ROLES[account_key]},
    )
    if role_id is None:
        raise RuntimeError(f"The {ACCOUNT_ROLES[account_key]} role is unavailable")
    await connection.execute(
        text(
            "INSERT INTO memberships (id, organization_id, user_id, status, joined_at) "
            "VALUES (:id, :organization_id, :user_id, 'active', now()) "
            "ON CONFLICT (id) DO UPDATE SET status = 'active', joined_at = now(), "
            "suspended_at = NULL, revoked_at = NULL, updated_at = now(), "
            "version = memberships.version + 1"
        ),
        {
            "id": local_membership_id,
            "organization_id": organization_id,
            "user_id": account.id,
        },
    )
    await connection.execute(
        text(
            "INSERT INTO membership_roles "
            "(id, organization_id, membership_id, role_id, property_id, assigned_by_user_id) "
            "VALUES (:id, :organization_id, :membership_id, :role_id, :property_id, :assigned_by) "
            "ON CONFLICT (id) DO UPDATE SET role_id = EXCLUDED.role_id, "
            "property_id = EXCLUDED.property_id, "
            "assigned_by_user_id = EXCLUDED.assigned_by_user_id, "
            "assigned_at = now()"
        ),
        {
            "id": assignment_id,
            "organization_id": organization_id,
            "membership_id": local_membership_id,
            "role_id": role_id,
            "property_id": property_id,
            "assigned_by": account.id if account_key in INTERNAL_ACCOUNTS else accounts_owner_id(),
        },
    )


def accounts_owner_id() -> uuid.UUID:
    return account_id("owner")


async def _upsert_mfa(
    connection: AsyncConnection,
    *,
    account_key: str,
    account: AccountFixture,
    cipher: MfaCipher,
    recovery_pepper: str,
) -> None:
    if account.totp_manual_entry_key is None:
        return
    encrypted_secret = cipher.encrypt(account.totp_manual_entry_key, user_id=account.id)
    recovery_hashes = [
        hash_recovery_code(code, user_id=account.id, pepper=recovery_pepper)
        for code in account.recovery_codes
    ]
    await connection.execute(
        text(
            "INSERT INTO mfa_methods "
            "(id, user_id, encrypted_secret, recovery_code_hashes, confirmed_at) "
            "VALUES (:id, :user_id, :secret, CAST(:recovery_hashes AS jsonb), now()) "
            "ON CONFLICT (user_id, method_type) DO UPDATE SET "
            "encrypted_secret = EXCLUDED.encrypted_secret, "
            "recovery_code_hashes = EXCLUDED.recovery_code_hashes, confirmed_at = now(), "
            "last_used_step = NULL, disabled_at = NULL, updated_at = now(), "
            "version = mfa_methods.version + 1"
        ),
        {
            "id": mfa_method_id(account_key),
            "user_id": account.id,
            "secret": encrypted_secret,
            "recovery_hashes": json.dumps(recovery_hashes),
        },
    )


async def _upsert_support_grants(
    connection: AsyncConnection,
    *,
    owner_id: uuid.UUID,
    support_id: uuid.UUID,
    grant_windows: dict[str, tuple[str, datetime, datetime, datetime | None]],
) -> None:
    permission_rows = (
        await connection.execute(
            text("SELECT id, code FROM permissions WHERE code = ANY(:codes)"),
            {"codes": list(GRANT_PERMISSIONS)},
        )
    ).mappings()
    permission_ids = {str(row["code"]): row["id"] for row in permission_rows}
    if set(permission_ids) != set(GRANT_PERMISSIONS):
        raise RuntimeError("The local support grant permission catalog is unavailable")
    for state in GRANT_ORDER:
        status, starts_at, expires_at, revoked_at = grant_windows[state]
        grant_id = fixture_id("support-grant", state)
        revoked = status == "revoked"
        await connection.execute(
            text(
                "INSERT INTO support_access_grants "
                "(id, organization_id, property_id, support_user_id, reason, status, "
                "starts_at, expires_at, created_by_user_id, revoked_by_user_id, revoked_at, "
                "revoked_reason, idempotency_key_hash, request_fingerprint) "
                "VALUES (:id, :organization_id, :property_id, :support_user_id, :reason, "
                ":status, :starts_at, :expires_at, :created_by, :revoked_by, :revoked_at, "
                ":revoked_reason, :idempotency_hash, :fingerprint) "
                "ON CONFLICT (id) DO UPDATE SET status = EXCLUDED.status, "
                "starts_at = EXCLUDED.starts_at, expires_at = EXCLUDED.expires_at, "
                "revoked_by_user_id = EXCLUDED.revoked_by_user_id, "
                "revoked_at = EXCLUDED.revoked_at, revoked_reason = EXCLUDED.revoked_reason, "
                "updated_at = now(), version = support_access_grants.version + 1"
            ),
            {
                "id": grant_id,
                "organization_id": PRIMARY_ORGANIZATION_ID,
                "property_id": PRIMARY_PROPERTY_ID,
                "support_user_id": support_id,
                "reason": f"Synthetic {state} support-access scenario",
                "status": status,
                "starts_at": starts_at,
                "expires_at": expires_at,
                "created_by": owner_id,
                "revoked_by": owner_id if revoked else None,
                "revoked_at": revoked_at,
                "revoked_reason": "Synthetic revoked scenario" if revoked else None,
                "idempotency_hash": hashlib.sha256(f"fixture-{state}".encode()).digest(),
                "fingerprint": hashlib.sha256(f"fixture-{state}-request".encode()).digest(),
            },
        )
        await connection.execute(
            text("DELETE FROM support_grant_permissions WHERE grant_id = :grant_id"),
            {"grant_id": grant_id},
        )
        for permission_code in GRANT_PERMISSIONS:
            await connection.execute(
                text(
                    "INSERT INTO support_grant_permissions "
                    "(grant_id, permission_id, organization_id, property_id) "
                    "VALUES (:grant_id, :permission_id, :organization_id, :property_id)"
                ),
                {
                    "grant_id": grant_id,
                    "permission_id": permission_ids[permission_code],
                    "organization_id": PRIMARY_ORGANIZATION_ID,
                    "property_id": PRIMARY_PROPERTY_ID,
                },
            )


async def create_fixture() -> None:
    if SeedEnvironment().app_env != "local":
        raise RuntimeError("Local authentication fixtures are permitted only when APP_ENV=local")
    migration_settings = get_migration_settings()
    runtime_settings = get_settings()
    assert_local_migration_target(
        app_env=migration_settings.app_env,
        database_url=migration_settings.migration_database_url,
    )
    accounts = load_or_create_accounts()
    password_manager = PasswordManager(runtime_settings.password_pepper.get_secret_value())
    cipher = MfaCipher.from_key_paths(
        key_paths=runtime_settings.mfa_key_paths,
        active_key_id=runtime_settings.mfa_active_key_id,
    )
    now = datetime.now(UTC)
    grant_windows = _grant_windows(now)

    engine = create_database_engine(migration_settings.migration_database_url)
    try:
        async with engine.begin() as connection:
            for account_key in ACCOUNT_ORDER:
                account = accounts[account_key]
                password = validate_password(
                    account.password,
                    context_values=("StayZa", account.email, account.email.partition("@")[0]),
                )
                await _upsert_user(
                    connection,
                    account,
                    password_hash=password_manager.hash(password),
                )
            await _upsert_organization(
                connection,
                organization_id=PRIMARY_ORGANIZATION_ID,
                legal_name="Ocean View Synthetic Hotel Private Limited",
                display_name="Ocean View Synthetic Hotel",
                slug="ocean-view-synthetic-hotel",
                created_by_user_id=accounts["owner"].id,
            )
            await _upsert_organization(
                connection,
                organization_id=INTERNAL_ORGANIZATION_ID,
                legal_name="Synthetic StayZa Internal",
                display_name="Synthetic StayZa Internal",
                slug="synthetic-stayza-internal",
                created_by_user_id=accounts["admin"].id,
            )
            await _upsert_property(
                connection,
                property_id=PRIMARY_PROPERTY_ID,
                code="OV-NORTH",
                name="Ocean View North Wing",
            )
            await _upsert_property(
                connection,
                property_id=SECONDARY_PROPERTY_ID,
                code="OV-SOUTH",
                name="Ocean View South Wing",
            )
            for account_key in ACCOUNT_ORDER:
                account = accounts[account_key]
                await _upsert_membership_and_role(
                    connection,
                    account_key=account_key,
                    account=account,
                )
                await _upsert_mfa(
                    connection,
                    account_key=account_key,
                    account=account,
                    cipher=cipher,
                    recovery_pepper=runtime_settings.mfa_recovery_pepper.get_secret_value(),
                )
            await _upsert_support_grants(
                connection,
                owner_id=accounts["owner"].id,
                support_id=accounts["support"].id,
                grant_windows=grant_windows,
            )
            await connection.execute(
                text(
                    "UPDATE sessions SET status = 'revoked', revoked_at = now(), "
                    "revoked_reason = 'local_fixture_refreshed' "
                    "WHERE user_id = ANY(:user_ids) AND status = 'active'"
                ),
                {"user_ids": [account.id for account in accounts.values()]},
            )
    finally:
        await engine.dispose()

    _write_fixture(fixture_payload(accounts, grant_windows=grant_windows))
    print(f"Synthetic local authentication fixtures are ready at {FIXTURE_PATH.relative_to(ROOT)}.")


if __name__ == "__main__":
    asyncio.run(create_fixture())
