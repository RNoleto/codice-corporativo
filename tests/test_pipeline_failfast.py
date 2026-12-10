from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "tools" / "studio" / "rodar_esteira.py"


class CódicePipelineTests(unittest.TestCase):
    def run_pipeline(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            cwd=REPO,
            capture_output=True,
            text=True,
        )

    def test_ep10_dry_run_lists_expected_steps(self):
        result = self.run_pipeline("--ep", "10", "--dry-run")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("[curar", result.stdout)
        self.assertIn("[capas", result.stdout)
        self.assertIn("[drive", result.stdout)
        self.assertNotIn("[tts]", result.stdout)


if __name__ == "__main__":
    unittest.main()