from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from stayza.main import create_app

ROOT = Path(__file__).resolve().parents[1]
ARTIFACT = ROOT / "docs" / "api" / "openapi.json"


def serialized_openapi() -> str:
    return json.dumps(create_app().openapi(), ensure_ascii=False, indent=2, sort_keys=True) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Export or verify StayZa's OpenAPI artifact")
    parser.add_argument("--write", action="store_true", help="write the canonical artifact")
    arguments = parser.parse_args()
    expected = serialized_openapi()
    if arguments.write:
        ARTIFACT.parent.mkdir(parents=True, exist_ok=True)
        ARTIFACT.write_text(expected, encoding="utf-8", newline="\n")
        print(f"Wrote {ARTIFACT.relative_to(ROOT).as_posix()}")
    elif not ARTIFACT.is_file() or ARTIFACT.read_text(encoding="utf-8") != expected:
        print("OpenAPI artifact is missing or stale; run `pnpm openapi:generate`.")
        return 1
    digest = hashlib.sha256(expected.encode()).hexdigest()
    print(f"OpenAPI SHA-256: {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
