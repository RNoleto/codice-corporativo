#!/usr/bin/env python3

"""
Dashboard de Status do Canal · YouTube Studio
Mostra episódios, branch e alterações Git do repositório em que o script está localizado.

Uso:
    python tools/studio/studio_status.py
"""

import subprocess
from pathlib import Path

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


def count_episodes(channel_dir: Path) -> tuple[int, int]:
    episodios = []
    producao = []
    for folder, target in (("episodios", episodios), ("producao", producao)):
        path = channel_dir / folder
        if path.exists():
            for p in path.iterdir():
                if p.is_dir() and (p.name.startswith("ep") or p.name.startswith("EP")):
                    target.append(p.name)
    return len(set(episodios)), len(set(producao))


def main():
    episodios, producao = count_episodes(REPO_DIR)
    branch, diff = get_git_info(REPO_DIR)

    print("\n" + "=" * 80)
    print(f"🎬 {CHANNEL_NAME.upper()} · RELATÓRIO OPERACIONAL")
    print("=" * 80)
    print(f"📍 Repositório: {REPO_DIR}")
    print(f"📚 Episódios em episodios/: {episodios}")
    print(f"📦 Pastas de produção:     {producao}")
    print(f"🌿 Branch:                 {branch}")
    print(f"📝 Alterações Git:         {diff}\n")


if __name__ == "__main__":
    main()
