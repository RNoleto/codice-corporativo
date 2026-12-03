"""
Sincronizador dos Atos 1 e 2 no Google Drive com a Nova Identidade Visual
Pasta do Episódio 01: 1KuYU4VWDvtFNIxRca9R-rgBoSTlMi6mp
"""

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from tools.google_drive_manager import GoogleDriveManager

def sync():
    drive = GoogleDriveManager()
    drive.authenticate()
    
    ep01_folder_id = "1KuYU4VWDvtFNIxRca9R-rgBoSTlMi6mp"
    base_dir = Path(__file__).resolve().parent.parent
    
    files = [
        (base_dir / "episodio01_master_completo.mp4", "episodio01_master_completo.mp4"),
        (base_dir / "assets" / "descricao_episodio01_com_capitulos.txt", "descricao_episodio01_com_capitulos.txt"),
    ]
    
    for fpath, name in files:
        if fpath.exists():
            print(f"Sincronizando {name} ({fpath.stat().st_size / (1024*1024):.1f} MB)...")
            res = drive.upload_file(fpath, ep01_folder_id, custom_name=name)
            print(f"✓ Concluído: {name} -> ID: {res.get('id')}")
        else:
            print(f"Arquivo não encontrado: {fpath}")

if __name__ == "__main__":
    sync()
