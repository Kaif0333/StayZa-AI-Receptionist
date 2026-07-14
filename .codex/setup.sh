#!/usr/bin/env sh
set -eu

NODE_VERSION="24.18.0"
PNPM_VERSION="11.13.0"
UV_VERSION="0.11.28"
REPOSITORY_ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
TOOLS_ROOT="$REPOSITORY_ROOT/.tools"
TOOLS_BIN="$TOOLS_ROOT/bin"
NODE_ROOT="$TOOLS_ROOT/node"

case "$(uname -m)" in
  x86_64|amd64)
    NODE_PLATFORM="linux-x64"
    NODE_ARCHIVE_SHA256="55aa7153f9d88f28d765fcdad5ae6945b5c0f98a36881703817e4c450fa76742"
    ;;
  aarch64|arm64)
    NODE_PLATFORM="linux-arm64"
    NODE_ARCHIVE_SHA256="58c9520501f6ae2b52d5b210444e24b9d0c029a58c5011b797bc1fe7105886f6"
    ;;
  *)
    printf 'StayZa setup supports Linux x64 and Arm64; detected %s\n' "$(uname -m)" >&2
    exit 1
    ;;
esac

NODE_DIRECTORY_NAME="node-v$NODE_VERSION-$NODE_PLATFORM"
NODE_ARCHIVE_NAME="$NODE_DIRECTORY_NAME.tar.xz"
NODE_HOME="$NODE_ROOT/$NODE_DIRECTORY_NAME"
NODE_EXECUTABLE="$NODE_HOME/bin/node"

if [ ! -x "$NODE_EXECUTABLE" ]; then
  TEMPORARY_ARCHIVE=$(mktemp "${TMPDIR:-/tmp}/stayza-node.XXXXXX.tar.xz")
  cleanup() {
    rm -f -- "$TEMPORARY_ARCHIVE"
  }
  trap cleanup EXIT HUP INT TERM

  curl --proto '=https' --tlsv1.2 --fail --silent --show-error --location \
    "https://nodejs.org/dist/v$NODE_VERSION/$NODE_ARCHIVE_NAME" \
    --output "$TEMPORARY_ARCHIVE"
  printf '%s  %s\n' "$NODE_ARCHIVE_SHA256" "$TEMPORARY_ARCHIVE" | sha256sum --check --status

  mkdir -p -- "$NODE_ROOT"
  if [ -e "$NODE_HOME" ]; then
    case "$NODE_HOME" in
      "$NODE_ROOT"/*) rm -rf -- "$NODE_HOME" ;;
      *) printf 'Refusing to replace Node path outside %s\n' "$NODE_ROOT" >&2; exit 1 ;;
    esac
  fi
  tar -xJf "$TEMPORARY_ARCHIVE" -C "$NODE_ROOT"
fi

INSTALLED_NODE_VERSION=$($NODE_EXECUTABLE --version)
if [ "$INSTALLED_NODE_VERSION" != "v$NODE_VERSION" ]; then
  printf 'Node %s is required; found %s\n' "$NODE_VERSION" "$INSTALLED_NODE_VERSION" >&2
  exit 1
fi

UV_EXECUTABLE="$TOOLS_ROOT/uv/uv"
INSTALLED_UV_VERSION=""
if [ -x "$UV_EXECUTABLE" ]; then
  INSTALLED_UV_VERSION=$($UV_EXECUTABLE --version)
fi
case "$INSTALLED_UV_VERSION" in
  "uv $UV_VERSION"|"uv $UV_VERSION "*) ;;
  *) sh "$REPOSITORY_ROOT/scripts/bootstrap-uv.sh" ;;
esac

mkdir -p -- "$TOOLS_BIN"
PATH="$NODE_HOME/bin:$TOOLS_BIN:$TOOLS_ROOT/uv:$PATH"
export PATH

"$NODE_HOME/bin/corepack" enable --install-directory "$TOOLS_BIN"
"$NODE_HOME/bin/corepack" prepare "pnpm@$PNPM_VERSION" --activate

INSTALLED_PNPM_VERSION=$($TOOLS_BIN/pnpm --version)
if [ "$INSTALLED_PNPM_VERSION" != "$PNPM_VERSION" ]; then
  printf 'pnpm %s is required; found %s\n' "$PNPM_VERSION" "$INSTALLED_PNPM_VERSION" >&2
  exit 1
fi

cd -- "$REPOSITORY_ROOT"
"$TOOLS_BIN/pnpm" bootstrap
