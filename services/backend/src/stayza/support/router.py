from __future__ import annotations

import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, Header, Query, Request, Response, status

from stayza.api.dependencies import DatabaseSessionDependency, SettingsDependency
from stayza.auth.router import CurrentPrincipalDependency
from stayza.support.schemas import SupportGrantCreate, SupportGrantList, SupportGrantView
from stayza.support.service import SupportService
from stayza.tenancy.router import request_audit_metadata

router = APIRouter(tags=["support-access"])


def support_service(
    session: DatabaseSessionDependency,
    settings: SettingsDependency,
) -> SupportService:
    return SupportService(session, settings)


SupportServiceDependency = Annotated[SupportService, Depends(support_service)]


@router.get(
    "/organizations/{organization_id}/support-grants",
    response_model=SupportGrantList,
)
async def support_grants(
    organization_id: uuid.UUID,
    request: Request,
    settings: SettingsDependency,
    principal: CurrentPrincipalDependency,
    service: SupportServiceDependency,
    cursor: Annotated[uuid.UUID | None, Query()] = None,
    limit: Annotated[int, Query(ge=1, le=50)] = 50,
) -> SupportGrantList:
    return await service.list_grants(
        principal,
        organization_id,
        cursor=cursor,
        limit=limit,
        metadata=request_audit_metadata(request, settings),
    )


@router.post(
    "/organizations/{organization_id}/support-grants",
    response_model=SupportGrantView,
    status_code=status.HTTP_201_CREATED,
)
async def create_support_grant(
    organization_id: uuid.UUID,
    body: SupportGrantCreate,
    request: Request,
    response: Response,
    settings: SettingsDependency,
    principal: CurrentPrincipalDependency,
    service: SupportServiceDependency,
    idempotency_key: Annotated[str, Header(alias="Idempotency-Key")],
) -> SupportGrantView:
    result = await service.create_grant(
        principal,
        organization_id,
        body,
        idempotency_key=idempotency_key,
        metadata=request_audit_metadata(request, settings),
    )
    response.status_code = status.HTTP_201_CREATED if result.created else status.HTTP_200_OK
    return result.grant


@router.delete("/support-grants/{grant_id}", response_model=SupportGrantView)
async def revoke_support_grant(
    grant_id: uuid.UUID,
    request: Request,
    settings: SettingsDependency,
    principal: CurrentPrincipalDependency,
    service: SupportServiceDependency,
    version: Annotated[int, Query(ge=1)],
    reason: Annotated[str, Query(min_length=3, max_length=500)],
) -> SupportGrantView:
    return await service.revoke_grant(
        principal,
        grant_id,
        version=version,
        reason=reason,
        metadata=request_audit_metadata(request, settings),
    )
