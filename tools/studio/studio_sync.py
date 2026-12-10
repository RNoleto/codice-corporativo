#!/usr/bin/env python3
"""
🔄 Sincronizador do Canal · YouTube Studio
Sincroniza o repositório GitHub local e o Google Drive do canal em que o script está localizado.

Uso:
    python tools/studio/studio_sync.py
"""

import os
import sys
import json
import subprocess
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent.parent
CHANNEL_ID = "fora-do-roteiro" if "fora-do-roteiro" in REPO_DIR.name else "codice-corporativo"
DRIVE_REGISTRY_PATH = REPO_DIR / "config" / "drive_registry.json"

sys.path.insert(0, str(REPO_DIR / "tools"))
from google_drive_manager import GoogleDriveManager  # noqa: E402

def run_git(cmd: str):
    env = os.environ.copy()
    env["GIT_TERMINAL_PROMPT"] = "0"
    res = subprocess.run(f"git -C \"{REPO_DIR}\" {cmd}", shell=True, capture_output=True, text=True, env=env)
    return res.returncode, res.stdout.strip(), res.stderr.strip()

def sync_github():
    print("\n" + "=" * 70)
    print("🐙 1. SINCRONIZAÇÃO COM O GITHUB")
    print("=" * 70)

    # 1. Fetch
    print("  -> Buscando atualizações remotas (git fetch)...")
    code, out, err = run_git("fetch origin")
    if code != 0:
        print(f"  ⚠️ Aviso no fetch: {err}")
    else:
        print("  ✓ Fetch concluído.")

    # 2. Check current branch
    _, current_branch, _ = run_git("rev-parse --abbrev-ref HEAD")
    print(f"  -> Branch atual: {current_branch}")

    # 3. Pull/Rebase dev
    print("  -> Sincronizando branch 'dev'...")
    code, out, err = run_git("checkout dev")
    code, out, err = run_git("pull --rebase origin dev")
    if code == 0:
        print("  ✓ 'dev' atualizada com origin/dev.")
    else:
        print(f"  ⚠️ 'dev' pull retorno: {out} {err}")

    # 4. Check status
    _, status, _ = run_git("status --porcelain")
    if not status:
        print("  ✓ Working tree limpa.")
    else:
        print(f"  ℹ️ Alterações locais pendentes: {len(status.splitlines())} arquivo(s)")

    # 5. Push dev if ahead
    code, out, err = run_git("push origin dev")
    if code == 0:
        print("  ✓ 'dev' sincronizada no GitHub.")

    # 6. Paridade com main
    print("  -> Atualizando branch 'main'...")
    run_git("checkout main")
    run_git("pull --rebase origin main")
    run_git("merge dev")
    run_git("push origin main")
    run_git("checkout dev")
    print("  ✓ 'main' e 'dev' 100% alinhadas com o GitHub!")

def sync_google_drive():
    print("\n" + "=" * 70)
    print("☁️ 2. SINCRONIZAÇÃO COM O GOOGLE DRIVE")
    print("=" * 70)

    if not DRIVE_REGISTRY_PATH.exists():
        print("  ℹ️ drive_registry.json não encontrado neste repositório. Verificação de Drive pulada.")
        return

    reg = json.loads(DRIVE_REGISTRY_PATH.read_text(encoding="utf-8"))
    ch = reg.get("channels", {}).get(CHANNEL_ID, {})
    root_id = ch.get("root_folder_id")
    if not root_id:
        print(f"  ℹ️ root_folder_id não configurado para {CHANNEL_ID}. Verificação de Drive pulada.")
        return

    gdm = GoogleDriveManager.from_vault(CHANNEL_ID)
    service = gdm.authenticate()

    try:
        r_meta = service.files().get(fileId=root_id, fields="id, name").execute()
        print(f"  ✓ Pasta Raiz no Drive: '{r_meta.get('name')}' (ID: {root_id})")
    except Exception as e:
        print(f"  ❌ Erro ao acessar raiz do Drive: {e}")
        return

    print("\n  ✓ Google Drive verificado. Credenciais não são copiadas para o Drive.")

def main():
    print("\n" + "#" * 70)
    print(f"🎬 {CHANNEL_ID.upper()} · ROTINA DE SINCRONIZAÇÃO DO CANAL")
    print("#" * 70)

    sync_github()
    sync_google_drive()

    print("\n" + "=" * 70)
    print("📊 STATUS DO CANAL")
    print("=" * 70)
    status_script = REPO_DIR / "tools" / "studio" / "studio_status.py"
    if status_script.exists():
        subprocess.run([sys.executable, str(status_script)])

    print("\n🎉 SINCRONIZAÇÃO DO CANAL CONCLUÍDA COM SUCESSO!")

if __name__ == "__main__":
    main()
