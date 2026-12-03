import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tools.google_drive_manager import GoogleDriveManager
import io
from googleapiclient.http import MediaIoBaseDownload

mgr = GoogleDriveManager()
mgr.authenticate()

file_id = "1VKaJ18O1wcbHpGyYd4Nta8s7g0GxoxZq"
request = mgr.service.files().get_media(fileId=file_id)
out_path = Path(__file__).resolve().parent.parent / "A_Dinastia_Gucci_Roteiro_Visual.pdf"

with open(out_path, "wb") as fh:
    downloader = MediaIoBaseDownload(fh, request)
    done = False
    while not done:
        status, done = downloader.next_chunk()
        print(f"Download {int(status.progress() * 100)}%")

print(f"✓ Salvo em: {out_path} ({out_path.stat().st_size} bytes)")
