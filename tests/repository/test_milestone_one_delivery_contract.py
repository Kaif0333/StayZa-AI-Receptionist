from __future__ import annotations

import json
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]


class MilestoneOneDeliveryContractTest(unittest.TestCase):
    def test_final_milestone_commands_are_public_and_portable(self) -> None:
        package = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
        scripts = package["scripts"]
        expected_scripts = {
            "auth:seed": "node scripts/platform.mjs auth-seed",
            "auth:acceptance": "node scripts/platform.mjs auth-acceptance",
            "migration:check": "node scripts/platform.mjs migration-check",
            "security": "node scripts/platform.mjs security-scan",
        }
        for name, command in expected_scripts.items():
            with self.subTest(script=name):
                self.assertEqual(scripts.get(name), command)

        makefile = (ROOT / "Makefile").read_text(encoding="utf-8")
        targets = set(re.findall(r"^([a-z][a-z0-9:-]*):", makefile, re.MULTILINE))
        for target in ("auth-seed", "auth-acceptance", "migration-check", "security"):
            with self.subTest(target=target):
                self.assertIn(target, targets)

        platform = (ROOT / "scripts" / "platform.mjs").read_text(encoding="utf-8")
        for command in ("auth-seed", "auth-acceptance", "migration-check"):
            with self.subTest(command=command):
                self.assertIn(f'"{command}"', platform)
                self.assertIn(f'case "{command}":', platform)

    def test_task_eleven_fixture_and_bounded_acceptance_files_exist(self) -> None:
        required_files = (
            "services/backend/scripts/create_local_auth_fixtures.py",
            "services/backend/scripts/clear_local_auth_state.py",
            "services/backend/tests/integration/test_local_auth_fixtures_integration.py",
            "tests/load/auth_boundaries.py",
            "tests/e2e/auth-tenancy-live.spec.ts",
        )
        for relative_path in required_files:
            with self.subTest(path=relative_path):
                self.assertTrue((ROOT / relative_path).is_file())

        ignored = (ROOT / ".gitignore").read_text(encoding="utf-8")
        self.assertIn(".runtime/", ignored)

    def test_credentialed_browser_acceptance_disables_failure_artifacts(self) -> None:
        live_spec = (ROOT / "tests" / "e2e" / "auth-tenancy-live.spec.ts").read_text(
            encoding="utf-8"
        )
        for artifact in ("screenshot", "trace", "video"):
            with self.subTest(artifact=artifact):
                self.assertRegex(live_spec, rf'{artifact}:\s*"off"')

    def test_admin_acceptance_proves_the_real_tenant_api_denies_implicit_access(self) -> None:
        live_spec = (ROOT / "tests" / "e2e" / "auth-tenancy-live.spec.ts").read_text(
            encoding="utf-8"
        )
        load_acceptance = (ROOT / "tests" / "load" / "auth_boundaries.py").read_text(
            encoding="utf-8"
        )

        self.assertIn("page.request.get(", live_spec)
        self.assertIn("fixture.organizations.primary.id", live_spec)
        self.assertIn("expect(tenantResponse.status()).toBe(401)", live_spec)
        self.assertIn('expect(tenantPayload.error.code).toBe("AUTH_SESSION_EXPIRED")', live_spec)

        self.assertIn('accounts["admin"]', load_acceptance)
        self.assertRegex(load_acceptance, r'organizations\[["\']primary["\']\]\[["\']id["\']\]')
        self.assertIn("tenant_response.status_code != 401", load_acceptance)
        self.assertIn('tenant_error != "AUTH_SESSION_EXPIRED"', load_acceptance)

    def test_ci_runs_milestone_one_migration_acceptance_and_security_gates(self) -> None:
        workflow = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
        for command in (
            "pnpm migration:check",
            "pnpm auth:acceptance",
            "pnpm security",
        ):
            with self.subTest(command=command):
                self.assertIn(command, workflow)
        self.assertIn("milestone-01-browser-failure-evidence", workflow)
        self.assertIn("milestone-01-cyclonedx-sboms", workflow)

    def test_task_twelve_evidence_is_complete_and_human_gated(self) -> None:
        evidence_root = ROOT / "docs" / "implementation" / "evidence" / "milestone-01"
        required_files = (
            "TEST_REPORT.md",
            "ACCEPTANCE_REPORT.md",
            "api-examples.md",
            "security-matrix.md",
            "rollback-report.md",
            "runtime/.gitkeep",
            "screenshots/.gitkeep",
        )
        for relative_path in required_files:
            with self.subTest(path=relative_path):
                self.assertTrue((evidence_root / relative_path).is_file())

        ignored = (ROOT / ".gitignore").read_text(encoding="utf-8")
        for directory in ("runtime", "screenshots"):
            with self.subTest(ignored_directory=directory):
                prefix = f"docs/implementation/evidence/milestone-01/{directory}"
                self.assertIn(f"{prefix}/*", ignored)
                self.assertIn(f"!{prefix}/.gitkeep", ignored)

        acceptance = (evidence_root / "ACCEPTANCE_REPORT.md").read_text(encoding="utf-8")
        self.assertIn(
            "**Overall state:** Owner-acceptance statement recorded;",
            acceptance,
        )
        self.assertIn("`i accept milestone 1`", acceptance)
        self.assertIn("`422e9e20efc4b7ac662066622697dcb4de2e54f1`", acceptance)
        self.assertIn("`28b4b3c1266db91aec2f5582ff1f8819b1ff6beb`", acceptance)
        self.assertIn("`HUM-M1-ACCESSIBILITY` remains pending evidence", acceptance)
        self.assertIn(
            "No per-journey keyboard order, visible focus, 200% browser zoom/reflow, "
            "or screen-reader observations were supplied",
            acceptance,
        )
        self.assertIn(
            "- **Reviewer:** Responsible human / project owner; owner statement recorded",
            acceptance,
        )
        self.assertIn(
            "- **Decision:** Owner-acceptance statement recorded; complete decision remains "
            "`pending_evidence`",
            acceptance,
        )
        self.assertIn("- **Owner-statement date:** 29 July 2026", acceptance)
        self.assertIn("- **Gate-acceptance date:** Not recorded", acceptance)
        self.assertIn("- **Merge authorization:** Not granted", acceptance)
        self.assertIn(
            "- **Milestone 2 authorization:** No merge or deployment authorization granted",
            acceptance,
        )

        api_examples = (evidence_root / "api-examples.md").read_text(encoding="utf-8")
        self.assertIn("illustrative and redacted", api_examples)
        self.assertIn("must not be executed as credentials", api_examples)

        status = (ROOT / "docs" / "implementation" / "status.md").read_text(encoding="utf-8")
        plans = (ROOT / "docs" / "implementation" / "plans" / "README.md").read_text(
            encoding="utf-8"
        )
        for document in (status, plans):
            normalized = " ".join(document.split())
            self.assertIn("Milestone 1 owner-acceptance statement is recorded", normalized)
            self.assertIn("`HUM-M1-ACCESSIBILITY` remains pending evidence", normalized)
            self.assertIn("Milestone 2 must not begin", normalized)
            self.assertIn("Merge to `main` remains deferred", normalized)


if __name__ == "__main__":
    unittest.main()
