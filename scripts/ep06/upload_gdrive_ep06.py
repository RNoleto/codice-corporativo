"""
Upload Completo para o Google Drive · Episódio 06 (A Espiã que Derrubou a Nvidia)
Códice Corporativo
"""

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR))
from tools.google_drive_manager import GoogleDriveManager

def main():
    print("=======================================================")
    print("☁️ SINCRONIZAÇÃO COM O GOOGLE DRIVE · CÓDICE CORPORATIVO")
    print("📌 Episódio 06: A Espiã que Derrubou a Nvidia")
    print("=======================================================")
    
    manager = GoogleDriveManager()
    manager.authenticate()
    
    # 1. Obter ou criar pasta do Episódio 06 na raiz do Códice Corporativo
    ep_folder_name = "Episódio 06 - A Espiã que Derrubou a Nvidia"
    ep_id, ep_link = manager.get_or_create_folder(ep_folder_name, parent_id=manager.root_folder_id)
    print(f"📁 Pasta do Episódio 06 vinculada: '{ep_folder_name}' (ID: {ep_id})")
    print(f"🔗 Link da Pasta: {ep_link}")
    
    # 2. Arquivos principais do Episódio 06
    master_video = BASE_DIR / "A_Espia_Que_Derrubou_a_Nvidia_Master_1080p.mp4"
    if not master_video.exists():
        master_video = BASE_DIR / "producao" / "ep06" / "A_Espia_Que_Derrubou_a_Nvidia_Master_1080p.mp4"
        
    thumb_oficial = BASE_DIR / "thumbnail_ep06_youtube.jpg"
    pdf_path = BASE_DIR / "A_Espia_Que_Derrubou_a_Nvidia_Roteiro_Visual.pdf"
    roteiro = BASE_DIR / "roteiros" / "roteiro-a-espia-que-derrubou-a-nvidia.md"
    html_showcase = BASE_DIR / "a-espia-que-derrubou-a-nvidia.html"
    
    files_to_upload = [
        (master_video, "A_Espia_Que_Derrubou_a_Nvidia_Master_1080p.mp4"),
        (thumb_oficial, "thumbnail_ep06_nvidia_espia_oficial.jpg"),
        (pdf_path, "A_Espia_Que_Derrubou_a_Nvidia_Roteiro_Visual.pdf"),
        (roteiro, "roteiro-a-espia-que-derrubou-a-nvidia.md"),
        (html_showcase, "a-espia-que-derrubou-a-nvidia.html"),
    ]
    
    # Opções de thumbnails
    thumbs_dir = BASE_DIR / "producao" / "ep06" / "thumbnails"
    if thumbs_dir.exists():
        for p in thumbs_dir.glob("*.jpg"):
            files_to_upload.append((p, p.name))
            
    # Capas capitulares
    capas_dir = BASE_DIR / "producao" / "ep06" / "capas"
    if capas_dir.exists():
        for p in capas_dir.glob("*.jpg"):
            files_to_upload.append((p, p.name))
            
    # Atos individuais em MP4
    video_dir = BASE_DIR / "producao" / "ep06" / "video"
    for i in range(1, 6):
        act_p = video_dir / f"ato{i}" / f"video_ato{i}.mp4"
        if act_p.exists():
            files_to_upload.append((act_p, f"Ato_{i}_A_Espia_Que_Derrubou_a_Nvidia.mp4"))
            
    print(f"\n📦 Iniciando upload de {len(files_to_upload)} arquivos do Episódio 06...")
    for fpath, fname in files_to_upload:
        if fpath.exists():
            size_mb = fpath.stat().st_size / (1024 * 1024)
            print(f"⬆️  Enviando: {fname} ({size_mb:.2f} MB)...")
            manager.upload_file(fpath, ep_id, custom_name=fname)
        else:
            print(f"⚠️ Arquivo não encontrado: {fpath}")
            
    # 3. Backup de Credenciais na pasta 00_CREDENCIAIS_E_CHAVES_DE_ACESSO (Regra 11)
    cred_id = "10ZAAg-J41ElCYWYSYZ998wBs6Bqc6SNn"
    print(f"\n🔐 Atualizando backup de credenciais e chaves em 00_CREDENCIAIS_E_CHAVES_DE_ACESSO (ID: {cred_id})...")
    cred_files = [
        (BASE_DIR / ".env", ".env"),
        (BASE_DIR / "client_secrets.json", "client_secrets.json"),
        (BASE_DIR / "token.json", "token.json"),
        (BASE_DIR / "token_drive.json", "token_drive.json")
    ]
    for cp, cn in cred_files:
        if cp.exists():
            print(f"⬆️  Backup credencial: {cn}...")
            manager.upload_file(cp, cred_id, custom_name=cn)

    print("\n🎉 Sincronização com o Google Drive finalizada com sucesso absoluto!")
    print(f"🔗 Acesse a pasta na nuvem: {ep_link}")

if __name__ == "__main__":
    main()
