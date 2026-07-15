from __future__ import annotations

import uuid
from dataclasses import dataclass

from sqlalchemy import false, select, text, tuple_
from sqlalchemy.ext.asyncio import AsyncSession

from stayza.audit.models import AuditEvent
from stayza.audit.redaction import redact_audit_state
from stayza.tenancy.repository import AuditMetadata


@dataclass(frozen=True, slots=True)
class AuditEventInput:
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
    metadata: AuditMetadata


class AuditRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def append(self, event: AuditEventInput) -> uuid.UUID:
        value = await self._session.scalar(
            text(
                "SELECT public.append_audit_event("
                ":organization_id, :property_id, :actor_type, :actor_id, :action, "
                ":resource_type, :resource_id, :outcome, :reason_code, "
                "CAST(:before_state AS jsonb), CAST(:after_state AS jsonb), "
                ":ip_hash, :user_agent, :request_id, :trace_id)"
            ),
            {
                "organization_id": event.organization_id,
                "property_id": event.property_id,
                "actor_type": event.actor_type,
                "actor_id": event.actor_id,
                "action": event.action,
                "resource_type": event.resource_type,
                "resource_id": event.resource_id,
                "outcome": event.outcome,
                "reason_code": event.reason_code,
                "before_state": _json(redact_audit_state(event.before_state)),
                "after_state": _json(redact_audit_state(event.after_state)),
                "ip_hash": event.metadata.ip_hash,
                "user_agent": event.metadata.user_agent_hash,
                "request_id": event.metadata.request_id,
                "trace_id": event.metadata.trace_id,
            },
        )
        if not isinstance(value, uuid.UUID):
            raise RuntimeError("Audit append did not return an event ID")
        return value

    async def list_tenant_events(
        self,
        *,
        organization_id: uuid.UUID,
        allowed_property_ids: frozenset[uuid.UUID] | None,
        after: uuid.UUID | None,
        limit: int,
    ) -> list[AuditEvent]:
        filters = [AuditEvent.organization_id == organization_id]
        if allowed_property_ids is not None:
            filters.append(
                AuditEvent.property_id.in_(allowed_property_ids)
                if allowed_property_ids
                else false()
            )
        statement = select(AuditEvent).where(*filters)
        if after is not None:
            cursor = (
                await self._session.execute(
                    select(AuditEvent.occurred_at, AuditEvent.id).where(
                        AuditEvent.id == after, *filters
                    )
                )
            ).one_or_none()
            if cursor is None:
                return []
            statement = statement.where(
                tuple_(AuditEvent.occurred_at, AuditEvent.id) < (cursor[0], cursor[1])
            )
        return list(
            (
                await self._session.scalars(
                    statement.order_by(AuditEvent.occurred_at.desc(), AuditEvent.id.desc()).limit(
                        limit
                    )
                )
            ).all()
        )


def _json(value: dict[str, object] | None) -> str | None:
    if value is None:
        return None
    import json

    return json.dumps(value, separators=(",", ":"), sort_keys=True)
