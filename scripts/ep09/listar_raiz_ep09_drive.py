import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from tools.google_drive_manager import GoogleDriveManager

mgr = GoogleDriveManager()
mgr.authenticate()

# Find Episode 09 folder
query = "name contains 'Episódio 09' and mimeType = 'application/vnd.google-apps.folder' and trashed = false"
folders = mgr.service.files().list(q=query, fields='files(id, name, webViewLink)').execute().get('files', [])

if not folders:
    print("Pasta do Episódio 09 não encontrada com a query!")
    root_items = mgr.service.files().list(q=f"'{mgr.root_folder_id}' in parents and trashed = false", fields='files(id, name, mimeType)').execute().get('files', [])
    for it in root_items:
        print(f"Root item: {it['name']} ({it['id']})")
else:
    ep09_folder = folders[0]
    fid = ep09_folder['id']
    print(f"Pasta Ep 09 encontrada: {ep09_folder['name']} (ID: {fid})")
    
    files = mgr.service.files().list(
        q=f"'{fid}' in parents and trashed = false",
        fields='files(id, name, mimeType, modifiedTime, size, webViewLink)'
    ).execute().get('files', [])
    
    print(f"Total de itens na raiz do Ep 09: {len(files)}")
    for f in sorted(files, key=lambda x: x.get('modifiedTime', ''), reverse=True):
        mtime = f.get('modifiedTime')
        sz = f.get('size', '0')
        print(f"  • {f['name']} | mtime={mtime} | size={sz} | link={f.get('webViewLink')}")
