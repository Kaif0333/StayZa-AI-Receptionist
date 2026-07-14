from __future__ import annotations

import pytest
from stayza.providers.models import ProviderKind, ProviderRequest, SimulatorMode
from stayza.providers.simulator import ProviderSimulator


@pytest.mark.unit
@pytest.mark.asyncio
async def test_success_is_deterministic_and_labeled_simulated() -> None:
    simulator = ProviderSimulator()
    request = ProviderRequest(request_id="req_demo_001", payload={"synthetic": True})
    result = await simulator.execute(ProviderKind.LLM, request, SimulatorMode.SUCCESS)
    assert result.status == "success"
    assert result.simulated is True
    assert result.provider_request_id == "sim-llm-req_demo_001"


@pytest.mark.unit
@pytest.mark.asyncio
async def test_timeout_is_a_typed_failure() -> None:
    simulator = ProviderSimulator()
    request = ProviderRequest(request_id="req_demo_002", payload={"synthetic": True})
    result = await simulator.execute(ProviderKind.TELEPHONY, request, SimulatorMode.TIMEOUT)
    assert result.status == "timeout"
    assert result.retryable is True


@pytest.mark.unit
@pytest.mark.asyncio
@pytest.mark.parametrize(
    ("mode", "status", "retryable", "usage_units"),
    [
        (SimulatorMode.SUCCESS, "success", False, 1),
        (SimulatorMode.TIMEOUT, "timeout", True, 0),
        (SimulatorMode.RATE_LIMIT, "rate_limited", True, 0),
        (SimulatorMode.MALFORMED_RESPONSE, "malformed_response", False, 1),
        (SimulatorMode.DUPLICATE_WEBHOOK, "duplicate", False, 1),
        (SimulatorMode.PERMANENT_FAILURE, "permanent_failure", False, 0),
    ],
)
async def test_every_mode_has_the_approved_outcome(
    mode: SimulatorMode,
    status: str,
    retryable: bool,
    usage_units: int,
) -> None:
    request = ProviderRequest(request_id="req_matrix", payload={"synthetic": True})
    result = await ProviderSimulator().execute(ProviderKind.EMAIL, request, mode)
    assert result.status == status
    assert result.retryable is retryable
    assert result.usage_units == usage_units
    assert result.cost_minor == 0
    assert result.payload == {"request_id": "req_matrix", "outcome": status}
