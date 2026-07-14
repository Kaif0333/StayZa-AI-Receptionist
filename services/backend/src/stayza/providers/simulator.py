from __future__ import annotations

from typing import NamedTuple

from stayza.providers.models import (
    ProviderKind,
    ProviderRequest,
    ProviderResult,
    ProviderStatus,
    SimulatorMode,
)


class SimulatorOutcome(NamedTuple):
    status: ProviderStatus
    retryable: bool
    usage_units: int
    cost_minor: int


OUTCOMES: dict[SimulatorMode, SimulatorOutcome] = {
    SimulatorMode.SUCCESS: SimulatorOutcome("success", False, 1, 0),
    SimulatorMode.TIMEOUT: SimulatorOutcome("timeout", True, 0, 0),
    SimulatorMode.RATE_LIMIT: SimulatorOutcome("rate_limited", True, 0, 0),
    SimulatorMode.MALFORMED_RESPONSE: SimulatorOutcome("malformed_response", False, 1, 0),
    SimulatorMode.DUPLICATE_WEBHOOK: SimulatorOutcome("duplicate", False, 1, 0),
    SimulatorMode.PERMANENT_FAILURE: SimulatorOutcome("permanent_failure", False, 0, 0),
}


class ProviderSimulator:
    async def execute(
        self,
        provider: ProviderKind,
        request: ProviderRequest,
        mode: SimulatorMode,
    ) -> ProviderResult:
        outcome = OUTCOMES[mode]
        return ProviderResult(
            provider=provider,
            status=outcome.status,
            retryable=outcome.retryable,
            provider_request_id=f"sim-{provider.value}-{request.request_id}",
            usage_units=outcome.usage_units,
            cost_minor=outcome.cost_minor,
            payload={
                "request_id": request.request_id,
                "outcome": outcome.status,
            },
        )
