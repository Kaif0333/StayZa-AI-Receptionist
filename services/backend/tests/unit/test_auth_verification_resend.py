from __future__ import annotations

import uuid

import pytest
from stayza.auth.verification_resend import (
    VerificationResendCommandCipher,
    VerificationResendCommandCipherError,
)

ROOT_KEY = b"r" * 32
ROTATED_ROOT_KEY = b"s" * 32


@pytest.mark.unit
def test_resend_command_cipher_round_trips_without_plaintext_and_supports_key_rotation() -> None:
    command_id = uuid.uuid4()
    identifier = "owner@example.com"
    encryptor = VerificationResendCommandCipher(
        root_keys={"current": ROOT_KEY, "next": ROTATED_ROOT_KEY},
        active_key_id="current",
    )
    decryptor = VerificationResendCommandCipher(
        root_keys={"current": ROOT_KEY, "next": ROTATED_ROOT_KEY},
        active_key_id="next",
    )

    encrypted = encryptor.encrypt(identifier, command_id=command_id)

    assert encrypted.key_id == "current"
    assert identifier.encode() not in encrypted.envelope
    assert decryptor.decrypt(encrypted.envelope, command_id=command_id) == identifier


@pytest.mark.unit
def test_resend_command_cipher_rejects_tampering_and_aad_rebinding() -> None:
    cipher = VerificationResendCommandCipher(
        root_keys={"current": ROOT_KEY},
        active_key_id="current",
    )
    command_id = uuid.uuid4()
    encrypted = cipher.encrypt("owner@example.com", command_id=command_id)
    tampered = encrypted.envelope[:-1] + bytes([encrypted.envelope[-1] ^ 1])

    with pytest.raises(VerificationResendCommandCipherError):
        cipher.decrypt(tampered, command_id=command_id)
    with pytest.raises(VerificationResendCommandCipherError):
        cipher.decrypt(encrypted.envelope, command_id=uuid.uuid4())
