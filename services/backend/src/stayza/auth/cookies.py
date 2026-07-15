from __future__ import annotations

from starlette.responses import Response

from stayza.auth.csrf import set_csrf_cookies
from stayza.config import Settings


def set_session_cookies(
    response: Response,
    settings: Settings,
    *,
    access_token: str,
    refresh_token: str,
    csrf_token: str,
    csrf_binding: str,
) -> None:
    response.set_cookie(
        settings.access_cookie_name,
        access_token,
        max_age=settings.access_token_ttl_seconds,
        path="/",
        secure=settings.secure_cookies,
        httponly=True,
        samesite="lax",
    )
    response.set_cookie(
        settings.refresh_cookie_name,
        refresh_token,
        max_age=settings.refresh_absolute_ttl_seconds,
        path="/",
        secure=settings.secure_cookies,
        httponly=True,
        samesite="lax",
    )
    set_csrf_cookies(response, settings, csrf_binding, csrf_token)


def clear_session_cookies(response: Response, settings: Settings) -> None:
    for cookie_name in (settings.access_cookie_name, settings.refresh_cookie_name):
        response.delete_cookie(
            cookie_name,
            path="/",
            secure=settings.secure_cookies,
            httponly=True,
            samesite="lax",
        )


def set_mfa_challenge_cookie(response: Response, settings: Settings, token: str) -> None:
    response.set_cookie(
        settings.mfa_challenge_cookie_name,
        token,
        max_age=settings.mfa_challenge_ttl_seconds,
        path="/",
        secure=settings.secure_cookies,
        httponly=True,
        samesite="lax",
    )


def clear_mfa_challenge_cookie(response: Response, settings: Settings) -> None:
    response.delete_cookie(
        settings.mfa_challenge_cookie_name,
        path="/",
        secure=settings.secure_cookies,
        httponly=True,
        samesite="lax",
    )
