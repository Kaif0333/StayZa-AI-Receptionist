from __future__ import annotations

import json
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]


class RepositoryContractTest(unittest.TestCase):
    def test_ci_workflow_pins_actions_and_runs_required_commands(self) -> None:
        workflow = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")

        for action in (
            "actions/checkout@93cb6efe18208431cddfb8368fd83d5badbf9bfd",
            "actions/setup-node@a0853c24544627f65ddf259abe73b1d18a591444",
            "astral-sh/setup-uv@37802adc94f370d6bfd71619e3f0bf239e1f3b78",
            "actions/upload-artifact@ea165f8d65b6e75b540449e92b4886f43607fa02",
        ):
            with self.subTest(action=action):
                self.assertIn(action, workflow)

        for command in (
            "pnpm lint",
            "pnpm typecheck",
            "pnpm test",
            "pnpm build",
            "pnpm security:scan",
            "pnpm test:e2e",
            "uv run python scripts/refresh_documentation_manifest.py --check",
        ):
            with self.subTest(command=command):
                self.assertIn(command, workflow)

        self.assertIn("permissions:\n  contents: read", workflow)
        self.assertIn("group: ci-stayza", workflow)
        self.assertIn("cancel-in-progress: false", workflow)
        self.assertEqual(workflow.count("package-manager-cache: false"), 4)
        self.assertNotIn("contents: write", workflow)
        for action in re.findall(r"uses:\s+(\S+)", workflow):
            with self.subTest(pinned_action=action):
                self.assertRegex(action, r"@[0-9a-f]{40}$")

    def test_runtime_and_workspace_files_are_pinned(self) -> None:
        self.assertEqual((ROOT / ".node-version").read_text().strip(), "24.18.0")
        self.assertEqual((ROOT / ".python-version").read_text().strip(), "3.13.14")

        package = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
        self.assertEqual(package["packageManager"].split("+", 1)[0], "pnpm@11.13.0")
        self.assertEqual(package["engines"]["node"], "24.18.0")

        workspace = (ROOT / "pnpm-workspace.yaml").read_text(encoding="utf-8")
        for member in ("apps/*", "packages/*"):
            self.assertIn(member, workspace)
        self.assertIn("typescript: 6.0.3", workspace)
        self.assertIn("eslint: 9.39.5", workspace)

        pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
        self.assertIn('requires-python = "==3.13.14"', pyproject)

    def test_required_lockfiles_exist(self) -> None:
        self.assertTrue((ROOT / "pnpm-lock.yaml").is_file())
        self.assertTrue((ROOT / "uv.lock").is_file())

    def test_sbom_scripts_create_the_ignored_artifact_directory(self) -> None:
        powershell = (ROOT / "scripts/security/generate-sbom.ps1").read_text(encoding="utf-8")
        shell = (ROOT / "scripts/security/generate-sbom.sh").read_text(encoding="utf-8")
        self.assertIn("New-Item -ItemType Directory -Path $artifactsDirectory -Force", powershell)
        self.assertIn('mkdir -p "$artifacts_directory"', shell)

    def test_dependency_build_scripts_are_explicitly_allowlisted(self) -> None:
        workspace = (ROOT / "pnpm-workspace.yaml").read_text(encoding="utf-8")
        self.assertIn("libxmljs2: true", workspace)
        self.assertIn("sharp: true", workspace)
        self.assertIn("unrs-resolver: true", workspace)
        self.assertNotIn("set this to true or false", workspace)

    def test_root_text_files_are_stable_in_fresh_checkouts(self) -> None:
        attributes = (ROOT / ".gitattributes").read_text(encoding="utf-8")
        self.assertIn("* text=auto eol=lf", attributes.splitlines())

        for relative_path in (".editorconfig", ".gitattributes", ".gitignore"):
            with self.subTest(path=relative_path):
                self.assertNotIn(b"\r\n", (ROOT / relative_path).read_bytes())


if __name__ == "__main__":
    unittest.main()
