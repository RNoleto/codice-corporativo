"""
Upload Oficial e Agendamento do Short Ep 10 no YouTube Studio
A Dinastia Gucci: Luxo, Paranoia e Sangue · Códice Corporativo
"""

import argparse
import json
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR))

from tools.youtube_uploader import YouTubeUploader

SHORT_VIDEO_FILE = BASE_DIR / "episodios" / "ep10_a_dinastia_gucci" / "video" / "Short_Ep10_A_Dinastia_Gucci_9x16.mp4"
if not SHORT_VIDEO_FILE.exists():
    SHORT_VIDEO_FILE = BASE_DIR / "producao" / "ep10" / "shorts" / "Short_Ep10_A_Dinastia_Gucci_9x16.mp4"

TITLE = "4 TIROS PELO IMPÉRIO DE 10 BILHÕES! 💥🔫 O Crime da Gucci #Shorts"

TAGS = [
    "Gucci", "A Dinastia Gucci", "Shorts", "Maurizio Gucci",
    "Patrizia Reggiani", "Paradeisos", "Historia dos Negocios",
    "True Crime", "Marcas de Luxo", "Codice Corporativo", "Curiosidades"
]

# Agendamento solicitado: Sexta-feira 27/11/2026 às 18:00 BRT (21:00 UTC)
PUBLISH_AT = "2026-11-27T21:00:00Z"


def resolve_full_video_url(explicit_video_id: str | None = None) -> str:
    if explicit_video_id:
        return f"https://youtu.be/{explicit_video_id}"
    for candidate in [
        BASE_DIR / "producao" / "ep10" / "youtube_upload_ep10.json",
        BASE_DIR / "episodios" / "ep10_a_dinastia_gucci" / "youtube_upload_ep10.json",
    ]:
        if candidate.exists():
            data = json.loads(candidate.read_text(encoding="utf-8"))
            if data.get("video_url"):
                return data["video_url"]
            if data.get("video_id"):
                return f"https://youtu.be/{data['video_id']}"
    return "https://www.youtube.com/@codicecorporativo"


def build_description(full_video_url: str) -> str:
    return f"""Em 1995, o último herdeiro da Gucci foi executado com 4 tiros na Via Palestro, em Milão. Mas a guerra começou décadas antes, quando o patriarca Guccio Gucci ensinou os filhos a lutarem entre si — levando a brigas com sangue na diretoria, denúncia ao fisco dos EUA e a expulsão de toda a família.

Rejeitada no divórcio, Patrizia Reggiani contratou um pistoleiro e escreveu no diário: "PARADEISOS". Acabou condenada a 29 anos de prisão.

🎬 ASSISTA AO DOCUMENTÁRIO COMPLETO VINCULADO:
👉 {full_video_url}

#Gucci #ADinastiaGucci #Shorts #CodiceCorporativo #PatriziaReggiani #MaurizioGucci #HistoriaDosNegocios #TrueCrime #Luxo #Curiosidades
"""


def main():
    parser = argparse.ArgumentParser(description="Upload e agendamento do Short Ep 10 no YouTube")
    parser.add_argument("--full-video-id", type=str, default=None, help="ID do vídeo completo Ep10 para vincular na descrição")
    args = parser.parse_args()

    full_video_url = resolve_full_video_url(args.full_video_id)
    description = build_description(full_video_url)

    links_file = BASE_DIR / "episodios" / "ep10_a_dinastia_gucci" / "LINKS_DRIVE_CAPAS_EP10.json"
    drive_web_link = ""
    if links_file.exists():
        drive_web_link = json.loads(links_file.read_text(encoding="utf-8")).get("short_video", "")

    print("=======================================================")
    print("🚀 ENVIANDO E AGENDANDO SHORT EPISÓDIO 10 NO YOUTUBE STUDIO")
    print(f"🔗 Vídeo completo vinculado: {full_video_url}")
    print("=======================================================")
    yt = YouTubeUploader()
    yt.authenticate()

    upload_res = yt.upload_video(
        file_path=SHORT_VIDEO_FILE,
        title=TITLE,
        description=description,
        tags=TAGS,
        category_id="27",
        privacy_status="private",
        publish_at=PUBLISH_AT,
    )
    vid_id = upload_res["video_id"]
    v_url = upload_res["url"]
    s_url = upload_res["studio_url"]

    print("\n=======================================================")
    print("🎉 SHORT EPISÓDIO 10 AGENDADO NO YOUTUBE COM SUCESSO!")
    print(f"ID do Short: {vid_id}")
    print(f"Link do Short: {v_url}")
    print(f"Painel Studio: {s_url}")
    print(f"Estreia Agendada: 27/11/2026 às 18:00 BRT ({PUBLISH_AT})")
    print("=======================================================")

    payload = {
        "videoId": vid_id,
        "url": v_url,
        "studioUrl": s_url,
        "fullVideoUrl": full_video_url,
        "driveLink": drive_web_link,
        "publishAt": PUBLISH_AT,
        "scheduledBrt": "27/11/2026 às 18:00 BRT",
        "title": TITLE,
    }
    for out_json in [
        BASE_DIR / "producao" / "ep10" / "youtube_short_upload.json",
        BASE_DIR / "episodios" / "ep10_a_dinastia_gucci" / "youtube_short_upload_ep10.json",
    ]:
        out_json.parent.mkdir(parents=True, exist_ok=True)
        out_json.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    print("✓ Metadados do Short salvos em youtube_short_upload.json")


if __name__ == "__main__":
    main()
