from __future__ import annotations

import base64
import hashlib
import hmac
import unicodedata
from collections.abc import Iterable

from pwdlib import PasswordHash
from pwdlib.exceptions import UnknownHashError
from pwdlib.hashers.argon2 import Argon2Hasher

MINIMUM_PASSWORD_LENGTH = 15
MAXIMUM_PASSWORD_LENGTH = 128
_BLOCKLIST = frozenset(
    {
        "123456789012345",
        "adminadminadmin",
        "correcthorsebatterystaple",
        "letmeinletmeinletmein",
        "passwordpassword",
        "password123456",
        "qwertyqwertyqwerty",
        "stayzastayzastayza",
        "welcome123456789",
    }
)


class PasswordPolicyError(ValueError):
    def __init__(self, code: str, public_message: str) -> None:
        super().__init__(public_message)
        self.code = code
        self.public_message = public_message


def normalize_password(password: str) -> str:
    return unicodedata.normalize("NFC", password)


def _comparison_value(value: str) -> str:
    return unicodedata.normalize("NFC", value).casefold().strip()


def validate_password(password: str, *, context_values: Iterable[str] = ()) -> str:
    normalized = normalize_password(password)
    if len(normalized) < MINIMUM_PASSWORD_LENGTH:
        raise PasswordPolicyError(
            "PASSWORD_TOO_SHORT",
            f"Use at least {MINIMUM_PASSWORD_LENGTH} characters.",
        )
    if len(normalized) > MAXIMUM_PASSWORD_LENGTH:
        raise PasswordPolicyError(
            "PASSWORD_TOO_LONG",
            f"Use no more than {MAXIMUM_PASSWORD_LENGTH} characters.",
        )
    if any(unicodedata.category(character) == "Cc" for character in normalized):
        raise PasswordPolicyError(
            "PASSWORD_INVALID",
            "Use a password without control characters.",
        )

    comparison = _comparison_value(normalized)
    contextual_blocklist = {
        _comparison_value(value) for value in context_values if _comparison_value(value)
    }
    if comparison in _BLOCKLIST or comparison in contextual_blocklist:
        raise PasswordPolicyError(
            "PASSWORD_BLOCKLISTED",
            "Choose a different password that is not commonly used or tied to this account.",
        )
    return normalized


class PasswordManager:
    def __init__(
        self,
        pepper: str,
        *,
        password_hash: PasswordHash | None = None,
    ) -> None:
        if len(pepper.encode("utf-8")) < 32:
            raise ValueError("Password pepper must contain at least 32 bytes")
        self._pepper = pepper.encode("utf-8")
        self._password_hash = password_hash or PasswordHash(
            [Argon2Hasher(memory_cost=19456, time_cost=2, parallelism=1)]
        )

    def _peppered(self, password: str) -> bytes:
        digest = hmac.new(
            self._pepper,
            normalize_password(password).encode("utf-8"),
            hashlib.sha256,
        ).digest()
        return base64.urlsafe_b64encode(digest)

    def hash(self, password: str) -> str:
        return self._password_hash.hash(self._peppered(password))

    def verify_and_update(self, password: str, password_hash: str) -> tuple[bool, str | None]:
        try:
            return self._password_hash.verify_and_update(
                self._peppered(password),
                password_hash,
            )
        except (UnknownHashError, ValueError):
            return False, None
