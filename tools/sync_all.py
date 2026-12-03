#!/usr/bin/env python3
"""
🔄 Sincronizador Geral de Ambientes · Códice Corporativo
Sincroniza automaticamente alterações entre o ambiente de trabalho e de casa:
1. Atualiza repositório Git (pull de main/dev).
2. Sincroniza acervo e pacotes no Google Drive (se autenticado).
"""

import os
import sys
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

def run_cmd(cmd, desc):
    print(f"\n▶ {desc}...")
    env = os.environ.copy()
    env["GIT_TERMINAL_PROMPT"] = "0"
    res = subprocess.run(cmd, cwd=str(BASE_DIR), shell=True, capture_output=True, text=True, env=env)
    if res.stdout:
        print(res.stdout.strip())
    if res.stderr and res.returncode != 0:
        print(f"⚠️ Erro: {res.stderr.strip()}")
    return res.returncode == 0

def main():
    print("=" * 60)
    print("🏛️ SINCRONIZAÇÃO COMPLETA · CÓDICE CORPORATIVO")
    print("=" * 60)

    # 1. GitHub Pull
    run_cmd("git pull origin main", "Puxando atualizações do GitHub (main)")
    run_cmd("git pull origin dev", "Puxando atualizações do GitHub (dev)")
    run_cmd("git status -s", "Status do repositório local")

    # 2. Google Drive (Pull & Push)
    def _find_file(name):
        for p in [
            BASE_DIR / "config" / "credentials" / name,
            BASE_DIR / "config" / name,
            BASE_DIR / name,
        ]:
            if p.exists():
                return p
        return None

    token_drive = _find_file("token_drive.json")
    client_secrets = _find_file("client_secrets.json")

    if token_drive or client_secrets:
        pull_script = BASE_DIR / "tools" / "pull_from_drive.py"
        if pull_script.exists():
            run_cmd(f"python {pull_script}", "Puxando atualizações e masters do Google Drive")

        upload_script = BASE_DIR / "scripts" / "ep02" / "upload_gdrive_ep02.py"
        if upload_script.exists():
            run_cmd(f"python {upload_script}", "Sincronizando materiais do Ep 02 com o Google Drive")
    else:
        print("\nℹ️ [Google Drive]: Credenciais 'token_drive.json' não detectadas localmente.")
        print("   Para sincronizar com a nuvem, certifique-se de autenticar uma vez:")
        print("   python tools/google_drive_manager.py --verify")

    print("\n" + "=" * 60)
    print("✓ SINCRONIZAÇÃO FINALIZADA!")
    print("=" * 60)

if __name__ == "__main__":
    main()
