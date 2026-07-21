from __future__ import annotations

import re
from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator


class LeadSubmissionCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    hotel_name: str = Field(..., min_length=2, max_length=255)
    contact_name: str = Field(..., min_length=2, max_length=255)
    email: EmailStr
    phone: str = Field(..., min_length=7, max_length=50)
    city: str = Field(..., min_length=2, max_length=100)
    property_type: str = Field(
        ...,
        description="boutique_hotel | resort | homestay | business_hotel | other",
    )
    room_count: int = Field(..., ge=1, le=5000)
    current_pms: str | None = Field(default=None, max_length=100)
    consent_given: bool = Field(..., description="Must be true to submit")
    lead_source: str = Field(
        default="demo_request",
        description="demo_request | founding_hotel_app | contact_form",
    )
    notes: str | None = Field(default=None, max_length=2000)

    @field_validator("consent_given")
    @classmethod
    def validate_consent(cls, value: bool) -> bool:
        if not value:
            raise ValueError("Consent to process business contact information is required.")
        return value

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value: str) -> str:
        cleaned = re.sub(r"[\s\-\(\)]", "", value)
        if not re.match(r"^\+?[0-9]{7,15}$", cleaned):
            raise ValueError("Invalid phone number format. Please provide a valid phone number.")
        return cleaned

    @field_validator("hotel_name", "contact_name", "city")
    @classmethod
    def sanitize_strings(cls, value: str) -> str:
        return value.strip()


class LeadSubmissionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    hotel_name: str
    contact_name: str
    email: str
    city: str
    property_type: str
    room_count: int
    consent_given: bool
    consent_timestamp: datetime
    lead_source: str
    status: str
    created_at: datetime
