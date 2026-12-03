"""
Publicador Unificado Dirigido por JSON · Códice Corporativo
Executa em lote: upload para Google Drive (com permissão de leitura), upload/agendamento no YouTube
e registro automático opcional no docs/MEMORY.md — sem duplicar scripts por episódio.

Exemplo de JSON de entrada (campos opcionais conforme --stages):
{
  "ep": "ep11",
  "ep_label": "Episódio 11",
  "theme_title": "Tema",
  "drive_ep_folder_id": "...",
  "output_json": "producao/ep11/publish_result.json",
  "video": {
    "file": "...",
    "thumb": "...",
    "title": "...",
    "description": "...",
    "tags": [...],
    "privacy_status": "private",
    "publish_at": "2026-11-30T21:00:00Z",
    "scheduled_brt": "30/11/2026 às 18:00 BRT",
    "drive_subfolder": "02_Videos_e_Atos_Completos"
  },
  "short": {
    "file": "...",
    "title": "...",
    "description": "...",
    "tags": [...],
    "privacy_status": "private",
    "publish_at": "2026-12-01T15:00:00Z",
    "scheduled_brt": "01/12/2026 às 12:00 BRT",
    "drive_subfolder": "03_Shorts"
  }
}
"""

import argparse
import json
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from tools.google_drive_manager import GoogleDriveManager
from tools.youtube_uploader import YouTubeUploader


def _resolve_path(p: str) -> Path:
    path = Path(p)
    return path if path.is_absolute() else (BASE_DIR / path)


def _set_anyone_reader(service, fid: str):
    try:
        service.permissions().create(fileId=fid, body={"role": "reader", "type": "anyone"}).execute()
    except Exception:
        pass


def upload_to_drive(mgr: GoogleDriveManager, local_file: Path, ep_folder_id: str, subfolder_name: str) -> dict:
    sub_id, sub_link = mgr.get_or_create_folder(subfolder_name, parent_id=ep_folder_id)
    _set_anyone_reader(mgr.service, sub_id)
    q = f"'{sub_id}' in parents and name = '{local_file.name}' and trashed = false"
    for old in mgr.service.files().list(q=q, fields="files(id)").execute().get("files", []):
        mgr.service.files().update(fileId=old["id"], body={"trashed": True}).execute()
    up = mgr.upload_file(local_file, sub_id, custom_name=local_file.name)
    fid = up.get("id")
    if fid:
        _set_anyone_reader(mgr.service, fid)
    return {
        "folder_link": sub_link or f"https://drive.google.com/drive/folders/{sub_id}",
        "file_link": up.get("webViewLink") or f"https://drive.google.com/file/d/{fid}/view?usp=drivesdk",
    }


def main():
    parser = argparse.ArgumentParser(description="Publicador unificado Drive + YouTube dirigido por JSON")
    parser.add_argument("--config", required=True, help="Caminho para o JSON de publicação")
    parser.add_argument("--stages", default="drive,youtube", help="Estágios separados por vírgula: drive,youtube")
    parser.add_argument("--targets", default="video,short", help="Alvos separados por vírgula: video,short")
    args = parser.parse_args()

    cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))
    stages = {s.strip() for s in args.stages.split(",") if s.strip()}
    targets = [t.strip() for t in args.targets.split(",") if t.strip() and t.strip() in cfg]

    drive_mgr = None
    if "drive" in stages:
        drive_mgr = GoogleDriveManager()
        drive_mgr.authenticate()

    yt_uploader = None
    if "youtube" in stages:
        yt_uploader = YouTubeUploader()
        yt_uploader.authenticate()

    result = {"ep": cfg.get("ep"), "targets": {}}
    full_video_url = cfg.get("full_video_url", "")

    for tgt in targets:
        item = cfg[tgt]
        fpath = _resolve_path(item["file"])
        if not fpath.exists():
            raise FileNotFoundError(f"Arquivo não encontrado ({tgt}): {fpath}")

        entry = {"file": str(fpath)}
        if "drive" in stages and cfg.get("drive_ep_folder_id"):
            sub_name = item.get("drive_subfolder", "03_Shorts" if tgt == "short" else "02_Videos_e_Atos_Completos")
            entry["drive"] = upload_to_drive(drive_mgr, fpath, cfg["drive_ep_folder_id"], sub_name)

        if "youtube" in stages:
            desc = item["description"]
            if tgt == "short" and full_video_url and "{full_video_url}" in desc:
                desc = desc.replace("{full_video_url}", full_video_url)
            thumb = _resolve_path(item["thumb"]) if item.get("thumb") else None
            up_res = yt_uploader.upload_video(
                file_path=fpath,
                title=item["title"],
                description=desc,
                tags=item.get("tags"),
                category_id=str(item.get("category_id", "27")),
                privacy_status=item.get("privacy_status", "private"),
                thumbnail_path=thumb,
                publish_at=item.get("publish_at"),
            )
            entry["youtube"] = {
                "video_id": up_res["video_id"],
                "url": up_res["url"],
                "studio_url": up_res["studio_url"],
                "publish_at": item.get("publish_at"),
                "scheduled_brt": item.get("scheduled_brt"),
            }
            if tgt == "video":
                full_video_url = up_res["url"]

        result["targets"][tgt] = entry

    out_path = _resolve_path(cfg.get("output_json", f"producao/{cfg.get('ep', 'ep')}/publish_result.json"))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\n✓ Resultado consolidado salvo em: {out_path}")


if __name__ == "__main__":
    main()
