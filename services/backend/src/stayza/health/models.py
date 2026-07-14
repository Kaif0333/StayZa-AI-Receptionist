from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict


class CheckStatus(BaseModel):
    model_config = ConfigDict(frozen=True)

    name: str
    status: Literal["up", "down"]
    latency_ms: int


class ReadinessStatus(BaseModel):
    model_config = ConfigDict(frozen=True)

    status: Literal["ready", "not_ready"]
    checks: list[CheckStatus]
