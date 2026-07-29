from __future__ import annotations

import base64
import hashlib
import hmac
import json
import os
import re
import secrets
import uuid
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

_ENVELOPE_VERSION = b"lead1"
_KEY_ID_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")


class LeadCipherError(ValueError):
    """Encrypted lead data could not be authenticated or decoded."""


@dataclass(frozen=True, slots=True)
class EncryptedLeadPayload:
    envelope: bytes
    key_id: str


def generate_lead_key_file(path: Path) -> None:
    """Create an ignored local AES/HMAC key without replacing existing material."""

    path.parent.mkdir(parents=True, exist_ok=True)
    encoded = base64.urlsafe_b64encode(secrets.token_bytes(32)).rstrip(b"=") + b"\n"
    try:
        descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError as error:
        if path.is_file():
            return
        raise ValueError("Unable to create local lead key material") from error
    except OSError as error:
        raise ValueError("Unable to create local lead key material") from error
    with os.fdopen(descriptor, "wb") as key_file:
        key_file.write(encoded)


def load_lead_key_file(path: Path, *, description: str) -> bytes:
    try:
        encoded = path.read_text(encoding="ascii").strip()
        padding = "=" * (-len(encoded) % 4)
        key = base64.urlsafe_b64decode(encoded + padding)
    except (OSError, UnicodeError, ValueError) as error:
        raise ValueError(f"Unable to load {description}") from error
    if len(key) != 32:
        raise ValueError(f"{description} must contain exactly 32 bytes")
    return key


class LeadCipher:
    def __init__(self, *, keys: dict[str, bytes], active_key_id: str) -> None:
        if active_key_id not in keys:
            raise ValueError("The active lead encryption key ID must be configured")
        for key_id, key in keys.items():
            if _KEY_ID_PATTERN.fullmatch(key_id) is None:
                raise ValueError("Lead encryption key IDs must use the approved format")
            if len(key) != 32:
                raise ValueError("Lead encryption keys must contain exactly 32 bytes")
        self._keys = dict(keys)
        self._active_key_id = active_key_id

    @classmethod
    def from_key_paths(cls, *, key_paths: dict[str, Path], active_key_id: str) -> LeadCipher:
        return cls(
            keys={
                key_id: load_lead_key_file(path, description=f"lead encryption key {key_id!r}")
                for key_id, path in key_paths.items()
            },
            active_key_id=active_key_id,
        )

    def encrypt(
        self,
        payload: Mapping[str, object],
        *,
        lead_id: uuid.UUID,
        lead_type: str,
    ) -> EncryptedLeadPayload:
        key_id = self._active_key_id
        nonce = secrets.token_bytes(12)
        plaintext = json.dumps(
            payload,
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
        ).encode("utf-8")
        ciphertext = AESGCM(self._keys[key_id]).encrypt(
            nonce,
            plaintext,
            self._associated_data(key_id, lead_id, lead_type),
        )
        encoded = base64.urlsafe_b64encode(nonce + ciphertext).rstrip(b"=")
        return EncryptedLeadPayload(
            envelope=b".".join((_ENVELOPE_VERSION, key_id.encode("ascii"), encoded)),
            key_id=key_id,
        )

    def decrypt(
        self,
        envelope: bytes,
        *,
        lead_id: uuid.UUID,
        lead_type: str,
    ) -> dict[str, object]:
        try:
            version, raw_key_id, encoded = envelope.split(b".", maxsplit=2)
            key_id = raw_key_id.decode("ascii")
            if version != _ENVELOPE_VERSION or _KEY_ID_PATTERN.fullmatch(key_id) is None:
                raise ValueError
            padding = b"=" * (-len(encoded) % 4)
            payload = base64.urlsafe_b64decode(encoded + padding)
            if len(payload) < 29:
                raise ValueError
            plaintext = AESGCM(self._keys[key_id]).decrypt(
                payload[:12],
                payload[12:],
                self._associated_data(key_id, lead_id, lead_type),
            )
            decoded = json.loads(plaintext.decode("utf-8"))
            if not isinstance(decoded, dict):
                raise ValueError
            return decoded
        except (InvalidTag, KeyError, UnicodeError, ValueError, json.JSONDecodeError) as error:
            raise LeadCipherError("Lead payload could not be authenticated") from error

    @staticmethod
    def _associated_data(key_id: str, lead_id: uuid.UUID, lead_type: str) -> bytes:
        if not lead_type.isascii() or not lead_type:
            raise ValueError("Lead type must be non-empty ASCII")
        return (
            b"stayza:business-lead:"
            + lead_id.bytes
            + b":"
            + key_id.encode("ascii")
            + b":"
            + lead_type.encode("ascii")
        )


class LeadLookupHasher:
    def __init__(self, key: bytes) -> None:
        if len(key) != 32:
            raise ValueError("Lead lookup HMAC key must contain exactly 32 bytes")
        self._key = key

    @classmethod
    def from_key_path(cls, path: Path) -> LeadLookupHasher:
        return cls(load_lead_key_file(path, description="lead lookup HMAC key"))

    def digest(self, purpose: str, value: str) -> bytes:
        if not purpose or not purpose.isascii() or not value:
            raise ValueError("Lead lookup input is invalid")
        message = f"{len(purpose)}!{purpose}!{len(value)}!{value}".encode()
        return hmac.new(self._key, message, hashlib.sha256).digest()
