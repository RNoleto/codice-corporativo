from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from tools.secrets_manager import CredentialStore, SecretNotFoundError


class FakeKeyring:
    def __init__(self):
        self.values: dict[tuple[str, str], str] = {}

    def get_password(self, service: str, username: str) -> str | None:
        return self.values.get((service, username))

    def set_password(self, service: str, username: str, password: str) -> None:
        self.values[(service, username)] = password

    def delete_password(self, service: str, username: str) -> None:
        del self.values[(service, username)]


class CredentialStoreTests(unittest.TestCase):
    def setUp(self):
        self.backend = FakeKeyring()
        self.store = CredentialStore("codice-corporativo", backend=self.backend)

    def test_secret_is_namespaced_and_round_trips(self):
        self.store.set_secret("youtube.token", "opaque-token")
        self.assertEqual(self.store.get_secret("youtube.token"), "opaque-token")
        self.assertIn(("devnoleto-youtube-studio", "codice-corporativo:youtube.token"), self.backend.values)

    def test_missing_secret_raises_actionable_error_without_exposing_values(self):
        with self.assertRaises(SecretNotFoundError) as caught:
            self.store.get_secret("drive.token")
        self.assertIn("codice-corporativo:drive.token", str(caught.exception))
        self.assertNotIn("opaque-token", str(caught.exception))

    def test_import_file_verifies_before_optional_source_deletion(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "token.json"
            source.write_text(json.dumps({"refresh_token": "opaque-token"}), encoding="utf-8")
            self.store.import_file("youtube.token", source, delete_source=False)
            self.assertTrue(source.exists())
            self.assertEqual(json.loads(self.store.get_secret("youtube.token"))["refresh_token"], "opaque-token")

            self.store.import_file("youtube.token", source, delete_source=True)
            self.assertFalse(source.exists())
            self.assertEqual(json.loads(self.store.get_secret("youtube.token"))["refresh_token"], "opaque-token")

    def test_empty_secret_is_rejected(self):
        with self.assertRaises(ValueError):
            self.store.set_secret("discord.bot_token", "  ")


if __name__ == "__main__":
    unittest.main()
