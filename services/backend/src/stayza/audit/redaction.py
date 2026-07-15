from __future__ import annotations

import re
from collections.abc import Mapping, Sequence

REDACTED = "[REDACTED]"
TRUNCATED = "[TRUNCATED]"

_SENSITIVE_KEY_PARTS = frozenset(
    {
        "aadhaar",
        "address",
        "authorization",
        "contact",
        "cookie",
        "credential",
        "document",
        "email",
        "identity",
        "mfa",
        "name",
        "otp",
        "password",
        "payment",
        "phone",
        "recording",
        "recovery",
        "secret",
        "token",
        "transcript",
    }
)
_EMAIL = re.compile(r"(?i)\b[^\s@]+@[^\s@]+\.[^\s@]+\b")
_PHONE = re.compile(r"(?<!\d)\+?[1-9]\d{7,14}(?!\d)")
_TOKEN = re.compile(r"(?i)\b(?:bearer\s+)?[a-z][a-z0-9_-]*\.[a-z0-9_-]{12,}\b")
_MAX_DEPTH = 5
_MAX_ITEMS = 40
_MAX_TEXT = 512


def redact_audit_state(value: Mapping[str, object] | None) -> dict[str, object] | None:
    if value is None:
        return None
    redacted = _redact(value, depth=0)
    return redacted if isinstance(redacted, dict) else {"value": redacted}


def _redact(value: object, *, depth: int) -> object:
    if depth >= _MAX_DEPTH:
        return TRUNCATED
    if isinstance(value, Mapping):
        result: dict[str, object] = {}
        for index, (raw_key, item) in enumerate(value.items()):
            if index >= _MAX_ITEMS:
                result[TRUNCATED] = True
                break
            key = str(raw_key)[:80]
            normalized = re.sub(r"[^a-z0-9]+", "_", key.lower())
            compact = normalized.replace("_", "")
            if any(part in compact for part in _SENSITIVE_KEY_PARTS):
                result[key] = REDACTED
            else:
                result[key] = _redact(item, depth=depth + 1)
        return result
    if isinstance(value, Sequence) and not isinstance(value, (str, bytes, bytearray)):
        items = list(value)
        sequence_result = [_redact(item, depth=depth + 1) for item in items[:_MAX_ITEMS]]
        if len(items) > _MAX_ITEMS:
            sequence_result.append(TRUNCATED)
        return sequence_result
    if isinstance(value, str):
        if _EMAIL.search(value) or _PHONE.search(value) or _TOKEN.search(value):
            return REDACTED
        return value if len(value) <= _MAX_TEXT else f"{value[:_MAX_TEXT]}{TRUNCATED}"
    if value is None or isinstance(value, (bool, int, float)):
        return value
    return REDACTED
