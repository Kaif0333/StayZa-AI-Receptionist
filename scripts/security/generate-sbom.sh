#!/usr/bin/env sh
set -eu

repository_root=$(CDPATH= cd -- "$(dirname -- "$0")/../.." && pwd)
artifacts_directory="$repository_root/artifacts"
javascript_sbom="$artifacts_directory/sbom-javascript.json"
python_sbom="$artifacts_directory/sbom-python.json"
staging_directory="${TMPDIR:-/tmp}/stayza-sbom-$$"
cyclonedx_log="$staging_directory/.cyclonedx-npm.log"

cleanup() {
  rm -rf "$staging_directory"
}
trap cleanup EXIT HUP INT TERM

mkdir -p "$artifacts_directory"
mkdir -p "$staging_directory/artifacts"
for relative_path in package.json pnpm-lock.yaml pnpm-workspace.yaml apps/*/package.json packages/*/package.json; do
  mkdir -p "$staging_directory/$(dirname "$relative_path")"
  cp "$repository_root/$relative_path" "$staging_directory/$relative_path"
done
if [ -d "$repository_root/patches" ]; then
  for patch in "$repository_root"/patches/*.patch; do
    [ -f "$patch" ] || continue
    relative_path=${patch#"$repository_root/"}
    mkdir -p "$staging_directory/$(dirname "$relative_path")"
    cp "$patch" "$staging_directory/$relative_path"
  done
fi

# cyclonedx-npm is npm-specific. A temporary hoisted install, resolved from
# the committed pnpm lockfile, avoids traversing pnpm's isolated symlink graph.
pnpm --dir "$staging_directory" install --frozen-lockfile --ignore-scripts --config.node-linker=hoisted
npm --prefix "$staging_directory" shrinkwrap --ignore-scripts

cd "$staging_directory"
node "$repository_root/scripts/security/run-cyclonedx-npm.mjs" --output-file artifacts/sbom-javascript.json --output-format JSON --package-lock-only --ignore-npm-errors --output-reproducible
mv "$staging_directory/artifacts/sbom-javascript.json" "$javascript_sbom"
rm -f "$cyclonedx_log"

cd "$repository_root"
uv run cyclonedx-py environment --output-file artifacts/sbom-python.json --output-format JSON

validate_sbom() {
  label=$1
  path=$2
  uv run python -c 'import json, pathlib, sys; path = pathlib.Path(sys.argv[1]); document = json.loads(path.read_text(encoding="utf-8")); components = document.get("components", []); assert path.stat().st_size > 0 and components, f"{sys.argv[2]} SBOM contains no components"; print(f"{sys.argv[2]} SBOM: {len(components)} components")' "$path" "$label"
}

validate_sbom JavaScript "$javascript_sbom"
validate_sbom Python "$python_sbom"
