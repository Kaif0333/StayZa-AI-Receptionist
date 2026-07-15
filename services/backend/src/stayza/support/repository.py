from __future__ import annotations

import uuid
from dataclasses import dataclass
from datetime import datetime
from typing import cast

from sqlalchemy import select, text
from sqlalchemy.ext.asyncio import AsyncSession

from stayza.infrastructure.tenant_context import Audience, TenantContext, apply_tenant_context
from stayza.support.models import SupportAccessGrant, SupportGrantPermission
from stayza.tenancy.models import Permission
from stayza.tenancy.permissions import PermissionCode


@dataclass(frozen=True, slots=True)
class SupportGrantCandidate:
    organization_id: uuid.UUID
    property_id: uuid.UUID | None
    status: str
    starts_at: datetime
    expires_at: datetime


class SupportRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def apply_user_context(self, user_id: uuid.UUID, *, audience: str = "app") -> None:
        await apply_tenant_context(
            self._session,
            TenantContext(user_id=user_id, audience=cast(Audience, audience)),
        )

    async def apply_tenant_context(
        self,
        *,
        user_id: uuid.UUID,
        organization_id: uuid.UUID,
        property_id: uuid.UUID | None,
        audience: str,
        grant_id: uuid.UUID | None = None,
    ) -> None:
        await apply_tenant_context(
            self._session,
            TenantContext(
                user_id=user_id,
                organization_id=organization_id,
                property_id=property_id,
                audience=cast(Audience, audience),
                support_grant_id=grant_id,
            ),
        )

    async def is_support_identity(self, user_id: uuid.UUID) -> bool:
        return bool(
            await self._session.scalar(
                text("SELECT public.is_support_access_identity(:user_id)"),
                {"user_id": user_id},
            )
        )

    async def tenant_grant_organization_id(self, grant_id: uuid.UUID) -> uuid.UUID | None:
        return cast(
            uuid.UUID | None,
            await self._session.scalar(
                text("SELECT public.tenant_support_grant_organization_id(:grant_id)"),
                {"grant_id": grant_id},
            ),
        )

    async def candidate(
        self, *, grant_id: uuid.UUID, support_user_id: uuid.UUID
    ) -> SupportGrantCandidate | None:
        row = (
            await self._session.execute(
                text(
                    "SELECT organization_id, property_id, status, starts_at, expires_at "
                    "FROM public.support_grant_candidate_scope(:grant_id, :support_user_id)"
                ),
                {"grant_id": grant_id, "support_user_id": support_user_id},
            )
        ).one_or_none()
        return (
            None
            if row is None
            else SupportGrantCandidate(
                organization_id=row[0],
                property_id=row[1],
                status=row[2],
                starts_at=row[3],
                expires_at=row[4],
            )
        )

    async def grant(
        self,
        *,
        organization_id: uuid.UUID,
        grant_id: uuid.UUID,
        support_user_id: uuid.UUID | None = None,
        for_update: bool = False,
    ) -> SupportAccessGrant | None:
        statement = select(SupportAccessGrant).where(
            SupportAccessGrant.organization_id == organization_id,
            SupportAccessGrant.id == grant_id,
        )
        if support_user_id is not None:
            statement = statement.where(SupportAccessGrant.support_user_id == support_user_id)
        if for_update:
            statement = statement.with_for_update()
        return (await self._session.execute(statement)).scalar_one_or_none()

    async def by_idempotency(
        self, *, organization_id: uuid.UUID, idempotency_key_hash: bytes
    ) -> SupportAccessGrant | None:
        return (
            await self._session.execute(
                select(SupportAccessGrant).where(
                    SupportAccessGrant.organization_id == organization_id,
                    SupportAccessGrant.idempotency_key_hash == idempotency_key_hash,
                )
            )
        ).scalar_one_or_none()

    async def lock_idempotency_key(
        self, *, organization_id: uuid.UUID, idempotency_key_hash: bytes
    ) -> None:
        lock_key = f"{organization_id}:{idempotency_key_hash.hex()}"
        await self._session.execute(
            text("SELECT pg_advisory_xact_lock(hashtextextended(:lock_key, 0))"),
            {"lock_key": lock_key},
        )

    async def list_grants(
        self,
        *,
        organization_id: uuid.UUID,
        after: uuid.UUID | None,
        limit: int,
        allowed_property_ids: frozenset[uuid.UUID] | None,
    ) -> list[SupportAccessGrant]:
        statement = select(SupportAccessGrant).where(
            SupportAccessGrant.organization_id == organization_id
        )
        if allowed_property_ids is not None:
            statement = statement.where(SupportAccessGrant.property_id.in_(allowed_property_ids))
        if after is not None:
            statement = statement.where(SupportAccessGrant.id > after)
        return list(
            (
                await self._session.scalars(statement.order_by(SupportAccessGrant.id).limit(limit))
            ).all()
        )

    async def permission_codes(
        self, *, organization_id: uuid.UUID, grant_id: uuid.UUID
    ) -> frozenset[PermissionCode]:
        rows = (
            await self._session.execute(
                select(Permission.code)
                .select_from(SupportGrantPermission)
                .join(Permission, Permission.id == SupportGrantPermission.permission_id)
                .where(
                    SupportGrantPermission.organization_id == organization_id,
                    SupportGrantPermission.grant_id == grant_id,
                )
            )
        ).scalars()
        return frozenset(PermissionCode(code) for code in rows)

    async def permission_ids(
        self, codes: frozenset[PermissionCode]
    ) -> dict[PermissionCode, uuid.UUID]:
        rows = (
            await self._session.execute(
                select(Permission.code, Permission.id).where(
                    Permission.code.in_([code.value for code in codes])
                )
            )
        ).all()
        return {PermissionCode(code): permission_id for code, permission_id in rows}

    async def add_grant(
        self,
        grant: SupportAccessGrant,
        *,
        permissions: frozenset[PermissionCode],
    ) -> None:
        self._session.add(grant)
        await self._session.flush()
        ids = await self.permission_ids(permissions)
        if set(ids) != set(permissions):
            raise RuntimeError("Support permission catalog is incomplete")
        self._session.add_all(
            [
                SupportGrantPermission(
                    grant_id=grant.id,
                    permission_id=ids[permission],
                    organization_id=grant.organization_id,
                    property_id=grant.property_id,
                )
                for permission in sorted(permissions, key=str)
            ]
        )
        await self._session.flush()
