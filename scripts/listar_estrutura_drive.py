"""
Listador de Pastas do Google Drive · Códice Corporativo
"""
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
from tools.google_drive_manager import GoogleDriveManager

def main():
    drive = GoogleDriveManager()
    drive.authenticate()
    
    root_id = drive.root_folder_id
    query = f"'{root_id}' in parents and trashed = false"
    res = drive.service.files().list(q=query, fields='files(id, name, mimeType)').execute()
    print(f"=== Pastas e Arquivos na Raiz do Códice Corporativo (ID: {root_id}) ===")
    for f in res.get('files', []):
        print(f"• {f['name']} (ID: {f['id']}) [{f['mimeType']}]")

if __name__ == "__main__":
    main()
