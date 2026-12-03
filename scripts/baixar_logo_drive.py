"""
Baixar e processar o logo oficial do canal Códice Corporativo fornecido pelo usuário via Google Drive.
File ID: 1LDbYaTRxqxBKjYGs8G24FgytHL0plSa1
"""

import sys
import io
from pathlib import Path
from googleapiclient.http import MediaIoBaseDownload
from PIL import Image

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
from tools.google_drive_manager import GoogleDriveManager

FILE_ID = "1LDbYaTRxqxBKjYGs8G24FgytHL0plSa1"
LOGO_DIR = BASE_DIR / "assets" / "logo"
LOGO_DIR.mkdir(parents=True, exist_ok=True)

def main():
    print("=======================================================")
    print("📥 BAIXANDO LOGO OFICIAL DO GOOGLE DRIVE")
    print(f"📌 File ID: {FILE_ID}")
    print("=======================================================")
    
    manager = GoogleDriveManager()
    service = manager.authenticate()
    
    # 1. Obter metadados
    file_meta = service.files().get(fileId=FILE_ID, fields="id, name, mimeType, size").execute()
    print(f"📄 Nome do arquivo no Drive: {file_meta.get('name')}")
    print(f"🏷️ MIME Type: {file_meta.get('mimeType')}")
    print(f"📦 Tamanho: {int(file_meta.get('size', 0)):,} bytes")
    
    orig_name = file_meta.get("name", "logo_oficial.png")
    dest_path = LOGO_DIR / orig_name
    
    # 2. Download do binário
    request = service.files().get_media(fileId=FILE_ID)
    fh = io.BytesIO()
    downloader = MediaIoBaseDownload(fh, request)
    done = False
    while not done:
        status, done = downloader.next_chunk()
        if status:
            print(f"Download: {int(status.progress() * 100)}%")
            
    fh.seek(0)
    with open(dest_path, "wb") as f:
        f.write(fh.read())
        
    print(f"✓ Arquivo salvo com sucesso em: {dest_path}")
    
    # Também salva como nome padronizado logo_oficial.png
    standard_logo = LOGO_DIR / "logo_oficial.png"
    if dest_path != standard_logo:
        import shutil
        shutil.copy2(dest_path, standard_logo)
        print(f"✓ Cópia padronizada salva em: {standard_logo}")
        
    # 3. Inspecionar com Pillow
    try:
        im = Image.open(standard_logo)
        print(f"\n🔍 INFORMAÇÕES DA IMAGEM:")
        print(f"📐 Dimensões: {im.size[0]} x {im.size[1]} px")
        print(f"🎨 Modo de cor: {im.mode}")
        print(f"🖼️ Formato: {im.format}")
    except Exception as e:
        print(f"Erro ao abrir com Pillow: {e}")

if __name__ == "__main__":
    main()
