"""
Upload Completo para o Google Drive · Episódio 02 (Ferrari vs Lamborghini)
Códice Corporativo
Sincroniza Capas IA Oficiais, Thumbnails, Roteiros e Metadados (SEM VÍDEOS).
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
    ep_name = "Episódio 02 - Ferrari vs Lamborghini"
    ep_id, ep_link = manager.get_or_create_folder(ep_name, parent_id=root_id)
    
    print(f"📁 Pasta do Episódio no Google Drive: {ep_name}")
    print(f"🔗 Link: {ep_link}\n")
    
    files_to_upload = [
        # Capas Oficiais Códice Corporativo (geradas com base em IA)
        (BASE_DIR / "assets" / "capas" / "ep02" / "capa_ato1_oficial.jpg", "capa_ato1_oficial.jpg"),
        (BASE_DIR / "assets" / "capas" / "ep02" / "capa_ato2_oficial.jpg", "capa_ato2_oficial.jpg"),
        (BASE_DIR / "assets" / "capas" / "ep02" / "capa_ato3_oficial.jpg", "capa_ato3_oficial.jpg"),
        (BASE_DIR / "assets" / "capas" / "ep02" / "capa_ato4_oficial.jpg", "capa_ato4_oficial.jpg"),
        (BASE_DIR / "assets" / "capas" / "ep02" / "capa_ato5_oficial.jpg", "capa_ato5_oficial.jpg"),
        # Capas Puras geradas por IA (sem tipografia)
        (BASE_DIR / "assets" / "capas" / "ep02" / "capa_ato1_ia_raw.jpg", "capa_ato1_ia_raw.jpg"),
        (BASE_DIR / "assets" / "capas" / "ep02" / "capa_ato2_ia_raw.jpg", "capa_ato2_ia_raw.jpg"),
        (BASE_DIR / "assets" / "capas" / "ep02" / "capa_ato3_ia_raw.jpg", "capa_ato3_ia_raw.jpg"),
        (BASE_DIR / "assets" / "capas" / "ep02" / "capa_ato4_ia_raw.jpg", "capa_ato4_ia_raw.jpg"),
        (BASE_DIR / "assets" / "capas" / "ep02" / "capa_ato5_ia_raw.jpg", "capa_ato5_ia_raw.jpg"),
        # Thumbnail e Documentos
        (BASE_DIR / "episodios" / "ep02_ferrari_vs_lamborghini" / "thumbnails" / "thumbnail_ep02_youtube.jpg", "thumbnail_ep02_youtube.jpg"),
        (BASE_DIR / "episodios" / "ep02_ferrari_vs_lamborghini" / "roteiros" / "roteiro-ferrari-vs-lamborghini.md", "roteiro-ferrari-vs-lamborghini.md"),
        (BASE_DIR / "episodios" / "ep02_ferrari_vs_lamborghini" / "roteiros" / "embalagem-ferrari-vs-lamborghini.md", "embalagem-ferrari-vs-lamborghini.md"),
    ]
    
    for fpath, fname in files_to_upload:
        if fpath.exists():
            print(f"Enviando {fname} ({fpath.stat().st_size / (1024*1024):.1f} MB)...")
            manager.upload_file(fpath, ep_id, custom_name=fname)
        else:
            print(f"⚠️ Arquivo não encontrado: {fpath}")
            
    print("\n🎉 Todas as Capas de IA e conteúdos novos foram sincronizados com sucesso no Google Drive!")

if __name__ == "__main__":
    main()
