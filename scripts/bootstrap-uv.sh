#!/usr/bin/env sh
set -eu

UV_VERSION="0.11.28"
INSTALLER_URL="https://astral.sh/uv/0.11.28/install.sh"
EXPECTED_SHA256="b7b3fe80cad1142a2a5794050b7db7b3291d1bac1423b0732571dd9366e8ca8b"
REPOSITORY_ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
INSTALL_DIRECTORY="$REPOSITORY_ROOT/.tools/uv"
TEMPORARY_INSTALLER=$(mktemp "${TMPDIR:-/tmp}/stayza-uv.XXXXXX.sh")

cleanup() {
  rm -f -- "$TEMPORARY_INSTALLER"
}
trap cleanup EXIT HUP INT TERM

curl --proto '=https' --tlsv1.2 --fail --silent --show-error --location \
  "$INSTALLER_URL" --output "$TEMPORARY_INSTALLER"
printf '%s  %s\n' "$EXPECTED_SHA256" "$TEMPORARY_INSTALLER" | sha256sum --check --status

mkdir -p -- "$INSTALL_DIRECTORY"
UV_INSTALL_DIR="$INSTALL_DIRECTORY" UV_NO_MODIFY_PATH=1 sh "$TEMPORARY_INSTALLER"

INSTALLED_VERSION=$($INSTALL_DIRECTORY/uv --version)
case "$INSTALLED_VERSION" in
  "uv $UV_VERSION"|"uv $UV_VERSION "*) ;;
  *) printf 'uv %s is required; found %s\n' "$UV_VERSION" "$INSTALLED_VERSION" >&2; exit 1 ;;
esac
