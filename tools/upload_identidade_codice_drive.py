import os
import sys
from pathlib import Path
from googleapiclient.http import MediaFileUpload

STUDIO_ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(STUDIO_ROOT / "codice-corporativo" / "tools"))
from google_drive_manager import GoogleDriveManager

FOLDER_ID_CODICE_IDENTIDADE = "1z-g4gS5xhrEbzUrs49mstnw0FHrs7mhB"

def upload_identidade_files():
    print("Iniciando upload dos manuais de identidade para o Google Drive...")
    gdm = GoogleDriveManager()
    service = gdm.authenticate()

    files_to_sync = [
        STUDIO_ROOT / "codice-corporativo" / "identidade-canal.html",
        STUDIO_ROOT / "codice-corporativo" / "docs" / "manual-identidade-canal.html",
        STUDIO_ROOT / "codice-corporativo" / "assets" / "identidade" / "foto_perfil_800x800.jpg",
        STUDIO_ROOT / "codice-corporativo" / "assets" / "identidade" / "banner_canal_2560x1440.jpg",
        STUDIO_ROOT / "codice-corporativo" / "assets" / "identidade" / "marca_dagua_video_150x150.png",
        STUDIO_ROOT / "codice-corporativo" / "assets" / "identidade" / "tela_final_outro_oficial_youtube_1080p.jpg"
    ]

    # Checar arquivos existentes na pasta do Drive
    q = f"'{FOLDER_ID_CODICE_IDENTIDADE}' in parents and trashed = false"
    res = service.files().list(q=q, fields="files(id, name)").execute().get("files", [])
    existing = {f["name"]: f["id"] for f in res}
    print(f"Arquivos já existentes na pasta de identidade do Códice: {len(existing)}")

    for p in files_to_sync:
        if not p.exists():
            continue
        fname = p.name
        mime = "text/html" if p.suffix == ".html" else ("image/png" if p.suffix == ".png" else "image/jpeg")
        media = MediaFileUpload(str(p), mimetype=mime, resumable=True)

        if fname in existing:
            service.files().update(fileId=existing[fname], media_body=media).execute()
            print(f"✓ Atualizado no Google Drive: {fname}")
        else:
            body = {"name": fname, "parents": [FOLDER_ID_CODICE_IDENTIDADE]}
            created = service.files().create(body=body, media_body=media, fields="id").execute()
            print(f"+ Enviado novo para o Google Drive: {fname} (ID: {created.get('id')})")

    print("\n✓ Todos os arquivos de Identidade Visual do Códice Corporativo sincronizados com o Google Drive!")

if __name__ == "__main__":
    upload_identidade_files()
