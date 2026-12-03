import sys
import io
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from tools.google_drive_manager import GoogleDriveManager
from googleapiclient.http import MediaIoBaseDownload

mgr = GoogleDriveManager()
mgr.authenticate()

target_files = [
    ("Arquivo_000.png", "1m_tuWsVCHq6-QKr-5IkkuWk6k87w-p_e"),
    ("IMG_3428.JPG", "1fT7bFj0SFzAf3epcaJTN6G01UxvVsTAA"),
    ("Arquivo_002.png", "1dNJ31Zv7G4gEn-07XByyCbWccr2uM5Nf")
]

dest_dir = Path(__file__).resolve().parent.parent.parent / "producao" / "ep09" / "acervo_usuario"
dest_dir.mkdir(parents=True, exist_ok=True)
brain_dir = Path.home() / ".gemini" / "antigravity-cli" / "brain" / "49eadb30-05f3-4f2d-8c1c-f666b869a302"

print("📥 Baixando as 3 imagens enviadas pelo usuário no Drive...")

for fname, fid in target_files:
    out_path = dest_dir / fname
    request = mgr.service.files().get_media(fileId=fid)
    fh = io.FileIO(str(out_path), "wb")
    downloader = MediaIoBaseDownload(fh, request)
    done = False
    while not done:
        status, done = downloader.next_chunk()
    fh.close()
    
    # Copia para artifacts
    brain_path = brain_dir / f"user_ep09_{fname}"
    with open(out_path, "rb") as sf, open(brain_path, "wb") as df:
        df.write(sf.read())
        
    # Inspeciona dimensões
    try:
        im = Image.open(out_path)
        print(f"✓ {fname}: dim={im.size}, mode={im.mode}, formato={im.format}")
    except Exception as e:
        print(f"✓ {fname}: baixado ({out_path.stat().st_size} bytes), erro ao abrir imagem: {e}")

print("🎉 Imagens baixadas e inspecionadas com sucesso!")
