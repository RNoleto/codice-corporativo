import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tools.google_drive_manager import GoogleDriveManager

mgr = GoogleDriveManager()
mgr.authenticate()

res = mgr.service.files().list(
    q="name contains 'Gucci' and trashed=false",
    fields="files(id, name, mimeType, parents, modifiedTime)",
    pageSize=50
).execute()

print("=== ARQUIVOS CONTENDO 'GUCCI' NO GOOGLE DRIVE ===")
for f in res.get("files", []):
    print(f"{f['name']} -> {f['id']} ({f.get('mimeType')}) | parents: {f.get('parents')}")
