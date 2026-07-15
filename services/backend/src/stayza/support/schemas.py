from __future__ import annotations

import uuid
from datetime import datetime
from typing import Self

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from stayza.tenancy.permissions import PermissionCode
from stayza.tenancy.schemas import normalized_text


class SupportGrantCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    support_user_id: uuid.UUID
    property_id: uuid.UUID | None = None
    reason: str = Field(min_length=10, max_length=500)
    starts_at: datetime
    expires_at: datetime
    permissions: list[PermissionCode] | None = Field(default=None, min_length=1, max_length=20)
    confirm_write: bool = False

    @field_validator("reason")
    @classmethod
    def normalize_reason(cls, value: str) -> str:
        return normalized_text(value)

    @field_validator("starts_at", "expires_at")
    @classmethod
    def timezone_required(cls, value: datetime) -> datetime:
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("Use an explicit timezone")
        return value

    @model_validator(mode="after")
    def valid_window_and_permissions(self) -> Self:
        if self.expires_at <= self.starts_at:
            raise ValueError("Support grant expiry must be after its start")
        if self.permissions is not None and len(set(self.permissions)) != len(self.permissions):
            raise ValueError("Support grant permissions must be unique")
        return self


class SupportGrantView(BaseModel):
    model_config = ConfigDict(extra="forbid", from_attributes=True)

    id: uuid.UUID
    organization_id: uuid.UUID
    property_id: uuid.UUID | None
    support_user_id: uuid.UUID
    reason: str
    status: str
    starts_at: datetime
    expires_at: datetime
    permissions: list[PermissionCode]
    created_by_user_id: uuid.UUID
    revoked_by_user_id: uuid.UUID | None
    revoked_at: datetime | None
    revoked_reason: str | None
    created_at: datetime
    updated_at: datetime
    version: int


class SupportGrantList(BaseModel):
    model_config = ConfigDict(extra="forbid")

    items: list[SupportGrantView]
    next_cursor: uuid.UUID | None = None
