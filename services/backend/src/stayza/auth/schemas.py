from __future__ import annotations

import unicodedata

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


class RegistrationRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    organization_name: str = Field(min_length=2, max_length=160)
    email: str | None = Field(default=None, max_length=254)
    phone: str | None = Field(default=None, max_length=32)
    password: str = Field(min_length=1, max_length=1024)

    @field_validator("organization_name")
    @classmethod
    def validate_organization_name(cls, value: str) -> str:
        normalized = unicodedata.normalize("NFKC", value).strip()
        if len(normalized) < 2 or any(
            unicodedata.category(character) == "Cc" for character in normalized
        ):
            raise ValueError("Enter a valid organization name")
        return normalized

    @model_validator(mode="after")
    def require_identifier(self) -> RegistrationRequest:
        if self.email is None and self.phone is None:
            raise ValueError("Email or phone is required")
        return self


class RegistrationAccepted(BaseModel):
    status: str = "accepted"
    message: str = "If these details can be used, verification instructions will be sent."


class VerificationRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    token: str = Field(min_length=64, max_length=128)


class VerificationCompleted(BaseModel):
    status: str = "verified"
