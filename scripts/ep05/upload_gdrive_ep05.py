"""
Upload Completo para o Google Drive · Episódio 05 (O Hack do GTA VI)
Códice Corporativo
"""

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR / "tools"))
from google_drive_manager import GoogleDriveManager

def main():
    manager = GoogleDriveManager()
    manager.authenticate()
    ep_id = "1mRgmj1lurKiTm9T3K-GKChQd5qG6_lnX"
    
    master_video = BASE_DIR / "O_Hack_do_Seculo_GTA_6_Rockstar_Games_Master_1080p.mp4"
    if not master_video.exists():
        master_video = BASE_DIR / "producao" / "ep05" / "O_Hack_do_Seculo_GTA_6_Rockstar_Games_Master_1080p.mp4"
        
    thumb_oficial = BASE_DIR / "thumbnail_ep05_youtube.jpg"
    pdf_path = BASE_DIR / "O_Hack_do_Seculo_GTA_6_Rockstar_Games_Roteiro_Visual.pdf"
    roteiro = BASE_DIR / "roteiros" / "roteiro-hack-gta6-rockstar.md"
    html_showcase = BASE_DIR / "o-hack-do-seculo-gta-6-rockstar-games.html"
    
    files_to_upload = [
        (master_video, "O_Hack_do_Seculo_GTA_6_Rockstar_Games_Master_1080p.mp4"),
        (thumb_oficial, "thumbnail_ep05_gta6_sinistra_oficial.jpg"),
        (pdf_path, "O_Hack_do_Seculo_GTA_6_Rockstar_Games_Roteiro_Visual.pdf"),
        (roteiro, "roteiro-hack-gta6-rockstar.md"),
        (html_showcase, "o-hack-do-seculo-gta-6-rockstar-games.html"),
    ]
    
    for p in (BASE_DIR / "producao" / "ep05" / "thumbnails").glob("thumb_sinistra_*.jpg"):
        files_to_upload.append((p, p.name))
        
    for fpath, fname in files_to_upload:
        if fpath.exists():
            size_mb = fpath.stat().st_size / (1024 * 1024)
            print(f"Enviando {fname} ({size_mb:.2f} MB)...")
            manager.upload_file(fpath, ep_id, custom_name=fname)
        else:
            print(f"⚠️ Arquivo ainda não disponível: {fpath.name}")
            
    print("\n🎉 Arquivos do EP05 sincronizados com sucesso no Google Drive!")

if __name__ == "__main__":
    main()
