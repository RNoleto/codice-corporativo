#!/usr/bin/env python3

"""
Dashboard de Status do Canal · YouTube Studio
Mostra episódios, branch e alterações Git do repositório em que o script está localizado.

Uso:
    python tools/studio/studio_status.py
"""

import re
import subprocess
from pathlib import Path

from indice_episodios import resolve_canonical, scan_episodes

REPO_DIR = Path(__file__).resolve().parent.parent.parent
CHANNEL_NAME = "Fora do Roteiro" if "fora-do-roteiro" in REPO_DIR.name else "Códice Corporativo"


def get_git_info(channel_dir: Path):
    git_dir = channel_dir if (channel_dir / ".git").exists() else None
    if not git_dir:
        return "Sem Git", "-"
    try:
        branch = subprocess.check_output(["git", "-C", str(git_dir), "rev-parse", "--abbrev-ref", "HEAD"], stderr=subprocess.DEVNULL).decode().strip()
        status = subprocess.check_output(["git", "-C", str(git_dir), "status", "--porcelain"], stderr=subprocess.DEVNULL).decode().strip()
        diff = "Limpo" if not status else f"{len(status.splitlines())} alteraçõe(s)"
        return branch, diff
    except Exception:
        return "Erro Git", "-"


def count_producao(channel_dir: Path) -> int:
    root = channel_dir / "producao"
    if root.exists():
        return len({
            p.name for p in root.iterdir()
            if p.is_dir() and (p.name.startswith("ep") or p.name.startswith("EP"))
        })
    episodes = channel_dir / "episodios"
    if episodes.exists():
        return len({
            p.name for p in episodes.iterdir()
            if p.is_dir() and re.match(r"^ep\d+", p.name, re.IGNORECASE)
        })
    return 0


def main():
    entries = scan_episodes(REPO_DIR)
    canonical, duplicates = resolve_canonical(entries)
    producao = count_producao(REPO_DIR)
    branch, diff = get_git_info(REPO_DIR)

    empty = [d for d in duplicates if d["removable_empty"]]
    with_content = [d for d in duplicates if not d["removable_empty"]]

    print("\n" + "=" * 80)
    print(f"🎬 {CHANNEL_NAME.upper()} · RELATÓRIO OPERACIONAL")
    print("=" * 80)
    print(f"📍 Repositório: {REPO_DIR}")
    print(f"📚 Episódios canônicos: {len(canonical)}")
    print(f"📁 Diretórios de episódios: {len(entries)}")
    if duplicates:
        print(f"⚠️  Duplicatas: {len(duplicates)} "
              f"(vazias removíveis: {len(empty)}, com conteúdo: {len(with_content)})")
        for duplicate in duplicates:
            status = "vazia — removível" if duplicate["removable_empty"] else "com conteúdo — revisar"
            print(f"   - EP {duplicate['number']:02d} `{duplicate['slug']}` → canônica "
                  f"`{duplicate['duplicate_of']}` ({status})")
    else:
        print("✅ Sem duplicatas.")
    print(f"📦 Pastas de produção:     {producao}")
    print(f"🌿 Branch:                 {branch}")
    print(f"📝 Alterações Git:         {diff}\n")


if __name__ == "__main__":
    main()
