from __future__ import annotations

import uuid
from dataclasses import dataclass
from typing import Literal

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncConnection, AsyncSession

Audience = Literal["app", "admin", "voice", "internal"]


@dataclass(frozen=True, slots=True)
class TenantContext:
    user_id: uuid.UUID
    organization_id: uuid.UUID | None = None
    property_id: uuid.UUID | None = None
    audience: Audience = "app"
    support_grant_id: uuid.UUID | None = None

    def __post_init__(self) -> None:
        if self.property_id is not None and self.organization_id is None:
            raise ValueError("A property context requires an organization context")
        if self.support_grant_id is not None and self.organization_id is None:
            raise ValueError("A support grant requires an organization context")
        if (
            self.audience == "admin"
            and self.organization_id is not None
            and self.support_grant_id is None
        ):
            raise ValueError("Admin tenant access requires an explicit support grant")


async def apply_tenant_context(
    connection: AsyncConnection | AsyncSession,
    context: TenantContext,
) -> None:
    settings = {
        "app.user_id": str(context.user_id),
        "app.organization_id": _optional_uuid(context.organization_id),
        "app.property_id": _optional_uuid(context.property_id),
        "app.audience": context.audience,
        "app.support_grant_id": _optional_uuid(context.support_grant_id),
    }
    for setting_name, setting_value in settings.items():
        await connection.execute(
            text("SELECT set_config(:setting_name, :setting_value, true)"),
            {"setting_name": setting_name, "setting_value": setting_value},
        )


def _optional_uuid(value: uuid.UUID | None) -> str:
    return "" if value is None else str(value)
