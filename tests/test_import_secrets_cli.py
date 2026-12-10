from __future__ import annotations

import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
TOOL = REPO_ROOT / "tools" / "import_secrets.py"
PY = Path(sys.executable)


class ImportSecretsCliTests(unittest.TestCase):
    def _run(self, *args: str) -> subprocess.CompletedProcess[str]:
        env = os.environ.copy()
        env["PYTHONPATH"] = str(REPO_ROOT / "tools")
        return subprocess.run(
            [str(PY), str(TOOL), "--channel", "codice-corporativo", *args],
            check=False,
            capture_output=True,
            text=True,
            env=env,
        )

    def test_dry_run_does_not_modify_files(self):
        creds = REPO_ROOT / "config" / "credentials"
        source = creds / "import_cli_fake.json"
        original = source.read_text(encoding="utf-8") if source.exists() else None
        source.write_text(json.dumps({"client_id": "fake"}), encoding="utf-8")
        try:
            result = self._run()
        finally:
            pass
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue("[DRY-RUN]" in result.stdout or "[SEM ARQUIVO]" in result.stdout)
        self.assertTrue(source.exists())
        if original is None:
            source.unlink(missing_ok=True)
        else:
            source.write_text(original, encoding="utf-8")

    def test_requires_confirmation_for_deletion(self):
        creds = REPO_ROOT / "config" / "credentials"
        source = creds / "import_cli_fake.json"
        original = source.read_text(encoding="utf-8") if source.exists() else None
        source.write_text(json.dumps({"client_id": "fake"}), encoding="utf-8")
        try:
            result = self._run("--apply", "--delete-source")
        finally:
            pass
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertTrue(source.exists())
        if original is None:
            source.unlink(missing_ok=True)
        else:
            source.write_text(original, encoding="utf-8")


if __name__ == "__main__":
    unittest.main()
