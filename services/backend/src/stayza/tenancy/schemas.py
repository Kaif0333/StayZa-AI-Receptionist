from __future__ import annotations

import uuid
from datetime import datetime
from typing import Annotated, Self
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from stayza.auth.identifiers import IdentifierError, canonicalize_email, canonicalize_phone
from stayza.tenancy.permissions import PermissionCode, RoleCode

ShortText = Annotated[str, Field(min_length=1, max_length=160)]


def normalized_text(value: str) -> str:
    normalized = " ".join(value.strip().split())
    if not normalized or any(ord(character) < 32 for character in normalized):
        raise ValueError("Enter supported text")
    return normalized


def valid_timezone(value: str) -> str:
    normalized = value.strip()
    try:
        ZoneInfo(normalized)
    except (ZoneInfoNotFoundError, ValueError) as error:
        raise ValueError("Enter a valid IANA timezone") from error
    return normalized


def valid_currency(value: str) -> str:
    normalized = value.strip().upper()
    if len(normalized) != 3 or not normalized.isascii() or not normalized.isalpha():
        raise ValueError("Enter a three-letter ISO currency")
    return normalized


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class RoleAssignmentInput(StrictModel):
    role_code: RoleCode
    property_id: uuid.UUID

    @model_validator(mode="after")
    def assignable_role(self) -> Self:
        if self.role_code not in {RoleCode.PROPERTY_MANAGER, RoleCode.FRONT_DESK_AGENT}:
            raise ValueError("This role cannot be assigned through tenant team workflows")
        return self


class OrganizationUpdate(StrictModel):
    version: int = Field(ge=1)
    display_name: ShortText | None = None
    default_locale: str | None = Field(default=None, min_length=2, max_length=16)
    timezone: str | None = None
    currency: str | None = None

    @field_validator("display_name")
    @classmethod
    def normalize_display_name(cls, value: str | None) -> str | None:
        return None if value is None else normalized_text(value)

    @field_validator("default_locale")
    @classmethod
    def normalize_locale(cls, value: str | None) -> str | None:
        if value is None:
            return None
        parts = value.strip().split("-")
        if not 1 <= len(parts) <= 2 or not parts[0].isalpha() or len(parts[0]) not in {2, 3}:
            raise ValueError("Enter a valid locale")
        normalized = parts[0].lower()
        if len(parts) == 2:
            if len(parts[1]) != 2 or not parts[1].isalpha():
                raise ValueError("Enter a valid locale")
            normalized = f"{normalized}-{parts[1].upper()}"
        return normalized

    @field_validator("timezone")
    @classmethod
    def normalize_timezone(cls, value: str | None) -> str | None:
        return None if value is None else valid_timezone(value)

    @field_validator("currency")
    @classmethod
    def normalize_currency(cls, value: str | None) -> str | None:
        return None if value is None else valid_currency(value)

    @model_validator(mode="after")
    def mutation_present(self) -> Self:
        if all(
            value is None
            for value in (self.display_name, self.default_locale, self.timezone, self.currency)
        ):
            raise ValueError("Provide at least one organization change")
        return self


class OrganizationView(StrictModel):
    model_config = ConfigDict(extra="forbid", from_attributes=True)

    id: uuid.UUID
    legal_name: str
    display_name: str
    slug: str
    status: str
    default_locale: str
    timezone: str
    currency: str
    version: int
    created_at: datetime
    updated_at: datetime


class OrganizationList(StrictModel):
    items: list[OrganizationView]
    next_cursor: uuid.UUID | None = None


class MembershipRoleView(StrictModel):
    role_code: RoleCode
    property_id: uuid.UUID | None


class MembershipView(StrictModel):
    id: uuid.UUID
    organization_id: uuid.UUID
    user_id: uuid.UUID
    status: str
    roles: list[MembershipRoleView]
    version: int
    joined_at: datetime | None
    created_at: datetime
    updated_at: datetime


class MembershipList(StrictModel):
    items: list[MembershipView]
    next_cursor: uuid.UUID | None = None


class InvitationCreate(StrictModel):
    email: str | None = None
    phone: str | None = None
    roles: list[RoleAssignmentInput] = Field(min_length=1, max_length=100)

    @field_validator("email")
    @classmethod
    def canonical_email(cls, value: str | None) -> str | None:
        if value is None:
            return None
        try:
            return canonicalize_email(value)
        except IdentifierError as error:
            raise ValueError("Enter a valid email address") from error

    @field_validator("phone")
    @classmethod
    def canonical_phone(cls, value: str | None) -> str | None:
        if value is None:
            return None
        try:
            return canonicalize_phone(value)
        except IdentifierError as error:
            raise ValueError("Enter a valid phone number") from error

    @model_validator(mode="after")
    def exactly_one_identifier(self) -> Self:
        if (self.email is None) == (self.phone is None):
            raise ValueError("Provide exactly one email or phone number")
        unique_assignments = {(item.role_code, item.property_id) for item in self.roles}
        if len(unique_assignments) != len(self.roles):
            raise ValueError("Role assignments must be unique")
        return self


class InvitationAccepted(StrictModel):
    accepted: bool = True


class InvitationAccept(StrictModel):
    token: str = Field(min_length=32, max_length=128)
    password: str | None = Field(default=None, min_length=15, max_length=128)


class InvitationIssued(StrictModel):
    accepted: bool = True


class MembershipUpdate(StrictModel):
    version: int = Field(ge=1)
    status: str

    @field_validator("status")
    @classmethod
    def mutable_status(cls, value: str) -> str:
        if value not in {"active", "suspended", "revoked"}:
            raise ValueError("Unsupported membership status")
        return value


class MembershipRoleUpdate(StrictModel):
    version: int = Field(ge=1)
    roles: list[RoleAssignmentInput] = Field(min_length=1, max_length=100)

    @model_validator(mode="after")
    def unique_roles(self) -> Self:
        if len({(item.role_code, item.property_id) for item in self.roles}) != len(self.roles):
            raise ValueError("Role assignments must be unique")
        return self


class PermissionSet(StrictModel):
    organization_id: uuid.UUID
    property_id: uuid.UUID | None
    permissions: frozenset[PermissionCode]
