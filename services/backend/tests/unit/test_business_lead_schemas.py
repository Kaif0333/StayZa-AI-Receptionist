from __future__ import annotations

import pytest
from pydantic import ValidationError
from stayza.leads.schemas import BusinessLeadSubmission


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
        "business_need": "We want to evaluate a guided front-desk demonstration.",
        "consent_given": True,
        "purpose": "guided_demo_request",
        "consent_version": "stayza-business-contact-v1",
        "website": "",
    }
    payload.update(overrides)
    return payload


@pytest.mark.unit
def test_business_lead_schema_normalizes_only_the_approved_business_fields() -> None:
    lead = BusinessLeadSubmission.model_validate(valid_submission())

    assert lead.contact_name == "Aarav Mehta"
    assert str(lead.work_email) == "aarav@example.in"
    assert lead.business_phone == "+919876543210"
    assert lead.property_name == "Sea View Lodge"
    assert lead.model_dump(mode="json") == {
        **valid_submission(),
        "business_phone": "+919876543210",
    }


@pytest.mark.unit
@pytest.mark.parametrize(
    ("field", "value"),
    (
        ("guest_name", "Guest Person"),
        ("booking_reference", "BOOK-123"),
        ("room_number", "201"),
        ("nightly_rate", 4999),
        ("hotel_policy", "allow"),
        ("payment_card", "4111111111111111"),
        ("aadhaar_number", "123412341234"),
        ("provider_api_key", "not-a-real-secret"),
        ("inventory", {"rooms": 10}),
    ),
)
def test_business_lead_schema_rejects_every_non_allowlisted_field(
    field: str,
    value: object,
) -> None:
    with pytest.raises(ValidationError) as captured:
        BusinessLeadSubmission.model_validate(valid_submission(**{field: value}))

    assert any(error["type"] == "extra_forbidden" for error in captured.value.errors())


@pytest.mark.unit
@pytest.mark.parametrize(
    "overrides",
    (
        {"consent_given": False},
        {"purpose": "founding_hotel_discovery"},
        {"lead_type": "founding_hotel", "purpose": "guided_demo_request"},
        {"contact_name": "Aarav\u0000Mehta"},
        {"business_need": "See https://example.invalid/private"},
        {"business_need": "api_key=example-value"},
        {"business_need": "Guest name: Example Guest"},
        {"preferred_contact_method": "phone", "business_phone": None},
        {"business_phone": "+91 123"},
        {"business_need": "x" * 501},
        {"consent_version": "another-version"},
    ),
)
def test_business_lead_schema_rejects_denied_consent_sensitive_or_unsafe_input(
    overrides: dict[str, object],
) -> None:
    with pytest.raises(ValidationError):
        BusinessLeadSubmission.model_validate(valid_submission(**overrides))


@pytest.mark.unit
def test_founding_hotel_purpose_is_explicit_and_valid() -> None:
    lead = BusinessLeadSubmission.model_validate(
        valid_submission(
            lead_type="founding_hotel",
            purpose="founding_hotel_discovery",
        )
    )

    assert lead.consent_given is True
    assert lead.purpose == "founding_hotel_discovery"
