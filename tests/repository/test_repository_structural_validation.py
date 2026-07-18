from __future__ import annotations

import hashlib
import importlib.util
import json
import pathlib
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
VALIDATOR_PATH = ROOT / "scripts" / "validate-repository.py"
sys.path.insert(0, str(VALIDATOR_PATH.parent))
SPEC = importlib.util.spec_from_file_location("stayza_repository_validator", VALIDATOR_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError(f"Unable to load {VALIDATOR_PATH}")
VALIDATOR = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = VALIDATOR
SPEC.loader.exec_module(VALIDATOR)


class RepositoryStructuralValidationTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.temp.name)

    def tearDown(self) -> None:
        self.temp.cleanup()

    def test_duplicate_json_and_yaml_keys_fail(self) -> None:
        json_path = self.root / "duplicate.json"
        json_path.write_text('{"key": 1, "key": 2}', encoding="utf-8")
        with self.assertRaises(ValueError):
            VALIDATOR.load_json_no_duplicates(json_path)

        yaml_path = self.root / "duplicate.yaml"
        yaml_path.write_text("key: 1\nkey: 2\n", encoding="utf-8")
        errors = VALIDATOR.validate_yaml(self.root, [pathlib.Path("duplicate.yaml")])
        self.assertTrue(any("duplicate key" in error for error in errors))

    def test_invalid_schema_is_reported(self) -> None:
        path = self.root / "invalid.schema.json"
        path.write_text(
            json.dumps({"$schema": "https://json-schema.org/draft/2020-12/schema", "type": 7}),
            encoding="utf-8",
        )
        errors = VALIDATOR.validate_json_schemas(self.root, [pathlib.Path(path.name)])
        self.assertTrue(errors)

    def test_exact_line_allowlist_is_hash_bound_and_must_be_used(self) -> None:
        policy = self.root / "policy.md"
        line = "The word TODO is discussed as policy."
        policy.write_text(line + "\n", encoding="utf-8")
        allowlist_path = self.root / "allowlist.json"
        record = {
            "path": "policy.md",
            "line_number": 1,
            "line_sha256": hashlib.sha256(line.encode()).hexdigest(),
            "rule_ids": ["PLACEHOLDER-TODO"],
            "rationale": "Policy discussion.",
            "owner": "Engineering owner",
            "revalidation_trigger": "Line changes",
        }
        allowlist_path.write_text(json.dumps({"entries": [record]}), encoding="utf-8")
        allowlist, errors = VALIDATOR.load_validation_allowlist(self.root, allowlist_path)
        self.assertEqual(errors, [])
        self.assertEqual(
            VALIDATOR.validate_rewrite_guards(self.root, [pathlib.Path("policy.md")], allowlist),
            [],
        )

        record["line_sha256"] = "0" * 64
        allowlist_path.write_text(json.dumps({"entries": [record]}), encoding="utf-8")
        allowlist, errors = VALIDATOR.load_validation_allowlist(self.root, allowlist_path)
        self.assertEqual(errors, [])
        findings = VALIDATOR.validate_rewrite_guards(
            self.root, [pathlib.Path("policy.md")], allowlist
        )
        self.assertTrue(any("stale" in error for error in findings))

    def test_unused_allowlist_entry_is_rejected(self) -> None:
        policy = self.root / "policy.md"
        line = "This line does not contain a guarded token."
        policy.write_text(line + "\n", encoding="utf-8")
        entry = VALIDATOR.AllowlistEntry(
            path="policy.md",
            line_number=1,
            line_sha256=hashlib.sha256(line.encode()).hexdigest(),
            rule_id="PLACEHOLDER-TODO",
            rationale="Policy discussion.",
            owner="Engineering owner",
            revalidation_trigger="Line changes",
        )
        errors = VALIDATOR.validate_rewrite_guards(self.root, [pathlib.Path("policy.md")], [entry])
        self.assertTrue(any("unused allowlist entry" in error for error in errors), errors)

    def test_each_unallowlisted_placeholder_is_rejected(self) -> None:
        for token, rule_id in (
            ("TBD", "PLACEHOLDER-TBD"),
            ("TODO", "PLACEHOLDER-TODO"),
            ("FIXME", "PLACEHOLDER-FIXME"),
        ):
            with self.subTest(token=token):
                path = self.root / f"{token.lower()}.md"
                path.write_text(f"Unresolved {token} value.\n", encoding="utf-8")
                errors = VALIDATOR.validate_rewrite_guards(self.root, [pathlib.Path(path.name)], [])
                self.assertTrue(any(rule_id in error for error in errors), errors)

    def test_clean_candidate_set_has_no_rewrite_findings(self) -> None:
        path = self.root / "clean.md"
        path.write_text("All values remain explicitly unclaimed.\n", encoding="utf-8")
        self.assertEqual(
            VALIDATOR.validate_rewrite_guards(self.root, [pathlib.Path(path.name)], []),
            [],
        )

    def test_rewrite_guard_does_not_scan_its_allowlist_metadata(self) -> None:
        path = self.root / VALIDATOR.ALLOWLIST_RELATIVE_PATH
        path.parent.mkdir(parents=True)
        path.write_text(
            json.dumps(
                {
                    "entries": [],
                    "documented_rule_names": [
                        "PLACEHOLDER-TODO",
                        "UNSUPPORTED-COMPLETION",
                    ],
                }
            ),
            encoding="utf-8",
        )

        errors = VALIDATOR.validate_rewrite_guards(
            self.root, [VALIDATOR.ALLOWLIST_RELATIVE_PATH], []
        )

        self.assertEqual(errors, [])

    def test_stale_language_and_fake_completion_are_rejected(self) -> None:
        path = self.root / "current.md"
        path.write_text(
            '"enabled_languages":["en-IN","hi-IN","te-IN"]\nEvidence: verified\n',
            encoding="utf-8",
        )
        errors = VALIDATOR.validate_rewrite_guards(self.root, [pathlib.Path(path.name)], [])
        self.assertTrue(any("STALE-LANGUAGE" in error for error in errors))
        self.assertTrue(any("UNSUPPORTED-COMPLETION" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
