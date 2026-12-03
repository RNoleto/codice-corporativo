"""
Upload do Vídeo Master e dos Atos para o Google Drive · Episódio 09: A Morte da Kodak
Códice Corporativo
Envia o Master Final 1080p e os 5 Atos individuais para a subpasta '02_Videos_e_Atos_Completos' no Drive.
"""

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR))
from tools.google_drive_manager import GoogleDriveManager

def upload_master_and_acts():
    print("=======================================================")
    print("☁️ ENVIANDO VÍDEO MASTER E ATOS PARA O GOOGLE DRIVE")
    print("📌 Episódio 09: A Morte da Kodak (A Invenção Proibida)")
    print("=======================================================")
    
    manager = GoogleDriveManager()
    manager.authenticate()
    
    ep09_id = "1hqquFMpohz_7X-g5KEGQ8oBxiMMde838"
    
    # Cria/obtém subpasta '02_Videos_e_Atos_Completos'
    folder_name = "02_Videos_e_Atos_Completos"
    sub_id, sub_link = manager.get_or_create_folder(folder_name, parent_id=ep09_id)
    print(f"📁 Subpasta de Vídeos vinculada: (ID: {sub_id})")
    print(f"🔗 Link da Subpasta: {sub_link}\n")
    
    # 1. Upload do Vídeo Master Completo
    master_p = BASE_DIR / "producao" / "ep09" / "A_Morte_da_Kodak_Master_1080p.mp4"
    if not master_p.exists():
        master_p = BASE_DIR / "A_Morte_da_Kodak_Master_1080p.mp4"
        
    master_link = None
    if master_p.exists():
        # Remove versão anterior se já existir no Drive para evitar duplicatas
        q_m = f"'{sub_id}' in parents and name = '{master_p.name}' and trashed = false"
        ex_m = manager.service.files().list(q=q_m, fields="files(id, name)").execute().get("files", [])
        for em in ex_m:
            try:
                manager.service.files().delete(fileId=em["id"]).execute()
                print(f"🗑️ Versão anterior de {master_p.name} removida do Drive.")
            except Exception as e:
                pass
                
        size_mb = master_p.stat().st_size / (1024 * 1024)
        print(f"⬆️  Enviando Vídeo Master {master_p.name} ({size_mb:.2f} MB)...")
        res_m = manager.upload_file(master_p, sub_id, custom_name=master_p.name)
        master_link = res_m.get("webViewLink")
        print(f"✓ Master enviado: {master_link}\n")
        
    # 2. Upload dos 5 Atos individuais
    video_dir = BASE_DIR / "producao" / "ep09" / "video"
    acts = sorted(list(video_dir.glob("Ato_*.mp4")))
    print(f"📦 Enviando {len(acts)} Atos individuais para revisão...")
    for act_file in acts:
        # Remove versão anterior do ato se existir
        q_a = f"'{sub_id}' in parents and name = '{act_file.name}' and trashed = false"
        ex_a = manager.service.files().list(q=q_a, fields="files(id, name)").execute().get("files", [])
        for ea in ex_a:
            try:
                manager.service.files().delete(fileId=ea["id"]).execute()
            except Exception:
                pass
                
        size_mb = act_file.stat().st_size / (1024 * 1024)
        print(f"  ⬆️  Enviando {act_file.name} ({size_mb:.2f} MB)...")
        res_a = manager.upload_file(act_file, sub_id, custom_name=act_file.name)
        print(f"     ✓ Link: {res_a.get('webViewLink')}")
        
    print("\n🎉 Todos os vídeos foram enviados para o Google Drive com sucesso!")
    print(f"🔗 Link da Pasta de Vídeos: {sub_link}")
    if master_link:
        print(f"🔗 Link Direto do Master: {master_link}")
        
    return master_link, sub_link

if __name__ == "__main__":
    upload_master_and_acts()
