from __future__ import annotations

import json
import os
import pathlib
import re
import shutil
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]

COMMANDS = (
    "auth-keys",
    "bootstrap",
    "dev",
    "stop",
    "reset",
    "lint",
    "typecheck",
    "test",
    "test-unit",
    "test-integration",
    "test-e2e",
    "test-voice",
    "migrate",
    "migration",
    "seed",
    "build",
    "security-scan",
    "openapi-generate",
    "openapi-check",
    "load-test",
)

PACKAGE_SCRIPTS = {
    "auth-keys": "auth:keys",
    "bootstrap": "bootstrap",
    "dev": "dev",
    "stop": "stop",
    "reset": "reset",
    "lint": "lint",
    "typecheck": "typecheck",
    "test": "test",
    "test-unit": "test:unit",
    "test-integration": "test:integration",
    "test-e2e": "test:e2e",
    "test-voice": "test:voice",
    "migrate": "migrate",
    "migration": "migration",
    "seed": "seed",
    "build": "build",
    "security-scan": "security:scan",
    "openapi-generate": "openapi:generate",
    "openapi-check": "openapi:check",
    "load-test": "load:test",
}


def command_environment() -> dict[str, str]:
    environment = os.environ.copy()
    tools = [ROOT / ".tools" / "bin", ROOT / ".tools" / "uv"]
    environment["PATH"] = os.pathsep.join(
        [*(str(path) for path in tools), environment.get("PATH", "")]
    )
    return environment


def node_executable(environment: dict[str, str]) -> str:
    executable = shutil.which("node", path=environment["PATH"])
    if executable is None:
        raise RuntimeError("Node is not available on PATH")
    return executable


class CommandContractTest(unittest.TestCase):
    def test_makefile_and_package_expose_appendix_m_commands(self) -> None:
        makefile = (ROOT / "Makefile").read_text(encoding="utf-8")
        targets = set(re.findall(r"^([a-z][a-z0-9-]*):", makefile, re.MULTILINE))

        package = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
        scripts = package["scripts"]

        for command in COMMANDS:
            with self.subTest(command=command):
                self.assertIn(command, targets)
                self.assertIn(PACKAGE_SCRIPTS[command], scripts)

    def test_bootstrap_downloads_are_versioned_and_hash_verified(self) -> None:
        expected = {
            "scripts/bootstrap-uv.ps1": (
                "https://astral.sh/uv/0.11.28/install.ps1",
                "09ac738e5c5eea1d94284b80ceb49b81097891218a79751d08116cd8552b492d",
            ),
            "scripts/bootstrap-uv.sh": (
                "https://astral.sh/uv/0.11.28/install.sh",
                "b7b3fe80cad1142a2a5794050b7db7b3291d1bac1423b0732571dd9366e8ca8b",
            ),
        }
        for relative_path, required_values in expected.items():
            with self.subTest(path=relative_path):
                contents = (ROOT / relative_path).read_text(encoding="utf-8")
                for value in required_values:
                    self.assertIn(value, contents)

    def test_platform_runner_uses_non_shell_argument_arrays(self) -> None:
        platform = (ROOT / "scripts/platform.mjs").read_text(encoding="utf-8")
        self.assertIn("spawnSync", platform)
        self.assertIn("shell: false", platform)
        self.assertIn('return run("pnpm", args, options);', platform)
        self.assertNotIn("execSync", platform)

    @unittest.skipIf(
        os.environ.get("STAYZA_SKIP_TOOLCHAIN_DOCTOR") == "1",
        "documentation-only CI explicitly skipped the local toolchain doctor",
    )
    def test_doctor_reports_the_exact_toolchain(self) -> None:
        environment = command_environment()
        result = subprocess.run(
            [node_executable(environment), "scripts/platform.mjs", "doctor"],
            cwd=ROOT,
            env=environment,
            capture_output=True,
            check=False,
            text=True,
            timeout=60,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            json.loads(result.stdout),
            {
                "docker": "available",
                "node": "24.18.0",
                "python": "3.13.14",
                "pnpm": "11.13.0",
                "uv": "0.11.28",
            },
        )

    def test_unknown_platform_command_is_rejected(self) -> None:
        environment = command_environment()
        result = subprocess.run(
            [node_executable(environment), "scripts/platform.mjs", "not-a-command"],
            cwd=ROOT,
            env=environment,
            capture_output=True,
            check=False,
            text=True,
            timeout=30,
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("Supported commands:", result.stderr)

    def test_destructive_reset_and_migration_name_are_explicit(self) -> None:
        environment = command_environment()
        executable = node_executable(environment)
        for command, expected_message in (
            ("reset", "--confirm-local-reset"),
            ("migration", "non-empty name"),
        ):
            with self.subTest(command=command):
                result = subprocess.run(
                    [executable, "scripts/platform.mjs", command],
                    cwd=ROOT,
                    env=environment,
                    capture_output=True,
                    check=False,
                    text=True,
                    timeout=30,
                )
                self.assertEqual(result.returncode, 2)
                self.assertIn(expected_message, result.stderr)


if __name__ == "__main__":
    unittest.main()
