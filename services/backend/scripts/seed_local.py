from __future__ import annotations

import asyncio
import json
import pathlib

from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import text
from stayza.config import get_migration_settings
from stayza.infrastructure.database import assert_local_migration_target, create_database_engine

ROOT = pathlib.Path(__file__).resolve().parents[3]
FIXTURE = ROOT / "packages/test-data/demo-property.v1.json"


class SeedEnvironment(BaseSettings):
    """Read only the environment boundary before constructing runtime settings."""

    model_config = SettingsConfigDict(
        env_file=ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_env: str = "local"


async def seed() -> str:
    if SeedEnvironment().app_env != "local":
        raise RuntimeError("Local demo seed is permitted only when APP_ENV=local")
    settings = get_migration_settings()
    assert_local_migration_target(
        app_env=settings.app_env,
        database_url=settings.migration_database_url,
    )
    payload = json.loads(FIXTURE.read_text(encoding="utf-8"))
    if payload.get("synthetic") is not True:
        raise RuntimeError("Demo seed must be explicitly synthetic")

    # Milestone 0's synthetic dev_seed schema is intentionally outside the
    # production domain/RLS model and remains an owner-only local fixture.
    engine = create_database_engine(settings.migration_database_url)
    try:
        async with engine.begin() as connection:
            await connection.execute(text("CREATE SCHEMA IF NOT EXISTS dev_seed"))
            await connection.execute(
                text(
                    "CREATE TABLE IF NOT EXISTS dev_seed.scenarios ("
                    "scenario_key text PRIMARY KEY, "
                    "payload jsonb NOT NULL, "
                    "seeded_at timestamptz NOT NULL DEFAULT now())"
                )
            )
            await connection.execute(
                text(
                    "INSERT INTO dev_seed.scenarios (scenario_key, payload) "
                    "VALUES (:scenario_key, CAST(:payload AS jsonb)) "
                    "ON CONFLICT (scenario_key) DO UPDATE "
                    "SET payload = EXCLUDED.payload, seeded_at = now()"
                ),
                {
                    "scenario_key": payload["scenario_key"],
                    "payload": json.dumps(payload),
                },
            )
    finally:
        await engine.dispose()
    return str(payload["scenario_key"])


if __name__ == "__main__":
    scenario_key = asyncio.run(seed())
    print(f"Synthetic local demo scenario is ready: {scenario_key}.")
