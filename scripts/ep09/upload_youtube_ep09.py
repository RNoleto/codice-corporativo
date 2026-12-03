"""
Upload Oficial e Agendamento no YouTube · Episódio 09
A Morte da Kodak: A Invenção Proibida no Laboratório · Códice Corporativo
"""

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR))

from tools.youtube_uploader import YouTubeUploader

VIDEO_FILE = BASE_DIR / "producao" / "ep09" / "A_Morte_da_Kodak_Master_1080p.mp4"
if not VIDEO_FILE.exists():
    VIDEO_FILE = BASE_DIR / "A_Morte_da_Kodak_Master_1080p.mp4"

THUMB_FILE = BASE_DIR / "producao" / "ep09" / "thumbnail_ep09_youtube.jpg"
if not THUMB_FILE.exists():
    THUMB_FILE = BASE_DIR / "thumbnail_ep09_youtube.jpg"

TITLE = "A AUDÁCIA DO MEDO: Como a Kodak Inventou a Câmera Digital e a Escondeu Para Não Matar o Filme"

DESCRIPTION = """Em dezembro de 1975, nos laboratórios secretos da Kodak em Rochester, um jovem engenheiro de 24 anos chamado Steven Sasson construiu algo que parecia ficção científica: um dispositivo mecânico de 3,6 kg, equipado com uma lente Super 8 e uma fita cassete, capaz de capturar luz e gravá-la em código binário sem uma única gota de filme químico. Era a primeira câmera digital do planeta Terra.

Quando Sasson apresentou sua invenção para a diretoria executiva, a resposta dos homens de terno selou a maior sentença de morte da história corporativa: "Isso é fofo, Steve... mas não conte para ninguém." 

A Kodak controlava 90% do mercado de filmes dos Estados Unidos e registrava margens de lucro brutais de 80%. Para proteger essa mina de ouro, a cúpula trancou a câmera no cofre, gastou bilhões adiando o inevitável e assistiu a Sony, a Canon e, finalmente, o iPhone de Steve Jobs destruírem um monopólio centenário em menos de uma década. Esta é a autópsia forense do colapso da Eastman Kodak.

📌 CAPÍTULOS DO DOSSIÊ:
00:00 - ATO I: O Império da Prata & A Máquina de Dinheiro
01:10 - ATO II: A Invenção Proibida no Laboratório (1975)
02:38 - ATO III: A Sala do Conselho & A Sentença do Cofre
04:06 - ATO IV: A Ilusão dos Lucros & A Queda Inevitável
05:30 - ATO V: A Falência do Capítulo 11 & A Lição Suprema
06:35 - O Veredito Editorial & Chamada para Ação

🎬 ASSISTA A SEGUIR NO CÓDICE CORPORATIVO:
• Ferrari vs. Lamborghini: A Vingança do Fabricante de Tratores 👉 https://youtu.be/_wVlHkXsp3g
• O Hack do Século: Como um Garoto de 17 Anos Roubou o GTA 6 👉 https://youtu.be/JtWNKdP6r-Y
• Adidas vs. Puma: O Ódio Entre 2 Irmãos que Criou um Império 👉 https://youtu.be/_QXRHMA6U5I
• A Queda da Theranos: A Farsa Bilionária de Elizabeth Holmes 👉 https://youtu.be/X_7p8ubbmWc
• Netflix vs. Blockbuster: A Recusa de 50 Milhões que Mudou o Cinema 👉 https://youtu.be/8VmpIy0EtJw
• A EspiÃ que Derrubou a Nvidia: A Armadilha Chinesa de 3 Trilhões 👉 https://youtu.be/eCY7bcGsqLs
• EA vs. Take-Two: A Recusa de 2 Bilhões que Salvou o GTA 👉 https://youtu.be/T0S88Pl_AvE
• Sony vs. Nintendo: A Traição de 1991 que Criou o PlayStation 👉 https://youtu.be/L-gUXwWSZmg

📢 PARTICIPE DO CONSELHO EDITORIAL:
👍 Deixe o seu like se esta investigação revelou novos bastidores sobre a soberba corporativa.
💬 Comente abaixo o que você achou: a Kodak tinha como sobreviver ou o medo da inovação era insuperável?
🔔 Inscreva-se no Códice Corporativo e ative o sininho para acompanhar os próximos dossiês semanais do poder.

#Kodak #AMorteDaKodak #SteveSasson #CameraDigital #CodiceCorporativo #Documentario #HistoriaDosNegocios #Inovacao #WallStreet #DilemaDoInovador
"""

TAGS = [
    "Kodak", "A Morte da Kodak", "Steve Sasson", "Primeira Camera Digital",
    "Falencia Kodak", "Eastman Kodak", "Historia dos Negocios", "Caso Kodak",
    "Curioso Mercado", "Codice Corporativo", "Documentario de Negocios",
    "Steve Jobs iPhone", "Inovacao Disruptiva", "Dilema do Inovador",
    "Estrategia Empresarial", "Wall Street", "Empreendedorismo", "Capitulo 11"
]

# Agendamento oficial: 02/12/2026 (Quarta-feira) às 19:00 BRT (22:00 UTC)
PUBLISH_AT = "2026-12-02T22:00:00Z"

def main():
    print("=======================================================")
    print("🚀 INICIANDO UPLOAD DO EPISÓDIO 09 NO YOUTUBE STUDIO")
    print("📌 A Morte da Kodak: A Invenção Proibida no Laboratório")
    print("=======================================================")
    uploader = YouTubeUploader()
    uploader.authenticate()
    
    res = uploader.upload_video(
        file_path=VIDEO_FILE,
        title=TITLE,
        description=DESCRIPTION,
        tags=TAGS,
        category_id="27", # Educação
        privacy_status="private",
        thumbnail_path=THUMB_FILE,
        publish_at=PUBLISH_AT
    )
    vid_id = res["video_id"]
    v_url = res["url"]
    s_url = res["studio_url"]
    
    print("\n=======================================================")
    print("🎉 EPISÓDIO 09 AGENDADO NO YOUTUBE COM SUCESSO!")
    print(f"ID do Vídeo: {vid_id}")
    print(f"Link do Vídeo: {v_url}")
    print(f"Painel Studio: {s_url}")
    print(f"Data Agendada: 02/12/2026 às 19:00 BRT ({PUBLISH_AT})")
    print("=======================================================")
    
    # Salva registro local para controle
    out_json = BASE_DIR / "producao" / "ep09" / "youtube_upload_ep09.json"
    import json
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump({
            "video_id": vid_id,
            "video_url": v_url,
            "studio_url": s_url,
            "publish_at": PUBLISH_AT,
            "scheduled_brt": "02/12/2026 às 19:00 BRT",
            "title": TITLE,
            "thumbnail": str(THUMB_FILE)
        }, f, indent=2, ensure_ascii=False)
    print(f"✓ Metadados de agendamento salvos em {out_json.name}")

if __name__ == "__main__":
    main()
