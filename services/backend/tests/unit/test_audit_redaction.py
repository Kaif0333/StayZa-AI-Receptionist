from __future__ import annotations

from stayza.audit.redaction import REDACTED, redact_audit_state


def test_audit_redaction_recurses_through_sensitive_keys_and_values() -> None:
    source = {
        "safe": "property.updated",
        "password": "Do not retain this",
        "nested": {
            "email": "guest@example.com",
            "items": [
                {"token": "v1.0123456789abcdef0123456789abcdef.secret"},
                "Call +919876543210 when ready",
            ],
        },
    }

    redacted = redact_audit_state(source)

    assert redacted == {
        "safe": "property.updated",
        "password": REDACTED,
        "nested": {
            "email": REDACTED,
            "items": [{"token": REDACTED}, REDACTED],
        },
    }
    assert source["password"] == "Do not retain this"


def test_audit_redaction_bounds_depth_collection_size_and_text() -> None:
    redacted = redact_audit_state(
        {
            "deep": {"a": {"b": {"c": {"d": {"e": "too deep"}}}}},
            "many": list(range(100)),
            "long": "x" * 2_000,
        }
    )

    assert redacted is not None
    assert len(str(redacted)) < 4_000


def test_audit_redaction_catches_camel_case_and_suffixed_sensitive_keys() -> None:
    redacted = redact_audit_state(
        {
            "accessToken": "opaque value",
            "passwordHash": "hash value",
            "guestEmailAddress": "guest@example.com",
            "safe_status": "active",
        }
    )

    assert redacted == {
        "accessToken": REDACTED,
        "passwordHash": REDACTED,
        "guestEmailAddress": REDACTED,
        "safe_status": "active",
    }
