from __future__ import annotations

from stayza.config import get_migration_settings, get_settings
from stayza.infrastructure.database import assert_local_auth_tooling_targets


def main() -> None:
    settings = get_settings()
    migration_settings = get_migration_settings()
    assert_local_auth_tooling_targets(
        app_env=settings.app_env,
        migration_database_url=migration_settings.migration_database_url,
        database_url=settings.database_url,
        redis_url=settings.redis_url,
    )
    print("Local authentication tooling targets verified.")


if __name__ == "__main__":
    main()
