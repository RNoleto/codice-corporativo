"""
Upload Completo para o Google Drive · Episódio 03 (A Queda da Theranos)
Códice Corporativo
Sincroniza Vídeo Master 1080p, Thumbnails de Alto CTR, Pacote de Embalagem e Roteiros.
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
    ep_name = "Episódio 03 - A Queda da Theranos"
    ep_id, ep_link = manager.get_or_create_folder(ep_name, parent_id=root_id)
    
    print(f"📁 Pasta do Episódio no Google Drive: {ep_name}")
    print(f"🔗 Link: {ep_link}\n")
    
    master_video = BASE_DIR / "A_Queda_da_Theranos_Master_1080p.mp4"
    thumb1 = BASE_DIR / "producao" / "ep03" / "thumbnail_oficial.jpg"
    thumb2 = BASE_DIR / "producao" / "ep03" / "thumb_opcao2_9_bilhoes_lixo.jpg"
    thumb3 = BASE_DIR / "producao" / "ep03" / "thumb_opcao3_a_farsa_do_sangue.jpg"
    embalagem = BASE_DIR / "embalagens" / "embalagem-a-queda-da-theranos.md"
    pdf_path = BASE_DIR / "A_Queda_da_Theranos_Elizabeth_Holmes_Roteiro_Visual.pdf"
    
    files_to_upload = [
        (master_video, "A_Queda_da_Theranos_Master_1080p.mp4"),
        (thumb1, "thumbnail_oficial_opcao1.jpg"),
        (thumb2, "thumbnail_opcao2_9_bilhoes_lixo.jpg"),
        (thumb3, "thumbnail_opcao3_a_farsa_do_sangue.jpg"),
        (embalagem, "embalagem-a-queda-da-theranos.md"),
        (pdf_path, "A_Queda_da_Theranos_Elizabeth_Holmes_Roteiro_Visual.pdf"),
    ]
    
    for fpath, fname in files_to_upload:
        if fpath.exists():
            size_mb = fpath.stat().st_size / (1024 * 1024)
            print(f"Enviando {fname} ({size_mb:.2f} MB)...")
            manager.upload_file(fpath, ep_id, custom_name=fname)
        else:
            print(f"⚠️ Arquivo não encontrado: {fpath}")
            
    print("\n🎉 Todos os arquivos do EP03 foram sincronizados com sucesso no Google Drive!")

if __name__ == "__main__":
    main()
