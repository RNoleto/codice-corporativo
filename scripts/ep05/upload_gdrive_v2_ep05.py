import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR / "tools"))
from google_drive_manager import GoogleDriveManager

def main():
    manager = GoogleDriveManager()
    manager.authenticate()
    ep_id = "1mRgmj1lurKiTm9T3K-GKChQd5qG6_lnX"
    
    files = [
        (BASE_DIR / "O_Hack_do_Seculo_GTA_6_Rockstar_Games_Roteiro_Visual.pdf", "O_Hack_do_Seculo_GTA_6_Rockstar_Games_Roteiro_Visual_v2.pdf"),
        (BASE_DIR / "thumbnail_ep05_youtube.jpg", "thumbnail_ep05_gta6_sinistra_oficial.jpg"),
    ]
    for p in (BASE_DIR / "producao" / "ep05" / "thumbnails").glob("thumb_sinistra_*.jpg"):
        files.append((p, p.name))
        
    for path, name in files:
        if path.exists():
            size_mb = path.stat().st_size / (1024 * 1024)
            print(f"⬆️  Enviando {name} ({size_mb:.2f} MB)...")
            manager.upload_file(path, ep_id, custom_name=name)
            
    print("✓ Upload para o Google Drive concluído com sucesso!")

if __name__ == "__main__":
    main()
