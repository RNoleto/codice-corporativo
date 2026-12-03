"""
Upload dos Shorts Âncora Fullscreen (EP01, EP02, EP03) para o Google Drive · Códice Corporativo
Cria/usa a subpasta '03_Shorts' dentro da pasta oficial de cada episódio com acesso liberado ('anyone' reader).
"""

import json
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from tools.google_drive_manager import GoogleDriveManager

SHORTS_TARGETS = [
    {
        "ep": "ep01",
        "label": "Episódio 01 · Adidas vs. Puma",
        "drive_ep_folder_id": "1KuYU4VWDvtFNIxRca9R-rgBoSTlMi6mp",
        "file": BASE_DIR / "producao" / "ep01" / "shorts" / "Short_Ep01_Adidas_vs_Puma_9x16.mp4",
    },
    {
        "ep": "ep02",
        "label": "Episódio 02 · Ferrari vs. Lamborghini",
        "drive_ep_folder_id": "1ALyls-BxyLOvsdjkDCiqIozux24c5DLu",
        "file": BASE_DIR / "producao" / "ep02" / "shorts" / "Short_Ep02_Ferrari_vs_Lamborghini_9x16.mp4",
    },
    {
        "ep": "ep03",
        "label": "Episódio 03 · A Queda da Theranos",
        "drive_ep_folder_id": "1eFVd0HJTMEvuKIMTgHbb63kz_qjaOxjO",
        "file": BASE_DIR / "producao" / "ep03" / "shorts" / "Short_Ep03_A_Queda_da_Theranos_9x16.mp4",
    },
]


def set_anyone_reader(service, fid: str):
    try:
        service.permissions().create(fileId=fid, body={"role": "reader", "type": "anyone"}).execute()
    except Exception:
        pass


def main():
    mgr = GoogleDriveManager()
    service = mgr.authenticate()
    results = {}

    for item in SHORTS_TARGETS:
        fpath: Path = item["file"]
        if not fpath.exists():
            raise FileNotFoundError(f"Short não encontrado: {fpath}")

        ep_id = item["drive_ep_folder_id"]
        sub_id, sub_link = mgr.get_or_create_folder("03_Shorts", parent_id=ep_id)
        set_anyone_reader(service, sub_id)

        q = f"'{sub_id}' in parents and name = '{fpath.name}' and trashed = false"
        for old in service.files().list(q=q, fields="files(id)").execute().get("files", []):
            service.files().update(fileId=old["id"], body={"trashed": True}).execute()

        up = mgr.upload_file(fpath, sub_id, custom_name=fpath.name)
        fid = up.get("id")
        if fid:
            set_anyone_reader(service, fid)
        web_link = up.get("webViewLink") or f"https://drive.google.com/file/d/{fid}/view?usp=drivesdk"

        results[item["ep"]] = {
            "label": item["label"],
            "file": str(fpath),
            "size_mb": round(fpath.stat().st_size / (1024 * 1024), 2),
            "shorts_folder_link": sub_link or f"https://drive.google.com/drive/folders/{sub_id}",
            "video_link": web_link,
        }
        print(f"✓ {item['label']} -> {web_link}")

    out_json = BASE_DIR / "producao" / "LINKS_SHORTS_ANCORA_EP01_03.json"
    out_json.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\n✓ Links salvos em {out_json}")


if __name__ == "__main__":
    main()
