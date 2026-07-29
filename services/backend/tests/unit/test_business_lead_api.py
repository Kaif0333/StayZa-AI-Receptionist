from __future__ import annotations

from pathlib import Path

import httpx
import pytest
from pydantic import ValidationError
from stayza.config import Settings
from stayza.main import create_app


@pytest.mark.unit
@pytest.mark.asyncio
async def test_public_lead_intake_is_registered_but_fails_closed_by_default() -> None:
    application = create_app()
    transport = httpx.ASGITransport(app=application)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        csrf = await client.get(
            "/api/v1/security/csrf",
            headers={"Origin": "http://localhost:3000"},
        )
        response = await client.post(
            "/api/v1/public/leads",
            headers={
                "Origin": "http://localhost:3000",
                "X-CSRF-Token": csrf.json()["csrf_token"],
                "Idempotency-Key": "disabled-default-0001",
            },
            json={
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
            },
        )

    assert response.status_code == 503
    assert response.json()["error"]["code"] == "PROVIDER_TEMPORARILY_UNAVAILABLE"
    assert "business" not in response.text.lower()
    operation = application.openapi()["paths"]["/api/v1/public/leads"]["post"]
    assert operation["x-stayza-authentication"] == "public"
    assert operation["x-stayza-tenant-scope"] == "none"
    assert operation["x-stayza-idempotency-key"] is True
    assert operation["security"] == []


@pytest.mark.unit
def test_lead_intake_configuration_requires_explicit_operational_controls() -> None:
    with pytest.raises(ValidationError, match="Operational lead readiness"):
        Settings(public_lead_operational_ready=True)

    with pytest.raises(ValidationError, match="approved retention period"):
        Settings(
            public_lead_intake_enabled=True,
            public_lead_operational_ready=True,
            public_lead_monthly_submission_cap=100,
        )

    with pytest.raises(ValidationError, match="hard monthly submission cap"):
        Settings(
            public_lead_intake_enabled=True,
            public_lead_operational_ready=True,
            public_lead_retention_days=30,
        )

    with pytest.raises(ValidationError, match="explicit, unique host"):
        Settings(public_lead_allowed_hosts=("*",))


@pytest.mark.unit
def test_ready_lead_intake_refuses_unloadable_encryption_material(tmp_path: Path) -> None:
    settings = Settings(
        app_env="test",
        public_lead_intake_enabled=True,
        public_lead_operational_ready=True,
        public_lead_retention_days=30,
        public_lead_monthly_submission_cap=100,
        public_lead_active_key_id="test-lead-key",
        public_lead_key_paths={"test-lead-key": tmp_path},
        public_lead_lookup_key_path=tmp_path / "lookup.key",
    )

    with pytest.raises(ValueError, match="Unable to create local lead key material"):
        create_app(settings)
