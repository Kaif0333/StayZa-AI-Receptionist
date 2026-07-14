from __future__ import annotations

import pathlib
import tomllib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]


class MilestoneOneContractTest(unittest.TestCase):
    def test_authentication_architecture_is_approved(self) -> None:
        plan = (
            ROOT
            / "docs"
            / "implementation"
            / "plans"
            / "MILESTONE_01_AUTHENTICATION_TENANCY_AND_RBAC_IMPLEMENTATION_PLAN.md"
        ).read_text(encoding="utf-8")
        adr = (ROOT / "docs" / "11-adrs" / "ADR-0011-auth-session-and-rls-boundaries.md").read_text(
            encoding="utf-8"
        )
        decision_log = (ROOT / "docs" / "00-governance" / "DECISION_LOG.md").read_text(
            encoding="utf-8"
        )

        self.assertIn("**Status:** Approved for implementation", plan)
        self.assertIn("- Decision: Approved for implementation", plan)
        self.assertIn("## Status\n\nAccepted", adr)
        self.assertIn("- Decision: Accepted for Milestone 1 implementation", adr)
        self.assertIn("| 0011 | Authentication session and RLS boundaries |", decision_log)
        self.assertNotIn("0011 | Authentication session and RLS boundaries (Proposed", decision_log)

    def test_authentication_dependencies_are_exact_and_locked(self) -> None:
        expected_direct_dependencies = {
            "cryptography==49.0.0": ("cryptography", "49.0.0"),
            "email-validator==2.3.0": ("email-validator", "2.3.0"),
            "pwdlib[argon2]==0.3.0": ("pwdlib", "0.3.0"),
            "PyJWT[crypto]==2.13.0": ("pyjwt", "2.13.0"),
            "pyotp==2.10.0": ("pyotp", "2.10.0"),
        }

        pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        direct_dependencies = set(pyproject["project"]["dependencies"])
        lock = tomllib.loads((ROOT / "uv.lock").read_text(encoding="utf-8"))
        locked_versions = {
            package["name"].lower(): package["version"] for package in lock["package"]
        }

        for requirement, (package_name, version) in expected_direct_dependencies.items():
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, direct_dependencies)
                self.assertEqual(locked_versions.get(package_name), version)

    def test_authentication_dependencies_are_in_license_register(self) -> None:
        license_register = (
            ROOT / "docs" / "07-engineering" / "THIRD_PARTY_LICENSE_REGISTER.md"
        ).read_text(encoding="utf-8")

        for dependency in (
            "cryptography 49.0.0",
            "email-validator 2.3.0",
            "pwdlib 0.3.0",
            "PyJWT 2.13.0",
            "pyotp 2.10.0",
        ):
            with self.subTest(dependency=dependency):
                self.assertIn(f"| {dependency} |", license_register)


if __name__ == "__main__":
    unittest.main()
