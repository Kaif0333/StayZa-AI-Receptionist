from __future__ import annotations

import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from stayza.audit.repository import AuditRepository
from stayza.audit.schemas import AuditEventList, AuditEventView
from stayza.auth.service import AuthenticatedPrincipal
from stayza.common.errors import RESOURCE_NOT_FOUND, APIError
from stayza.tenancy.permissions import PermissionCode
from stayza.tenancy.repository import AuditMetadata
from stayza.tenancy.service import TenantAuthorizer


class AuditService:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session
        self._repository = AuditRepository(session)
        self._authorizer = TenantAuthorizer(session)

    async def list_events(
        self,
        principal: AuthenticatedPrincipal,
        organization_id: uuid.UUID,
        *,
        cursor: uuid.UUID | None,
        limit: int,
        metadata: AuditMetadata,
    ) -> AuditEventList:
        async with self._session.begin():
            decision = await self._authorizer.organization_access(
                principal=principal,
                organization_id=organization_id,
                required_permission=PermissionCode.AUDIT_VIEW,
                allow_property_scoped_permission=True,
                metadata=metadata,
                resource_type="audit_event",
            )
            if decision.error is not None or decision.access is None:
                raise APIError(decision.error or RESOURCE_NOT_FOUND)
            resolution = decision.access.permissions
            allowed = (
                None
                if resolution.is_organization_wide(PermissionCode.AUDIT_VIEW)
                else resolution.property_ids_for(PermissionCode.AUDIT_VIEW)
            )
            rows = await self._repository.list_tenant_events(
                organization_id=organization_id,
                allowed_property_ids=allowed,
                after=cursor,
                limit=limit + 1,
            )
            visible = rows[:limit]
            return AuditEventList(
                items=[AuditEventView.model_validate(row) for row in visible],
                next_cursor=visible[-1].id if len(rows) > limit and visible else None,
            )
