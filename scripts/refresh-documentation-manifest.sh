#!/usr/bin/env sh
set -eu

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
REPOSITORY_ROOT=$(dirname "$SCRIPT_DIR")
LOCAL_UV="$REPOSITORY_ROOT/.tools/uv/uv"

if [ -x "$LOCAL_UV" ]; then
  UV_EXECUTABLE=$LOCAL_UV
elif command -v uv >/dev/null 2>&1; then
  UV_EXECUTABLE=$(command -v uv)
else
  echo "uv is required; run .codex/setup.sh first." >&2
  exit 2
fi

exec "$UV_EXECUTABLE" run python "$SCRIPT_DIR/refresh_documentation_manifest.py" "$@"
