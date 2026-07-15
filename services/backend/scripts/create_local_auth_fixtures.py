from __future__ import annotations

import asyncio
import json
import os
import secrets
import uuid
from dataclasses import dataclass
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import text
from stayza.auth.mfa import (
    MfaCipher,
    generate_recovery_codes,
    generate_totp_secret,
    hash_recovery_code,
)
from stayza.auth.passwords import PasswordManager, validate_password
from stayza.config import get_settings
from stayza.infrastructure.database import create_database_engine

ROOT = Path(__file__).resolve().parents[3]
FIXTURE_PATH = ROOT / ".runtime/auth/local-admin-fixture.json"
FIXTURE_NAMESPACE = uuid.uuid5(uuid.NAMESPACE_URL, "https://stayza.example/local-fixtures")
USER_ID = uuid.uuid5(FIXTURE_NAMESPACE, "internal-admin-user")
ORGANIZATION_ID = uuid.uuid5(FIXTURE_NAMESPACE, "internal-organization")
MEMBERSHIP_ID = uuid.uuid5(FIXTURE_NAMESPACE, "internal-admin-membership")
ASSIGNMENT_ID = uuid.uuid5(FIXTURE_NAMESPACE, "internal-admin-role-assignment")
MFA_METHOD_ID = uuid.uuid5(FIXTURE_NAMESPACE, "internal-admin-mfa")
ADMIN_EMAIL = "synthetic-admin@internal.stayza.example.com"


class SeedEnvironment(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_env: str = "local"


@dataclass(frozen=True, slots=True)
class LocalAdminFixture:
    email: str
    password: str
    totp_manual_entry_key: str
    recovery_codes: list[str]

    def as_json(self) -> dict[str, object]:
        return {
            "synthetic": True,
            "email": self.email,
            "password": self.password,
            "totp_manual_entry_key": self.totp_manual_entry_key,
            "recovery_codes": self.recovery_codes,
        }


def _load_or_create_fixture() -> LocalAdminFixture:
    if FIXTURE_PATH.exists():
        payload = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))
        if payload.get("synthetic") is not True:
            raise RuntimeError("Local admin fixture must be explicitly synthetic")
        email = payload.get("email")
        password = payload.get("password")
        secret = payload.get("totp_manual_entry_key")
        recovery_codes = payload.get("recovery_codes")
        if not (
            isinstance(email, str)
            and isinstance(password, str)
            and isinstance(secret, str)
            and isinstance(recovery_codes, list)
            and all(isinstance(code, str) for code in recovery_codes)
        ):
            raise RuntimeError("Local admin fixture is malformed")
        return LocalAdminFixture(
            email=email,
            password=password,
            totp_manual_entry_key=secret,
            recovery_codes=recovery_codes,
        )

    fixture = LocalAdminFixture(
        email=ADMIN_EMAIL,
        password=f"StayZa-local-{secrets.token_urlsafe(24)}",
        totp_manual_entry_key=generate_totp_secret(),
        recovery_codes=generate_recovery_codes(),
    )
    FIXTURE_PATH.parent.mkdir(parents=True, exist_ok=True)
    temporary_path = FIXTURE_PATH.with_suffix(".tmp")
    file_descriptor = os.open(
        temporary_path,
        os.O_WRONLY | os.O_CREAT | os.O_TRUNC,
        0o600,
    )
    with os.fdopen(file_descriptor, "w", encoding="utf-8") as fixture_file:
        json.dump(fixture.as_json(), fixture_file, indent=2)
        fixture_file.write("\n")
    os.replace(temporary_path, FIXTURE_PATH)
    return fixture


async def create_fixture() -> None:
    if SeedEnvironment().app_env != "local":
        raise RuntimeError("Local authentication fixtures are permitted only when APP_ENV=local")
    settings = get_settings()
    fixture = _load_or_create_fixture()
    normalized_password = validate_password(
        fixture.password,
        context_values=("StayZa", fixture.email, fixture.email.partition("@")[0]),
    )
    password_hash = PasswordManager(settings.password_pepper.get_secret_value()).hash(
        normalized_password
    )
    cipher = MfaCipher.from_key_paths(
        key_paths=settings.mfa_key_paths,
        active_key_id=settings.mfa_active_key_id,
    )
    encrypted_secret = cipher.encrypt(fixture.totp_manual_entry_key, user_id=USER_ID)
    recovery_hashes = [
        hash_recovery_code(
            code,
            user_id=USER_ID,
            pepper=settings.mfa_recovery_pepper.get_secret_value(),
        )
        for code in fixture.recovery_codes
    ]

    engine = create_database_engine(settings.migration_database_url)
    try:
        async with engine.begin() as connection:
            internal_role_id = await connection.scalar(
                text("SELECT id FROM roles WHERE code = 'STAYZA_ADMIN' AND is_internal IS TRUE")
            )
            if internal_role_id is None:
                raise RuntimeError("The internal administrator role catalog is unavailable")
            await connection.execute(
                text(
                    "INSERT INTO users "
                    "(id, email_canonical, password_hash, status, email_verified_at) "
                    "VALUES (:user_id, :email, :password_hash, 'active', now()) "
                    "ON CONFLICT (id) DO UPDATE SET "
                    "email_canonical = EXCLUDED.email_canonical, "
                    "password_hash = EXCLUDED.password_hash, status = 'active', "
                    "email_verified_at = COALESCE(users.email_verified_at, now()), "
                    "disabled_at = NULL, updated_at = now(), version = users.version + 1"
                ),
                {
                    "user_id": USER_ID,
                    "email": fixture.email,
                    "password_hash": password_hash,
                },
            )
            await connection.execute(
                text(
                    "INSERT INTO organizations "
                    "(id, legal_name, display_name, slug, status, created_by_user_id) "
                    "VALUES (:organization_id, 'Synthetic StayZa Internal', "
                    "'Synthetic StayZa Internal', 'synthetic-stayza-internal', 'active', :user_id) "
                    "ON CONFLICT (id) DO UPDATE SET status = 'active', updated_at = now(), "
                    "version = organizations.version + 1"
                ),
                {"organization_id": ORGANIZATION_ID, "user_id": USER_ID},
            )
            await connection.execute(
                text(
                    "INSERT INTO memberships "
                    "(id, organization_id, user_id, status, joined_at) "
                    "VALUES (:membership_id, :organization_id, :user_id, 'active', now()) "
                    "ON CONFLICT (id) DO UPDATE SET status = 'active', joined_at = now(), "
                    "updated_at = now(), version = memberships.version + 1"
                ),
                {
                    "membership_id": MEMBERSHIP_ID,
                    "organization_id": ORGANIZATION_ID,
                    "user_id": USER_ID,
                },
            )
            await connection.execute(
                text(
                    "INSERT INTO membership_roles "
                    "(id, organization_id, membership_id, role_id, assigned_by_user_id) "
                    "VALUES (:assignment_id, :organization_id, :membership_id, :role_id, :user_id) "
                    "ON CONFLICT (id) DO UPDATE SET role_id = EXCLUDED.role_id, "
                    "assigned_by_user_id = EXCLUDED.assigned_by_user_id, assigned_at = now()"
                ),
                {
                    "assignment_id": ASSIGNMENT_ID,
                    "organization_id": ORGANIZATION_ID,
                    "membership_id": MEMBERSHIP_ID,
                    "role_id": internal_role_id,
                    "user_id": USER_ID,
                },
            )
            await connection.execute(
                text(
                    "INSERT INTO mfa_methods "
                    "(id, user_id, encrypted_secret, recovery_code_hashes, confirmed_at) "
                    "VALUES (:method_id, :user_id, :encrypted_secret, "
                    "CAST(:recovery_hashes AS jsonb), now()) "
                    "ON CONFLICT (user_id, method_type) DO UPDATE SET "
                    "encrypted_secret = EXCLUDED.encrypted_secret, "
                    "recovery_code_hashes = EXCLUDED.recovery_code_hashes, "
                    "confirmed_at = now(), last_used_step = NULL, disabled_at = NULL, "
                    "updated_at = now(), version = mfa_methods.version + 1"
                ),
                {
                    "method_id": MFA_METHOD_ID,
                    "user_id": USER_ID,
                    "encrypted_secret": encrypted_secret,
                    "recovery_hashes": json.dumps(recovery_hashes),
                },
            )
            await connection.execute(
                text(
                    "UPDATE sessions SET status = 'revoked', revoked_at = now(), "
                    "revoked_reason = 'local_fixture_refreshed' "
                    "WHERE user_id = :user_id AND status = 'active'"
                ),
                {"user_id": USER_ID},
            )
    finally:
        await engine.dispose()
    print(f"Synthetic local admin fixture is ready at {FIXTURE_PATH.relative_to(ROOT)}.")


if __name__ == "__main__":
    asyncio.run(create_fixture())
