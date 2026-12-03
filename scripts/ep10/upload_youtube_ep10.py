"""
Upload Oficial e Agendamento no YouTube · Episódio 10
A Dinastia Gucci: Luxo, Paranoia e Sangue · Códice Corporativo
"""

import json
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR))

from tools.youtube_uploader import YouTubeUploader

VIDEO_FILE = BASE_DIR / "producao" / "ep10" / "A_Dinastia_Gucci_Master_1080p.mp4"
if not VIDEO_FILE.exists():
    VIDEO_FILE = BASE_DIR / "episodios" / "ep10_a_dinastia_gucci" / "video" / "A_Dinastia_Gucci_Master_1080p.mp4"

THUMB_FILE = BASE_DIR / "episodios" / "ep10_a_dinastia_gucci" / "thumbnails" / "thumbnail_ep10_youtube.jpg"
if not THUMB_FILE.exists():
    THUMB_FILE = BASE_DIR / "producao" / "ep10" / "thumbnail_ep10_youtube.jpg"

TITLE = "A DINASTIA DE SANGUE: Como a Família Gucci Se Destruiu Por Dentro Até 4 Tiros em Milão"

DESCRIPTION = """Em 27 de março de 1995, às 8h30 da manhã, o último herdeiro com o sobrenome Gucci subiu os degraus de mármore da Via Palestro, em Milão — e tombou com quatro tiros disparados à queima-ropa por um assassino de aluguel. Naquela mesma manhã, sua ex-esposa Patrizia Reggiani abriu seu diário dourado da Cartier e escreveu uma única palavra em grego: "PARADEISOS". Paraíso.

Mas a tragédia não começou em Milão. Ela foi forjada décadas antes por Guccio Gucci, um ex-lavador de pratos do Hotel Savoy em Londres que ensinou os próprios filhos a se odiarem para torná-los predadores no comércio.

De brigas sangrentas na sala do conselho e escutas clandestinas entregues ao fisco americano — que mandaram Aldo Gucci, aos 81 anos, para a prisão — até a venda forçada que expulsou toda a família da própria empresa, esta é a autópsia forense completa de como a dinastia mais luxuosa do mundo se destruiu por dentro.

📌 CAPÍTULOS DO DOSSIÊ:
00:00 - ATO I: O Couro e a Forja (1897 — 1953)
01:42 - ATO II: O Império da 5ª Avenida (1953 — 1980)
03:30 - ATO III: O Filho que Traiu o Pai (1980 — 1986)
05:08 - ATO IV: O Último Golpe de Maurizio (1986 — 1993)
06:46 - ATO V: Quatro Tiros na Via Palestro (1994 — 1998)
08:27 - O Veredito Editorial & Chamada para Ação

🎬 ASSISTA A SEGUIR NO CÓDICE CORPORATIVO:
• A Morte da Kodak: A Invenção Proibida no Laboratório 👉 https://youtu.be/xjJcZP_Z-bk
• Sony vs. Nintendo: A Traição de 1991 que Criou o PlayStation 👉 https://youtu.be/L-gUXwWSZmg
• EA vs. Take-Two: A Recusa de 2 Bilhões que Salvou o GTA 👉 https://youtu.be/T0S88Pl_AvE
• A Espiã que Derrubou a Nvidia: A Armadilha Chinesa de 3 Trilhões 👉 https://youtu.be/eCY7bcGsqLs
• Netflix vs. Blockbuster: A Recusa de 50 Milhões que Mudou o Cinema 👉 https://youtu.be/8VmpIy0EtJw
• O Hack do Século: Como um Garoto de 17 Anos Roubou o GTA 6 👉 https://youtu.be/JtWNKdP6r-Y
• A Queda da Theranos: A Farsa Bilionária de Elizabeth Holmes 👉 https://youtu.be/X_7p8ubbmWc
• Ferrari vs. Lamborghini: A Vingança do Fabricante de Tratores 👉 https://youtu.be/_wVlHkXsp3g
• Adidas vs. Puma: O Ódio Entre 2 Irmãos que Criou um Império 👉 https://youtu.be/_QXRHMA6U5I

📢 PARTICIPE DO CONSELHO EDITORIAL:
👍 Deixe o seu like se este dossiê revelou novos bastidores sobre a ascensão e queda da família Gucci.
💬 Comente abaixo o que você achou: a maldição do patriarca Guccio ou a ambição cega dos herdeiros selou o destino da dinastia?
🔔 Inscreva-se no Códice Corporativo e ative as notificações para acompanhar os próximos dossiês semanais do poder.

#Gucci #ADinastiaGucci #PatriziaReggiani #MaurizioGucci #CodiceCorporativo #Documentario #HistoriaDosNegocios #Luxo #TrueCrime #Milao
"""

TAGS = [
    "Gucci", "A Dinastia Gucci", "Casa Gucci", "Maurizio Gucci",
    "Patrizia Reggiani", "Guccio Gucci", "Aldo Gucci", "Paolo Gucci",
    "Rodolfo Gucci", "Tom Ford Gucci", "Paradeisos", "Viuva Negra",
    "Via Palestro Milao", "Historia dos Negocios", "Codice Corporativo",
    "Documentario de Negocios", "Marcas de Luxo", "Impero do Luxo",
    "Investcorp", "Traicao Familiar"
]

# Agendamento oficial: 27/11/2026 (Sexta-feira) às 18:00 BRT (21:00 UTC)
PUBLISH_AT = "2026-11-27T21:00:00Z"


def main():
    print("=======================================================")
    print("🚀 INICIANDO UPLOAD DO EPISÓDIO 10 NO YOUTUBE STUDIO")
    print("📌 A Dinastia Gucci: Luxo, Paranoia e Sangue")
    print("=======================================================")
    uploader = YouTubeUploader()
    uploader.authenticate()

    res = uploader.upload_video(
        file_path=VIDEO_FILE,
        title=TITLE,
        description=DESCRIPTION,
        tags=TAGS,
        category_id="27",  # Educação
        privacy_status="private",
        thumbnail_path=THUMB_FILE,
        publish_at=PUBLISH_AT,
    )
    vid_id = res["video_id"]
    v_url = res["url"]
    s_url = res["studio_url"]

    print("\n=======================================================")
    print("🎉 EPISÓDIO 10 AGENDADO NO YOUTUBE COM SUCESSO!")
    print(f"ID do Vídeo: {vid_id}")
    print(f"Link do Vídeo: {v_url}")
    print(f"Painel Studio: {s_url}")
    print(f"Data Agendada: 27/11/2026 às 18:00 BRT ({PUBLISH_AT})")
    print("=======================================================")

    out_payload = {
        "video_id": vid_id,
        "video_url": v_url,
        "studio_url": s_url,
        "publish_at": PUBLISH_AT,
        "scheduled_brt": "27/11/2026 às 18:00 BRT",
        "title": TITLE,
        "thumbnail": str(THUMB_FILE),
    }
    for out_json in [
        BASE_DIR / "producao" / "ep10" / "youtube_upload_ep10.json",
        BASE_DIR / "episodios" / "ep10_a_dinastia_gucci" / "youtube_upload_ep10.json",
    ]:
        out_json.parent.mkdir(parents=True, exist_ok=True)
        out_json.write_text(json.dumps(out_payload, indent=2, ensure_ascii=False), encoding="utf-8")
    print("✓ Metadados de agendamento salvos em youtube_upload_ep10.json")


if __name__ == "__main__":
    main()
