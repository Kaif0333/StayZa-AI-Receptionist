from __future__ import annotations

from enum import StrEnum
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class ProviderKind(StrEnum):
    TELEPHONY = "telephony"
    STT = "stt"
    TTS = "tts"
    LLM = "llm"
    WHATSAPP = "whatsapp"
    EMAIL = "email"
    SMS = "sms"
    GUEST_PAYMENT = "guest_payment"
    PLATFORM_BILLING = "platform_billing"
    OBJECT_STORAGE = "object_storage"
    N8N_CALLBACK = "n8n_callback"


class SimulatorMode(StrEnum):
    SUCCESS = "success"
    TIMEOUT = "timeout"
    RATE_LIMIT = "rate_limit"
    MALFORMED_RESPONSE = "malformed_response"
    DUPLICATE_WEBHOOK = "duplicate_webhook"
    PERMANENT_FAILURE = "permanent_failure"


type ProviderStatus = Literal[
    "success",
    "timeout",
    "rate_limited",
    "malformed_response",
    "duplicate",
    "permanent_failure",
]


class ProviderRequest(BaseModel):
    model_config = ConfigDict(frozen=True)

    request_id: str = Field(min_length=1)
    payload: dict[str, object]


class ProviderResult(BaseModel):
    model_config = ConfigDict(frozen=True)

    provider: ProviderKind
    status: ProviderStatus
    simulated: Literal[True] = True
    retryable: bool
    provider_request_id: str
    usage_units: int
    cost_minor: int
    payload: dict[str, object]


class ProviderHealth(BaseModel):
    model_config = ConfigDict(frozen=True)

    mode: Literal["simulated"]
    status: Literal["up"]
    providers: list[ProviderKind]
