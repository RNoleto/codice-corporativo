"""
Upload do Short Ep 08 para Google Drive e YouTube Studio
Códice Corporativo
"""

import sys
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR))

from tools.google_drive_manager import GoogleDriveManager
from tools.youtube_uploader import YouTubeUploader

SHORT_VIDEO_FILE = BASE_DIR / "producao" / "ep08" / "shorts" / "Short_Ep08_Sony_vs_Nintendo_9x16.mp4"
DRIVE_EP08_FOLDER_ID = "1Bq1G7IR3BV7OC04dsqEBg6J4hod4TcoH"

TITLE = "A MAIOR BURRICE DA HISTÓRIA DOS GAMES! 💥🎮 #Shorts"

DESCRIPTION = """Em 1991, a Nintendo humilhou a Sony publicamente na feira CES de Chicago ao cancelar o leitor de CD do Super Nintendo. Mal sabiam que estavam gerando o PlayStation — o monstro de 100 milhões que iria devorá-los!

🎬 ASSISTA AO DOCUMENTÁRIO COMPLETO VINCULADO:
👉 https://youtu.be/L-gUXwWSZmg

#Sony #Nintendo #PlayStation #Shorts #CodiceCorporativo #HistoriaDosGames #Curiosidades #GuerraDosConsoles #Empreendedorismo
"""

TAGS = ["Sony", "Nintendo", "PlayStation", "Shorts", "Super Nintendo", "Games", "Curiosidades", "E3 1995", "Codice Corporativo"]

# Agendamento estratégico: Sábado 28/11/2026 às 12:00 BRT (15:00 UTC)
PUBLISH_AT = "2026-11-28T15:00:00Z"

def main():
    print("=======================================================")
    print("🚀 1. ENVIANDO SHORT EPISÓDIO 08 PARA O GOOGLE DRIVE")
    print("=======================================================")
    drive_mgr = GoogleDriveManager()
    drive_mgr.authenticate()
    
    drive_resp = drive_mgr.upload_file(
        file_path=SHORT_VIDEO_FILE,
        folder_id=DRIVE_EP08_FOLDER_ID,
        custom_name="Short_Ep08_Sony_vs_Nintendo_9x16.mp4"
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
    vid_id = upload_res[0]
    v_url = upload_res[1]
    s_url = upload_res[2]
    
    print("\n=======================================================")
    print(f"🎉 SHORT EPISÓDIO 08 AGENDADO NO YOUTUBE COM SUCESSO!")
    print(f"ID do Short: {vid_id}")
    print(f"Link do Short: {v_url}")
    print(f"Painel Studio: {s_url}")
    print(f"Estreia Agendada: 28/11/2026 às 12:00 BRT ({PUBLISH_AT})")
    print("=======================================================")

    # Salva dados para persistência
    out_json = BASE_DIR / "producao" / "ep08" / "youtube_short_upload.json"
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump({
            "videoId": vid_id,
            "url": v_url,
            "studioUrl": s_url,
            "driveLink": drive_web_link,
            "publishAt": PUBLISH_AT
        }, f, indent=2)

if __name__ == "__main__":
    main()
