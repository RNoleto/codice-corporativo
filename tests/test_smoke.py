from __future__ import annotations

import json
import py_compile
import subprocess
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
CHANNEL_ID = "fora-do-roteiro" if "fora-do-roteiro" in REPO.name else "codice-corporativo"


class SmokeTests(unittest.TestCase):
    def test_environment_lockfiles_exist(self):
        self.assertTrue((REPO / "pyproject.toml").exists(), "pyproject.toml ausente")
        self.assertTrue((REPO / "uv.lock").exists(), "uv.lock ausente")

    def test_studio_scripts_compile(self):
        scripts = sorted((REPO / "tools" / "studio").glob("*.py"))
        self.assertGreater(len(scripts), 0)
        for script in scripts:
            with self.subTest(script=script.name):
                py_compile.compile(str(script), doraise=True)

    def test_drive_registry_is_valid_and_channel_specific(self):
        data = json.loads((REPO / "config" / "drive_registry.json").read_text(encoding="utf-8"))
        self.assertIn("channels", data)
        self.assertIn(CHANNEL_ID, data["channels"])

    def test_no_credentials_are_tracked(self):
        tracked = subprocess.check_output(
            ["git", "-C", str(REPO), "ls-files"],
            text=True,
        ).splitlines()
        forbidden = {
            ".env",
            "client_secrets.json",
            "token.json",
            "token_drive.json",
        }
        offenders = [path for path in tracked if path in forbidden]
        self.assertEqual(offenders, [], f"credenciais versionadas: {offenders}")


if __name__ == "__main__":
    unittest.main()