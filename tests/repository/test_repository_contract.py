from __future__ import annotations

import json
import pathlib
import re
import unittest

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]


class RepositoryContractTest(unittest.TestCase):
    def test_repository_has_no_secret_bearing_contribution_workflows(self) -> None:
        def mapping_nodes(node: object) -> list[dict[object, object]]:
            if isinstance(node, dict):
                return [node, *[item for value in node.values() for item in mapping_nodes(value)]]
            if isinstance(node, list):
                return [item for value in node for item in mapping_nodes(value)]
            return []

        def action_references(node: object) -> list[str]:
            return [str(mapping["uses"]) for mapping in mapping_nodes(node) if "uses" in mapping]

        workflows = ROOT / ".github" / "workflows"
        retired = (
            workflows / "stayza-contribution-tracker.yml",
            workflows / "stayza-contribution-history-backfill.yml",
        )
        for path in retired:
            with self.subTest(path=path.name):
                self.assertFalse(
                    path.exists(),
                    "Contribution automation must remain local/secretless until a "
                    "protected external trust boundary is configured.",
                )

        secret_expression = re.compile(
            r"\$\{\{(?:(?!\}\})[\s\S])*?\bsecrets\b",
            re.IGNORECASE,
        )
        for unsafe_expression in (
            "${{ secrets.PROVIDER_TOKEN }}",
            "${{secrets.PROVIDER_TOKEN}}",
            "${{\n secrets.PROVIDER_TOKEN }}",
            "${{ secrets ['PROVIDER_TOKEN'] }}",
            "${{ toJSON(secrets) }}",
        ):
            self.assertRegex(unsafe_expression, secret_expression)

        quoted_mutable = yaml.safe_load(
            'jobs:\n  test:\n    steps:\n      - uses : "actions/checkout@v4"\n'
        )
        self.assertEqual(action_references(quoted_mutable), ["actions/checkout@v4"])
        inherited_secrets = yaml.safe_load(
            "jobs:\n  caller:\n    uses: owner/repository/.github/workflows/job.yml@main\n"
            "    secrets: inherit\n"
        )
        self.assertTrue(
            any(mapping.get("secrets") == "inherit" for mapping in mapping_nodes(inherited_secrets))
        )

        workflow_paths = (*workflows.glob("*.yml"), *workflows.glob("*.yaml"))
        for path in workflow_paths:
            workflow = path.read_text(encoding="utf-8")
            with self.subTest(path=path.name):
                self.assertNotRegex(workflow, secret_expression)
                parsed_workflow = yaml.safe_load(workflow)
                mappings = mapping_nodes(parsed_workflow)
                for mapping in mappings:
                    self.assertNotIn("secrets", mapping)
                for action in action_references(parsed_workflow):
                    self.assertRegex(action, r"^[^@\s]+@[0-9a-f]{40}$")
                checkout_steps = [
                    mapping
                    for mapping in mappings
                    if str(mapping.get("uses", "")).startswith("actions/checkout@")
                ]
                for step in checkout_steps:
                    with_config = step.get("with")
                    self.assertIsInstance(with_config, dict)
                    self.assertIs(with_config.get("persist-credentials"), False)

    def test_ci_workflow_pins_actions_and_runs_required_commands(self) -> None:
        workflow = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")

        for action in (
            "actions/checkout@93cb6efe18208431cddfb8368fd83d5badbf9bfd",
            "actions/setup-node@a0853c24544627f65ddf259abe73b1d18a591444",
            "astral-sh/setup-uv@37802adc94f370d6bfd71619e3f0bf239e1f3b78",
            "actions/upload-artifact@043fb46d1a93c77aae656e7c1c64a875d1fc6a0a",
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
        self.assertIn("cancel-in-progress: true", workflow)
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

    def test_high_severity_transitive_dependency_fixes_remain_pinned(self) -> None:
        workspace = (ROOT / "pnpm-workspace.yaml").read_text(encoding="utf-8")
        lockfile = (ROOT / "pnpm-lock.yaml").read_text(encoding="utf-8")

        patched = {
            "fast-uri": "3.1.5",
            "sharp": "0.35.3",
            "shell-quote": "1.10.0",
        }
        for package, version in patched.items():
            with self.subTest(package=package):
                self.assertIn(f"  {package}: {version}", workspace)
                self.assertIn(f"  {package}@{version}:", lockfile)

        for vulnerable_resolution in (
            "fast-uri@3.1.3:",
            "sharp@0.34.5:",
            "shell-quote@1.8.4:",
        ):
            with self.subTest(vulnerable_resolution=vulnerable_resolution):
                self.assertNotIn(vulnerable_resolution, lockfile)

    def test_frontend_concept_is_not_misclassified_as_an_official_brand_original(
        self,
    ) -> None:
        misplaced = (
            ROOT
            / "packages"
            / "brand"
            / "source"
            / "drive-originals"
            / "Reference for Frontend.png"
        )
        reference = ROOT / "docs" / "02-design" / "references" / "stayza-frontend-vision-board.png"
        notes = ROOT / "docs" / "02-design" / "references" / "README.md"

        self.assertFalse(misplaced.exists())
        self.assertTrue(reference.is_file())
        self.assertIn("non-authoritative", notes.read_text(encoding="utf-8").lower())

    def test_root_orientation_matches_m02_fieldwork_and_cr0004_gate(self) -> None:
        start = (ROOT / "START_HERE.md").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        codex_prompt = (ROOT / "docs" / "09-prompts" / "CODEX_MASTER_START.md").read_text(
            encoding="utf-8"
        )

        for document in (start, readme):
            self.assertIn("Milestone 2", document)
            self.assertIn("CR-0004", document)
            self.assertIn("4afa383de3c8b0ea8cb5b6fe5e480965a87feda1", document)
        self.assertIn("CR-0004", codex_prompt)
        self.assertIn("historical implementation references", codex_prompt)
        self.assertNotIn("The repository is documentation-only", start)
        self.assertNotIn("implementation plan for Milestone 0 only", codex_prompt)
        self.assertIn("Milestone 2", start)
        self.assertIn("Milestones 0 and 1 accepted", codex_prompt)
        self.assertIn("FIELDWORK_READINESS_REPORT.md", readme)
        self.assertIn("planned and unaccepted", codex_prompt)
        self.assertIn("full M03 remains dependent on M02", codex_prompt)

    def test_required_lockfiles_exist(self) -> None:
        self.assertTrue((ROOT / "pnpm-lock.yaml").is_file())
        self.assertTrue((ROOT / "uv.lock").is_file())

    def test_internal_automation_security_tests_are_in_the_root_suite(self) -> None:
        pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
        self.assertIn('"automation/tests"', pyproject)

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
