from __future__ import annotations

import uuid

import pytest
from stayza.leads.crypto import LeadCipher, LeadCipherError, LeadLookupHasher

ACTIVE_KEY = b"a" * 32
OLD_KEY = b"b" * 32
LOOKUP_KEY = b"c" * 32


@pytest.mark.unit
def test_lead_cipher_uses_authenticated_aes_gcm_and_record_binding() -> None:
    lead_id = uuid.uuid4()
    cipher = LeadCipher(keys={"current": ACTIVE_KEY}, active_key_id="current")
    payload = {"contact_name": "Aarav Mehta", "work_email": "aarav@example.in"}

    encrypted = cipher.encrypt(payload, lead_id=lead_id, lead_type="demo")

    assert b"aarav@example.in" not in encrypted.envelope
    assert encrypted.key_id == "current"
    assert (
        cipher.decrypt(
            encrypted.envelope,
            lead_id=lead_id,
            lead_type="demo",
        )
        == payload
    )
    with pytest.raises(LeadCipherError):
        cipher.decrypt(encrypted.envelope, lead_id=uuid.uuid4(), lead_type="demo")
    with pytest.raises(LeadCipherError):
        cipher.decrypt(encrypted.envelope, lead_id=lead_id, lead_type="founding_hotel")


@pytest.mark.unit
def test_lead_cipher_decrypts_old_key_envelopes_after_rotation() -> None:
    lead_id = uuid.uuid4()
    previous = LeadCipher(keys={"old": OLD_KEY}, active_key_id="old")
    envelope = previous.encrypt(
        {"work_email": "owner@example.in"},
        lead_id=lead_id,
        lead_type="demo",
    ).envelope
    rotated = LeadCipher(
        keys={"old": OLD_KEY, "current": ACTIVE_KEY},
        active_key_id="current",
    )

    assert rotated.decrypt(envelope, lead_id=lead_id, lead_type="demo") == {
        "work_email": "owner@example.in"
    }
    assert (
        rotated.encrypt(
            {"work_email": "owner@example.in"},
            lead_id=lead_id,
            lead_type="demo",
        ).key_id
        == "current"
    )


@pytest.mark.unit
def test_lead_lookup_hashes_are_purpose_bound_keyed_and_never_raw() -> None:
    hasher = LeadLookupHasher(LOOKUP_KEY)

    contact = hasher.digest("contact", "owner@example.in")
    dedup = hasher.digest("dedup", "owner@example.in")

    assert len(contact) == 32
    assert len(dedup) == 32
    assert contact != dedup
    assert b"owner@example.in" not in contact
    assert hasher.digest("contact", "owner@example.in") == contact
