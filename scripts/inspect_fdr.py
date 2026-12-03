import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tools.google_drive_manager import GoogleDriveManager

mgr = GoogleDriveManager()
mgr.authenticate()

folders = [
    ("Root", "1Ai0NoJO4lHXe6q6jFW_HjMGhvJfW8396"),
    ("Identidade", "1fnRM1F6kliNJEVM2J0lcOu1rPMV-7fDp"),
    ("Config", "1gkg6sT-0EG0PT6hN4UHAWBvApLARGtbC"),
    ("Episodios", "1OMnckZv8s2CugTkiCOweTVHRGNE9uN6b")
]

for name, fid in folders:
    q = f"'{fid}' in parents and trashed=false"
    res = mgr.service.files().list(q=q, fields="files(id, name, mimeType)").execute()
    print(f"=== {name} ({fid}) ===")
    for f in res.get("files", []):
        print(f"  {f['name']} ({f['id']}) [{f.get('mimeType')}]")
