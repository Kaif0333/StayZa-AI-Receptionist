from __future__ import annotations

from stayza.auth.jwt import generate_ed25519_key_files
from stayza.auth.mfa import generate_mfa_key_file
from stayza.config import get_settings


def main() -> None:
    settings = get_settings()
    if settings.app_env not in {"local", "test"}:
        raise SystemExit("Local authentication key generation is disabled outside local/test")
    public_path = settings.jwt_public_keys.get(settings.jwt_active_key_id)
    if public_path is None:
        raise SystemExit("The active local JWT public key path is not configured")
    generate_ed25519_key_files(settings.jwt_private_key_path, public_path)
    mfa_path = settings.mfa_key_paths.get(settings.mfa_active_key_id)
    if mfa_path is None:
        raise SystemExit("The active local MFA encryption key path is not configured")
    generate_mfa_key_file(mfa_path)
    print(f"Local authentication keys are ready under {settings.jwt_private_key_path.parent}.")


if __name__ == "__main__":
    main()
