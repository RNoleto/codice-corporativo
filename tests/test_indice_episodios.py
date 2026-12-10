from __future__ import annotations

import unittest
from pathlib import Path

import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "studio"))

from indice_episodios import resolve_canonical, scan_episodes

REPO = Path(__file__).resolve().parents[1]


class CódiceEpisodeIndexTests(unittest.TestCase):
    def test_real_repo_has_11_canonical_episodes_without_duplicates(self):
        canonical, duplicates = resolve_canonical(scan_episodes(REPO))
        self.assertEqual(len(canonical), 11)
        self.assertEqual(len(duplicates), 0)


if __name__ == "__main__":
    unittest.main()