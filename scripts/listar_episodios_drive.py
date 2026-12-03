import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tools.google_drive_manager import GoogleDriveManager

mgr = GoogleDriveManager()
mgr.authenticate()

res = mgr.service.files().list(
    q="'16GVisk3TuaSPfGjJGdyVSSLX_B6Xie0d' in parents and mimeType='application/vnd.google-apps.folder' and trashed=false",
    fields="files(id, name)",
    orderBy="name"
).execute()

print("Pastas de Episodios no Drive:")
for f in res.get("files", []):
    print(f"  {f['name']} -> {f['id']}")
