from __future__ import annotations

import uuid
from datetime import UTC, datetime

from sqlalchemy.ext.asyncio import AsyncSession

from stayza.auth.service import AuthenticatedPrincipal
from stayza.common.errors import (
    PERMISSION_DENIED,
    RESOURCE_NOT_FOUND,
    VERSION_CONFLICT,
    APIError,
    ErrorSpec,
)
from stayza.properties.models import Property
from stayza.properties.repository import PropertyRepository
from stayza.properties.schemas import PropertyCreate, PropertyList, PropertyUpdate, PropertyView
from stayza.tenancy.permissions import PermissionCode
from stayza.tenancy.repository import AuditMetadata, TenancyRepository
from stayza.tenancy.service import TenantAuthorizer


class PropertyService:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session
        self._repository = PropertyRepository(session)
        self._tenancy_repository = TenancyRepository(session)
        self._authorizer = TenantAuthorizer(session)

    async def list_properties(
        self,
        principal: AuthenticatedPrincipal,
        organization_id: uuid.UUID,
        *,
        cursor: uuid.UUID | None,
        limit: int,
        metadata: AuditMetadata,
    ) -> PropertyList:
        result: PropertyList | None = None
        error: ErrorSpec | None = None
        async with self._session.begin():
            decision = await self._authorizer.organization_access(
                principal=principal,
                organization_id=organization_id,
                required_permission=PermissionCode.ORGANIZATION_VIEW,
                allow_property_scoped_permission=True,
                metadata=metadata,
            )
            if decision.error is not None or decision.access is None:
                error = decision.error or RESOURCE_NOT_FOUND
            else:
                resolution = decision.access.permissions
                allowed = (
                    None
                    if resolution.is_organization_wide(PermissionCode.PROPERTY_VIEW)
                    else resolution.property_ids_for(PermissionCode.PROPERTY_VIEW)
                )
                records = await self._repository.properties(
                    organization_id=organization_id,
                    after=cursor,
                    limit=limit + 1,
                    allowed_property_ids=allowed,
                )
                visible = records[:limit]
                result = PropertyList(
                    items=[self._view(record) for record in visible],
                    next_cursor=(visible[-1].id if len(records) > limit else None),
                )
        if error is not None or result is None:
            raise APIError(error or RESOURCE_NOT_FOUND)
        return result

    async def create_property(
        self,
        principal: AuthenticatedPrincipal,
        organization_id: uuid.UUID,
        request: PropertyCreate,
        metadata: AuditMetadata,
    ) -> PropertyView:
        result: Property | None = None
        error: ErrorSpec | None = None
        async with self._session.begin():
            decision = await self._authorizer.organization_access(
                principal=principal,
                organization_id=organization_id,
                required_permission=PermissionCode.PROPERTY_CREATE,
                allow_property_scoped_permission=False,
                metadata=metadata,
            )
            if decision.error is not None or decision.access is None:
                error = decision.error or PERMISSION_DENIED
            else:
                result = await self._repository.add(
                    Property(
                        id=uuid.uuid4(),
                        organization_id=organization_id,
                        code=request.code,
                        name=request.name,
                        timezone=request.timezone,
                        currency=request.currency,
                        address=request.address,
                        contact=request.contact,
                        status="active",
                    )
                )
                await self._tenancy_repository.append_audit_event(
                    organization_id=organization_id,
                    property_id=result.id,
                    actor_id=principal.user.id,
                    actor_type="user",
                    action="property.created",
                    resource_type="property",
                    resource_id=result.id,
                    outcome="success",
                    reason_code=None,
                    metadata=metadata,
                    after_state={
                        "code": result.code,
                        "name": result.name,
                        "status": result.status,
                        "timezone": result.timezone,
                        "currency": result.currency,
                    },
                )
        if error is not None or result is None:
            raise APIError(error or RESOURCE_NOT_FOUND)
        return self._view(result)

    async def get_property(
        self,
        principal: AuthenticatedPrincipal,
        property_id: uuid.UUID,
        metadata: AuditMetadata,
    ) -> PropertyView:
        result: Property | None = None
        error: ErrorSpec | None = None
        async with self._session.begin():
            decision = await self._authorizer.property_access(
                principal=principal,
                property_id=property_id,
                required_permission=PermissionCode.PROPERTY_VIEW,
                metadata=metadata,
            )
            if decision.error is not None or decision.access is None:
                error = decision.error or RESOURCE_NOT_FOUND
            else:
                result = decision.access.property
        if error is not None or result is None:
            raise APIError(error or RESOURCE_NOT_FOUND)
        return self._view(result)

    async def update_property(
        self,
        principal: AuthenticatedPrincipal,
        property_id: uuid.UUID,
        request: PropertyUpdate,
        metadata: AuditMetadata,
    ) -> PropertyView:
        result: Property | None = None
        error: ErrorSpec | None = None
        async with self._session.begin():
            decision = await self._authorizer.property_access(
                principal=principal,
                property_id=property_id,
                required_permission=PermissionCode.PROPERTY_EDIT,
                metadata=metadata,
            )
            if decision.error is not None or decision.access is None:
                error = decision.error or RESOURCE_NOT_FOUND
            else:
                organization_id = decision.access.organization.id
                changes = request.model_dump(exclude={"version"}, exclude_none=True)
                safe_fields = {"name", "status", "timezone", "currency"}
                before = {
                    key: getattr(decision.access.property, key)
                    for key in changes
                    if key in safe_fields and decision.access.property is not None
                }
                result = await self._repository.update_property(
                    organization_id=organization_id,
                    property_id=property_id,
                    expected_version=request.version,
                    changes=changes,
                    now=datetime.now(UTC),
                )
                if result is None:
                    await self._tenancy_repository.append_audit_event(
                        organization_id=organization_id,
                        property_id=property_id,
                        actor_id=principal.user.id,
                        actor_type="user",
                        action="property.updated",
                        resource_type="property",
                        resource_id=property_id,
                        outcome="denied",
                        reason_code="version_conflict",
                        metadata=metadata,
                    )
                    error = VERSION_CONFLICT
                else:
                    await self._tenancy_repository.append_audit_event(
                        organization_id=organization_id,
                        property_id=property_id,
                        actor_id=principal.user.id,
                        actor_type="user",
                        action="property.updated",
                        resource_type="property",
                        resource_id=property_id,
                        outcome="success",
                        reason_code=None,
                        metadata=metadata,
                        before_state=before,
                        after_state={
                            key: getattr(result, key) for key in changes if key in safe_fields
                        },
                    )
        if error is not None or result is None:
            raise APIError(error or RESOURCE_NOT_FOUND)
        return self._view(result)

    @staticmethod
    def _view(record: Property) -> PropertyView:
        return PropertyView(
            id=record.id,
            organization_id=record.organization_id,
            code=record.code,
            name=record.name,
            status=record.status,
            timezone=record.timezone,
            currency=record.currency,
            address=record.address,
            contact=record.contact,
            version=record.version,
            created_at=record.created_at,
            updated_at=record.updated_at,
        )
