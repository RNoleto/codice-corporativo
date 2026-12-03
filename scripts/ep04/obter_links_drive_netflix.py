import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR / "tools"))
from google_drive_manager import GoogleDriveManager

mgr = GoogleDriveManager()
mgr.authenticate()

res = mgr.service.files().list(
    q="name contains 'Netflix' and trashed = false",
    fields="files(id, name, webViewLink)"
).execute()

for f in res.get("files", []):
    print(f"{f['name']} -> {f.get('webViewLink')}")
