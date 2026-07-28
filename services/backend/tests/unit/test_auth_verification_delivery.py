from __future__ import annotations

import asyncio
import uuid
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest
from stayza.auth.mfa import generate_mfa_key_file
from stayza.auth.notifier import VerificationDelivery
from stayza.auth.verification_delivery import (
    VerificationDeliveryCipher,
    VerificationDeliveryCipherError,
    run_verification_delivery_dispatcher,
)


@pytest.mark.unit
def test_verification_delivery_envelope_is_confidential_context_bound_and_tamper_evident(
    tmp_path: Path,
) -> None:
    key_path = tmp_path / "auth-root.key"
    generate_mfa_key_file(key_path)
    cipher = VerificationDeliveryCipher.from_key_paths(
        key_paths={"test-key": key_path},
        active_key_id="test-key",
    )
    delivery_id = uuid.uuid4()
    token_id = uuid.uuid4()
    user_id = uuid.uuid4()
    organization_id = uuid.uuid4()
    delivery = VerificationDelivery(
        delivery_id=delivery_id,
        identifier_kind="email",
        destination="owner@example.com",
        token="v1." + ("a" * 80),
        expires_at=datetime.now(UTC) + timedelta(hours=1),
    )

    encrypted = cipher.encrypt(
        delivery,
        token_id=token_id,
        user_id=user_id,
        organization_id=organization_id,
    )

    assert encrypted.key_id == "test-key"
    assert b"owner@example.com" not in encrypted.envelope
    assert delivery.token.encode() not in encrypted.envelope
    assert (
        cipher.decrypt(
            encrypted.envelope,
            delivery_id=delivery_id,
            token_id=token_id,
            user_id=user_id,
            organization_id=organization_id,
            identifier_kind="email",
        )
        == delivery
    )

    version, key_id, encoded = encrypted.envelope.split(b".", maxsplit=2)
    tamper_index = len(encoded) // 2
    replacement = b"A" if encoded[tamper_index : tamper_index + 1] != b"A" else b"B"
    tampered = b".".join(
        (
            version,
            key_id,
            encoded[:tamper_index] + replacement + encoded[tamper_index + 1 :],
        )
    )
    with pytest.raises(VerificationDeliveryCipherError):
        cipher.decrypt(
            tampered,
            delivery_id=delivery_id,
            token_id=token_id,
            user_id=user_id,
            organization_id=organization_id,
            identifier_kind="email",
        )
    with pytest.raises(VerificationDeliveryCipherError):
        cipher.decrypt(
            encrypted.envelope,
            delivery_id=delivery_id,
            token_id=token_id,
            user_id=user_id,
            organization_id=uuid.uuid4(),
            identifier_kind="email",
        )


class RecordingVerificationDeliveryProcessor:
    def __init__(self, *, fail_once: bool = False) -> None:
        self.batch_limits: list[int] = []
        self.called = asyncio.Event()
        self._fail_once = fail_once

    async def process_pending(self, *, limit: int = 25) -> int:
        self.batch_limits.append(limit)
        self.called.set()
        if self._fail_once:
            self._fail_once = False
            raise RuntimeError("provider payload that must not reach logs")
        return 0


@pytest.mark.unit
@pytest.mark.asyncio
async def test_verification_delivery_dispatcher_is_bounded_and_stops_on_cancellation() -> None:
    processor = RecordingVerificationDeliveryProcessor()
    release_iteration = asyncio.Event()

    async def process_pending(*, limit: int = 25) -> int:
        processor.batch_limits.append(limit)
        processor.called.set()
        await release_iteration.wait()
        return 0

    processor.process_pending = process_pending  # type: ignore[method-assign]
    task = asyncio.create_task(
        run_verification_delivery_dispatcher(
            processor,  # type: ignore[arg-type]
            poll_interval_seconds=60,
            batch_limit=7,
        )
    )

    await asyncio.wait_for(processor.called.wait(), timeout=1)
    task.cancel()
    await asyncio.sleep(0)
    assert not task.done()
    release_iteration.set()
    with pytest.raises(asyncio.CancelledError):
        await task

    assert task.cancelled()
    assert processor.batch_limits == [7]


@pytest.mark.unit
@pytest.mark.asyncio
async def test_verification_delivery_dispatcher_retries_without_logging_provider_details(
    caplog: pytest.LogCaptureFixture,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    processor = RecordingVerificationDeliveryProcessor(fail_once=True)
    second_call = asyncio.Event()

    async def process_pending(*, limit: int = 25) -> int:
        result = await RecordingVerificationDeliveryProcessor.process_pending(
            processor,
            limit=limit,
        )
        if len(processor.batch_limits) == 2:
            second_call.set()
        return result

    monkeypatch.setattr(processor, "process_pending", process_pending)
    task = asyncio.create_task(
        run_verification_delivery_dispatcher(
            processor,  # type: ignore[arg-type]
            poll_interval_seconds=0.01,
            batch_limit=5,
        )
    )
    try:
        await asyncio.wait_for(second_call.wait(), timeout=1)
    finally:
        task.cancel()
        with pytest.raises(asyncio.CancelledError):
            await task

    rendered = caplog.text.lower()
    assert "verification delivery dispatcher iteration failed" in rendered
    assert "provider payload that must not reach logs" not in rendered
    assert processor.batch_limits == [5, 5]
