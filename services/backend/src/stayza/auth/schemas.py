from __future__ import annotations

import unicodedata
import uuid
from datetime import datetime
from typing import Literal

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
    def require_exactly_one_identifier(self) -> RegistrationRequest:
        if (self.email is None) == (self.phone is None):
            raise ValueError("Provide exactly one email or phone identifier")
        return self


class RegistrationAccepted(BaseModel):
    status: str = "accepted"
    message: str = "If these details can be used, verification instructions will be sent."


class VerificationResendRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    identifier: str = Field(min_length=3, max_length=254)


class VerificationResendAccepted(BaseModel):
    status: str = "accepted"
    message: str = "If the account still needs verification, new instructions will be sent."


class VerificationRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    token: str = Field(min_length=64, max_length=128)


class VerificationCompleted(BaseModel):
    status: str = "verified"


class LoginRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    identifier: str = Field(min_length=3, max_length=254)
    password: str = Field(min_length=1, max_length=1024)
    audience: Literal["app", "admin"] = "app"


class AuthenticationCompleted(BaseModel):
    status: str = "authenticated"


class RefreshRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    audience: Literal["app", "admin"]


class LogoutRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    audience: Literal["app", "admin"]


class MfaChallengeRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    identifier: str = Field(min_length=3, max_length=254)
    password: str = Field(min_length=1, max_length=1024)
    audience: Literal["admin"] = "admin"


class MfaChallengeIssued(BaseModel):
    status: str = "challenge_issued"
    expires_in: int


class MfaVerificationRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    code: str = Field(min_length=6, max_length=64)


class MfaEnrollmentStarted(BaseModel):
    status: str = "pending_confirmation"
    manual_entry_key: str


class MfaEnrollmentConfirmed(BaseModel):
    status: str = "confirmed"
    recovery_codes: list[str]


class MfaEnrollmentRevocationRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    code: str | None = Field(default=None, min_length=6, max_length=64)


class SessionView(BaseModel):
    id: uuid.UUID
    audience: Literal["app", "admin"]
    mfa_level: Literal["none", "totp", "recovery"]
    current: bool
    created_at: datetime
    last_seen_at: datetime
    idle_expires_at: datetime
    absolute_expires_at: datetime


class SessionList(BaseModel):
    sessions: list[SessionView]


class ForgotPasswordRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    identifier: str = Field(min_length=3, max_length=254)


class ForgotPasswordAccepted(BaseModel):
    status: str = "accepted"
    message: str = "If the account can be recovered, password reset instructions will be sent."


class ResetPasswordRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    token: str = Field(min_length=64, max_length=128)
    password: str = Field(min_length=1, max_length=1024)


class PasswordResetCompleted(BaseModel):
    status: str = "password_reset"
