from __future__ import annotations

import re
import unicodedata
from typing import Annotated, Literal, Self

from pydantic import BaseModel, ConfigDict, EmailStr, Field, StringConstraints, model_validator

CONSENT_VERSION = "stayza-business-contact-v1"

LeadType = Literal["demo", "founding_hotel"]
LeadPurpose = Literal["guided_demo_request", "founding_hotel_discovery"]
ConsentVersion = Literal["stayza-business-contact-v1"]
PropertyType = Literal[
    "hotel",
    "resort",
    "villa",
    "lodge",
    "hostel",
    "pg",
    "service_apartment",
    "other",
]
RoomCountBand = Literal["1_14", "15_30", "31_50", "51_100", "101_plus", "unknown"]
EnquiryChannel = Literal["phone", "whatsapp", "website", "ota", "mixed", "other"]
ContactMethod = Literal["email", "phone", "whatsapp"]

RequiredText = Annotated[str, StringConstraints(strict=True, min_length=2)]
OptionalText = Annotated[str, StringConstraints(strict=True)]

_URL_PATTERN = re.compile(
    r"(?i)(?:https?://|www\.|(?:[a-z0-9-]+\.)+(?:com|in|ai|org|net|io)(?:[/\s]|$))"
)
_SECRET_PATTERN = re.compile(
    r"(?i)(?:api[_ -]?key|access[_ -]?token|bearer\s+|password\s*[:=]|"
    r"private[_ -]?key|client[_ -]?secret|webhook[_ -]?secret|credential\s*[:=]|"
    r"\bsk-[a-z0-9_-]{8,})"
)
_PROHIBITED_DATA_PATTERN = re.compile(
    r"(?i)(?:guest\s+(?:name|phone|email)\s*[:=]|booking\s+(?:id|reference)\s*[:=]|"
    r"room\s+(?:number|id)\s*[:=]|(?:nightly\s+)?rate\s*[:=]|hotel\s+policy\s*[:=]|"
    r"payment\s+(?:card|upi|reference|transaction)\s*[:=]|aadhaar|passport\s+(?:number|id)|"
    r"pan\s+(?:number|id))"
)
_PHONE_ALLOWED = re.compile(r"^[+()\-\s0-9]+$")


def _has_control_character(value: str) -> bool:
    return any(unicodedata.category(character).startswith("C") for character in value)


def _normalize_text(value: str, *, maximum: int) -> str:
    normalized = " ".join(unicodedata.normalize("NFKC", value).strip().split())
    if not normalized or len(normalized) > maximum or _has_control_character(normalized):
        raise ValueError("Text is outside the supported boundary")
    return normalized


class BusinessLeadSubmission(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    lead_type: LeadType
    contact_name: RequiredText = Field(max_length=80)
    work_email: EmailStr
    business_phone: str | None = Field(default=None, max_length=32)
    property_name: RequiredText = Field(max_length=120)
    city_state: RequiredText = Field(max_length=120)
    property_type: PropertyType
    room_count_band: RoomCountBand
    current_enquiry_channel: EnquiryChannel
    preferred_contact_method: ContactMethod
    business_need: OptionalText | None = Field(default=None, max_length=500)
    consent_given: Literal[True]
    purpose: LeadPurpose
    consent_version: ConsentVersion
    website: str = Field(default="", max_length=120)

    @model_validator(mode="after")
    def normalize_and_enforce_boundary(self) -> Self:
        expected_purpose: LeadPurpose = (
            "guided_demo_request" if self.lead_type == "demo" else "founding_hotel_discovery"
        )
        if self.purpose != expected_purpose:
            raise ValueError("Lead type and consent purpose do not match")

        normalized_fields = {
            "contact_name": _normalize_text(self.contact_name, maximum=80),
            "property_name": _normalize_text(self.property_name, maximum=120),
            "city_state": _normalize_text(self.city_state, maximum=120),
        }
        for field_name, value in normalized_fields.items():
            if _URL_PATTERN.search(value) or _SECRET_PATTERN.search(value):
                raise ValueError(f"{field_name} contains unsupported data")
            object.__setattr__(self, field_name, value)

        email = str(self.work_email).casefold()
        if len(email) > 254 or _has_control_character(email):
            raise ValueError("Email is outside the supported boundary")
        object.__setattr__(self, "work_email", email)

        phone = self.business_phone
        if phone is not None:
            phone = unicodedata.normalize("NFKC", phone).strip()
            if _PHONE_ALLOWED.fullmatch(phone) is None or _has_control_character(phone):
                raise ValueError("Phone is outside the supported boundary")
            digits = "".join(
                character for character in phone if character.isascii() and character.isdigit()
            )
            if not 8 <= len(digits) <= 15:
                raise ValueError("Phone is outside the supported boundary")
            phone = f"+{digits}"
            object.__setattr__(self, "business_phone", phone)
        if self.preferred_contact_method in {"phone", "whatsapp"} and phone is None:
            raise ValueError("The selected contact method requires a business phone")

        if self.business_need is not None:
            business_need = _normalize_text(self.business_need, maximum=500)
            if (
                _URL_PATTERN.search(business_need)
                or _SECRET_PATTERN.search(business_need)
                or _PROHIBITED_DATA_PATTERN.search(business_need)
            ):
                raise ValueError("Business need contains unsupported data")
            object.__setattr__(self, "business_need", business_need)

        honeypot = unicodedata.normalize("NFKC", self.website).strip()
        if len(honeypot) > 120 or _has_control_character(honeypot):
            raise ValueError("Honeypot is outside the supported boundary")
        object.__setattr__(self, "website", honeypot)
        return self

    def encrypted_payload(self) -> dict[str, object]:
        """Return only approved durable fields; the honeypot is transport-only."""

        return self.model_dump(mode="json", exclude={"website"})


class BusinessLeadAccepted(BaseModel):
    accepted: Literal[True] = True
    message: Literal["Thanks. If your property is a fit, the StayZa team will follow up."] = (
        "Thanks. If your property is a fit, the StayZa team will follow up."
    )


class BusinessLeadAdminReason(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    reason: Annotated[str, StringConstraints(strict=True, min_length=8, max_length=300)]

    @model_validator(mode="after")
    def normalize_reason(self) -> Self:
        reason = _normalize_text(self.reason, maximum=300)
        if _URL_PATTERN.search(reason) or _SECRET_PATTERN.search(reason):
            raise ValueError("Reason contains unsupported data")
        object.__setattr__(self, "reason", reason)
        return self


class BusinessLeadExport(BaseModel):
    lead_id: str
    lead_type: LeadType
    purpose: LeadPurpose
    consent_version: ConsentVersion
    consented_at: str
    retained_until: str
    data: dict[str, object]


class BusinessLeadRetentionPurgeRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    limit: int = Field(default=50, ge=1, le=100)


class BusinessLeadRetentionPurgeResult(BaseModel):
    purged: int = Field(ge=0, le=100)
