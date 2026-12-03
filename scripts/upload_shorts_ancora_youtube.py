"""
Upload Oficial no YouTube Studio dos Shorts Âncora Fullscreen (EP01, EP02, EP03) · Códice Corporativo
- EP01 (Adidas vs. Puma): Publicado imediatamente (public)
- EP02 (Ferrari vs. Lamborghini): Agendado para hoje 27/11/2026 às 11:00 BRT (14:00 UTC)
- EP03 (A Queda da Theranos): Agendado para hoje 27/11/2026 às 15:00 BRT (18:00 UTC)
"""

import json
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from tools.youtube_uploader import YouTubeUploader

UPLOADS = [
    {
        "ep": "ep01",
        "label": "Episódio 01 · Adidas vs. Puma",
        "file": BASE_DIR / "producao" / "ep01" / "shorts" / "Short_Ep01_Adidas_vs_Puma_9x16.mp4",
        "full_video_url": "https://youtu.be/_QXRHMA6U5I",
        "privacy_status": "public",
        "publish_at": None,
        "scheduled_brt": "Publicado imediatamente (27/11/2026)",
        "title": "A CIDADE ONDE OLHAVAM PARA OS PÉS ANTES DOS OLHOS! 👟🔥 #Shorts",
        "description": """Em Herzogenaurach, na Alemanha, por meio século ninguém olhava nos olhos de ninguém antes de olhar para os pés. Se você calçasse a marca errada, era expulso da padaria na hora.

Uma única frase dita em um abrigo escuro em 1943 rachou dois irmãos de sangue para sempre — e deu origem à Adidas e à Puma.

🎬 ASSISTA AO DOCUMENTÁRIO COMPLETO VINCULADO:
👉 https://youtu.be/_QXRHMA6U5I

#Adidas #Puma #Shorts #CodiceCorporativo #AdidasVsPuma #IrmaosDassler #HistoriaDosNegocios #Curiosidades
""",
        "tags": [
            "Adidas vs Puma", "Adidas", "Puma", "Irmaos Dassler", "Herzogenaurach",
            "Shorts", "Codice Corporativo", "Historia dos Negocios", "Curiosidades"
        ],
    },
    {
        "ep": "ep02",
        "label": "Episódio 02 · Ferrari vs. Lamborghini",
        "file": BASE_DIR / "producao" / "ep02" / "shorts" / "Short_Ep02_Ferrari_vs_Lamborghini_9x16.mp4",
        "full_video_url": "https://youtu.be/_wVlHkXsp3g",
        "privacy_status": "private",
        "publish_at": "2026-11-27T14:00:00Z",
        "scheduled_brt": "27/11/2026 às 11:00 BRT",
        "title": "A FRASE ARROGANTE QUE CRIOU A LAMBORGHINI! 🐂🔥 #Shorts",
        "description": """Em 1962, Ferruccio Lamborghini desmontou suas próprias Ferraris e descobriu que a embreagem que quebrava sem parar era idêntica à dos seus tratores de dez liras.

Quando confrontou Enzo Ferrari cara a cara, ouviu o insulto que mudou a história do automobilismo para sempre.

🎬 ASSISTA AO DOCUMENTÁRIO COMPLETO VINCULADO:
👉 https://youtu.be/_wVlHkXsp3g

#Ferrari #Lamborghini #FerrariVsLamborghini #Shorts #CodiceCorporativo #HistoriaDosNegocios #Supercarros #Curiosidades
""",
        "tags": [
            "Ferrari vs Lamborghini", "Ferrari", "Lamborghini", "Enzo Ferrari",
            "Ferruccio Lamborghini", "Lamborghini Miura", "Shorts", "Codice Corporativo",
            "Historia dos Negocios", "Curiosidades"
        ],
    },
    {
        "ep": "ep03",
        "label": "Episódio 03 · A Queda da Theranos",
        "file": BASE_DIR / "producao" / "ep03" / "shorts" / "Short_Ep03_A_Queda_da_Theranos_9x16.mp4",
        "full_video_url": "https://youtu.be/X_7p8ubbmWc",
        "privacy_status": "private",
        "publish_at": "2026-11-27T18:00:00Z",
        "scheduled_brt": "27/11/2026 às 15:00 BRT",
        "title": "PROIBIDO ABRIR A CAIXA PRETA DE US$ 9 BILHÕES! 🩸🔬 #Shorts",
        "description": """Prometendo revolucionar a medicina com uma única gota de sangue, Elizabeth Holmes ergueu um império avaliado em US$ 9 bilhões no Vale do Silício.

Mas atrás das portas blindadas, as máquinas quebravam e os exames reais eram rodados escondidos no subsolo — até dois jovens arriscarem tudo para expor a farsa.

🎬 ASSISTA AO DOCUMENTÁRIO COMPLETO VINCULADO:
👉 https://youtu.be/X_7p8ubbmWc

#Theranos #ElizabethHolmes #Shorts #CodiceCorporativo #FraudeCorporativa #ValeDoSilicio #HistoriaDosNegocios #TrueCrime
""",
        "tags": [
            "Theranos", "Elizabeth Holmes", "A Queda da Theranos", "Vale do Silicio",
            "Shorts", "Codice Corporativo", "Fraude Corporativa", "Historia dos Negocios", "Curiosidades"
        ],
    },
]


def main():
    yt = YouTubeUploader()
    yt.authenticate()
    ch = yt.get_channel_info()
    print(f"📺 Canal autenticado: {ch['title']} ({ch['id']})\n")
    if ch["id"] != "UCh0XXlS1_w84DDPtSw47ctQ":
        raise RuntimeError(f"Canal incorreto autenticado: {ch}")

    drive_links_file = BASE_DIR / "producao" / "LINKS_SHORTS_ANCORA_EP01_03.json"
    drive_links = json.loads(drive_links_file.read_text(encoding="utf-8")) if drive_links_file.exists() else {}

    out_results = {}
    for item in UPLOADS:
        fpath: Path = item["file"]
        if not fpath.exists():
            raise FileNotFoundError(f"Short não encontrado: {fpath}")

        res = yt.upload_video(
            file_path=fpath,
            title=item["title"],
            description=item["description"],
            tags=item["tags"],
            category_id="27",
            privacy_status=item["privacy_status"],
            publish_at=item["publish_at"],
        )
        ep = item["ep"]
        out_results[ep] = {
            "label": item["label"],
            "videoId": res["video_id"],
            "url": res["url"],
            "studioUrl": res["studio_url"],
            "fullVideoUrl": item["full_video_url"],
            "privacyStatus": item["privacy_status"],
            "publishAt": item["publish_at"],
            "scheduledBrt": item["scheduled_brt"],
            "title": item["title"],
            "driveLink": drive_links.get(ep, {}).get("video_link", ""),
            "driveFolder": drive_links.get(ep, {}).get("shorts_folder_link", ""),
        }

    out_json = BASE_DIR / "producao" / "YOUTUBE_SHORTS_ANCORA_EP01_03.json"
    out_json.write_text(json.dumps(out_results, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\n✓ Todos os metadados salvos em {out_json}")


if __name__ == "__main__":
    main()
