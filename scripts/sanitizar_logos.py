"""
Script para inspecionar hierarquia completa da raiz do canal no Drive.
"""

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR / "codice-corporativo"))

from tools.google_drive_manager import GoogleDriveManager

def main():
    mgr = GoogleDriveManager()
    mgr.authenticate()

    root_id = "1CB3pXZOWVW8faF5M9o3l1RCDG5JxBVh8"

    def list_folder_recursive(fid, depth=0):
        indent = "  " * depth
        f_meta = mgr.service.files().get(fileId=fid, fields="id, name").execute()
        print(f"{indent}📁 [{f_meta['id']}] {f_meta['name']}")
        q = f"'{fid}' in parents and trashed = false"
        items = mgr.service.files().list(q=q, fields="files(id, name, mimeType, size)").execute().get("files", [])
        for it in items:
            if it["mimeType"] == "application/vnd.google-apps.folder":
                list_folder_recursive(it["id"], depth + 1)
            else:
                print(f"{indent}   📄 [{it['id']}] {it['name']} ({it.get('size')} bytes)")

    list_folder_recursive(root_id)

if __name__ == "__main__":
    main()
