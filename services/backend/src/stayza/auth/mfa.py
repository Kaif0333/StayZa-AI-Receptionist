from __future__ import annotations

import base64
import hashlib
import hmac
import os
import re
import secrets
import uuid
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Literal, cast

import pyotp
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from redis.asyncio import Redis
from redis.exceptions import RedisError

from stayza.auth.jwt import Audience

_ENVELOPE_VERSION = b"mfa1"
_KEY_ID_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")
_RECOVERY_ALPHABET_PATTERN = re.compile(r"^[A-Z2-7]{20,64}$")
_CHALLENGE_PREFIX = "mc1."
_CHALLENGE_TOKEN_BYTES = 32
_TOTP_INTERVAL_SECONDS = 30
_TOTP_WINDOW_STEPS = 1

_CONSUME_CHALLENGE_SCRIPT = """
if redis.call('exists', KEYS[1]) == 0 then
  return 0
end
if redis.call('hget', KEYS[1], 'user_id') ~= ARGV[1]
   or redis.call('hget', KEYS[1], 'audience') ~= ARGV[2]
   or redis.call('hget', KEYS[1], 'ip') ~= ARGV[3]
   or redis.call('hget', KEYS[1], 'user_agent') ~= ARGV[4] then
  return 0
end
redis.call('del', KEYS[1])
return 1
"""

_RECORD_CHALLENGE_FAILURE_SCRIPT = """
if redis.call('exists', KEYS[1]) == 0 then
  return 0
end
local failures = redis.call('hincrby', KEYS[1], 'failures', 1)
if failures >= tonumber(ARGV[1]) then
  redis.call('del', KEYS[1])
  return 0
end
return tonumber(ARGV[1]) - failures
"""


class MfaSecretError(ValueError):
    """Raised when encrypted MFA material cannot be authenticated or decoded."""


class MfaChallengeUnavailable(RuntimeError):
    """Raised when the mandatory server-side challenge store is unavailable."""


class MfaCipher:
    def __init__(self, *, keys: dict[str, bytes], active_key_id: str) -> None:
        if active_key_id not in keys:
            raise ValueError("The active MFA encryption key ID must be configured")
        for key_id, key in keys.items():
            if _KEY_ID_PATTERN.fullmatch(key_id) is None:
                raise ValueError("MFA encryption key IDs must use the approved format")
            if len(key) != 32:
                raise ValueError("MFA encryption keys must contain exactly 32 bytes")
        self._keys = dict(keys)
        self._active_key_id = active_key_id

    @classmethod
    def from_key_paths(
        cls,
        *,
        key_paths: dict[str, Path],
        active_key_id: str,
    ) -> MfaCipher:
        keys: dict[str, bytes] = {}
        for key_id, path in key_paths.items():
            try:
                encoded = path.read_text(encoding="ascii").strip()
                padding = "=" * (-len(encoded) % 4)
                key = base64.urlsafe_b64decode(encoded + padding)
            except (OSError, UnicodeError, ValueError) as error:
                raise ValueError(f"Unable to load MFA encryption key ID {key_id!r}") from error
            keys[key_id] = key
        return cls(keys=keys, active_key_id=active_key_id)

    def encrypt(self, secret: str, *, user_id: uuid.UUID) -> bytes:
        if not secret or not secret.isascii():
            raise ValueError("TOTP secrets must be non-empty ASCII values")
        key_id = self._active_key_id
        nonce = secrets.token_bytes(12)
        associated_data = self._associated_data(key_id, user_id)
        ciphertext = AESGCM(self._keys[key_id]).encrypt(
            nonce,
            secret.encode("ascii"),
            associated_data,
        )
        encoded = base64.urlsafe_b64encode(nonce + ciphertext).rstrip(b"=")
        return b".".join((_ENVELOPE_VERSION, key_id.encode("ascii"), encoded))

    def decrypt(self, envelope: bytes, *, user_id: uuid.UUID) -> str:
        try:
            version, raw_key_id, encoded = envelope.split(b".", maxsplit=2)
            key_id = raw_key_id.decode("ascii")
            if version != _ENVELOPE_VERSION or _KEY_ID_PATTERN.fullmatch(key_id) is None:
                raise ValueError
            key = self._keys[key_id]
            padding = b"=" * (-len(encoded) % 4)
            payload = base64.urlsafe_b64decode(encoded + padding)
            if len(payload) < 29:
                raise ValueError
            plaintext = AESGCM(key).decrypt(
                payload[:12],
                payload[12:],
                self._associated_data(key_id, user_id),
            )
            secret = plaintext.decode("ascii")
            if not secret:
                raise ValueError
            return secret
        except (InvalidTag, KeyError, UnicodeError, ValueError) as error:
            raise MfaSecretError("MFA secret could not be authenticated") from error

    @staticmethod
    def _associated_data(key_id: str, user_id: uuid.UUID) -> bytes:
        return b"stayza:mfa:totp:" + user_id.bytes + b":" + key_id.encode("ascii")


def generate_mfa_key_file(path: Path) -> None:
    """Create an ignored local AES-256 key without ever replacing an existing key."""

    path.parent.mkdir(parents=True, exist_ok=True)
    encoded = base64.urlsafe_b64encode(secrets.token_bytes(32)).rstrip(b"=") + b"\n"
    try:
        file_descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError:
        return
    with os.fdopen(file_descriptor, "wb") as key_file:
        key_file.write(encoded)


def generate_totp_secret() -> str:
    return pyotp.random_base32()


def verify_totp_code(
    secret: str,
    code: str,
    *,
    now: datetime | None = None,
    last_used_step: int | None,
) -> int | None:
    candidate = code.strip()
    if len(candidate) != 6 or not candidate.isascii() or not candidate.isdigit():
        return None
    instant = now or datetime.now(UTC)
    totp = pyotp.TOTP(secret, digits=6, interval=_TOTP_INTERVAL_SECONDS)
    current_step = totp.timecode(instant)
    matching_step: int | None = None
    for offset in range(-_TOTP_WINDOW_STEPS, _TOTP_WINDOW_STEPS + 1):
        step = current_step + offset
        expected = totp.generate_otp(step)
        if hmac.compare_digest(candidate, expected):
            matching_step = step
    if matching_step is None or (last_used_step is not None and matching_step <= last_used_step):
        return None
    return matching_step


def generate_recovery_codes(*, count: int = 10) -> list[str]:
    if count < 1 or count > 20:
        raise ValueError("Recovery code count is outside the supported range")
    codes: set[str] = set()
    while len(codes) < count:
        compact = base64.b32encode(secrets.token_bytes(15)).decode("ascii").rstrip("=")
        codes.add("-".join(compact[index : index + 4] for index in range(0, len(compact), 4)))
    return sorted(codes)


def hash_recovery_code(code: str, *, user_id: uuid.UUID, pepper: str) -> str:
    normalized = _normalize_recovery_code(code)
    if normalized is None or len(pepper.encode("utf-8")) < 32:
        raise ValueError("Recovery code hashing input is invalid")
    message = b"stayza:mfa:recovery:" + user_id.bytes + b":" + normalized.encode("ascii")
    digest = hmac.new(pepper.encode("utf-8"), message, hashlib.sha256).digest()
    return base64.urlsafe_b64encode(digest).rstrip(b"=").decode("ascii")


def consume_recovery_code(
    candidate: str,
    stored_hashes: list[str],
    *,
    user_id: uuid.UUID,
    pepper: str,
) -> list[str] | None:
    normalized = _normalize_recovery_code(candidate)
    if normalized is None:
        return None
    expected = hash_recovery_code(normalized, user_id=user_id, pepper=pepper)
    matched_index: int | None = None
    for index, stored_hash in enumerate(stored_hashes):
        if hmac.compare_digest(expected, stored_hash) and matched_index is None:
            matched_index = index
    if matched_index is None:
        return None
    return [value for index, value in enumerate(stored_hashes) if index != matched_index]


def _normalize_recovery_code(code: str) -> str | None:
    normalized = code.strip().upper().replace("-", "").replace(" ", "")
    if _RECOVERY_ALPHABET_PATTERN.fullmatch(normalized) is None:
        return None
    return normalized


@dataclass(frozen=True, slots=True)
class IssuedMfaChallenge:
    token: str
    expires_in: int


@dataclass(frozen=True, slots=True)
class StoredMfaChallenge:
    user_id: uuid.UUID
    audience: Literal["admin"]
    ip_fingerprint: str
    user_agent_fingerprint: str


class RedisMfaChallengeStore:
    def __init__(
        self,
        redis: Redis,
        *,
        pepper: str,
        ttl_seconds: int,
        max_attempts: int,
    ) -> None:
        if len(pepper.encode("utf-8")) < 32:
            raise ValueError("MFA challenge pepper must contain at least 32 bytes")
        if ttl_seconds < 60 or ttl_seconds > 600:
            raise ValueError("MFA challenge lifetime must be between 60 and 600 seconds")
        if max_attempts < 3 or max_attempts > 10:
            raise ValueError("MFA challenge attempts must be between 3 and 10")
        self._redis = redis
        self._pepper = pepper
        self._ttl_seconds = ttl_seconds
        self._max_attempts = max_attempts

    async def issue(
        self,
        *,
        user_id: uuid.UUID,
        audience: Audience,
        ip_address: str,
        user_agent: str | None,
    ) -> IssuedMfaChallenge:
        if audience != "admin":
            raise ValueError("Only admin pre-authentication challenges are supported")
        token = _CHALLENGE_PREFIX + secrets.token_urlsafe(_CHALLENGE_TOKEN_BYTES)
        key = self._key(token)
        ip_fingerprint = self._fingerprint("ip", ip_address or "unknown-ip")
        user_agent_fingerprint = self._fingerprint("user-agent", user_agent or "unknown-agent")
        try:
            async with self._redis.pipeline(transaction=True) as pipeline:
                pipeline.hset(
                    key,
                    mapping={
                        "user_id": str(user_id),
                        "audience": audience,
                        "ip": ip_fingerprint,
                        "user_agent": user_agent_fingerprint,
                        "failures": "0",
                    },
                )
                pipeline.expire(key, self._ttl_seconds)
                await pipeline.execute()
        except (RedisError, TypeError, ValueError) as error:
            raise MfaChallengeUnavailable from error
        return IssuedMfaChallenge(token=token, expires_in=self._ttl_seconds)

    async def resolve(
        self,
        token: str,
        *,
        ip_address: str,
        user_agent: str | None,
    ) -> StoredMfaChallenge | None:
        key = self._key_or_none(token)
        if key is None:
            return None
        try:
            values = await self._redis.hgetall(key)
        except RedisError as error:
            raise MfaChallengeUnavailable from error
        if not values:
            return None
        expected_ip = self._fingerprint("ip", ip_address or "unknown-ip")
        expected_user_agent = self._fingerprint("user-agent", user_agent or "unknown-agent")
        raw_user_id = values.get("user_id")
        audience = values.get("audience")
        stored_ip = values.get("ip")
        stored_user_agent = values.get("user_agent")
        if not all(
            isinstance(value, str)
            for value in (raw_user_id, audience, stored_ip, stored_user_agent)
        ):
            return None
        raw_user_id = cast(str, raw_user_id)
        audience = cast(str, audience)
        stored_ip = cast(str, stored_ip)
        stored_user_agent = cast(str, stored_user_agent)
        try:
            user_id = uuid.UUID(raw_user_id)
        except ValueError:
            return None
        bindings_match = hmac.compare_digest(stored_ip, expected_ip) and hmac.compare_digest(
            stored_user_agent, expected_user_agent
        )
        if audience != "admin" or not bindings_match:
            return None
        return StoredMfaChallenge(
            user_id=user_id,
            audience="admin",
            ip_fingerprint=stored_ip,
            user_agent_fingerprint=stored_user_agent,
        )

    async def consume(self, token: str, challenge: StoredMfaChallenge) -> bool:
        key = self._key_or_none(token)
        if key is None:
            return False
        try:
            consumed = await self._redis.eval(
                _CONSUME_CHALLENGE_SCRIPT,
                1,
                key,
                str(challenge.user_id),
                challenge.audience,
                challenge.ip_fingerprint,
                challenge.user_agent_fingerprint,
            )
            return int(consumed) == 1
        except (RedisError, TypeError, ValueError) as error:
            raise MfaChallengeUnavailable from error

    async def record_failure(self, token: str) -> int:
        key = self._key_or_none(token)
        if key is None:
            return 0
        try:
            remaining = await self._redis.eval(
                _RECORD_CHALLENGE_FAILURE_SCRIPT,
                1,
                key,
                self._max_attempts,
            )
            return int(remaining)
        except (RedisError, TypeError, ValueError) as error:
            raise MfaChallengeUnavailable from error

    async def revoke(self, token: str | None) -> None:
        key = self._key_or_none(token or "")
        if key is None:
            return
        try:
            await self._redis.delete(key)
        except RedisError as error:
            raise MfaChallengeUnavailable from error

    def _key_or_none(self, token: str) -> str | None:
        if (
            not token.startswith(_CHALLENGE_PREFIX)
            or len(token) < 40
            or len(token) > 128
            or not token.isascii()
        ):
            return None
        return self._key(token)

    def _key(self, token: str) -> str:
        return "stayza:auth:mfa-challenge:" + self._fingerprint("token", token)

    def _fingerprint(self, purpose: str, value: str) -> str:
        message = f"{len(purpose)}!{purpose}!{len(value)}!{value}".encode()
        digest = hmac.new(self._pepper.encode("utf-8"), message, hashlib.sha256).digest()
        return base64.urlsafe_b64encode(digest).rstrip(b"=").decode("ascii")
