"""Faz upload das novas capas e thumbnails A/B/C do Episódio 10 (A Dinastia Gucci) para o Google Drive."""

import json
import sys
from pathlib import Path

STUDIO_ROOT = Path(__file__).resolve().parent.parent.parent
CODICE_DIR = STUDIO_ROOT / "codice-corporativo"
EP10_DIR = CODICE_DIR / "episodios" / "ep10_a_dinastia_gucci"
EP10_DRIVE_ID = "1JSPX_9rkrxkDgaAFhoht_bVqg4Jh0Bkt"

sys.path.insert(0, str(CODICE_DIR))
from tools.google_drive_manager import GoogleDriveManager  # noqa: E402


def get_or_create_folder(service, parent_id: str, name: str) -> str:
    q = (
        f"'{parent_id}' in parents and name = '{name}' "
        "and mimeType = 'application/vnd.google-apps.folder' and trashed = false"
    )
    res = service.files().list(q=q, fields="files(id, name)").execute().get("files", [])
    if res:
        return res[0]["id"]
    meta = {"name": name, "mimeType": "application/vnd.google-apps.folder", "parents": [parent_id]}
    created = service.files().create(body=meta, fields="id").execute()
    return created["id"]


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
    set_anyone_reader(service, fid)
    return res.get("webViewLink") or f"https://drive.google.com/file/d/{fid}/view?usp=drivesdk"


def main():
    mgr = GoogleDriveManager()
    service = mgr.authenticate()

    capas_only = "--only-imagens" not in sys.argv
    with_imagens = ("--with-imagens" in sys.argv) or ("--only-imagens" in sys.argv)

    capas_folder_id = get_or_create_folder(service, EP10_DRIVE_ID, "capas")
    thumbs_folder_id = get_or_create_folder(service, EP10_DRIVE_ID, "thumbnails")
    imagens_folder_id = get_or_create_folder(service, EP10_DRIVE_ID, "imagens")
    set_anyone_reader(service, capas_folder_id)
    set_anyone_reader(service, thumbs_folder_id)
    set_anyone_reader(service, imagens_folder_id)

    capas_files = sorted((EP10_DIR / "capas").glob("*.jpg"))
    thumbs_files = sorted((EP10_DIR / "thumbnails").glob("*.jpg"))
    imagens_files = sorted((EP10_DIR / "imagens").glob("*.jpg"))

    links_path = EP10_DIR / "LINKS_DRIVE_CAPAS_EP10.json"
    links = json.loads(links_path.read_text(encoding="utf-8")) if links_path.exists() else {}
    links.update({
        "ep10_folder": f"https://drive.google.com/drive/folders/{EP10_DRIVE_ID}",
        "capas_folder": f"https://drive.google.com/drive/folders/{capas_folder_id}",
        "thumbnails_folder": f"https://drive.google.com/drive/folders/{thumbs_folder_id}",
        "imagens_folder": f"https://drive.google.com/drive/folders/{imagens_folder_id}",
        "capas": links.get("capas", {}),
        "thumbnails": links.get("thumbnails", {}),
        "imagens_count": len(imagens_files),
    })

    if capas_only:
        print("=== 1. SUBINDO CAPAS OFICIAIS & ATOS DO EP 10 ===")
        for p in capas_files:
            lnk = upload_replacing(mgr, service, p, capas_folder_id)
            links["capas"][p.name] = lnk
            print(f"  [OK] {p.name} -> {lnk}")

        for p in [EP10_DIR / "capas" / "capa_oficial.jpg", EP10_DIR / "capas" / "sheet_capas_atos_ep10.jpg", EP10_DIR / "thumbnails" / "sheet_thumbnails_ep10.jpg"]:
            if p.exists():
                upload_replacing(mgr, service, p, EP10_DRIVE_ID)

        print("\n=== 2. SUBINDO THUMBNAILS A/B/C DO EP 10 ===")
        for p in thumbs_files:
            lnk = upload_replacing(mgr, service, p, thumbs_folder_id)
            links["thumbnails"][p.name] = lnk
            print(f"  [OK] {p.name} -> {lnk}")

    if with_imagens:
        print(f"\n=== 3. SUBINDO ACERVO DE IMAGENS ({len(imagens_files)} ARQUIVOS) PARA O DRIVE ===")
        existing = {}
        page_token = None
        while True:
            resp = service.files().list(q=f"'{imagens_folder_id}' in parents and trashed = false", fields="nextPageToken, files(id, name)", pageSize=200, pageToken=page_token).execute()
            for f in resp.get("files", []):
                existing[f["name"]] = f["id"]
            page_token = resp.get("nextPageToken")
            if not page_token:
                break
        for fp in imagens_files:
            if fp.name in existing:
                service.files().update(fileId=existing[fp.name], body={"trashed": True}).execute()
            res = mgr.upload_file(fp, imagens_folder_id, custom_name=fp.name)
            fid = res.get("id")
            if fid:
                set_anyone_reader(service, fid)
        for meta_p in [EP10_DIR / "manifest_acervo_ep10.json", EP10_DIR / "imagens" / "sheet_acervo_ep10.jpg"]:
            if meta_p.exists():
                upload_replacing(mgr, service, meta_p, EP10_DRIVE_ID)
        print(f"  [OK] {len(imagens_files)} imagens sincronizadas em 'imagens/' no Drive!")

    links_path.write_text(json.dumps(links, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\n[CONCLUIDO] Links salvos em {links_path}")


if __name__ == "__main__":
    main()
