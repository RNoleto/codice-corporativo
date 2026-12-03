"""
Upload Oficial e Agendamento no YouTube · Episódio 08
Sony vs. Nintendo · Códice Corporativo
"""

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR))

from tools.youtube_uploader import YouTubeUploader
VIDEO_FILE = BASE_DIR / "producao" / "ep08" / "video" / "A_Traicao_Que_Criou_o_PlayStation_Master_1080p.mp4"
THUMB_FILE = BASE_DIR / "thumbnail_ep08_youtube.jpg"

if not VIDEO_FILE.exists():
    VIDEO_FILE = BASE_DIR / "A_Traicao_Que_Criou_o_PlayStation_Master_1080p.mp4"

TITLE = "A TRAIÇÃO DE 1991: Como a Humilhação Pública da Nintendo Criou o PlayStation"

DESCRIPTION = """Em 2 de junho de 1991, na feira CES de Chicago, a Nintendo cometeu a maior burrice corporativa da história: humilhou publicamente sua parceira Sony diante da imprensa mundial, rompendo um contrato secreto para anunciar uma aliança com a rival Philips. 

Mal sabia Hiroshi Yamauchi que, ao tentar sabotar a parceira, estava selando o destino do seu próprio império e criando o monstro que iria devorá-lo. Esta é a investigação forense completa dos bastidores que transformaram a vingança do engenheiro Ken Kutaragi e do CEO Norio Ohga na criação do PlayStation — o primeiro console da história a vender mais de 100 milhões de unidades.

📌 CAPÍTULOS DO DOSSIÊ:
00:00 - ATO I: O Pacto Secreto & A Ilusão do CD (1988 — 1990)
01:05 - O Chip Acústico SPC700 & A Aliança Tóquio-Quioto
02:10 - ATO II: A Humilhação Pública de Chicago (Junho de 1991)
03:15 - A Cláusula Fatal do Contrato & A Traição da Philips na CES
04:20 - ATO III: A Sala de Guerra em Tóquio (1992 — 1993)
05:10 - A Fúria de Kutaragi & A Ordem de Guerra de Norio Ohga
06:05 - ATO IV: A Guerra dos Cartuchos vs. O Poder do CD (1994 — 1996)
06:55 - A Deserção de Final Fantasy VII & O Tiro de US$ 299 na E3
07:45 - ATO V: O Império de 100 Milhões & A Lição do Códice
08:30 - Veredito Editorial & Tela Final

🎬 ASSISTA A SEGUIR NO CÓDICE CORPORATIVO:
• Ferrari vs. Lamborghini: A Vingança do Fabricante de Tratores 👉 https://youtu.be/_wVlHkXsp3g
• O Hack do Século: Como um Garoto de 17 Anos Roubou o GTA 6 👉 https://youtu.be/JtWNKdP6r-Y
• Adidas vs. Puma: O Ódio Entre 2 Irmãos que Criou um Império 👉 https://youtu.be/_QXRHMA6U5I
• A Queda da Theranos: A Farsa Bilionária de Elizabeth Holmes 👉 https://youtu.be/X_7p8ubbmWc
• Netflix vs. Blockbuster: A Recusa de 50 Milhões que Mudou o Cinema 👉 https://youtu.be/8VmpIy0EtJw
• A Espiã que Derrubou a Nvidia: A Armadilha de 3 Trilhões 👉 https://youtu.be/eCY7bcGsqLs
• EA vs. Take-Two: A Recusa de 2 Bilhões que Salvou o GTA 👉 https://youtu.be/T0S88Pl_AvE

📢 PARTICIPE DO CONSELHO EDITORIAL:
👍 Curta este vídeo se a investigação revelou fatos que você não conhecia.
💬 Comente abaixo o que você achou: a soberba de Yamauchi foi o maior erro dos games?
🔔 Inscreva-se no Códice Corporativo e ative as notificações para os próximos dossiês semanais.

#Sony #Nintendo #PlayStation #SuperNintendo #CodiceCorporativo #Documentario #HistoriaDosNegocios #Games
"""

TAGS = [
    "Sony vs Nintendo", "PlayStation", "Super Nintendo", "Ken Kutaragi",
    "Hiroshi Yamauchi", "Norio Ohga", "Nintendo PlayStation", "E3 1995 299",
    "Final Fantasy VII", "Historia dos Videogames", "Guerra dos Consoles",
    "Codice Corporativo", "Documentario de Negocios", "Curioso Mercado",
    "Empreendedorismo", "Estrategia Empresarial", "Ridge Racer", "Snes CD-ROM"
]

# Agendamento oficial: 27/11/2026 (Sexta-feira) às 19:00 BRT (22:00 UTC)
PUBLISH_AT = "2026-11-27T22:00:00Z"

def main():
    print("=======================================================")
    print("🚀 INICIANDO UPLOAD DO EPISÓDIO 08 NO YOUTUBE STUDIO")
    print("=======================================================")
    uploader = YouTubeUploader()
    uploader.authenticate()
    
    vid_id, v_url, s_url = uploader.upload_video(
        file_path=VIDEO_FILE,
        title=TITLE,
        description=DESCRIPTION,
        tags=TAGS,
        category_id="27", # Educação
        privacy_status="private",
        thumbnail_path=THUMB_FILE,
        publish_at=PUBLISH_AT
    )
    
    print("\n=======================================================")
    print(f"🎉 EPISÓDIO 08 AGENDADO NO YOUTUBE COM SUCESSO!")
    print(f"ID do Vídeo: {vid_id}")
    print(f"Link do Vídeo: {v_url}")
    print(f"Painel Studio: {s_url}")
    print(f"Data Agendada: 27/11/2026 às 19:00 BRT ({PUBLISH_AT})")
    print("=======================================================")

if __name__ == "__main__":
    main()
