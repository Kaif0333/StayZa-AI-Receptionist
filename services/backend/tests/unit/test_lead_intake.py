from __future__ import annotations

import pytest
from pydantic import ValidationError
from stayza.leads.schemas import LeadSubmissionCreate


def test_lead_submission_valid() -> None:
    payload = LeadSubmissionCreate(
        hotel_name="Grand Heritage Palace",
        contact_name="Rajesh Sharma",
        email="rajesh@grandheritage.com",
        phone="+91 98765 43210",
        city="Udaipur",
        property_type="boutique_hotel",
        room_count=35,
        current_pms="Phet",
        consent_given=True,
        lead_source="demo_request",
    )
    assert payload.hotel_name == "Grand Heritage Palace"
    assert payload.phone == "+919876543210"
    assert payload.consent_given is True


def test_lead_submission_consent_required() -> None:
    with pytest.raises(ValidationError) as exc_info:
        LeadSubmissionCreate(
            hotel_name="Sunset Resort",
            contact_name="Anita Roy",
            email="anita@sunsetresort.com",
            phone="9876543210",
            city="Goa",
            property_type="resort",
            room_count=20,
            consent_given=False,
        )
    assert "Consent to process business contact information is required" in str(exc_info.value)


def test_lead_submission_invalid_phone() -> None:
    with pytest.raises(ValidationError) as exc_info:
        LeadSubmissionCreate(
            hotel_name="Sunset Resort",
            contact_name="Anita Roy",
            email="anita@sunsetresort.com",
            phone="invalid-phone",
            city="Goa",
            property_type="resort",
            room_count=20,
            consent_given=True,
        )
    assert "Invalid phone number format" in str(exc_info.value)
