"""
Script para apagar todos os vídeos do Episódio 02 (localmente e no Google Drive)
Códice Corporativo
"""

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR / "tools"))
from google_drive_manager import GoogleDriveManager

def delete_drive_videos():
    print("=======================================================")
    print("🗑️ APAGANDO VÍDEOS DO EPISÓDIO 02 NO GOOGLE DRIVE")
    print("=======================================================")
    manager = GoogleDriveManager()
    manager.authenticate()
    
    root_id, _ = manager.get_root_folder()
    ep_name = "Episódio 02 - Ferrari vs Lamborghini"
    ep_id, ep_link = manager.get_or_create_folder(ep_name, parent_id=root_id)
    
    query = f"'{ep_id}' in parents and trashed = false"
    results = manager.service.files().list(
        q=query,
        spaces="drive",
        fields="files(id, name, mimeType)"
    ).execute()
    
    files = results.get("files", [])
    print(f"Arquivos encontrados na pasta do Drive ({len(files)}):")
    for f in files:
        print(f" - {f['name']} ({f['mimeType']})")
        if f['name'].endswith(".mp4") or "video" in f['mimeType']:
            print(f"   🔥 Apagando do Drive: {f['name']} (ID: {f['id']})...")
            manager.service.files().delete(fileId=f['id']).execute()
            print(f"   ✓ Apagado do Drive com sucesso!")

def delete_local_videos():
    print("\n=======================================================")
    print("🗑️ APAGANDO VÍDEOS DO EPISÓDIO 02 LOCALMENTE")
    print("=======================================================")
    # 1. Master video
    master = BASE_DIR / "episodio02_master_completo.mp4"
    if master.exists():
        size_mb = master.stat().st_size / (1024 * 1024)
        master.unlink()
        print(f"✓ Apagado: {master.name} ({size_mb:.1f} MB)")
        
    # 2. Vídeos dos atos
    count = 0
    total_bytes = 0
    for act in range(1, 6):
        vdir = BASE_DIR / "producao" / "ep02" / f"ato{act}" / "video"
        if vdir.exists():
            for vfile in vdir.glob("*.mp4"):
                total_bytes += vfile.stat().st_size
                vfile.unlink()
                count += 1
                
    print(f"✓ {count} arquivos de vídeo (.mp4) removidos de producao/ep02/ato*/video/ ({total_bytes / (1024*1024):.1f} MB liberados).")

if __name__ == "__main__":
    delete_drive_videos()
    delete_local_videos()
    print("\n🎉 Todos os vídeos foram apagados localmente e no Google Drive com sucesso!")
