from __future__ import annotations

import pathlib
import shutil
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]


class ComposeContractTest(unittest.TestCase):
    def test_compose_configuration_is_valid(self) -> None:
        docker = shutil.which("docker")
        self.assertIsNotNone(docker, "Docker must be available for the Compose contract")
        result = subprocess.run(
            [docker, "compose", "--env-file", ".env.example", "config", "--quiet"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_required_services_and_digests_are_present(self) -> None:
        compose = (ROOT / "compose.yaml").read_text(encoding="utf-8")
        for service in ("postgres:", "redis:", "minio:", "minio-init:"):
            self.assertIn(service, compose)
        for digest in (
            "7cfd7f5e307dbd8cf5d88761b22934c042a749362c0ab7efc41805572d58b3a3",
            "aa6acc8e590894b180ebc89fdb701e9dd64fdd33cde018e4b6bf170d4fc3bbe9",
            "14cea493d9a34af32f524e538b8346cf79f3321eff8e708c1e2960462bd8936e",
            "a7fe349ef4bd8521fb8497f55c6042871b2ae640607cf99d9bede5e9bdf11727",
        ):
            self.assertIn(digest, compose)

    def test_one_shot_initializer_is_not_part_of_default_wait(self) -> None:
        compose = (ROOT / "compose.yaml").read_text(encoding="utf-8")
        self.assertIn('profiles: ["bootstrap"]', compose)


if __name__ == "__main__":
    unittest.main()
