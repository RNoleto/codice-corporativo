"""
Cron 3: Coletor de Analytics & Crescimento · Códice Corporativo
Coleta estatísticas do canal via YouTube Data API v3, registra histórico de visualizações
e inscritos, e atualiza o painel de métricas em docs/METRICAS_CANAL.md.
"""

import os
import sys
import json
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR))
sys.path.insert(0, str(BASE_DIR / "tools"))

from youtube_uploader import YouTubeUploader

def collect_metrics():
    print("=" * 65)
    print("📊 [CRON] COLETOR DE ANALYTICS & MÉTRICAS DO CANAL")
    print(f"Data/Hora: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 65)

    yt = YouTubeUploader()
    try:
        yt.authenticate()
    except Exception as e:
        print(f"❌ Erro ao autenticar no YouTube: {e}")
        return False

    try:
        # 1. Dados gerais do canal
        ch_res = yt.service.channels().list(
            part="snippet,statistics,contentDetails",
            mine=True
        ).execute()

        channel = ch_res["items"][0]
        stats = channel.get("statistics", {})
        title = channel["snippet"]["title"]
        handle = channel["snippet"].get("customUrl", "")

        subscribers = int(stats.get("subscriberCount", 0))
        total_views = int(stats.get("viewCount", 0))
        total_videos = int(stats.get("videoCount", 0))

        print(f"🏛️ Canal: {title} ({handle})")
        print(f"👥 Inscritos: {subscribers:,}")
        print(f"👀 Visualizações Totais: {total_views:,}")
        print(f"🎬 Vídeos Publicados: {total_videos}")

        # 2. Dados dos vídeos recentes
        uploads_id = channel["contentDetails"]["relatedPlaylists"]["uploads"]
        p_items = yt.service.playlistItems().list(
            part="snippet",
            playlistId=uploads_id,
            maxResults=10
        ).execute().get("items", [])

        video_ids = [item["snippet"]["resourceId"]["videoId"] for item in p_items]
        v_res = yt.service.videos().list(
            part="snippet,statistics,status",
            id=",".join(video_ids)
        ).execute().get("items", [])

        # 3. Monta o documento de métricas
        metrics_file = BASE_DIR / "docs" / "METRICAS_CANAL.md"
        
        table_rows = []
        for v in v_res:
            v_title = v["snippet"]["title"]
            v_id = v["id"]
            v_stats = v.get("statistics", {})
            views = int(v_stats.get("viewCount", 0))
            likes = int(v_stats.get("likeCount", 0))
            comments = int(v_stats.get("commentCount", 0))
            privacy = v["status"]["privacyStatus"]

            table_rows.append(
                f"| `{v_id}` | [{v_title[:45]}...](https://youtu.be/{v_id}) | `{privacy}` | {views:,} | {likes:,} | {comments:,} |"
            )

        content = f"""# 📊 Métricas & Inteligência de Crescimento · Códice Corporativo
*Última atualização: {datetime.now().strftime('%d/%m/%Y às %H:%M:%S')}*

## 📈 Resumo do Canal
* **Canal Oficial:** {title} ({handle})
* **Inscritos Totais:** `{subscribers:,}`
* **Visualizações Totais:** `{total_views:,}`
* **Total de Vídeos:** `{total_videos}`

---

## 🎬 Performance dos Vídeos Recentes

| ID | Título | Status | Visualizações | Likes | Comentários |
| :---: | :--- | :---: | :---: | :---: | :---: |
{chr(10).join(table_rows)}

---

## 🎯 Aprendizados e Otimização de Retenção
* Vídeos com confronto direto polarizado (50/50 em split-screen) e títulos com antagonismo claro apresentam CTR superior no feed mobile.
* Manter o pacing rigoroso de 8 a 15 segundos por corte para maximizar a retenção acima de 50% nos primeiros 2 minutos.
"""
        metrics_file.write_text(content, encoding="utf-8")
        print(f"\n✓ Painel de métricas atualizado com sucesso em: {metrics_file.name}")
        return True

    except Exception as e:
        print(f"❌ Erro ao coletar analytics: {e}")
        return False

if __name__ == "__main__":
    collect_metrics()
