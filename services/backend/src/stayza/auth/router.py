from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends, status

from stayza.api.dependencies import (
    AuthNotifierDependency,
    DatabaseSessionDependency,
    PasswordManagerDependency,
    SettingsDependency,
)
from stayza.auth.schemas import (
    RegistrationAccepted,
    RegistrationRequest,
    VerificationCompleted,
    VerificationRequest,
)
from stayza.auth.service import AuthService

router = APIRouter(prefix="/auth", tags=["authentication"])


def auth_service(
    session: DatabaseSessionDependency,
    settings: SettingsDependency,
    password_manager: PasswordManagerDependency,
    notifier: AuthNotifierDependency,
) -> AuthService:
    return AuthService(
        session=session,
        settings=settings,
        password_manager=password_manager,
        notifier=notifier,
    )


AuthServiceDependency = Annotated[AuthService, Depends(auth_service)]


@router.post(
    "/register",
    response_model=RegistrationAccepted,
    status_code=status.HTTP_202_ACCEPTED,
)
async def register(
    request: RegistrationRequest,
    service: AuthServiceDependency,
) -> RegistrationAccepted:
    return await service.register(request)


@router.post("/verify", response_model=VerificationCompleted)
async def verify(
    request: VerificationRequest,
    service: AuthServiceDependency,
) -> VerificationCompleted:
    return await service.verify(request.token)
