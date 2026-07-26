from __future__ import annotations

import pytest
from pydantic import SecretStr, ValidationError
from stayza.analytics.schemas import PublicAnalyticsEvent
from stayza.config import Settings


@pytest.mark.unit
def test_public_analytics_schema_accepts_only_coarse_consented_allowlisted_events() -> None:
    event = PublicAnalyticsEvent.model_validate(
        {
            "event_name": "page_view",
            "route_path": "/pricing",
            "consent_given": True,
            "consent_version": "stayza-public-analytics-v1",
        }
    )
    assert event.route_path == "/pricing"

    for invalid in (
        {"event_name": "form_content"},
        {"route_path": "/login"},
        {"route_path": "/pricing?email=owner@example.in"},
        {"consent_given": False},
        {"consent_version": "old-version"},
        {"referrer": "https://example.com"},
    ):
        payload = {
            "event_name": "page_view",
            "route_path": "/pricing",
            "consent_given": True,
            "consent_version": "stayza-public-analytics-v1",
        } | invalid
        with pytest.raises(ValidationError):
            PublicAnalyticsEvent.model_validate(payload)


@pytest.mark.unit
def test_public_analytics_configuration_fails_closed_without_cap_and_retention() -> None:
    with pytest.raises(ValidationError):
        Settings(
            app_env="test",
            public_analytics_enabled=True,
            public_analytics_operational_ready=True,
            public_analytics_monthly_event_cap=None,
            public_analytics_retention_days=None,
        )

    settings = Settings(
        app_env="test",
        rate_limit_pepper=SecretStr("analytics-test-rate-limit-pepper-is-long-enough"),
        public_analytics_enabled=True,
        public_analytics_operational_ready=True,
        public_analytics_monthly_event_cap=1000,
        public_analytics_retention_days=30,
    )
    assert settings.public_analytics_ready is True
