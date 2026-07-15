from __future__ import annotations

import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, Query, Request, status

from stayza.api.dependencies import DatabaseSessionDependency, SettingsDependency
from stayza.auth.router import CurrentPrincipalDependency
from stayza.properties.schemas import PropertyCreate, PropertyList, PropertyUpdate, PropertyView
from stayza.properties.service import PropertyService
from stayza.tenancy.router import request_audit_metadata

router = APIRouter(tags=["properties"])


def property_service(session: DatabaseSessionDependency) -> PropertyService:
    return PropertyService(session)


PropertyServiceDependency = Annotated[PropertyService, Depends(property_service)]


@router.get(
    "/organizations/{organization_id}/properties",
    response_model=PropertyList,
)
async def properties(
    organization_id: uuid.UUID,
    request: Request,
    settings: SettingsDependency,
    principal: CurrentPrincipalDependency,
    service: PropertyServiceDependency,
    cursor: Annotated[uuid.UUID | None, Query()] = None,
    limit: Annotated[int, Query(ge=1, le=50)] = 50,
) -> PropertyList:
    return await service.list_properties(
        principal,
        organization_id,
        cursor=cursor,
        limit=limit,
        metadata=request_audit_metadata(request, settings),
    )


@router.post(
    "/organizations/{organization_id}/properties",
    response_model=PropertyView,
    status_code=status.HTTP_201_CREATED,
)
async def create_property(
    organization_id: uuid.UUID,
    body: PropertyCreate,
    request: Request,
    settings: SettingsDependency,
    principal: CurrentPrincipalDependency,
    service: PropertyServiceDependency,
) -> PropertyView:
    return await service.create_property(
        principal,
        organization_id,
        body,
        request_audit_metadata(request, settings),
    )


@router.get("/properties/{property_id}", response_model=PropertyView)
async def property_record(
    property_id: uuid.UUID,
    request: Request,
    settings: SettingsDependency,
    principal: CurrentPrincipalDependency,
    service: PropertyServiceDependency,
) -> PropertyView:
    return await service.get_property(
        principal,
        property_id,
        request_audit_metadata(request, settings),
    )


@router.patch("/properties/{property_id}", response_model=PropertyView)
async def update_property(
    property_id: uuid.UUID,
    body: PropertyUpdate,
    request: Request,
    settings: SettingsDependency,
    principal: CurrentPrincipalDependency,
    service: PropertyServiceDependency,
) -> PropertyView:
    return await service.update_property(
        principal,
        property_id,
        body,
        request_audit_metadata(request, settings),
    )
