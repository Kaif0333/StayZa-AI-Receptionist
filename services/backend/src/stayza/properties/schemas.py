from __future__ import annotations

import re
import uuid
from datetime import datetime
from typing import Self

from pydantic import Field, field_validator, model_validator

from stayza.tenancy.schemas import StrictModel, normalized_text, valid_currency, valid_timezone

_PROPERTY_CODE = re.compile(r"^[A-Z0-9][A-Z0-9-]{1,31}$")


class PropertyCreate(StrictModel):
    code: str = Field(min_length=2, max_length=32)
    name: str = Field(min_length=1, max_length=160)
    timezone: str = "Asia/Kolkata"
    currency: str = "INR"
    address: dict[str, object] = Field(default_factory=dict)
    contact: dict[str, object] = Field(default_factory=dict)

    @field_validator("code")
    @classmethod
    def normalize_code(cls, value: str) -> str:
        normalized = value.strip().upper()
        if _PROPERTY_CODE.fullmatch(normalized) is None:
            raise ValueError("Use 2-32 letters, numbers, or hyphens")
        return normalized

    @field_validator("name")
    @classmethod
    def normalize_name(cls, value: str) -> str:
        return normalized_text(value)

    @field_validator("timezone")
    @classmethod
    def normalize_timezone(cls, value: str) -> str:
        return valid_timezone(value)

    @field_validator("currency")
    @classmethod
    def normalize_currency(cls, value: str) -> str:
        return valid_currency(value)


class PropertyUpdate(StrictModel):
    version: int = Field(ge=1)
    name: str | None = Field(default=None, min_length=1, max_length=160)
    status: str | None = None
    timezone: str | None = None
    currency: str | None = None
    address: dict[str, object] | None = None
    contact: dict[str, object] | None = None

    @field_validator("name")
    @classmethod
    def normalize_name(cls, value: str | None) -> str | None:
        return None if value is None else normalized_text(value)

    @field_validator("status")
    @classmethod
    def normalize_status(cls, value: str | None) -> str | None:
        if value is not None and value not in {"active", "suspended", "archived"}:
            raise ValueError("Unsupported property status")
        return value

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
            for value in (
                self.name,
                self.status,
                self.timezone,
                self.currency,
                self.address,
                self.contact,
            )
        ):
            raise ValueError("Provide at least one property change")
        return self


class PropertyView(StrictModel):
    id: uuid.UUID
    organization_id: uuid.UUID
    code: str
    name: str
    status: str
    timezone: str
    currency: str
    address: dict[str, object]
    contact: dict[str, object]
    version: int
    created_at: datetime
    updated_at: datetime


class PropertyList(StrictModel):
    items: list[PropertyView]
    next_cursor: uuid.UUID | None = None
