import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tools.google_drive_manager import GoogleDriveManager

mgr = GoogleDriveManager()
mgr.authenticate()

gucci_id = "1JSPX_9rkrxkDgaAFhoht_bVqg4Jh0Bkt"

def list_folder_recursive(folder_id, indent=0):
    res = mgr.service.files().list(
        q=f"'{folder_id}' in parents and trashed=false",
        fields="files(id, name, mimeType)",
        pageSize=100
    ).execute()
    for f in res.get("files", []):
        prefix = "  " * indent
        print(f"{prefix}- {f['name']} ({f['id']}) [{f.get('mimeType')}]")
        if f.get("mimeType") == "application/vnd.google-apps.folder":
            list_folder_recursive(f["id"], indent + 1)

print("Estrutura completa da pasta Episódio 10 - A Dinastia Gucci:")
list_folder_recursive(gucci_id)
