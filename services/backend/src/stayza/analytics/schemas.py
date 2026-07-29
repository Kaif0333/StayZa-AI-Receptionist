from __future__ import annotations

from typing import Literal, Self

from pydantic import BaseModel, ConfigDict, Field, model_validator

ANALYTICS_CONSENT_VERSION = "stayza-public-analytics-v1"

AnalyticsEventName = Literal[
    "page_view",
    "primary_cta",
    "lead_form_started",
    "lead_form_submitted",
]

PUBLIC_ANALYTICS_PATHS = frozenset(
    {
        "/",
        "/contact",
        "/demo",
        "/faq",
        "/features",
        "/founding-hotels",
        "/get-started",
        "/help",
        "/how-it-works",
        "/pilot",
        "/pricing",
        "/privacy",
        "/product",
        "/resources",
        "/security",
        "/solutions",
        "/solutions/hotels",
        "/solutions/hostels",
        "/solutions/lodges",
        "/solutions/pgs",
        "/solutions/resorts",
        "/solutions/service-apartments",
        "/solutions/villas",
        "/terms",
    }
)


class PublicAnalyticsEvent(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    event_name: AnalyticsEventName
    route_path: str = Field(min_length=1, max_length=80)
    consent_given: Literal[True]
    consent_version: Literal["stayza-public-analytics-v1"]

    @model_validator(mode="after")
    def enforce_coarse_event_boundary(self) -> Self:
        if self.route_path not in PUBLIC_ANALYTICS_PATHS:
            raise ValueError("Route is outside the public analytics allowlist")
        return self


class PublicAnalyticsAccepted(BaseModel):
    accepted: Literal[True] = True
