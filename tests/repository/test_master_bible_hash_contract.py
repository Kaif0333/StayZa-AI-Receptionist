from __future__ import annotations

import hashlib
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

from scripts.master_bible_hash import (
    MasterBibleHashContractError,
    calculate_master_bible_sha256,
    find_current_hash_mismatches,
    refresh_current_hash_markers,
)

ROOT = pathlib.Path(__file__).resolve().parents[2]
REFRESH_SCRIPT = ROOT / "scripts/refresh_master_bible_hashes.py"
BASELINE = "52920e5344226e1d2c598ba6ee41d9a217e2416d"
RECEIVED_HASH = "50c9391f7ae87904aca7b54167e42dbf7c2f498be37ecfde7f8dc49c52e7c566"
HISTORICAL_REVIEW_SHA256 = "34e9d63b4d95eb3aaf90e0ae88205fda0d5b1059bdd899d5c17fa2c95aef8a64"
BASELINE_MARKER_PATHS = {
    "README.md",
    "docs/01-product/FUTURE_ROADMAP.md",
    "docs/01-product/MVP_SCOPE.md",
    "docs/01-product/PERSONAS_AND_ROLES.md",
    "docs/01-product/PRICING_BILLING_AND_UNIT_ECONOMICS.md",
    "docs/01-product/PRODUCT_CHARTER.md",
    "docs/01-product/PRODUCT_REQUIREMENTS.md",
    "docs/01-product/USER_JOURNEYS.md",
    "docs/01-product/VISION.md",
    "docs/02-design/BRAND_GUIDELINES.md",
    "docs/02-design/INFORMATION_ARCHITECTURE.md",
    "docs/02-design/UI_UX_SPEC.md",
    "docs/03-architecture/API_SPEC.md",
    "docs/03-architecture/DATABASE_SCHEMA.md",
    "docs/03-architecture/DOMAIN_MODEL.md",
    "docs/03-architecture/EVENT_CATALOG.md",
    "docs/03-architecture/MULTI_TENANCY_AND_RBAC.md",
    "docs/03-architecture/PROVIDER_ADAPTERS.md",
    "docs/03-architecture/STATE_MACHINES.md",
    "docs/03-architecture/SUBDOMAIN_AND_NETWORK_ARCHITECTURE.md",
    "docs/03-architecture/SYSTEM_ARCHITECTURE.md",
    "docs/04-voice-ai/CONVERSATION_FLOWS.md",
    "docs/04-voice-ai/STT_TTS_LLM_TELEPHONY.md",
    "docs/04-voice-ai/VOICE_AI_SPEC.md",
    "docs/04-voice-ai/VOICE_EVALUATION_PLAN.md",
    "docs/04-voice-ai/VOICE_RUNTIME_ARCHITECTURE.md",
    "docs/05-automation-messaging/BACKGROUND_JOBS.md",
    "docs/05-automation-messaging/N8N_AUTOMATION_SPEC.md",
    "docs/05-automation-messaging/WHATSAPP_EMAIL_SMS.md",
    "docs/06-security/IDENTITY_AADHAAR_AND_DOCUMENTS.md",
    "docs/06-security/PRIVACY_AND_RETENTION.md",
    "docs/06-security/SECURITY_ARCHITECTURE.md",
    "docs/07-engineering/CI_CD.md",
    "docs/07-engineering/DEFINITION_OF_DONE.md",
    "docs/07-engineering/DEPLOYMENT_AND_INFRASTRUCTURE.md",
    "docs/07-engineering/DEVELOPMENT_STANDARDS.md",
    "docs/07-engineering/OBSERVABILITY_RUNBOOK.md",
    "docs/07-engineering/REPOSITORY_STRUCTURE.md",
    "docs/07-engineering/RISK_REGISTER.md",
    "docs/07-engineering/TEST_STRATEGY.md",
    "docs/08-roadmap/PILOT_PLAN.md",
    "docs/08-roadmap/ROADMAP.md",
}
HISTORICAL_PATHS = {
    "docs/implementation/plans/"
    "MILESTONE_00_REPOSITORY_SOURCE_OF_TRUTH_AND_LOCAL_PLATFORM_IMPLEMENTATION_PLAN.md",
    "docs/source-of-truth/STAYZA_FINAL_DOCUMENT_REVIEW_REPORT.md",
}


def baseline_marker_paths() -> set[str]:
    git = shutil.which("git")
    if git is None:
        return set(BASELINE_MARKER_PATHS)
    result = subprocess.run(
        [
            git,
            "grep",
            "-F",
            "-l",
            "**Master Bible SHA-256:**",
            BASELINE,
            "--",
            "README.md",
            "docs",
        ],
        cwd=ROOT,
        check=False,
        capture_output=True,
        text=True,
    )
    if result.returncode == 0:
        discovered = {line.split(":", 1)[1] for line in result.stdout.splitlines()}
        if discovered != BASELINE_MARKER_PATHS:
            raise AssertionError("available historical baseline differs from fail-closed fallback")
        return discovered
    return set(BASELINE_MARKER_PATHS)


class MasterBibleHashContractTest(unittest.TestCase):
    def test_every_current_hash_marker_matches_the_bible(self) -> None:
        self.assertEqual([], find_current_hash_mismatches(ROOT))

    def test_historical_hash_records_remain_historical(self) -> None:
        plan = (
            ROOT / "docs/implementation/plans/"
            "MILESTONE_00_REPOSITORY_SOURCE_OF_TRUTH_AND_LOCAL_PLATFORM_IMPLEMENTATION_PLAN.md"
        ).read_text(encoding="utf-8")
        review = (ROOT / "docs/source-of-truth/STAYZA_FINAL_DOCUMENT_REVIEW_REPORT.md").read_text(
            encoding="utf-8"
        )
        self.assertIn(RECEIVED_HASH, plan)
        self.assertIn(RECEIVED_HASH, review)

    def test_historical_review_is_byte_identical_to_milestone_one_base(self) -> None:
        relative = "docs/source-of-truth/STAYZA_FINAL_DOCUMENT_REVIEW_REPORT.md"
        current = (ROOT / relative).read_bytes()
        git = shutil.which("git")
        if git is None:
            self.assertEqual(HISTORICAL_REVIEW_SHA256, hashlib.sha256(current).hexdigest())
            return
        result = subprocess.run(
            [git, "show", f"{BASELINE}:{relative}"],
            cwd=ROOT,
            check=False,
            capture_output=True,
        )
        if result.returncode == 0:
            self.assertEqual(result.stdout, current)
        self.assertEqual(HISTORICAL_REVIEW_SHA256, hashlib.sha256(current).hexdigest())

    def test_inventory_matches_baseline_declarations_and_historical_exclusions(self) -> None:
        inventory = json.loads(
            (ROOT / "machine/master-bible-hash-inventory.json").read_text(encoding="utf-8")
        )
        expected_current = baseline_marker_paths()
        expected_current.update(
            {
                "docs/00-governance/SOURCE_OF_TRUTH.md",
                "docs/00-governance/EXECUTION_BASELINE.md",
            }
        )
        self.assertEqual(44, len(inventory["current"]))
        self.assertEqual(2, len(inventory["historical"]))
        self.assertEqual(expected_current, set(inventory["current"]))
        self.assertEqual(HISTORICAL_PATHS, set(inventory["historical"]))

    def test_source_of_truth_distinguishes_received_and_current_hashes(self) -> None:
        source = (ROOT / "docs/00-governance/SOURCE_OF_TRUTH.md").read_text(encoding="utf-8")
        self.assertIn(f"Received pack-generation SHA-256: `{RECEIVED_HASH}`", source)
        self.assertIn(
            f"**Current approved Master Bible SHA-256:** `{calculate_master_bible_sha256(ROOT)}`",
            source,
        )

    def test_current_marker_files_are_utf8_lf_without_marker_trailing_space(self) -> None:
        inventory = json.loads(
            (ROOT / "machine/master-bible-hash-inventory.json").read_text(encoding="utf-8")
        )
        for relative in inventory["current"]:
            content = (ROOT / relative).read_bytes()
            with self.subTest(path=relative):
                self.assertFalse(content.startswith(b"\xef\xbb\xbf"))
                self.assertNotIn(b"\r\n", content)
                for line in content.decode("utf-8").splitlines():
                    if "Master Bible SHA-256:**" in line:
                        self.assertEqual(line, line.rstrip())

    def test_current_hash_check_is_nonmutating_when_repository_is_current(self) -> None:
        inventory = json.loads(
            (ROOT / "machine/master-bible-hash-inventory.json").read_text(encoding="utf-8")
        )
        before = {relative: (ROOT / relative).read_bytes() for relative in inventory["current"]}

        self.assertEqual([], find_current_hash_mismatches(ROOT))

        after = {relative: (ROOT / relative).read_bytes() for relative in inventory["current"]}
        self.assertEqual(before, after)


class MasterBibleInventoryMutationTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.temporary_directory.name)
        (self.root / "machine").mkdir()
        (self.root / "docs" / "source-of-truth").mkdir(parents=True)
        (self.root / "docs" / "current").mkdir()
        (self.root / "docs" / "history").mkdir()
        self.bible = (
            self.root / "docs/source-of-truth/STAYZA_MASTER_PRODUCT_AND_DEVELOPMENT_BIBLE.md"
        )
        self.bible.write_text("bible\n", encoding="utf-8", newline="\n")
        self.digest = hashlib.sha256(self.bible.read_bytes()).hexdigest()
        self.current = self.root / "docs/current/current.md"
        self.current.write_text(
            f"**Master Bible SHA-256:** `{'0' * 64}`  \n",
            encoding="utf-8",
            newline="\n",
        )
        self.historical = self.root / "docs/history/history.md"
        self.historical.write_text(
            f"**Master Bible SHA-256:** `{RECEIVED_HASH}`  \n",
            encoding="utf-8",
            newline="\n",
        )
        self.inventory_path = self.root / "machine/master-bible-hash-inventory.json"
        self.write_inventory(["docs/current/current.md"], ["docs/history/history.md"])

    def tearDown(self) -> None:
        self.temporary_directory.cleanup()

    def write_inventory(self, current: list[str], historical: list[str]) -> None:
        self.inventory_path.write_text(
            json.dumps({"current": current, "historical": historical}) + "\n",
            encoding="utf-8",
            newline="\n",
        )

    def test_refresh_updates_only_current_entry_and_normalizes_marker_line(self) -> None:
        historical_before = self.historical.read_bytes()

        self.assertEqual(1, refresh_current_hash_markers(self.root))

        self.assertEqual(historical_before, self.historical.read_bytes())
        self.assertEqual(
            f"**Master Bible SHA-256:** `{self.digest}`\n",
            self.current.read_text(encoding="utf-8"),
        )
        self.assertEqual([], find_current_hash_mismatches(self.root))
        self.assertEqual(0, refresh_current_hash_markers(self.root))

    def test_inventory_rejects_duplicate_entries(self) -> None:
        self.write_inventory(
            ["docs/current/current.md", "docs/current/current.md"],
            ["docs/history/history.md"],
        )
        with self.assertRaises(MasterBibleHashContractError):
            find_current_hash_mismatches(self.root)

    def test_inventory_rejects_separator_alias_duplicates(self) -> None:
        self.write_inventory(
            ["docs/current/current.md", r"docs\current\current.md"],
            ["docs/history/history.md"],
        )
        with self.assertRaises(MasterBibleHashContractError):
            find_current_hash_mismatches(self.root)

    def test_inventory_rejects_drive_relative_paths_as_unsafe(self) -> None:
        self.write_inventory(["C:relative.md"], ["docs/history/history.md"])
        with self.assertRaisesRegex(MasterBibleHashContractError, "unsafe"):
            find_current_hash_mismatches(self.root)

    def test_inventory_rejects_unsafe_missing_and_non_markdown_entries(self) -> None:
        unsafe_entries = [
            "../outside.md",
            r"..\outside.md",
            "/absolute.md",
            r"C:\absolute.md",
            r"\\server\share\absolute.md",
            "docs/current/missing.md",
            "docs/current/current.txt",
        ]
        for unsafe in unsafe_entries:
            with self.subTest(path=unsafe):
                self.write_inventory([unsafe], ["docs/history/history.md"])
                with self.assertRaises(MasterBibleHashContractError):
                    find_current_hash_mismatches(self.root)

    def test_refresh_validates_every_marker_before_writing_any_file(self) -> None:
        second = self.root / "docs/current/second.md"
        second.write_text("missing marker\n", encoding="utf-8", newline="\n")
        self.write_inventory(
            ["docs/current/current.md", "docs/current/second.md"],
            ["docs/history/history.md"],
        )
        original = self.current.read_bytes()

        with self.assertRaises(MasterBibleHashContractError):
            refresh_current_hash_markers(self.root)

        self.assertEqual(original, self.current.read_bytes())

    def test_refresh_cli_writes_only_exact_changed_paths(self) -> None:
        paths_file = self.root / "runtime/changed-paths.txt"
        result = subprocess.run(
            [
                sys.executable,
                str(REFRESH_SCRIPT),
                "--root",
                str(self.root),
                "--paths-file",
                str(paths_file),
            ],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )

        self.assertEqual(0, result.returncode, result.stderr)
        self.assertEqual(b"docs/current/current.md\n", paths_file.read_bytes())
        self.assertNotIn("changed", paths_file.read_text(encoding="utf-8"))

    def test_refresh_cli_clears_paths_file_when_validation_fails(self) -> None:
        paths_file = self.root / "runtime/changed-paths.txt"
        paths_file.parent.mkdir()
        paths_file.write_text("stale.md\n", encoding="utf-8", newline="\n")
        self.write_inventory(["../outside.md"], ["docs/history/history.md"])

        result = subprocess.run(
            [
                sys.executable,
                str(REFRESH_SCRIPT),
                "--root",
                str(self.root),
                "--paths-file",
                str(paths_file),
            ],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )

        self.assertEqual(2, result.returncode)
        self.assertEqual(b"", paths_file.read_bytes())


if __name__ == "__main__":
    unittest.main()
