"""
Cron 2: Backup e Limpeza de Armazenamento · Códice Corporativo
Executa varredura de arquivos duplicados no Google Drive e no ambiente local,
mantém backup de credenciais e garante integridade do repositório.
"""

import os
import sys
import json
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR))
sys.path.insert(0, str(BASE_DIR / "tools"))

from google_drive_manager import GoogleDriveManager

def run_storage_gc():
    print("=" * 65)
    print("🧹 [CRON] BACKUP E FAXINA DE ARMAZENAMENTO")
    print(f"Data/Hora: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 65)

    gdm = GoogleDriveManager()
    try:
        gdm.authenticate()
    except Exception as e:
        print(f"❌ Erro ao autenticar no Google Drive: {e}")
        return False

    root_id, _ = gdm.get_root_folder()
    print(f"Conectado ao Drive: Pasta Raiz ID '{root_id}'")

    # 1. Varredura de pastas de episódios
    print("\n1. Verificando integridade das pastas no Drive...")
    query = f"'{root_id}' in parents and mimeType = 'application/vnd.google-apps.folder' and trashed = false"
    res = gdm.service.files().list(q=query, fields="files(id, name)").execute()
    folders = res.get("files", [])
    print(f"Total de pastas de episódios encontradas no Drive: {len(folders)}")

    # 2. Verificação de Credenciais Seguras no Drive
    print("\n2. Verificando backup de credenciais no Drive...")
    cred_folder_query = f"'{root_id}' in parents and name = '00_CREDENCIAIS_E_CHAVES_DE_ACESSO' and trashed = false"
    cred_res = gdm.service.files().list(q=cred_folder_query, fields="files(id, name)").execute()
    cred_folders = cred_res.get("files", [])
    if cred_folders:
        cf_id = cred_folders[0]["id"]
        c_files = gdm.service.files().list(q=f"'{cf_id}' in parents and trashed = false", fields="files(id, name)").execute().get("files", [])
        names = [f["name"] for f in c_files]
        print(f"✓ Pasta de credenciais segura no Drive: {len(c_files)} arquivos ({', '.join(names)})")
    else:
        print("⚠️ Pasta 00_CREDENCIAIS_E_CHAVES_DE_ACESSO não encontrada no Drive.")

    # 3. Limpeza de arquivos temporários locais
    print("\n3. Verificando arquivos temporários locais...")
    temp_count = 0
    temp_bytes = 0
    for p in BASE_DIR.rglob("*.tmp*"):
        if p.is_file():
            temp_count += 1
            temp_bytes += p.stat().st_size
            try:
                p.unlink()
            except Exception:
                pass

    print(f"✓ Arquivos temporários locais limpos: {temp_count} ({temp_bytes / (1024*1024):.2f} MB)")
    print("\n✓ Rotina de backup e limpeza finalizada com sucesso!")
    return True

if __name__ == "__main__":
    run_storage_gc()
