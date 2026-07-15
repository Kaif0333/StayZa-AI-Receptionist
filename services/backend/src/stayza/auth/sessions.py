from __future__ import annotations

import re
import secrets
import uuid

from stayza.auth.tokens import hash_token

REFRESH_TOKEN_PURPOSE = "session-refresh"  # noqa: S105
_REFRESH_TOKEN_PATTERN = re.compile(r"^r1\.([0-9a-f]{32})\.([A-Za-z0-9_-]{43})$")


def create_refresh_token(session_id: uuid.UUID) -> str:
    return f"r1.{session_id.hex}.{secrets.token_urlsafe(32)}"


def refresh_token_session_id(token: str) -> uuid.UUID | None:
    if len(token) > 128:
        return None
    matched = _REFRESH_TOKEN_PATTERN.fullmatch(token)
    if matched is None:
        return None
    try:
        return uuid.UUID(hex=matched.group(1))
    except ValueError:
        return None


def hash_refresh_token(token: str, pepper: str) -> bytes:
    return hash_token(token, REFRESH_TOKEN_PURPOSE, pepper)
