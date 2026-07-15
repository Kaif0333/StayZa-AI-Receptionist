from __future__ import annotations

import hashlib
import hmac
import re
import secrets
import uuid

_TOKEN_PATTERN = re.compile(r"^v1\.([0-9a-f]{32})\.([A-Za-z0-9_-]{43})$")
_PASSWORD_RESET_PATTERN = re.compile(r"^p1\.([0-9a-f]{32})\.([A-Za-z0-9_-]{43})$")
_MEMBERSHIP_INVITATION_PATTERN = re.compile(r"^i1\.([0-9a-f]{32})\.([A-Za-z0-9_-]{43})$")


def create_verification_token(organization_id: uuid.UUID) -> str:
    return f"v1.{organization_id.hex}.{secrets.token_urlsafe(32)}"


def verification_token_organization(token: str) -> uuid.UUID | None:
    if len(token) > 128:
        return None
    matched = _TOKEN_PATTERN.fullmatch(token)
    if matched is None:
        return None
    try:
        return uuid.UUID(hex=matched.group(1))
    except ValueError:
        return None


def create_password_reset_token(user_id: uuid.UUID) -> str:
    return f"p1.{user_id.hex}.{secrets.token_urlsafe(32)}"


def password_reset_token_user(token: str) -> uuid.UUID | None:
    if len(token) > 128:
        return None
    matched = _PASSWORD_RESET_PATTERN.fullmatch(token)
    if matched is None:
        return None
    try:
        return uuid.UUID(hex=matched.group(1))
    except ValueError:
        return None


def create_membership_invitation_token(organization_id: uuid.UUID) -> str:
    return f"i1.{organization_id.hex}.{secrets.token_urlsafe(32)}"


def membership_invitation_token_organization(token: str) -> uuid.UUID | None:
    if len(token) > 128:
        return None
    matched = _MEMBERSHIP_INVITATION_PATTERN.fullmatch(token)
    if matched is None:
        return None
    try:
        return uuid.UUID(hex=matched.group(1))
    except ValueError:
        return None


def hash_token(token: str, purpose: str, pepper: str) -> bytes:
    if len(pepper.encode("utf-8")) < 32:
        raise ValueError("Token pepper must contain at least 32 bytes")
    if not purpose or len(purpose) > 64 or len(token) > 512:
        raise ValueError("Token hashing input is invalid")
    message = f"{len(purpose)}!{purpose}!{len(token)}!{token}".encode()
    return hmac.new(pepper.encode("utf-8"), message, hashlib.sha256).digest()
