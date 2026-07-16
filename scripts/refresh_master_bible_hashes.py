from __future__ import annotations

import argparse
import pathlib
import sys

from master_bible_hash import (
    MasterBibleHashContractError,
    find_current_hash_mismatches,
    refresh_current_hash_marker_paths,
)


def _write_paths_file(path: pathlib.Path, paths: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    content = "".join(f"{item}\n" for item in paths).encode("utf-8")
    path.write_bytes(content)


def parse_arguments(arguments: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Refresh current Master Bible hash markers.")
    parser.add_argument("--check", action="store_true", help="Check without changing files.")
    parser.add_argument(
        "--paths-file",
        type=pathlib.Path,
        help="Write exact changed repository-relative paths, one per line.",
    )
    parser.add_argument(
        "--root",
        type=pathlib.Path,
        default=pathlib.Path(__file__).resolve().parents[1],
        help=argparse.SUPPRESS,
    )
    return parser.parse_args(arguments)


def main(arguments: list[str] | None = None) -> int:
    options = parse_arguments(arguments)
    root = options.root.resolve()
    try:
        if options.check:
            mismatches = find_current_hash_mismatches(root)
            paths = [message.split(":", 1)[0] for message in mismatches]
            if options.paths_file is not None:
                _write_paths_file(options.paths_file, paths)
            if mismatches:
                for mismatch in mismatches:
                    print(mismatch, file=sys.stderr)
                print(f"Master Bible hash check failed for {len(mismatches)} file(s).")
                return 1
            print("Master Bible hash check passed for all current declarations.")
            return 0

        changed = refresh_current_hash_marker_paths(root)
        if options.paths_file is not None:
            _write_paths_file(options.paths_file, changed)
        print(f"Master Bible hash refresh changed {len(changed)} file(s).")
        for path in changed:
            print(path)
        return 0
    except MasterBibleHashContractError as error:
        if options.paths_file is not None:
            _write_paths_file(options.paths_file, [])
        print(f"Master Bible hash refresh failed: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
