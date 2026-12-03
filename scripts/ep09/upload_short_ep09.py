"""
Upload do Short Ep 09 para Google Drive e YouTube Studio
A Morte da Kodak: A Invenção Proibida no Laboratório · Códice Corporativo
"""

import sys
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR))

from tools.google_drive_manager import GoogleDriveManager
from tools.youtube_uploader import YouTubeUploader

SHORT_VIDEO_FILE = BASE_DIR / "producao" / "ep09" / "shorts" / "Short_Ep09_A_Invencao_Proibida_da_Kodak_9x16.mp4"
if not SHORT_VIDEO_FILE.exists():
    SHORT_VIDEO_FILE = BASE_DIR / "Short_Ep09_A_Invencao_Proibida_da_Kodak_9x16.mp4"

DRIVE_EP09_FOLDER_ID = "1hqquFMpohz_7X-g5KEGQ8oBxiMMde838"

TITLE = "A INVENÇÃO QUE DESTRUIU A KODAK! 💥📷 #Shorts"

DESCRIPTION = """Em 1975, um jovem engenheiro da Kodak inventou a primeira câmera digital do mundo. Quando mostrou aos diretores, a ordem foi brutal: "Isso é fofo, Steve... mas tranque no cofre e não conte a ninguém!"

Com medo de matar os lucros de 80% dos filmes, a Kodak escondeu a invenção até ser aniquilada pela própria tecnologia que criou.

🎬 ASSISTA AO DOCUMENTÁRIO COMPLETO VINCULADO:
👉 https://youtu.be/xjJcZP_Z-bk

#Kodak #AMorteDaKodak #Shorts #CodiceCorporativo #SteveSasson #CameraDigital #Inovacao #Empreendedorismo #Curiosidades #DilemaDoInovador
"""

TAGS = [
    "Kodak", "Camera Digital", "Shorts", "Steve Sasson", "Historia dos Negocios",
    "Curiosidades", "Steve Jobs", "iPhone", "Codice Corporativo", "Dilema do Inovador"
]

# Agendamento estratégico: Quinta-feira 03/12/2026 às 12:00 BRT (15:00 UTC)
PUBLISH_AT = "2026-12-03T15:00:00Z"

def main():
    print("=======================================================")
    print("🚀 1. ENVIANDO SHORT EPISÓDIO 09 PARA O GOOGLE DRIVE")
    print("=======================================================")
    drive_mgr = GoogleDriveManager()
    drive_mgr.authenticate()
    
    # Cria/obtém subpasta '03_Shorts' na pasta do Ep 09
    shorts_folder_id, shorts_folder_link = drive_mgr.get_or_create_folder("03_Shorts", parent_id=DRIVE_EP09_FOLDER_ID)
    print(f"📁 Subpasta de Shorts vinculada: (ID: {shorts_folder_id})")
    print(f"🔗 Link da Subpasta: {shorts_folder_link}\n")
    
    # Remove versão anterior se existir
    q = f"'{shorts_folder_id}' in parents and name = '{SHORT_VIDEO_FILE.name}' and trashed = false"
    ex = drive_mgr.service.files().list(q=q, fields="files(id, name)").execute().get("files", [])
    for item in ex:
        try:
            drive_mgr.service.files().delete(fileId=item["id"]).execute()
            print(f"🗑️ Versão anterior de {SHORT_VIDEO_FILE.name} removida do Drive.")
        except Exception:
            pass
            
    drive_resp = drive_mgr.upload_file(
        file_path=SHORT_VIDEO_FILE,
        folder_id=shorts_folder_id,
        custom_name=SHORT_VIDEO_FILE.name
    )
    drive_file_id = drive_resp.get("id") if isinstance(drive_resp, dict) else str(drive_resp)
    drive_web_link = drive_resp.get("webViewLink", f"https://drive.google.com/file/d/{drive_file_id}/view") if isinstance(drive_resp, dict) else ""
    print(f"✓ Short enviado para o Drive com sucesso! ID: {drive_file_id}")
    print(f"🔗 Link no Drive: {drive_web_link}")

    print("\n=======================================================")
    print("🚀 2. ENVIANDO E AGENDANDO SHORT NO YOUTUBE STUDIO")
    print("=======================================================")
    yt = YouTubeUploader()
    yt.authenticate()
    
    upload_res = yt.upload_video(
        file_path=SHORT_VIDEO_FILE,
        title=TITLE,
        description=DESCRIPTION,
        tags=TAGS,
        category_id="27",
        privacy_status="private",
        publish_at=PUBLISH_AT
    )
    vid_id = upload_res.get("video_id")
    v_url = upload_res.get("url")
    s_url = upload_res.get("studio_url")
    
    print("\n=======================================================")
    print("🎉 SHORT EPISÓDIO 09 AGENDADO NO YOUTUBE COM SUCESSO!")
    print(f"ID do Short: {vid_id}")
    print(f"Link do Short: {v_url}")
    print(f"Painel Studio: {s_url}")
    print(f"Estreia Agendada: 03/12/2026 às 12:00 BRT ({PUBLISH_AT})")
    print("=======================================================")

    # Salva dados para persistência
    out_json = BASE_DIR / "producao" / "ep09" / "youtube_short_upload.json"
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump({
            "videoId": vid_id,
            "url": v_url,
            "studioUrl": s_url,
            "driveLink": drive_web_link,
            "publishAt": PUBLISH_AT,
            "scheduledBrt": "03/12/2026 às 12:00 BRT",
            "title": TITLE
        }, f, indent=2, ensure_ascii=False)
    print(f"✓ Metadados do Short salvos em {out_json.name}")

if __name__ == "__main__":
    main()
