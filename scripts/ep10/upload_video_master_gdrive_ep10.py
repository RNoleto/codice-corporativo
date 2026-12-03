"""
Upload do Vídeo Master 1080p e dos 5 Atos para o Google Drive · Episódio 10: A Dinastia Gucci
Códice Corporativo
Envia o Master Final 1080p e os 5 Atos individuais para '02_Videos_e_Atos_Completos' no Drive.
"""

import json
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP10_DIR = BASE_DIR / "episodios" / "ep10_a_dinastia_gucci"
EP10_DRIVE_ID = "1JSPX_9rkrxkDgaAFhoht_bVqg4Jh0Bkt"

sys.path.insert(0, str(BASE_DIR))
from tools.google_drive_manager import GoogleDriveManager  # noqa: E402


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


def upload_master_and_acts():
    print("=======================================================")
    print("☁️ ENVIANDO VÍDEO MASTER E ATOS PARA O GOOGLE DRIVE")
    print("📌 Episódio 10: A Dinastia Gucci (Luxo, Paranoia e Sangue)")
    print("=======================================================")

    manager = GoogleDriveManager()
    service = manager.authenticate()

    folder_name = "02_Videos_e_Atos_Completos"
    sub_id, sub_link = manager.get_or_create_folder(folder_name, parent_id=EP10_DRIVE_ID)
    set_anyone_reader(service, sub_id)
    print(f"📁 Subpasta de Vídeos vinculada: (ID: {sub_id})")
    print(f"🔗 Link da Subpasta: {sub_link}\n")

    master_p = BASE_DIR / "producao" / "ep10" / "A_Dinastia_Gucci_Master_1080p.mp4"
    if not master_p.exists():
        master_p = EP10_DIR / "video" / "A_Dinastia_Gucci_Master_1080p.mp4"

    master_link = None
    if master_p.exists():
        master_link = upload_replacing(manager, service, master_p, sub_id)
        print(f"✓ Master enviado: {master_link}\n")

    video_dir = BASE_DIR / "producao" / "ep10" / "video"
    acts = sorted(list(video_dir.glob("Ato_*.mp4")))
    act_links = {}
    print(f"📦 Enviando {len(acts)} Atos individuais...")
    for act_file in acts:
        lnk = upload_replacing(manager, service, act_file, sub_id)
        act_links[act_file.name] = lnk
        print(f"  ✓ {act_file.name}: {lnk}")

    links_path = EP10_DIR / "LINKS_DRIVE_CAPAS_EP10.json"
    links = json.loads(links_path.read_text(encoding="utf-8")) if links_path.exists() else {}
    links.update({
        "videos_folder": sub_link or f"https://drive.google.com/drive/folders/{sub_id}",
        "master_video": master_link,
        "acts": act_links,
    })
    links_path.write_text(json.dumps(links, indent=2, ensure_ascii=False), encoding="utf-8")

    print("\n🎉 Todos os vídeos do Ep10 foram enviados para o Google Drive!")
    print(f"🔗 Pasta Vídeos: {links['videos_folder']}")
    if master_link:
        print(f"🔗 Link Direto do Master: {master_link}")
    return master_link, links["videos_folder"]


if __name__ == "__main__":
    upload_master_and_acts()
