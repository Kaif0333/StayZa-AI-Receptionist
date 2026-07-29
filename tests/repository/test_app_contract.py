from __future__ import annotations

import json
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]

APPS = {
    "marketing-web": 3000,
    "hotel-web": 3001,
    "admin-web": 3002,
}

REQUIRED_SOURCE_FILES = (
    "src/app/layout.tsx",
    "src/app/page.tsx",
    "src/app/theme-preview/page.tsx",
    "src/app/globals.css",
)

THEME_HEX_VALUE = re.compile(r"#[0-9a-fA-F]{3,8}\b")


class ApplicationContractTest(unittest.TestCase):
    def test_applications_follow_the_workspace_contract(self) -> None:
        for app_name, port in APPS.items():
            with self.subTest(app=app_name):
                app_root = ROOT / "apps" / app_name
                package_path = app_root / "package.json"
                self.assertTrue(package_path.is_file())

                package = json.loads(package_path.read_text(encoding="utf-8"))
                self.assertIs(package["private"], True)
                self.assertEqual(package["dependencies"]["next"], "catalog:")
                self.assertEqual(package["dependencies"]["react"], "catalog:")
                self.assertEqual(package["dependencies"]["react-dom"], "catalog:")
                for dependency in ("@stayza/brand", "@stayza/i18n", "@stayza/ui"):
                    self.assertEqual(package["dependencies"][dependency], "workspace:*")
                self.assertEqual(package["scripts"]["dev"], f"next dev --port {port}")
                self.assertEqual(package["scripts"]["start"], f"next start --port {port}")

                tsconfig = json.loads((app_root / "tsconfig.json").read_text(encoding="utf-8"))
                self.assertIs(tsconfig["compilerOptions"]["strict"], True)

                next_config = (app_root / "next.config.ts").read_text(encoding="utf-8")
                self.assertIn("reactStrictMode: true", next_config)
                for workspace_package in (
                    "@stayza/brand",
                    "@stayza/i18n",
                    "@stayza/ui",
                ):
                    self.assertIn(f'"{workspace_package}"', next_config)

                for relative_path in REQUIRED_SOURCE_FILES:
                    self.assertTrue((app_root / relative_path).is_file())

                layout = (app_root / "src/app/layout.tsx").read_text(encoding="utf-8")
                self.assertIn('lang="en-IN"', layout)
                self.assertIn("<ThemeProvider>{children}</ThemeProvider>", layout)
                self.assertIn('@stayza/ui/styles/tokens.css"', layout)

                application_sources = "\n".join(
                    source_path.read_text(encoding="utf-8")
                    for source_path in (app_root / "src").rglob("*")
                    if source_path.suffix in {".ts", ".tsx"}
                )
                for workspace_package in (
                    "@stayza/brand",
                    "@stayza/i18n",
                    "@stayza/ui",
                ):
                    self.assertIn(
                        f'from "{workspace_package}"',
                        application_sources,
                        f"{app_name} must consume {workspace_package} through its "
                        "application source, not necessarily its route entrypoint.",
                    )

                for starter_asset in (
                    "file.svg",
                    "globe.svg",
                    "next.svg",
                    "vercel.svg",
                    "window.svg",
                ):
                    self.assertFalse((app_root / "public" / starter_asset).exists())

                for source_path in (app_root / "src").rglob("*"):
                    if source_path.suffix in {".css", ".ts", ".tsx"}:
                        self.assertIsNone(
                            THEME_HEX_VALUE.search(source_path.read_text(encoding="utf-8")),
                            f"Theme hex value found in {source_path.relative_to(ROOT)}",
                        )


if __name__ == "__main__":
    unittest.main()
