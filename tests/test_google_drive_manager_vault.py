"""Regressão: token renovado pelo Drive deve voltar ao cofre e o temporário deve ser removido."""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

TOOLS_DIR = Path(__file__).resolve().parents[1] / "tools"
sys.path.insert(0, str(TOOLS_DIR))

import google_drive_manager as gdm  # noqa: E402
import secrets_manager  # noqa: E402


class _FakeStore:
    def __init__(self, secrets: dict[str, str]) -> None:
        self.secrets = dict(secrets)

    def get_secret(self, name: str) -> str:
        if name not in self.secrets:
            raise RuntimeError(f"Segredo ausente no cofre de teste: {name}")
        return self.secrets[name]

    def set_secret(self, name: str, value: str) -> None:
        self.secrets[name] = value

    def delete_secret(self, name: str) -> None:
        self.secrets.pop(name, None)


class GoogleDriveManagerVaultTests(unittest.TestCase):
    def test_authenticate_persists_refreshed_token_and_closes_tmp(self) -> None:
        client_secrets = json.dumps(
            {
                "installed": {
                    "client_id": "test-client",
                    "client_secret": "test-secret",
                    "redirect_uris": ["http://localhost"],
                }
            }
        )
        old_token = json.dumps(
            {
                "access_token": "old-token",
                "refresh_token": "refresh-token",
                "token_uri": "https://oauth2.googleapis.com/token",
                "client_id": "test-client",
                "client_secret": "test-secret",
                "scopes": ["https://www.googleapis.com/auth/drive"],
            }
        )
        new_token = json.dumps(
            {
                "access_token": "new-token",
                "refresh_token": "refresh-token",
                "token_uri": "https://oauth2.googleapis.com/token",
                "client_id": "test-client",
                "client_secret": "test-secret",
                "scopes": ["https://www.googleapis.com/auth/drive"],
            }
        )
        store = _FakeStore(
            {
                "drive.client_secrets": client_secrets,
                "drive.token": old_token,
            }
        )

        creds = MagicMock()
        creds.valid = False
        creds.expired = True
        creds.refresh_token = "refresh-token"

        def refresh(_request):
            creds.valid = True

        creds.refresh.side_effect = refresh
        creds.to_json.return_value = new_token

        tmp_paths: list[Path] = []
        original_mkdtemp = gdm.tempfile.mkdtemp

        def tracking_mkdtemp(*args, **kwargs):
            path = Path(original_mkdtemp(*args, **kwargs))
            tmp_paths.append(path)
            return str(path)

        with (
            patch.object(gdm.tempfile, "mkdtemp", side_effect=tracking_mkdtemp),
            patch.object(secrets_manager, "CredentialStore", return_value=store),
            patch.object(gdm.Credentials, "from_authorized_user_file", return_value=creds),
            patch.object(gdm, "build", return_value="service") as build,
        ):
            manager = gdm.GoogleDriveManager.from_vault("test")
            tmp_dir = Path(manager._tmp_dir)
            self.assertTrue(tmp_dir.exists())

            self.assertEqual(manager.authenticate(), "service")

            self.assertEqual(store.get_secret("drive.token"), new_token)
            self.assertFalse(tmp_dir.exists())
            self.assertIsNone(manager._tmp_dir)
            build.assert_called_once()
            self.assertEqual(len(tmp_paths), 1)


if __name__ == "__main__":
    unittest.main()
