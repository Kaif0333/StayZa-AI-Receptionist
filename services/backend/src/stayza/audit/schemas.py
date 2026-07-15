from __future__ import annotations

import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class AuditEventView(BaseModel):
    model_config = ConfigDict(extra="forbid", from_attributes=True)

    id: uuid.UUID
    organization_id: uuid.UUID | None
    property_id: uuid.UUID | None
    actor_type: str
    actor_id: uuid.UUID | None
    action: str
    resource_type: str
    resource_id: uuid.UUID | None
    outcome: str
    reason_code: str | None
    before_state: dict[str, object] | None
    after_state: dict[str, object] | None
    request_id: str | None
    trace_id: str | None
    occurred_at: datetime


class AuditEventList(BaseModel):
    model_config = ConfigDict(extra="forbid")

    items: list[AuditEventView]
    next_cursor: uuid.UUID | None = None
