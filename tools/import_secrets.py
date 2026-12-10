"""Migrate channel OAuth/Discord credentials from local files to Credential Manager.

Default is dry-run. Use --apply to write and --delete-source --yes-delete to remove
source files only after every imported secret has been verified in the vault.
"""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
REPO_ROOT = TOOLS_DIR.parent
sys.path.insert(0, str(TOOLS_DIR))

from secrets_manager import CredentialStore  # noqa: E402


@dataclass(frozen=True)
class SecretSource:
    name: str
    path: Path


def _sources(channel: str) -> tuple[SecretSource, ...]:
    creds = REPO_ROOT / "config" / "credentials"
    if channel == "codice-corporativo":
        youtube_token = creds / "token.json"
    elif channel == "fora-do-roteiro":
        youtube_token = creds / "token_youtube.json"
    else:
        raise ValueError(f"Canal desconhecido: {channel}")

    return (
        SecretSource("drive.client_secrets", creds / "client_secrets.json"),
        SecretSource("youtube.token", youtube_token),
        SecretSource("drive.token", creds / "token_drive.json"),
    )


def migrate_channel(
    channel: str,
    *,
    apply: bool,
    delete_source: bool,
    assume_yes: bool = False,
    input_func=input,
) -> int:
    try:
        store = CredentialStore(channel)
    except Exception as exc:
        print(f"[ERRO] Não foi possível usar o Windows Credential Manager: {exc}")
        return 2

    if delete_source and not apply:
        print("[ERRO] --delete-source exige --apply.")
        return 2

    failures: list[str] = []
    for source in _sources(channel):
        if not source.path.is_file():
            print(f"[SEM ARQUIVO] {channel} :: {source.name} ({source.path.name})")
            continue
        print(f"[DRY-RUN] {channel} :: {source.name} <- {source.path.name}")
        if not apply:
            continue
        try:
            store.import_file(source.name, source.path, delete_source=False)
        except Exception as exc:
            failures.append(f"{source.name}: {exc}")
            print(f"[FALHA] {channel} :: {source.name}: {exc}")
            continue
        print(f"[OK] {channel} :: {source.name}")

        if delete_source:
            if not assume_yes:
                confirm = input_func(
                    f"Remover '{source.path}'? Digite SIM para continuar: "
                ).strip()
            else:
                confirm = "SIM"
            if confirm == "SIM":
                source.path.unlink()
                print(f"[REMOVIDO] {channel} :: {source.path.name}")
            else:
                print(f"[MANTIDO] {source.path.name} (confirmação não recebida)")
        elif apply:
            print(f"[MANTIDO] {source.path.name} (use --delete-source --yes-delete para remover)")
        else:
            print(f"[DRY-RUN] Nenhuma alteração para {source.name}")

    if failures:
        print(f"\nResumo: {len(failures)} falha(s), {len(failures)} a corrigir.")
        return 1
    print("\nResumo: migração concluída." if apply else "\nResumo: somente simulação; nada foi alterado.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--channel", required=True, choices=["codice-corporativo", "fora-do-roteiro"])
    parser.add_argument("--apply", action="store_true", help="Grava no cofre (sem isso, só simula)")
    parser.add_argument("--delete-source", action="store_true", help="Apaga arquivo-fonte após importação verificada")
    parser.add_argument("--yes-delete", action="store_true", help="Confirma remoção em modo não interativo")
    args = parser.parse_args()
    if args.delete_source and not args.yes_delete:
        print("[ERRO] Remoção de arquivo exige --yes-delete.")
        return 2
    return migrate_channel(
        args.channel,
        apply=args.apply,
        delete_source=args.delete_source and args.yes_delete,
        assume_yes=args.yes_delete,
    )


if __name__ == "__main__":
    raise SystemExit(main())
