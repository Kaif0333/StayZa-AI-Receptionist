from __future__ import annotations

from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "StayZa"
    app_env: Literal["local", "test", "staging", "production"] = "local"
    app_version: str = "0.0.0"
    migration_database_url: str = (
        "postgresql+asyncpg://stayza_local:stayza-local-postgres-only@localhost:5432/stayza_local"
    )
    database_url: str = (
        "postgresql+asyncpg://stayza_app:stayza-local-app-only@localhost:5432/stayza_local"
    )
    redis_url: str = "redis://:stayza-local-redis-only@localhost:6379/0"
    provider_mode: Literal["simulated"] = "simulated"


@lru_cache
def get_settings() -> Settings:
    return Settings()
