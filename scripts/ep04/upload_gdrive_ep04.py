"""
Upload Completo para o Google Drive · Episódio 04 (Netflix vs. Blockbuster)
Códice Corporativo
Sincroniza Vídeo Master 1080p, Thumbnails de Alto CTR, Pacote de Embalagem, PDF e Roteiros.
"""

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR / "tools"))
from google_drive_manager import GoogleDriveManager

def main():
    manager = GoogleDriveManager()
    manager.authenticate()
    
    root_id, root_link = manager.get_root_folder()
    ep_name = "Episódio 04 - Netflix vs Blockbuster"
    ep_id, ep_link = manager.get_or_create_folder(ep_name, parent_id=root_id)
    
    print(f"📁 Pasta do Episódio no Google Drive: {ep_name}")
    print(f"🔗 Link: {ep_link}\n")
    
    master_video = BASE_DIR / "A_Guerra_do_Streaming_Netflix_vs_Blockbuster_Master_1080p.mp4"
    thumb1 = BASE_DIR / "thumbnail_ep04_youtube.jpg"
    embalagem = BASE_DIR / "embalagens" / "embalagem-netflix-vs-blockbuster.md"
    pdf_path = BASE_DIR / "A_Guerra_do_Streaming_Netflix_vs_Blockbuster_Roteiro_Visual.pdf"
    roteiro = BASE_DIR / "roteiros" / "roteiro-netflix-vs-blockbuster.md"
    
    files_to_upload = [
        (master_video, "A_Guerra_do_Streaming_Netflix_vs_Blockbuster_Master_1080p.mp4"),
        (thumb1, "thumbnail_ep04_confronto_youtube.jpg"),
        (embalagem, "embalagem-netflix-vs-blockbuster.md"),
        (pdf_path, "A_Guerra_do_Streaming_Netflix_vs_Blockbuster_Roteiro_Visual.pdf"),
        (roteiro, "roteiro-netflix-vs-blockbuster.md"),
    ]
    
    for fpath, fname in files_to_upload:
        if fpath.exists():
            size_mb = fpath.stat().st_size / (1024 * 1024)
            print(f"Enviando {fname} ({size_mb:.2f} MB)...")
            manager.upload_file(fpath, ep_id, custom_name=fname)
        else:
            print(f"⚠️ Arquivo ainda não disponível para envio: {fpath.name}")
            
    print("\n🎉 Arquivos do EP04 sincronizados com sucesso no Google Drive!")

if __name__ == "__main__":
    main()
