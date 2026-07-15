from __future__ import annotations

import secrets
import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, Request, Response, status

from stayza.api.dependencies import (
    AuthNotifierDependency,
    AuthRateLimiterDependency,
    DatabaseSessionDependency,
    DummyPasswordHashDependency,
    JwtServiceDependency,
    PasswordManagerDependency,
    SettingsDependency,
)
from stayza.auth.cookies import clear_session_cookies, set_session_cookies
from stayza.auth.csrf import create_csrf_token, set_csrf_cookies
from stayza.auth.schemas import (
    AuthenticationCompleted,
    ForgotPasswordAccepted,
    ForgotPasswordRequest,
    LoginRequest,
    PasswordResetCompleted,
    RegistrationAccepted,
    RegistrationRequest,
    ResetPasswordRequest,
    SessionList,
    SessionView,
    VerificationCompleted,
    VerificationRequest,
)
from stayza.auth.service import (
    AuthenticatedPrincipal,
    AuthenticatedSession,
    AuthService,
    ClientContext,
)
from stayza.common.errors import AUTHENTICATION_REQUIRED, APIError

router = APIRouter(prefix="/auth", tags=["authentication"])


def auth_service(
    session: DatabaseSessionDependency,
    settings: SettingsDependency,
    password_manager: PasswordManagerDependency,
    notifier: AuthNotifierDependency,
    jwt_service: JwtServiceDependency,
    rate_limiter: AuthRateLimiterDependency,
    dummy_password_hash: DummyPasswordHashDependency,
) -> AuthService:
    return AuthService(
        session=session,
        settings=settings,
        password_manager=password_manager,
        notifier=notifier,
        jwt_service=jwt_service,
        rate_limiter=rate_limiter,
        dummy_password_hash=dummy_password_hash,
    )


AuthServiceDependency = Annotated[AuthService, Depends(auth_service)]


def client_context(request: Request) -> ClientContext:
    return ClientContext(
        ip_address=request.client.host if request.client is not None else "unknown-ip",
        user_agent=request.headers.get("user-agent"),
    )


async def current_app_principal(
    request: Request,
    settings: SettingsDependency,
    service: AuthServiceDependency,
) -> AuthenticatedPrincipal:
    access_token = request.cookies.get(settings.access_cookie_name)
    if access_token is None:
        raise APIError(AUTHENTICATION_REQUIRED)
    return await service.authenticate_access(access_token, audience="app")


CurrentPrincipalDependency = Annotated[AuthenticatedPrincipal, Depends(current_app_principal)]


def set_authenticated_cookies(
    response: Response,
    settings: SettingsDependency,
    authenticated: AuthenticatedSession,
) -> None:
    binding = str(authenticated.session.id)
    csrf_token = create_csrf_token(binding, settings.csrf_signing_key)
    set_session_cookies(
        response,
        settings,
        access_token=authenticated.access_token,
        refresh_token=authenticated.refresh_token,
        csrf_token=csrf_token,
        csrf_binding=binding,
    )


def set_anonymous_cookies(response: Response, settings: SettingsDependency) -> None:
    clear_session_cookies(response, settings)
    binding = secrets.token_urlsafe(32)
    csrf_token = create_csrf_token(binding, settings.csrf_signing_key)
    set_csrf_cookies(response, settings, binding, csrf_token)


@router.post(
    "/register",
    response_model=RegistrationAccepted,
    status_code=status.HTTP_202_ACCEPTED,
)
async def register(
    body: RegistrationRequest,
    request: Request,
    service: AuthServiceDependency,
) -> RegistrationAccepted:
    return await service.register(body, client_context(request))


@router.post("/verify", response_model=VerificationCompleted)
async def verify(
    body: VerificationRequest,
    request: Request,
    service: AuthServiceDependency,
) -> VerificationCompleted:
    return await service.verify(body.token, client_context(request))


@router.post("/login", response_model=AuthenticationCompleted)
async def login(
    body: LoginRequest,
    request: Request,
    response: Response,
    settings: SettingsDependency,
    service: AuthServiceDependency,
) -> AuthenticationCompleted:
    authenticated = await service.login(
        identifier=body.identifier,
        password=body.password,
        audience=body.audience,
        client=client_context(request),
    )
    set_authenticated_cookies(response, settings, authenticated)
    return AuthenticationCompleted()


@router.post("/refresh", response_model=AuthenticationCompleted)
async def refresh(
    request: Request,
    response: Response,
    settings: SettingsDependency,
    service: AuthServiceDependency,
) -> AuthenticationCompleted:
    authenticated = await service.refresh(
        request.cookies.get(settings.refresh_cookie_name, ""),
        client_context(request),
    )
    set_authenticated_cookies(response, settings, authenticated)
    return AuthenticationCompleted()


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
async def logout(
    request: Request,
    response: Response,
    settings: SettingsDependency,
    service: AuthServiceDependency,
) -> None:
    await service.logout(
        request.cookies.get(settings.refresh_cookie_name),
        client_context(request),
    )
    set_anonymous_cookies(response, settings)


@router.get("/session", response_model=SessionView)
async def current_session(
    principal: CurrentPrincipalDependency,
    service: AuthServiceDependency,
) -> SessionView:
    return await service.session_view(principal)


@router.get("/sessions", response_model=SessionList)
async def sessions(
    principal: CurrentPrincipalDependency,
    service: AuthServiceDependency,
) -> SessionList:
    return await service.list_sessions(principal)


@router.delete("/sessions/{session_id}", status_code=status.HTTP_204_NO_CONTENT)
async def revoke_session(
    session_id: uuid.UUID,
    request: Request,
    response: Response,
    settings: SettingsDependency,
    principal: CurrentPrincipalDependency,
    service: AuthServiceDependency,
) -> None:
    revoked_current = await service.revoke_own_session(
        principal,
        session_id,
        client_context(request),
    )
    if revoked_current:
        set_anonymous_cookies(response, settings)


@router.post(
    "/forgot-password",
    response_model=ForgotPasswordAccepted,
    status_code=status.HTTP_202_ACCEPTED,
)
async def forgot_password(
    body: ForgotPasswordRequest,
    request: Request,
    service: AuthServiceDependency,
) -> ForgotPasswordAccepted:
    return await service.forgot_password(body.identifier, client_context(request))


@router.post("/reset-password", response_model=PasswordResetCompleted)
async def reset_password(
    body: ResetPasswordRequest,
    request: Request,
    response: Response,
    settings: SettingsDependency,
    service: AuthServiceDependency,
) -> PasswordResetCompleted:
    completed = await service.reset_password(
        body.token,
        body.password,
        client_context(request),
    )
    set_anonymous_cookies(response, settings)
    return completed
