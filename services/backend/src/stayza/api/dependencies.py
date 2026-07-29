from __future__ import annotations

from collections.abc import AsyncIterator
from dataclasses import dataclass
from typing import Annotated, cast

from fastapi import Depends, Request
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from stayza.auth.csrf import browser_source_is_allowed
from stayza.auth.jwt import JwtService
from stayza.auth.mfa import MfaCipher, RedisMfaChallengeStore
from stayza.auth.notifier import AuthNotifier
from stayza.auth.passwords import PasswordManager
from stayza.auth.rate_limit import RedisAuthRateLimiter
from stayza.auth.verification_delivery import (
    VerificationDeliveryCipher,
    VerificationDeliveryProcessor,
)
from stayza.auth.verification_resend import VerificationResendCommandCipher
from stayza.common.errors import CSRF_INVALID, APIError
from stayza.common.request_context import request_id_from_scope, trace_id_from_scope
from stayza.config import Settings


@dataclass(frozen=True, slots=True)
class RequestIdentifiers:
    request_id: str
    trace_id: str


def active_settings(request: Request) -> Settings:
    return cast(Settings, request.app.state.settings)


def request_identifiers(request: Request) -> RequestIdentifiers:
    return RequestIdentifiers(
        request_id=request_id_from_scope(request.scope),
        trace_id=trace_id_from_scope(request.scope),
    )


async def database_session(request: Request) -> AsyncIterator[AsyncSession]:
    factory = cast(async_sessionmaker[AsyncSession], request.app.state.database_session_factory)
    async with factory() as session:
        yield session


def active_password_manager(request: Request) -> PasswordManager:
    return cast(PasswordManager, request.app.state.password_manager)


def active_auth_notifier(request: Request) -> AuthNotifier:
    return cast(AuthNotifier, request.app.state.auth_notifier)


def active_jwt_service(request: Request) -> JwtService:
    return cast(JwtService, request.app.state.jwt_service)


def active_auth_rate_limiter(request: Request) -> RedisAuthRateLimiter:
    return cast(RedisAuthRateLimiter, request.app.state.auth_rate_limiter)


def active_verification_delivery_cipher(request: Request) -> VerificationDeliveryCipher:
    return cast(
        VerificationDeliveryCipher,
        request.app.state.verification_delivery_cipher,
    )


def active_verification_delivery_processor(request: Request) -> VerificationDeliveryProcessor:
    return cast(
        VerificationDeliveryProcessor,
        request.app.state.verification_delivery_processor,
    )


def active_verification_resend_command_cipher(
    request: Request,
) -> VerificationResendCommandCipher:
    return cast(
        VerificationResendCommandCipher,
        request.app.state.verification_resend_command_cipher,
    )


def active_mfa_cipher(request: Request) -> MfaCipher:
    return cast(MfaCipher, request.app.state.mfa_cipher)


def active_mfa_challenges(request: Request) -> RedisMfaChallengeStore:
    return cast(RedisMfaChallengeStore, request.app.state.mfa_challenges)


def active_dummy_password_hash(request: Request) -> str:
    return cast(str, request.app.state.dummy_password_hash)


def require_allowed_browser_source(
    request: Request,
    settings: Annotated[Settings, Depends(active_settings)],
) -> None:
    if not browser_source_is_allowed(request.headers, settings):
        raise APIError(CSRF_INVALID)


SettingsDependency = Annotated[Settings, Depends(active_settings)]
BrowserSourceDependency = Annotated[None, Depends(require_allowed_browser_source)]
DatabaseSessionDependency = Annotated[AsyncSession, Depends(database_session)]
PasswordManagerDependency = Annotated[PasswordManager, Depends(active_password_manager)]
AuthNotifierDependency = Annotated[AuthNotifier, Depends(active_auth_notifier)]
JwtServiceDependency = Annotated[JwtService, Depends(active_jwt_service)]
AuthRateLimiterDependency = Annotated[RedisAuthRateLimiter, Depends(active_auth_rate_limiter)]
VerificationDeliveryCipherDependency = Annotated[
    VerificationDeliveryCipher,
    Depends(active_verification_delivery_cipher),
]
VerificationDeliveryProcessorDependency = Annotated[
    VerificationDeliveryProcessor,
    Depends(active_verification_delivery_processor),
]
VerificationResendCommandCipherDependency = Annotated[
    VerificationResendCommandCipher,
    Depends(active_verification_resend_command_cipher),
]
MfaCipherDependency = Annotated[MfaCipher, Depends(active_mfa_cipher)]
MfaChallengesDependency = Annotated[RedisMfaChallengeStore, Depends(active_mfa_challenges)]
DummyPasswordHashDependency = Annotated[str, Depends(active_dummy_password_hash)]
