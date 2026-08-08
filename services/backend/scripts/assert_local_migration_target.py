from __future__ import annotations

from stayza.config import get_migration_settings
from stayza.infrastructure.database import assert_local_migration_target


def main() -> None:
    settings = get_migration_settings()
    assert_local_migration_target(
        app_env=settings.app_env,
        database_url=settings.migration_database_url,
    )
    print("Local migration target verified.")


if __name__ == "__main__":
    main()
