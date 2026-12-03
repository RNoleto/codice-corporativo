"""Upload do Short Ep10 (A Dinastia Gucci) e Capa 9:16 para o Google Drive · Códice Corporativo."""

import json
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP10_DIR = BASE_DIR / "episodios" / "ep10_a_dinastia_gucci"
SHORTS_DIR = BASE_DIR / "producao" / "ep10" / "shorts"
EP10_DRIVE_ID = "1JSPX_9rkrxkDgaAFhoht_bVqg4Jh0Bkt"

sys.path.insert(0, str(BASE_DIR))
from tools.google_drive_manager import GoogleDriveManager  # noqa: E402

SHORT_VIDEO = SHORTS_DIR / "Short_Ep10_A_Dinastia_Gucci_9x16.mp4"
SHORT_COVER = SHORTS_DIR / "capa_short_ep10_gucci_9x16.jpg"


def set_anyone_reader(service, fid: str):
    try:
        service.permissions().create(fileId=fid, body={"role": "reader", "type": "anyone"}).execute()
    except Exception:
        pass


def upload_replacing(mgr, service, local_path: Path, folder_id: str) -> str:
    q = f"'{folder_id}' in parents and name = '{local_path.name}' and trashed = false"
    for old in service.files().list(q=q, fields="files(id)").execute().get("files", []):
        service.files().update(fileId=old["id"], body={"trashed": True}).execute()
    res = mgr.upload_file(local_path, folder_id, custom_name=local_path.name)
    fid = res.get("id")
    if fid:
        set_anyone_reader(service, fid)
    return res.get("webViewLink") or f"https://drive.google.com/file/d/{fid}/view?usp=drivesdk"


def main():
    mgr = GoogleDriveManager()
    service = mgr.authenticate()

    shorts_folder_id, shorts_folder_link = mgr.get_or_create_folder("03_Shorts", parent_id=EP10_DRIVE_ID)
    set_anyone_reader(service, shorts_folder_id)

    video_link = upload_replacing(mgr, service, SHORT_VIDEO, shorts_folder_id)
    cover_link = upload_replacing(mgr, service, SHORT_COVER, shorts_folder_id)

    links_path = EP10_DIR / "LINKS_DRIVE_CAPAS_EP10.json"
    links = json.loads(links_path.read_text(encoding="utf-8")) if links_path.exists() else {}
    links.update({
        "shorts_folder": shorts_folder_link or f"https://drive.google.com/drive/folders/{shorts_folder_id}",
        "short_video": video_link,
        "short_cover": cover_link,
    })
    links_path.write_text(json.dumps(links, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"\n🔗 SHORT VIDEO: {video_link}")
    print(f"🖼️ SHORT COVER: {cover_link}")
    print(f"📁 SHORTS FOLDER: {links['shorts_folder']}")


if __name__ == "__main__":
    main()
