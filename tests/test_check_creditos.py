import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "studio"))

import check_creditos  # noqa: E402


COMPLETE = {
    "mode": "fit",
    "source": "FRAME:00:01:00:00",
    "file": "g01.jpg",
    "md5": "x",
    "source_type": "anime_frame",
    "work_title": "Obra",
    "author_rights_holder": "Titular",
    "license": "Fair use/editorial",
    "attribution": "Crédito",
    "usage_basis": "crítica/comentário, trecho curto",
    "reviewed_by": "Você",
    "reviewed_at": "2026-12-10",
}


def _write_repo(root: Path, shots: dict, flat: bool = False) -> None:
    ep = root / "episodios" / "ep01_teste"
    ep.mkdir(parents=True, exist_ok=True)
    if flat:
        (ep / "manifest_acervo_ep01.json").write_text(json.dumps(shots), encoding="utf-8")
    else:
        out = ep / "acervo_final"
        out.mkdir(parents=True, exist_ok=True)
        (out / "manifest.json").write_text(json.dumps({"shots": shots}), encoding="utf-8")


class TestCheckCreditos(unittest.TestCase):
    def test_complete_third_party_passes(self):
        with tempfile.TemporaryDirectory() as td:
            _write_repo(Path(td), {"g01.jpg": dict(COMPLETE)})
            rows, stats = check_creditos.check_episode(Path(td), 1)
            self.assertEqual(stats["pending"], 0)
            self.assertEqual(rows[0]["status"], "ok")

    def test_missing_license_fails(self):
        shot = dict(COMPLETE)
        shot.pop("license")
        with tempfile.TemporaryDirectory() as td:
            _write_repo(Path(td), {"g01.jpg": shot})
            rows, stats = check_creditos.check_episode(Path(td), 1)
            self.assertEqual(stats["pending"], 1)
            self.assertIn("license", rows[0]["missing"])

    def test_channel_owned_minimal_passes_flat_manifest(self):
        shot = {
            "source": "original:c1.jpg",
            "source_type": "original",
            "reviewed_by": "Você",
            "reviewed_at": "2026-12-10",
        }
        with tempfile.TemporaryDirectory() as td:
            _write_repo(Path(td), {"c1.jpg": shot}, flat=True)
            rows, stats = check_creditos.check_episode(Path(td), 1)
            self.assertEqual(stats["pending"], 0)
            self.assertEqual(rows[0]["ownership"], "canal")

    def test_channel_owned_missing_review_fails(self):
        shot = {
            "source": "desk:c1.jpg",
            "source_type": "desenho",
        }
        with tempfile.TemporaryDirectory() as td:
            _write_repo(Path(td), {"c1.jpg": shot}, flat=True)
            rows, stats = check_creditos.check_episode(Path(td), 1)
            self.assertEqual(stats["pending"], 1)
            self.assertIn("reviewed_by", rows[0]["missing"])

    def test_a_registrar_fails(self):
        shot = dict(COMPLETE)
        shot["source"] = "a registrar"
        with tempfile.TemporaryDirectory() as td:
            _write_repo(Path(td), {"g01.jpg": shot})
            rows, stats = check_creditos.check_episode(Path(td), 1)
            self.assertEqual(stats["pending"], 1)
            self.assertIn("source_reference", rows[0]["missing"])


if __name__ == "__main__":
    unittest.main()