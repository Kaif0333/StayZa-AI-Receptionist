from __future__ import annotations

import asyncio
import json
import secrets
import subprocess
import sys
from pathlib import Path
from typing import Any, cast

import httpx
import pyotp
import pytest
from pydantic import SecretStr
from sqlalchemy import text
from stayza.config import Settings, get_migration_settings, get_settings
from stayza.infrastructure.database import create_database_engine
from stayza.leads.crypto import LeadCipher
from stayza.main import create_app

ORIGIN = "http://localhost:3000"
ADMIN_ORIGIN = "http://localhost:3002"
ROOT = Path(__file__).resolve().parents[4]
LOCAL_AUTH_FIXTURE_SCRIPT = ROOT / "services/backend/scripts/create_local_auth_fixtures.py"
LOCAL_AUTH_FIXTURE_FILE = ROOT / ".runtime/auth/local-auth-fixtures.json"
GENERIC_RESPONSE = {
    "accepted": True,
    "message": "Thanks. If your property is a fit, the StayZa team will follow up.",
}


def valid_submission(**overrides: object) -> dict[str, object]:
    payload: dict[str, object] = {
        "lead_type": "demo",
        "contact_name": "Aarav Mehta",
        "work_email": "aarav@example.in",
        "business_phone": "+91 98765 43210",
        "property_name": "Sea View Lodge",
        "city_state": "Kochi, Kerala",
        "property_type": "lodge",
        "room_count_band": "31_50",
        "current_enquiry_channel": "mixed",
        "preferred_contact_method": "email",
        "business_need": "We want to evaluate the guided demonstration.",
        "consent_given": True,
        "purpose": "guided_demo_request",
        "consent_version": "stayza-business-contact-v1",
        "website": "",
    }
    payload.update(overrides)
    return payload


def enabled_settings(
    tmp_path: Path,
    *,
    database_url: str | None = None,
    redis_url: str | None = None,
    ip_limit: int = 20,
    contact_limit: int = 20,
) -> Settings:
    key_id = "test-leads-current"
    defaults = get_settings()
    return Settings(
        app_env="test",
        database_url=database_url or defaults.database_url,
        redis_url=redis_url or defaults.redis_url,
        rate_limit_pepper=SecretStr(f"test-lead-rate-{secrets.token_urlsafe(32)}"),
        public_lead_intake_enabled=True,
        public_lead_operational_ready=True,
        public_lead_allowed_hosts=("test",),
        public_lead_rate_limit_ip_requests=ip_limit,
        public_lead_rate_limit_contact_requests=contact_limit,
        public_lead_rate_limit_window_seconds=60,
        public_lead_monthly_submission_cap=100,
        public_lead_retention_days=30,
        public_lead_active_key_id=key_id,
        public_lead_key_paths={key_id: tmp_path / "lead-aes.key"},
        public_lead_lookup_key_path=tmp_path / "lead-lookup.key",
    )


async def clear_business_leads() -> None:
    engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with engine.begin() as connection:
            await connection.execute(text("DELETE FROM public.business_lead_admin_events"))
            await connection.execute(text("DELETE FROM public.business_lead_submissions"))
            await connection.execute(text("DELETE FROM public.business_leads"))
    finally:
        await engine.dispose()


async def csrf(client: httpx.AsyncClient) -> str:
    response = await client.get(
        "/api/v1/security/csrf",
        headers={"Origin": ORIGIN},
    )
    assert response.status_code == 200
    return cast(str, response.json()["csrf_token"])


def mutation_headers(token: str, idempotency_key: str) -> dict[str, str]:
    return {
        "Origin": ORIGIN,
        "X-CSRF-Token": token,
        "Idempotency-Key": idempotency_key,
    }


async def lead_rows() -> list[dict[str, Any]]:
    engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with engine.connect() as connection:
            return [
                dict(row)
                for row in (
                    await connection.execute(
                        text(
                            "SELECT id, lead_type, purpose, consent_version, consented_at, "
                            "retained_until, encrypted_payload, encryption_key_id, "
                            "contact_lookup_hash, deduplication_hash, status, deleted_at "
                            "FROM public.business_leads ORDER BY created_at"
                        )
                    )
                ).mappings()
            ]
    finally:
        await engine.dispose()


async def submission_count() -> int:
    engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with engine.connect() as connection:
            return int(
                await connection.scalar(
                    text("SELECT count(*) FROM public.business_lead_submissions")
                )
            )
    finally:
        await engine.dispose()


async def admin_event_count() -> int:
    engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with engine.connect() as connection:
            return int(
                await connection.scalar(
                    text("SELECT count(*) FROM public.business_lead_admin_events")
                )
            )
    finally:
        await engine.dispose()


@pytest.mark.integration
@pytest.mark.asyncio
async def test_public_lead_submission_is_encrypted_idempotent_and_deduplicated(
    tmp_path: Path,
    caplog: pytest.LogCaptureFixture,
) -> None:
    await clear_business_leads()
    application = create_app(enabled_settings(tmp_path))
    transport = httpx.ASGITransport(app=application)
    caplog.set_level("INFO", logger="stayza.business_leads")
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        token = await csrf(client)
        created = await client.post(
            "/api/v1/public/leads",
            headers=mutation_headers(token, "business-lead-0001"),
            json=valid_submission(),
        )
        replayed = await client.post(
            "/api/v1/public/leads",
            headers=mutation_headers(token, "business-lead-0001"),
            json=valid_submission(),
        )
        deduplicated = await client.post(
            "/api/v1/public/leads",
            headers=mutation_headers(token, "business-lead-0002"),
            json=valid_submission(
                contact_name="  Aarav   Mehta ",
                work_email="AARAV@example.in",
                business_phone="+91-98765-43210",
            ),
        )
        conflict = await client.post(
            "/api/v1/public/leads",
            headers=mutation_headers(token, "business-lead-0001"),
            json=valid_submission(business_need="A different approved business request."),
        )

    assert created.status_code == replayed.status_code == deduplicated.status_code == 202
    assert created.json() == replayed.json() == deduplicated.json() == GENERIC_RESPONSE
    assert conflict.status_code == 409
    assert conflict.json()["error"]["code"] == "IDEMPOTENCY_CONFLICT"
    rows = await lead_rows()
    assert len(rows) == 1
    assert await submission_count() == 2
    row = rows[0]
    encrypted = cast(bytes, row["encrypted_payload"])
    assert b"aarav@example.in" not in encrypted.lower()
    assert b"Aarav Mehta" not in encrypted
    assert len(cast(bytes, row["contact_lookup_hash"])) == 32
    assert len(cast(bytes, row["deduplication_hash"])) == 32
    assert row["consent_version"] == "stayza-business-contact-v1"
    assert row["retained_until"] > row["consented_at"]
    cipher = cast(LeadCipher, application.state.business_lead_cipher)
    decrypted = cipher.decrypt(
        encrypted,
        lead_id=row["id"],
        lead_type=row["lead_type"],
    )
    expected = valid_submission() | {"business_phone": "+919876543210"}
    expected.pop("website")
    assert decrypted == expected
    rendered_logs = caplog.text.lower()
    for forbidden in ("aarav", "example.in", "98765", "sea view lodge", "kochi"):
        assert forbidden not in rendered_logs


@pytest.mark.integration
@pytest.mark.asyncio
async def test_public_lead_rejects_forbidden_data_honeypots_and_boundary_bypass(
    tmp_path: Path,
) -> None:
    await clear_business_leads()
    application = create_app(enabled_settings(tmp_path))
    transport = httpx.ASGITransport(app=application)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        token = await csrf(client)
        forbidden = await client.post(
            "/api/v1/public/leads",
            headers=mutation_headers(token, "business-lead-forbidden"),
            json=valid_submission(guest_name="Example Guest"),
        )
        denied_consent = await client.post(
            "/api/v1/public/leads",
            headers=mutation_headers(token, "business-lead-consent"),
            json=valid_submission(consent_given=False),
        )
        honeypot = await client.post(
            "/api/v1/public/leads",
            headers=mutation_headers(token, "business-lead-honeypot"),
            json=valid_submission(website="bot-filled-value"),
        )
        bad_host = await client.post(
            "/api/v1/public/leads",
            headers=mutation_headers(token, "business-lead-host") | {"Host": "evil.example"},
            json=valid_submission(),
        )
        bad_origin = await client.post(
            "/api/v1/public/leads",
            headers=mutation_headers(token, "business-lead-origin")
            | {"Origin": "https://evil.example"},
            json=valid_submission(),
        )
        oversized = await client.post(
            "/api/v1/public/leads",
            headers=mutation_headers(token, "business-lead-oversized")
            | {"Content-Type": "application/json"},
            content=json.dumps(valid_submission(business_need="x" * 9000)),
        )

    assert forbidden.status_code == denied_consent.status_code == 422
    assert honeypot.status_code == 202
    assert honeypot.json() == GENERIC_RESPONSE
    assert bad_host.status_code == 400
    assert bad_host.json()["error"]["code"] == "REQUEST_REJECTED"
    assert bad_origin.status_code == 403
    assert bad_origin.json()["error"]["code"] == "CSRF_INVALID"
    assert oversized.status_code == 400
    assert oversized.json()["error"]["code"] == "REQUEST_REJECTED"
    assert oversized.headers["access-control-allow-origin"] == ORIGIN
    assert oversized.headers["x-content-type-options"] == "nosniff"
    assert oversized.headers["x-request-id"].startswith("req_")
    assert await lead_rows() == []


@pytest.mark.integration
@pytest.mark.asyncio
async def test_public_lead_rate_limits_and_fails_closed_for_redis_or_database_outage(
    tmp_path: Path,
) -> None:
    await clear_business_leads()
    rate_limited_app = create_app(
        enabled_settings(tmp_path / "limited", ip_limit=2, contact_limit=2)
    )
    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=rate_limited_app),
        base_url="http://test",
    ) as client:
        token = await csrf(client)
        responses = [
            await client.post(
                "/api/v1/public/leads",
                headers=mutation_headers(token, f"business-lead-rate-{index}"),
                json=valid_submission(work_email=f"owner{index}@example.in"),
            )
            for index in range(3)
        ]
    assert [response.status_code for response in responses] == [202, 202, 429]
    assert responses[-1].json()["error"]["code"] == "RATE_LIMITED"
    assert int(responses[-1].headers["retry-after"]) >= 1

    redis_down_app = create_app(
        enabled_settings(tmp_path / "redis-down", redis_url="redis://:unused@127.0.0.1:1/0")
    )
    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=redis_down_app),
        base_url="http://test",
    ) as client:
        token = await csrf(client)
        redis_down = await client.post(
            "/api/v1/public/leads",
            headers=mutation_headers(token, "business-lead-redis-down"),
            json=valid_submission(),
        )
    assert redis_down.status_code == 503
    assert redis_down.json()["error"]["code"] == "PROVIDER_TEMPORARILY_UNAVAILABLE"

    defaults = get_settings()
    database_down_app = create_app(
        enabled_settings(
            tmp_path / "database-down",
            database_url=defaults.database_url.replace(":5432/", ":1/"),
        )
    )
    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=database_down_app),
        base_url="http://test",
    ) as client:
        token = await csrf(client)
        database_down = await client.post(
            "/api/v1/public/leads",
            headers=mutation_headers(token, "business-lead-database-down"),
            json=valid_submission(work_email="database-down@example.in"),
        )
    assert database_down.status_code == 503
    assert database_down.json()["error"]["code"] == "PROVIDER_TEMPORARILY_UNAVAILABLE"


@pytest.mark.integration
@pytest.mark.asyncio
async def test_business_leads_have_no_public_read_or_delete_surface(tmp_path: Path) -> None:
    application = create_app(enabled_settings(tmp_path))
    transport = httpx.ASGITransport(app=application)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        public_read = await client.get("/api/v1/public/leads")
        token = await csrf(client)
        unauthenticated_export = await client.post(
            "/api/v1/admin/business-leads/00000000-0000-0000-0000-000000000001/export",
            headers={"Origin": ORIGIN, "X-CSRF-Token": token},
            json={"reason": "Approved privacy request verification"},
        )
        unauthenticated_delete = await client.request(
            "DELETE",
            "/api/v1/admin/business-leads/00000000-0000-0000-0000-000000000001",
            headers={"Origin": ORIGIN, "X-CSRF-Token": token},
            json={"reason": "Approved privacy deletion request"},
        )

    assert public_read.status_code == 405
    assert unauthenticated_export.status_code == 401
    assert unauthenticated_delete.status_code == 401
    assert unauthenticated_export.json()["error"]["code"] == "AUTHENTICATION_REQUIRED"
    assert unauthenticated_delete.json()["error"]["code"] == "AUTHENTICATION_REQUIRED"


@pytest.mark.integration
@pytest.mark.asyncio
async def test_authorized_admin_export_delete_and_bounded_retention_purge(
    tmp_path: Path,
) -> None:
    await clear_business_leads()
    fixture_result = await asyncio.to_thread(
        subprocess.run,
        [sys.executable, str(LOCAL_AUTH_FIXTURE_SCRIPT)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert fixture_result.returncode == 0
    fixture = json.loads(LOCAL_AUTH_FIXTURE_FILE.read_text(encoding="utf-8"))
    admin = fixture["accounts"]["admin"]
    email = str(admin["email"])
    password = str(admin["password"])
    totp_secret = str(admin["totp_manual_entry_key"])
    combined_output = fixture_result.stdout + fixture_result.stderr
    assert email not in combined_output
    assert password not in combined_output
    assert totp_secret not in combined_output

    application = create_app(enabled_settings(tmp_path))
    transport = httpx.ASGITransport(app=application)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        token = await csrf(client)
        submitted = await client.post(
            "/api/v1/public/leads",
            headers=mutation_headers(token, "business-lead-admin-0001"),
            json=valid_submission(),
        )
        first_lead_id = (await lead_rows())[0]["id"]

        challenge = await client.post(
            "/api/v1/auth/mfa/challenge",
            headers={"Origin": ADMIN_ORIGIN, "X-CSRF-Token": token},
            json={"identifier": email, "password": password, "audience": "admin"},
        )
        verified = await client.post(
            "/api/v1/auth/mfa/verify",
            headers={"Origin": ADMIN_ORIGIN, "X-CSRF-Token": token},
            json={"code": pyotp.TOTP(totp_secret).now()},
        )
        admin_csrf = client.cookies["stayza_csrf"]
        exported = await client.post(
            f"/api/v1/admin/business-leads/{first_lead_id}/export",
            headers={"Origin": ADMIN_ORIGIN, "X-CSRF-Token": admin_csrf},
            json={"reason": "Approved business-contact export request"},
        )
        deleted = await client.request(
            "DELETE",
            f"/api/v1/admin/business-leads/{first_lead_id}",
            headers={"Origin": ADMIN_ORIGIN, "X-CSRF-Token": admin_csrf},
            json={"reason": "Approved business-contact deletion request"},
        )
        export_after_delete = await client.post(
            f"/api/v1/admin/business-leads/{first_lead_id}/export",
            headers={"Origin": ADMIN_ORIGIN, "X-CSRF-Token": admin_csrf},
            json={"reason": "Approved post-deletion verification"},
        )

        second = await client.post(
            "/api/v1/public/leads",
            headers=mutation_headers(admin_csrf, "business-lead-admin-0002"),
            json=valid_submission(
                work_email="second-owner@example.in",
                property_name="Second Synthetic Lodge",
            ),
        )
        second_lead_id = next(row["id"] for row in await lead_rows() if row["status"] == "new")
        engine = create_database_engine(get_migration_settings().migration_database_url)
        try:
            async with engine.begin() as connection:
                await connection.execute(
                    text(
                        "UPDATE public.business_leads SET "
                        "consented_at = now() - interval '2 days', "
                        "retained_until = now() - interval '1 day' WHERE id = :lead_id"
                    ),
                    {"lead_id": second_lead_id},
                )
        finally:
            await engine.dispose()
        purged = await client.post(
            "/api/v1/admin/business-leads/retention/purge",
            headers={"Origin": ADMIN_ORIGIN, "X-CSRF-Token": admin_csrf},
            json={"limit": 1},
        )

    assert submitted.status_code == second.status_code == 202
    assert challenge.status_code == 202
    assert verified.status_code == 200
    assert exported.status_code == 200
    assert exported.json()["lead_id"] == str(first_lead_id)
    assert exported.json()["data"]["work_email"] == "aarav@example.in"
    assert deleted.status_code == 204
    assert export_after_delete.status_code == 404
    assert purged.status_code == 200
    assert purged.json() == {"purged": 1}
    rows = await lead_rows()
    assert len(rows) == 2
    assert all(row["status"] == "deleted" for row in rows)
    assert all(row["encrypted_payload"] is None for row in rows)
    assert all(row["encryption_key_id"] is None for row in rows)
    assert all(row["contact_lookup_hash"] is None for row in rows)
    assert all(row["deduplication_hash"] is None for row in rows)
    assert await submission_count() == 0
    assert await admin_event_count() == 3
