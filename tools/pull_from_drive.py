import sys
import io
import time
from pathlib import Path
from googleapiclient.http import MediaIoBaseDownload

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str((BASE_DIR / "tools").resolve()))

from google_drive_manager import GoogleDriveManager

DRIVE_EPISODE_MAP = {
    "01": "episodios/ep01_adidas_vs_puma",
    "02": "episodios/ep02_ferrari_vs_lamborghini",
    "03": "episodios/ep03_a_queda_da_theranos",
    "04": "episodios/ep04_netflix_vs_blockbuster",
    "05": "episodios/ep05_o_hack_do_gta_6",
    "06": "episodios/ep06_a_espia_que_derrubou_a_nvidia",
    "07": "episodios/ep07_a_recusa_de_2_bilhoes_ea_vs_take_two",
    "08": "episodios/ep08_sony_vs_nintendo",
    "09": "episodios/ep09_a_morte_da_kodak",
    "10": "episodios/ep10_a_dinastia_gucci",
}

def download_file(service, file_id, dest_path, custom_name=None):
    dest_path = Path(dest_path)
    dest_path.parent.mkdir(parents=True, exist_ok=True)
    name = custom_name or dest_path.name

    request = service.files().get_media(fileId=file_id)
    print(f"⬇️  Baixando: {name}...", flush=True)
    with open(dest_path, "wb") as fh:
        downloader = MediaIoBaseDownload(fh, request, chunksize=5*1024*1024)
        done = False
        while not done:
            status, done = downloader.next_chunk()
            if status:
                print(f"   [Progresso] {int(status.progress() * 100)}%", end="\r", flush=True)
    size_mb = dest_path.stat().st_size / (1024 * 1024)
    print(f"\n   ✓ Concluído: {name} ({size_mb:.2f} MB)")
    return True

def sync_root_documents(manager):
    service = manager.service
    docs = [
        ("MEMORY_CRONOGRAMA_E_STATUS.md", "16seu4S63Hzi2tg2kuykKREd5B3Msy3Gi"),
        ("CONFIGURACOES_E_CHAVES_SEGURAS.md", "126KV78ZLxWftVX_ST0Q7JXrocdcDpEiy"),
        ("TUTORIAL_OPERACIONAL_AUTOMACAO_COMPLETA.md", "1Awe-_6eiyhiIOUTItsWfqrFohPcxV7wd"),
    ]

    print("\n=======================================================")
    print("📄 SINCRONIZANDO DOCUMENTOS DA RAIZ DO DRIVE EM docs/")
    print("=======================================================")
    for fname, fid in docs:
        dest = BASE_DIR / "docs" / fname
        try:
            download_file(service, fid, dest)
        except Exception as e:
            pass

def is_target_asset(name):
    lower = name.lower()
    if "master" in lower and lower.endswith(".mp4"):
        return True
    if lower.startswith("short") and lower.endswith(".mp4"):
        return True
    if lower.endswith(".pdf") and ("roteiro" in lower or "diagramado" in lower):
        return True
    if lower.endswith(".html") and any(k in lower for k in ["showcase", "episodio", "guerra", "morte", "recusa", "queda", "traicao"]):
        return True
    if lower.endswith(".md") and "roteiro" in lower:
        return True
    if ("thumbnail" in lower or "thumb_" in lower) and (lower.endswith(".jpg") or lower.endswith(".png")):
        return True
    return False

def get_dest_subpath(ep_folder_name, file_name):
    lower = file_name.lower()
    ep_prefix = None

    # First check if filename itself has ep indicator (e.g. ep06, ep07)
    for k in DRIVE_EPISODE_MAP:
        if f"ep{k}" in lower or f"ep_{k}" in lower or f"episodio{k}" in lower:
            ep_prefix = DRIVE_EPISODE_MAP[k]
            break

    # Otherwise fallback to folder name
    if not ep_prefix:
        for k in DRIVE_EPISODE_MAP:
            if f" {k}" in ep_folder_name or ep_folder_name.startswith(k) or f"episodio {k}" in ep_folder_name.lower() or f"episódio {k}" in ep_folder_name.lower():
                ep_prefix = DRIVE_EPISODE_MAP[k]
                break

    if not ep_prefix:
        ep_prefix = "episodios/outros"

    if lower.endswith(".mp4"):
        return BASE_DIR / ep_prefix / "video" / file_name
    elif lower.endswith(".pdf"):
        return BASE_DIR / ep_prefix / "pdf" / file_name
    elif lower.endswith(".html"):
        return BASE_DIR / ep_prefix / "showcase" / file_name
    elif lower.endswith(".md"):
        return BASE_DIR / ep_prefix / "roteiros" / file_name
    elif lower.endswith(".jpg") or lower.endswith(".png"):
        return BASE_DIR / ep_prefix / "thumbnails" / file_name
    return BASE_DIR / ep_prefix / file_name

def sync_folder_recursive(service, folder_id, ep_name):
    query = f"'{folder_id}' in parents and trashed = false"
    res = service.files().list(q=query, fields="files(id, name, mimeType, size)").execute()
    files = res.get("files", [])

    for f in files:
        if f["mimeType"] == "application/vnd.google-apps.folder":
            folder_name = f["name"].lower()
            if any(skip in folder_name for skip in ["01_imagens", "cenas", "cortes", "raw", "assets"]):
                continue
            sync_folder_recursive(service, f["id"], ep_name)
        else:
            fname = f["name"]
            if is_target_asset(fname):
                dest = get_dest_subpath(ep_name, fname)
                # If file already exists locally, skip
                if dest.exists() and dest.stat().st_size > 0:
                    continue
                download_file(service, f["id"], dest)

def sync_all_episodes(manager):
    service = manager.service
    root_id, _ = manager.get_root_folder()
    query = f"'{root_id}' in parents and trashed = false and mimeType = 'application/vnd.google-apps.folder'"
    res = service.files().list(q=query, fields="files(id, name)").execute()
    folders = res.get("files", [])

    print("\n=======================================================")
    print("🎬 SINCRONIZANDO ARQUIVOS-CHAVE EM episodios/")
    print("=======================================================")

    for fold in sorted(folders, key=lambda x: x["name"]):
        name = fold["name"]
        if name.startswith("00") or "IDENTIDADE" in name.upper() or "CREDENCIAIS" in name.upper():
            continue
        print(f"\n📁 Verificando acervo: {name}...")
        sync_folder_recursive(service, fold["id"], name)

def main():
    print("=" * 60)
    print("☁️ PULL DO GOOGLE DRIVE · CÓDICE CORPORATIVO")
    print("=" * 60)
    
    manager = GoogleDriveManager()
    manager.authenticate()
    
    sync_root_documents(manager)
    sync_all_episodes(manager)
    
    print("\n" + "=" * 60)
    print("🎉 SINCRONIZAÇÃO COMPLETA DO DRIVE FINALIZADA!")
    print("=" * 60)

if __name__ == "__main__":
    main()
