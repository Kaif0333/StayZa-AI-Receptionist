#!/usr/bin/env sh
set -eu

REPOSITORY_ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
TOOLS_ROOT="$REPOSITORY_ROOT/.tools"

case "$(uname -m)" in
  x86_64|amd64) NODE_PLATFORM="linux-x64" ;;
  aarch64|arm64) NODE_PLATFORM="linux-arm64" ;;
  *) printf 'Unsupported architecture: %s\n' "$(uname -m)" >&2; exit 1 ;;
esac

NODE_HOME="$TOOLS_ROOT/node/node-v24.18.0-$NODE_PLATFORM"
TOOLS_BIN="$TOOLS_ROOT/bin"
if [ ! -x "$NODE_HOME/bin/node" ] || [ ! -x "$TOOLS_BIN/pnpm" ]; then
  printf 'Pinned tools are missing. Run sh .codex/setup.sh first.\n' >&2
  exit 1
fi

PATH="$NODE_HOME/bin:$TOOLS_BIN:$TOOLS_ROOT/uv:$PATH"
export PATH
cd -- "$REPOSITORY_ROOT"

pnpm install --frozen-lockfile
uv sync --frozen --all-groups
pnpm migrate
pnpm lint
pnpm typecheck
pnpm test
pnpm build
