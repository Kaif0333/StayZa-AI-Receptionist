from __future__ import annotations

import json
import os
import pathlib
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[4]
FIXTURE = ROOT / "packages/test-data/demo-property.v1.json"
SEED_SCRIPT = ROOT / "services/backend/scripts/seed_local.py"
AUTH_FIXTURE_SCRIPT = ROOT / "services/backend/scripts/create_local_auth_fixtures.py"
CLEAR_AUTH_STATE_SCRIPT = ROOT / "services/backend/scripts/clear_local_auth_state.py"


@pytest.mark.unit
def test_demo_property_has_required_synthetic_shape() -> None:
    payload = json.loads(FIXTURE.read_text(encoding="utf-8"))
    assert payload["scenario_key"] == "stayza-demo-v1"
    assert payload["synthetic"] is True
    assert len(payload["organizations"]) == 1
    assert len(payload["properties"]) == 1
    assert len(payload["floors"]) == 2
    assert len(payload["room_types"]) == 3
    assert len(payload["rooms"]) == 10
    assert {staff["role"] for staff in payload["staff"]} == {
        "owner",
        "manager",
        "receptionist",
    }
    serialized = json.dumps(payload).lower()
    assert "@demo.stayza.local" in serialized
    assert "@gmail.com" not in serialized
    assert "aadhaar" not in serialized


@pytest.mark.unit
def test_seed_command_refuses_non_local_environment() -> None:
    environment = os.environ.copy()
    environment["APP_ENV"] = "production"
    result = subprocess.run(
        [sys.executable, str(SEED_SCRIPT)],
        cwd=ROOT,
        env=environment,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode != 0
    assert "Local demo seed is permitted only when APP_ENV=local" in result.stderr


@pytest.mark.unit
def test_internal_auth_fixture_refuses_non_local_environment() -> None:
    environment = os.environ.copy()
    environment["APP_ENV"] = "production"
    result = subprocess.run(
        [sys.executable, str(AUTH_FIXTURE_SCRIPT)],
        cwd=ROOT,
        env=environment,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode != 0
    assert "Local authentication fixtures are permitted only when APP_ENV=local" in result.stderr


@pytest.mark.unit
@pytest.mark.parametrize(
    ("script", "environment_name", "unsafe_url"),
    (
        (
            SEED_SCRIPT,
            "MIGRATION_DATABASE_URL",
            "postgresql+asyncpg://stayza_local:do-not-print@127.0.0.1:1/stayza_local",
        ),
        (
            AUTH_FIXTURE_SCRIPT,
            "MIGRATION_DATABASE_URL",
            "postgresql+asyncpg://stayza_local:do-not-print@127.0.0.1:1/stayza_local",
        ),
        (
            CLEAR_AUTH_STATE_SCRIPT,
            "REDIS_URL",
            "redis://:do-not-print@127.0.0.1:1/0",
        ),
    ),
)
def test_local_tooling_sinks_refuse_unsafe_targets_before_connecting(
    script: pathlib.Path,
    environment_name: str,
    unsafe_url: str,
) -> None:
    environment = os.environ.copy()
    environment.update({"APP_ENV": "local", environment_name: unsafe_url})
    result = subprocess.run(
        [sys.executable, str(script)],
        cwd=ROOT,
        env=environment,
        capture_output=True,
        text=True,
        check=False,
        timeout=20,
    )

    assert result.returncode != 0
    assert "require" in result.stderr
    assert unsafe_url not in result.stderr
    assert "do-not-print" not in result.stderr
