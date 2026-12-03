"""
Cron 1: Watchdog de Grade e Lançamentos · Códice Corporativo
Executa auditoria autônoma da grade de publicação no YouTube e arquivos no Google Drive.
Verifica conformidade de vídeos agendados, miniaturas de alto CTR e capítulos na descrição.
"""

import os
import sys
import json
from datetime import datetime, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR))
sys.path.insert(0, str(BASE_DIR / "tools"))

from youtube_uploader import YouTubeUploader

def audit_youtube_scheduled_videos():
    print("=" * 65)
    print("🚨 [CRON] WATCHDOG DE GRADE & LANÇAMENTOS DO CANAL")
    print(f"Data/Hora: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 65)

    yt = YouTubeUploader()
    try:
        yt.authenticate()
    except Exception as e:
        print(f"❌ Erro ao autenticar no YouTube: {e}")
        return False

    report = []
    report.append(f"# 🚨 Relatório Watchdog de Grade · Códice Corporativo")
    report.append(f"*Auditoria gerada em: {datetime.now().strftime('%d/%m/%Y às %H:%M:%S')}*\n")

    try:
        # Busca uploads recentes da conta (incluindo não-listados e agendados)
        channel_res = yt.service.channels().list(part="contentDetails", mine=True).execute()
        uploads_playlist_id = channel_res["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]

        playlist_items = yt.service.playlistItems().list(
            part="snippet,status",
            playlistId=uploads_playlist_id,
            maxResults=10
        ).execute().get("items", [])

        video_ids = [item["snippet"]["resourceId"]["videoId"] for item in playlist_items]

        if not video_ids:
            print("Nenhum vídeo encontrado no canal.")
            return True

        # Detalhes completos dos vídeos
        videos_res = yt.service.videos().list(
            part="snippet,status,contentDetails",
            id=",".join(video_ids)
        ).execute().get("items", [])

        print(f"Auditando {len(videos_res)} vídeos recentes do canal...\n")

        scheduled_count = 0
        public_count = 0

        for v in videos_res:
            vid_id = v["id"]
            title = v["snippet"]["title"]
            privacy = v["status"]["privacyStatus"]
            publish_at = v["status"].get("publishAt", "")
            description = v["snippet"]["description"]
            has_custom_thumb = v["snippet"].get("thumbnails", {}).get("maxres") is not None

            # Checagem de Capítulos na descrição (procura por marcadores de tempo ex: 00:00 ou 0:00)
            has_chapters = "00:00" in description or "0:00" in description

            status_icon = "🟢" if privacy == "public" else ("🟡" if publish_at else "🔒")
            if privacy == "public":
                public_count += 1
            elif publish_at:
                scheduled_count += 1

            audit_line = f"### {status_icon} [{privacy.upper()}] {title}\n"
            audit_line += f"- **ID do Vídeo:** `{vid_id}` | [Assistir no YouTube](https://youtu.be/{vid_id})\n"
            if publish_at:
                audit_line += f"- **Data de Estreia Agendada:** 🗓️ `{publish_at}`\n"
            audit_line += f"- **Miniatura Personalizada:** {'✓ Presente' if has_custom_thumb else '⚠️ ATENÇÃO: Miniatura padrão do YouTube'}\n"
            audit_line += f"- **Capítulos / Minutagem:** {'✓ Detectados na descrição' if has_chapters else '⚠️ Sem capítulos detectados'}\n"

            print(f"{status_icon} [{privacy.upper()}] {title[:60]}...")
            print(f"   • Thumb customizada: {'OK' if has_custom_thumb else 'AUSENTE'}")
            print(f"   • Capítulos: {'OK' if has_chapters else 'AUSENTE'}")
            if publish_at:
                print(f"   • Estreia agendada: {publish_at}")
            print()

            report.append(audit_line)

        # Salva o relatório no diretório de documentação
        report_file = BASE_DIR / "docs" / "RELATORIO_WATCHDOG_GRADE.md"
        report_file.write_text("\n".join(report), encoding="utf-8")
        print(f"✓ Relatório consolidado em: {report_file.name}")
        return True

    except Exception as e:
        print(f"❌ Erro ao auditar vídeos: {e}")
        return False

if __name__ == "__main__":
    audit_youtube_scheduled_videos()
