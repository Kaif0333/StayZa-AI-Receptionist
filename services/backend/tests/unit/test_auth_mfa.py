from __future__ import annotations

import uuid
from datetime import UTC, datetime, timedelta

import pyotp
import pytest
from stayza.auth.mfa import (
    MfaCipher,
    MfaSecretError,
    consume_recovery_code,
    generate_recovery_codes,
    hash_recovery_code,
    verify_totp_code,
)

MFA_KEY = bytes(range(32))
ROTATED_MFA_KEY = bytes(reversed(range(32)))
RECOVERY_PEPPER = "unit-mfa-recovery-pepper-with-at-least-32-bytes"


@pytest.mark.unit
def test_totp_secret_is_authenticated_encrypted_and_bound_to_the_user() -> None:
    user_id = uuid.uuid4()
    secret = pyotp.random_base32()
    cipher = MfaCipher(keys={"test-2026-07": MFA_KEY}, active_key_id="test-2026-07")

    encrypted = cipher.encrypt(secret, user_id=user_id)

    assert secret.encode() not in encrypted
    assert cipher.decrypt(encrypted, user_id=user_id) == secret
    with pytest.raises(MfaSecretError):
        cipher.decrypt(encrypted, user_id=uuid.uuid4())


@pytest.mark.unit
def test_mfa_cipher_reads_old_key_ids_after_rotation_but_only_writes_the_active_key() -> None:
    user_id = uuid.uuid4()
    secret = pyotp.random_base32()
    original = MfaCipher(keys={"old": MFA_KEY}, active_key_id="old")
    encrypted_with_old_key = original.encrypt(secret, user_id=user_id)
    rotated = MfaCipher(
        keys={"old": MFA_KEY, "current": ROTATED_MFA_KEY},
        active_key_id="current",
    )

    assert rotated.decrypt(encrypted_with_old_key, user_id=user_id) == secret
    assert rotated.encrypt(secret, user_id=user_id).startswith(b"mfa1.current.")


@pytest.mark.unit
def test_totp_window_is_bounded_and_a_time_step_can_be_used_only_once() -> None:
    now = datetime(2026, 7, 15, 8, 0, 15, tzinfo=UTC)
    secret = pyotp.random_base32()
    totp = pyotp.TOTP(secret)
    current_code = totp.at(now)
    current_step = verify_totp_code(secret, current_code, now=now, last_used_step=None)

    assert current_step == totp.timecode(now)
    assert (
        verify_totp_code(
            secret,
            current_code,
            now=now,
            last_used_step=current_step,
        )
        is None
    )
    assert verify_totp_code(
        secret,
        totp.at(now - timedelta(seconds=30)),
        now=now,
        last_used_step=None,
    ) == totp.timecode(now - timedelta(seconds=30))
    for outside_window in (now - timedelta(seconds=60), now + timedelta(seconds=60)):
        assert (
            verify_totp_code(
                secret,
                totp.at(outside_window),
                now=now,
                last_used_step=None,
            )
            is None
        )


@pytest.mark.unit
def test_recovery_codes_are_high_entropy_hashed_and_consumed_exactly_once() -> None:
    user_id = uuid.uuid4()
    codes = generate_recovery_codes(count=10)
    hashes = [hash_recovery_code(code, user_id=user_id, pepper=RECOVERY_PEPPER) for code in codes]

    assert len(codes) == len(set(codes)) == 10
    assert all(len(code.replace("-", "")) >= 20 for code in codes)
    assert all(code not in stored for code in codes for stored in hashes)

    remaining = consume_recovery_code(
        codes[3],
        hashes,
        user_id=user_id,
        pepper=RECOVERY_PEPPER,
    )
    assert remaining is not None
    assert len(remaining) == 9
    assert (
        consume_recovery_code(
            codes[3],
            remaining,
            user_id=user_id,
            pepper=RECOVERY_PEPPER,
        )
        is None
    )
    assert (
        consume_recovery_code(
            "NOT-A-RECOVERY-CODE",
            remaining,
            user_id=user_id,
            pepper=RECOVERY_PEPPER,
        )
        is None
    )
