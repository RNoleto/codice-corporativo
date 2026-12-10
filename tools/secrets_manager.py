"""Windows Credential Manager access for channel credentials.

Secrets are namespaced per channel and never written to project files by this module.
"""
from __future__ import annotations

import platform
from pathlib import Path
from typing import Protocol

SERVICE_NAME = "devnoleto-youtube-studio"


class KeyringBackend(Protocol):
    def get_password(self, service: str, username: str) -> str | None: ...
    def set_password(self, service: str, username: str, password: str) -> None: ...
    def delete_password(self, service: str, username: str) -> None: ...


class SecretNotFoundError(RuntimeError):
    """Raised when a requested credential is absent from the local vault."""


def _windows_keyring_backend() -> KeyringBackend:
    if platform.system() != "Windows":
        raise RuntimeError("Este cofre local está configurado para o Windows Credential Manager.")
    try:
        import keyring
    except ImportError as exc:
        raise RuntimeError("Dependência ausente: instale os requisitos do projeto, incluindo keyring.") from exc

    backend = keyring.get_keyring()
    backend_type = type(backend)
    if not backend_type.__module__.startswith("keyring.backends.Windows") or getattr(backend, "priority", 0) <= 0:
        raise RuntimeError("O backend ativo não é o Windows Credential Manager; nenhum segredo foi lido ou gravado.")
    return keyring


class CredentialStore:
    """Store credentials in the current Windows user's Credential Manager."""

    def __init__(self, channel: str, backend: KeyringBackend | None = None):
        normalized = channel.strip().lower()
        if not normalized or any(ch not in "abcdefghijklmnopqrstuvwxyz0123456789-_." for ch in normalized):
            raise ValueError("channel deve ser um identificador simples, por exemplo 'fora-do-roteiro'.")
        self.channel = normalized
        self.backend = backend if backend is not None else _windows_keyring_backend()

    def _account(self, name: str) -> str:
        normalized = name.strip().lower()
        if not normalized or any(ch not in "abcdefghijklmnopqrstuvwxyz0123456789-_." for ch in normalized):
            raise ValueError("O nome do segredo deve conter apenas letras, números, '.', '_' ou '-'.")
        return f"{self.channel}:{normalized}"

    def get_secret(self, name: str) -> str:
        account = self._account(name)
        secret = self.backend.get_password(SERVICE_NAME, account)
        if secret is None:
            raise SecretNotFoundError(
                f"Segredo ausente no Windows Credential Manager: {account}. "
                "Use a ferramenta de migração local do canal para cadastrá-lo."
            )
        return secret

    def set_secret(self, name: str, secret: str) -> None:
        if not isinstance(secret, str) or not secret.strip():
            raise ValueError("O segredo não pode ser vazio.")
        self.backend.set_password(SERVICE_NAME, self._account(name), secret)

    def delete_secret(self, name: str) -> None:
        self.backend.delete_password(SERVICE_NAME, self._account(name))

    def import_file(self, name: str, source: str | Path, *, delete_source: bool = False) -> None:
        """Import a local file, verify the round trip, then optionally remove the source."""
        source_path = Path(source)
        if not source_path.is_file():
            raise FileNotFoundError(source_path)
        value = source_path.read_text(encoding="utf-8")
        if not value.strip():
            raise ValueError(f"Arquivo de segredo vazio: {source_path.name}")
        self.set_secret(name, value)
        if self.get_secret(name) != value:
            raise RuntimeError(f"Falha ao verificar a gravação no cofre para {self._account(name)}.")
        if delete_source:
            source_path.unlink()
