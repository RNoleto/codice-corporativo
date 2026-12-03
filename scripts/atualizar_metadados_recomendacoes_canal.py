"""
Atualização de Horários de Agendamento e Inclusão de Recomendações Cruzadas
Códice Corporativo · YouTube Data API v3
"""

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from tools.youtube_uploader import YouTubeUploader

RECOMMENDATION_BLOCK = """
🎬 ASSISTA A SEGUIR NO CÓDICE CORPORATIVO:
• Ferrari vs. Lamborghini: A Vingança do Fabricante de Tratores 👉 https://youtu.be/_wVlHkXsp3g
• O Hack do Século: Como um Garoto de 17 Anos Roubou o GTA 6 👉 https://youtu.be/JtWNKdP6r-Y
• Adidas vs. Puma: O Ódio Entre 2 Irmãos que Criou um Império 👉 https://youtu.be/_QXRHMA6U5I
• A Queda da Theranos: A Farsa Bilionária de Elizabeth Holmes 👉 https://youtu.be/X_7p8ubbmWc
• Netflix vs. Blockbuster: A Recusa de 50 Milhões que Mudou o Cinema 👉 https://youtu.be/8VmpIy0EtJw
• A Espiã que Derrubou a Nvidia: A Armadilha de 3 Trilhões 👉 https://youtu.be/eCY7bcGsqLs
• EA vs. Take-Two: A Recusa de 2 Bilhões que Salvou o GTA 👉 https://youtu.be/T0S88Pl_AvE
• Sony vs. Nintendo: A Traição que Criou o PlayStation 👉 https://youtu.be/L-gUXwWSZmg
"""

def update_schedules_and_descriptions():
    uploader = YouTubeUploader()
    yt = uploader.authenticate()

    # 1. Ajustar horários de estreia dos long-forms de semana para 19:00 BRT (22:00:00Z)
    schedule_updates = {
        "eCY7bcGsqLs": "2026-11-23T22:00:00Z", # Ep 06: Segunda 23/11 às 19h BRT
        "T0S88Pl_AvE": "2026-11-24T22:00:00Z", # Ep 07: Terça 24/11 às 19h BRT
    }

    print("\n⏰ 1. AJUSTANDO HORÁRIOS DE AGENDAMENTO (19:00 BRT)...")
    for vid, new_time in schedule_updates.items():
        try:
            item = yt.videos().list(id=vid, part="snippet,status").execute()["items"][0]
            status = item["status"]
            status["publishAt"] = new_time
            status["privacyStatus"] = "private"
            res = yt.videos().update(part="status", body={"id": vid, "status": status}).execute()
            print(f"✓ {vid} agendamento atualizado para: {res['status']['publishAt']}")
        except Exception as e:
            print(f"⚠️ Erro ao atualizar status de {vid}: {e}")

    # 2. Atualizar Descrições com o Bloco Oficial de Recomendações Cruzadas
    print("\n📝 2. ATUALIZANDO DESCRIÇÕES COM RECOMENDAÇÕES CRUZADAS...")
    video_ids = [
        "_QXRHMA6U5I", # Ep 01
        "_wVlHkXsp3g", # Ep 02
        "X_7p8ubbmWc", # Ep 03
        "8VmpIy0EtJw", # Ep 04
        "JtWNKdP6r-Y", # Ep 05
        "eCY7bcGsqLs", # Ep 06
        "T0S88Pl_AvE", # Ep 07
    ]

    for vid in video_ids:
        try:
            item = yt.videos().list(id=vid, part="snippet").execute()["items"][0]
            snippet = item["snippet"]
            desc = snippet.get("description", "")
            
            # Se já possui bloco de recomendação, substitui; se não possui, adiciona
            if "🎬 ASSISTA A SEGUIR NO CÓDICE CORPORATIVO:" in desc:
                # Substitui a seção
                parts = desc.split("🎬 ASSISTA A SEGUIR NO CÓDICE CORPORATIVO:")
                prefix = parts[0].strip()
                # Encontra onde termina o bloco anterior (se houver seção posterior)
                suffix = ""
                if "📢 PARTICIPE DO CONSELHO EDITORIAL:" in parts[1]:
                    suffix = "\n\n📢 PARTICIPE DO CONSELHO EDITORIAL:" + parts[1].split("📢 PARTICIPE DO CONSELHO EDITORIAL:")[1]
                elif "#" in parts[1]:
                    first_hash = parts[1].find("#")
                    suffix = "\n\n" + parts[1][first_hash:]
                new_desc = prefix + "\n\n" + RECOMMENDATION_BLOCK.strip() + suffix
            else:
                # Adiciona antes das hashtags ou ao final
                if "#" in desc:
                    first_hash = desc.find("#")
                    new_desc = desc[:first_hash].strip() + "\n\n" + RECOMMENDATION_BLOCK.strip() + "\n\n" + desc[first_hash:]
                else:
                    new_desc = desc.strip() + "\n\n" + RECOMMENDATION_BLOCK.strip()
                    
            snippet["description"] = new_desc
            yt.videos().update(part="snippet", body={"id": vid, "snippet": snippet}).execute()
            print(f"✓ Descrição de {vid} ({snippet['title'][:40]}...) atualizada com sucesso!")
        except Exception as e:
            print(f"⚠️ Erro ao atualizar descrição de {vid}: {e}")

if __name__ == "__main__":
    update_schedules_and_descriptions()
