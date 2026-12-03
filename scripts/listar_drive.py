import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tools.google_drive_manager import GoogleDriveManager

mgr = GoogleDriveManager()
mgr.authenticate()

def list_rec(folder_id, indent=""):
    res = mgr.service.files().list(
        q=f"'{folder_id}' in parents and trashed=false",
        fields="files(id, name, mimeType)",
        pageSize=50
    ).execute()
    for f in res.get("files", []):
        print(f"{indent}{f['name']} -> {f['id']} ({f.get('mimeType')})")
        if f.get('mimeType') == 'application/vnd.google-apps.folder':
            list_rec(f['id'], indent + "  ")

print("=== ESTRUTURA COMPLETA DA PASTA GUCCI NO DRIVE ===")
list_rec('1JSPX_9rkrxkDgaAFhoht_bVqg4Jh0Bkt')
