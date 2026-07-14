from __future__ import annotations

import datetime as dt
import hashlib
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "refresh_documentation_manifest.py"


class DocumentationManifestRefreshTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.repository = pathlib.Path(self.temporary_directory.name)
        (self.repository / "machine").mkdir()
        (self.repository / "packages" / "brand" / "source").mkdir(parents=True)
        (self.repository / "docs").mkdir()

        self.logo = self.repository / "packages" / "brand" / "source" / "logo.bin"
        self.logo.write_bytes(b"approved-brand-bytes\n")
        brand_manifest = {
            "assets": [
                {"path": "source/logo.bin", "present": True},
                {"path": "derived/not-received.png", "present": False},
            ]
        }
        (self.repository / "packages" / "brand" / "manifest.json").write_text(
            json.dumps(brand_manifest), encoding="utf-8", newline="\n"
        )
        (self.repository / "docs" / "z-last.md").write_bytes(b"z\r\n")
        (self.repository / "a-first.txt").write_bytes(b"alpha\n")

        self.known_missing = [
            {
                "path": "packages/brand/derived/not-received.png",
                "status": "unavailable-in-received-workspace",
            }
        ]
        manifest = {
            "pack": "StayZa test pack",
            "version": "3.1",
            "generated": "2026-07-14",
            "last_verified": "2020-01-01",
            "audit_result": "PASS_WITH_DECLARED_GAPS",
            "self_entry_excluded": True,
            "file_count_excluding_manifest": 0,
            "received_manifest_notes": ["Preserve this note."],
            "known_missing_artifacts": self.known_missing,
            "files": [],
        }
        self.manifest_path = self.repository / "machine" / "documentation-manifest.json"
        self.manifest_path.write_text(
            json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n"
        )
        git = shutil.which("git")
        if git is None:
            self.fail("git is required for the manifest refresh contract")
        subprocess.run(
            [git, "init", "--quiet"], cwd=self.repository, check=True, capture_output=True
        )

    def tearDown(self) -> None:
        self.temporary_directory.cleanup()

    def run_refresh(self, *arguments: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--root", str(self.repository), *arguments],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )

    def test_refresh_writes_exact_sorted_manifest_and_preserves_metadata(self) -> None:
        utc_date_before_refresh = dt.datetime.now(dt.UTC).date().isoformat()
        result = self.run_refresh()
        self.assertEqual(result.returncode, 0, result.stderr)
        utc_date_after_refresh = dt.datetime.now(dt.UTC).date().isoformat()

        raw_manifest = self.manifest_path.read_bytes()
        self.assertFalse(raw_manifest.startswith(b"\xef\xbb\xbf"))
        self.assertNotIn(b"\r\n", raw_manifest)
        manifest = json.loads(raw_manifest)
        self.assertEqual(manifest["pack"], "StayZa test pack")
        self.assertEqual(manifest["version"], "3.1")
        self.assertEqual(manifest["generated"], "2026-07-14")
        self.assertEqual(manifest["audit_result"], "PASS_WITH_DECLARED_GAPS")
        self.assertIn(
            manifest["last_verified"],
            {utc_date_before_refresh, utc_date_after_refresh},
        )
        self.assertEqual(manifest["received_manifest_notes"], ["Preserve this note."])
        self.assertEqual(manifest["known_missing_artifacts"], self.known_missing)

        paths = [entry["path"] for entry in manifest["files"]]
        self.assertEqual(paths, sorted(paths))
        self.assertNotIn("machine/documentation-manifest.json", paths)
        self.assertFalse(any(path.startswith(".git/") for path in paths))
        self.assertEqual(manifest["file_count_excluding_manifest"], len(paths))

        first_entry = next(entry for entry in manifest["files"] if entry["path"] == "a-first.txt")
        content = (self.repository / "a-first.txt").read_bytes()
        self.assertEqual(first_entry["size_bytes"], len(content))
        self.assertEqual(first_entry["sha256"], hashlib.sha256(content).hexdigest())

        check_result = self.run_refresh("--check")
        self.assertEqual(check_result.returncode, 0, check_result.stderr)

    def test_verification_date_is_timezone_stable_utc(self) -> None:
        implementation = SCRIPT.read_text(encoding="utf-8")

        self.assertIn("dt.datetime.now(dt.UTC).date().isoformat()", implementation)
        self.assertNotIn("dt.date.today()", implementation)

    def test_check_reports_drift_without_modifying_manifest(self) -> None:
        self.assertEqual(self.run_refresh().returncode, 0)
        original_manifest = self.manifest_path.read_bytes()
        (self.repository / "new-file.txt").write_text("new\n", encoding="utf-8")

        result = self.run_refresh("--check")

        self.assertEqual(result.returncode, 1)
        self.assertIn("out of date", result.stderr.lower())
        self.assertEqual(self.manifest_path.read_bytes(), original_manifest)

    def test_declared_present_brand_asset_must_exist(self) -> None:
        original_manifest = self.manifest_path.read_bytes()
        self.logo.unlink()

        result = self.run_refresh()

        self.assertEqual(result.returncode, 2)
        self.assertIn("declared present brand asset is missing", result.stderr.lower())
        self.assertNotIn(str(self.repository), result.stderr)
        self.assertEqual(self.manifest_path.read_bytes(), original_manifest)

    def test_platform_wrappers_forward_all_arguments_to_the_common_engine(self) -> None:
        powershell = (ROOT / "scripts" / "refresh-documentation-manifest.ps1").read_text(
            encoding="utf-8"
        )
        shell = (ROOT / "scripts" / "refresh-documentation-manifest.sh").read_text(encoding="utf-8")
        self.assertIn("refresh_documentation_manifest.py", powershell)
        self.assertIn("@args", powershell)
        self.assertIn("refresh_documentation_manifest.py", shell)
        self.assertIn('"$@"', shell)


if __name__ == "__main__":
    unittest.main()
