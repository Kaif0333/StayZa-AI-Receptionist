from __future__ import annotations

import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, Query, Request

from stayza.api.dependencies import DatabaseSessionDependency, SettingsDependency
from stayza.audit.schemas import AuditEventList
from stayza.audit.service import AuditService
from stayza.auth.router import CurrentPrincipalDependency
from stayza.tenancy.router import request_audit_metadata

router = APIRouter(tags=["audit"])


def audit_service(session: DatabaseSessionDependency) -> AuditService:
    return AuditService(session)


AuditServiceDependency = Annotated[AuditService, Depends(audit_service)]


@router.get("/organizations/{organization_id}/audit-events", response_model=AuditEventList)
async def audit_events(
    organization_id: uuid.UUID,
    request: Request,
    settings: SettingsDependency,
    principal: CurrentPrincipalDependency,
    service: AuditServiceDependency,
    cursor: Annotated[uuid.UUID | None, Query()] = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 50,
) -> AuditEventList:
    return await service.list_events(
        principal,
        organization_id,
        cursor=cursor,
        limit=limit,
        metadata=request_audit_metadata(request, settings),
    )
