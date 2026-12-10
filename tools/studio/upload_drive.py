#!/usr/bin/env python3
"""
Upload Universal para o Google Drive (Modo Enxuto por padrão) · Canal atual.

No modo padrão (--lite), envia apenas os entregáveis finais (Master MP4, Short 9:16,
Capa do Short, Thumbnails A/B/C, Capas Noir, Roteiro .md e docs de status),
economizando ~90% do tempo e evitando timeouts. Use --full para incluir subpastas brutas e PDF.

Uso:
    python tools/studio/upload_drive.py --ep 06
    python tools/studio/upload_drive.py --ep 06 --full
    python tools/studio/upload_drive.py --ep 06 --dry-run
"""

import argparse
import json
import sys
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent.parent
CHANNEL_ID = "fora-do-roteiro" if "fora-do-roteiro" in REPO_DIR.name else "codice-corporativo"
DRIVE_REGISTRY_PATH = REPO_DIR / "config" / "drive_registry.json"

sys.path.insert(0, str(REPO_DIR / "tools"))
from google_drive_manager import GoogleDriveManager  # noqa: E402


def load_config():
    if not DRIVE_REGISTRY_PATH.exists():
        raise FileNotFoundError(
            f"drive_registry.json não encontrado em {DRIVE_REGISTRY_PATH}. "
            "Configure as pastas do Drive deste canal antes de enviar."
        )
    reg = json.loads(DRIVE_REGISTRY_PATH.read_text(encoding="utf-8"))
    ch = reg.get("channels", {}).get(CHANNEL_ID, {})
    subfolders = ch.get("subfolders", {})
    return {
        "episodios_id": ch.get("root_folder_id") or subfolders.get("episodios"),
        "masters_id": subfolders.get("mastros") or subfolders.get("masters"),
        "arq_config_id": subfolders.get("arq_config"),
    }


def authenticate_drive():
    mgr = GoogleDriveManager.from_vault(CHANNEL_ID)
    return mgr, mgr.authenticate()


def find_ep_dir(ch_dir: Path, ep: int) -> Path:
    prefix = f"ep{ep:02d}_"
    matches = sorted([d for d in (ch_dir / "episodios").iterdir() if d.is_dir() and d.name.startswith(prefix)])
    if not matches:
        raise FileNotFoundError(f"Nenhuma pasta '{prefix}*' em {ch_dir / 'episodios'}")
    return matches[-1]


def get_or_create_folder(service, parent_id: str, name: str) -> str:
    safe = name.replace("'", "\\'")
    q = f"'{parent_id}' in parents and name = '{safe}' and mimeType = 'application/vnd.google-apps.folder' and trashed = false"
    files = service.files().list(q=q, fields="files(id)").execute().get("files", [])
    if files:
        return files[0]["id"]
    meta = {"name": name, "mimeType": "application/vnd.google-apps.folder", "parents": [parent_id]}
    return service.files().create(body=meta, fields="id").execute()["id"]


def set_anyone_reader(service, file_id: str):
    try:
        service.permissions().create(fileId=file_id, body={"type": "anyone", "role": "reader"}, fields="id").execute()
    except Exception:
        pass


def upload_replacing(mgr, service, local_path: Path, folder_id: str) -> str:
    safe = local_path.name.replace("'", "\\'")
    q = f"'{folder_id}' in parents and name = '{safe}' and trashed = false"
    for item in service.files().list(q=q, fields="files(id)").execute().get("files", []):
        service.files().update(fileId=item["id"], body={"trashed": True}).execute()
    res = mgr.upload_file(local_path, folder_id, custom_name=local_path.name)
    fid = res.get("id")
    if fid:
        set_anyone_reader(service, fid)
    return res.get("webViewLink", f"https://drive.google.com/file/d/{fid}/view")


def main():
    parser = argparse.ArgumentParser(description="Upload Universal para Google Drive (Modo Enxuto por padrão)")
    parser.add_argument("--ep", required=True, type=int, help="Número do episódio (ex: 6)")
    parser.add_argument("--full", action="store_true", help="Inclui PDF, HTML e subpastas de acervo/clipes")
    parser.add_argument("--dry-run", action="store_true", help="Apenas lista os arquivos que seriam enviados")
    args = parser.parse_args()

    try:
        folders = load_config()
        if not folders["episodios_id"]:
            raise ValueError("root_folder_id não configurado para este canal.")
    except Exception as e:
        print(f"❌ {e}")
        sys.exit(1)

    ch_dir = REPO_DIR
    ep_dir = find_ep_dir(ch_dir, args.ep)

    master_p = next(iter(sorted((ep_dir / "renders").glob("*Master*.mp4"))), None) or next(iter(sorted((ep_dir / "renders").glob("*.mp4"))), None)
    short_p = next(iter(sorted((ep_dir / "short").glob("short_*.mp4"))), None)
    short_cov = next(iter(sorted((ep_dir / "short").glob("capa_short*.jpg"))), None)
    roteiro_md = next(iter(sorted((ep_dir / "roteiro").glob("roteiro_*.md"))), None)
    sheet_capas = ep_dir / "capas" / "sheet_capas_atos_noir.jpg"
    sheet_thumbs = next(iter(sorted((ep_dir / "thumbnails").glob("sheet_thumbs*.jpg"))), None)
    roadmap_p = ch_dir / "docs" / "ROADMAP_EPISODIOS.md"
    memory_p = ch_dir / "docs" / "MEMORY.md"

    root_files = [p for p in [master_p, short_p, short_cov, roteiro_md, sheet_capas, sheet_thumbs, roadmap_p] if p and p.exists()]
    root_files.extend(sorted((ep_dir / "thumbnails").glob("thumb_*.jpg")))
    if args.full:
        root_files.extend(sorted(ep_dir.glob("*.pdf")))
        root_files.extend(sorted(ep_dir.glob("*.html")))

    print(f"=== DRIVE UPLOAD ({'FULL' if args.full else 'LITE'}) · {ep_dir.name} · {CHANNEL_ID} ===")
    for p in root_files:
        print(f"  -> {p.name} ({p.stat().st_size/(1024*1024):.1f} MB)")

    if args.dry_run:
        print("[DRY-RUN] Nenhum arquivo enviado.")
        return

    mgr, service = authenticate_drive()
    links_p = ep_dir / f"LINKS_DRIVE_EP{args.ep:02d}.json"
    links = json.loads(links_p.read_text(encoding="utf-8")) if links_p.exists() else {}
    folder_id = links.get(f"ep{args.ep:02d}_folder_id") or get_or_create_folder(service, folders["episodios_id"], f"Episódio {args.ep:02d} - {ep_dir.name}")
    set_anyone_reader(service, folder_id)
    links.setdefault("root_files", {})

    for p in root_files:
        lnk = upload_replacing(mgr, service, p, folder_id)
        links["root_files"][p.name] = lnk
        print(f"  [OK] {p.name}")

    if master_p and master_p.exists() and folders.get("masters_id"):
        upload_replacing(mgr, service, master_p, folders["masters_id"])
    if short_p and short_p.exists() and folders.get("masters_id"):
        upload_replacing(mgr, service, short_p, folders["masters_id"])
    for cfg in [roadmap_p, memory_p]:
        if cfg.exists() and folders.get("arq_config_id"):
            upload_replacing(mgr, service, cfg, folders["arq_config_id"])

    links_p.write_text(json.dumps(links, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[CONCLUIDO] Links salvos em {links_p}")
    mgr.close()


if __name__ == "__main__":
    main()
