"""
Upload & Agendamento do Episódio 07 no YouTube · Códice Corporativo
Episódio 07: A Recusa de 2 Bilhões (EA vs. Take-Two / GTA 4)
Canal Oficial @codicecorporativo
"""

import os
import sys
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR / "tools"))
from youtube_uploader import YouTubeUploader

def main():
    print("=======================================================")
    print("🚀 INICIANDO UPLOAD E AGENDAMENTO MASTER NO YOUTUBE (EP 07)")
    print("=======================================================")
    
    uploader = YouTubeUploader()
    uploader.authenticate()
    
    info = uploader.get_channel_info()
    print(f"🎬 Canal Conectado: {info['title']} ({info['custom_url']}) · ID: {info['id']}")
    
    video_path = BASE_DIR / "A_Recusa_de_2_Bilhoes_Master_1080p.mp4"
    if not video_path.exists():
        video_path = BASE_DIR / "producao" / "ep07" / "A_Recusa_de_2_Bilhoes_Master_1080p.mp4"
        
    thumbnail_path = BASE_DIR / "thumbnail_ep07_youtube.jpg"
    if not thumbnail_path.exists():
        thumbnail_path = BASE_DIR / "producao" / "ep07" / "thumbnails" / "thumb_gta4_ea_opcao3_nunca_venda.jpg"
        
    title = "A RECUSA DE 2 BILHÕES: Como a Dona do GTA Humilhou a EA e Criou um Império de 30 Bilhões"
    
    description = (
        "Em fevereiro de 2008, a Electronic Arts lançou a mais agressiva e predatória oferta de aquisição hostil "
        "da história da indústria do entretenimento: dois bilhões de dólares em dinheiro vivo para comprar a Take-Two Interactive "
        "e assumir o controle total da Rockstar Games, poucas semanas antes do lançamento de Grand Theft Auto IV.\n\n"
        "Com as ações da Take-Two em queda livre e Wall Street pressionando por uma capitulação imediata, o presidente Strauss Zelnick "
        "e os irmãos Sam e Dan Houser tomaram uma das decisões mais arriscadas dos negócios modernos: rasgaram a proposta da EA, "
        "rejeitaram os dois bilhões de dólares e apostaram a própria sobrevivência no lançamento de GTA 4.\n\n"
        "O resultado? Em apenas 24 horas, Grand Theft Auto IV faturou US$ 500 milhões, quebrou o recorde mundial do Guinness Book "
        "e humilhou a Electronic Arts perante o mercado financeiro global. Aquela recusa histórica transformou uma empresa à beira da falência "
        "em um império bilionário que hoje ultrapassa trinta bilhões de dólares.\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "⏱️ CAPÍTULOS & LINHA DO TEMPO:\n"
        "00:00 — O Cerco Predatório & A Oferta Hostil de US$ 2 Bilhões\n"
        "01:04 — A Máquina de Caos da Rockstar & O Rolo Compressor da EA\n"
        "02:17 — A Guerra dos 180 Dias & O Blefe de Wall Street\n"
        "03:43 — A Retirada Humilhante & A Investigação Antitruste\n"
        "04:51 — O Império de 30 Bilhões & O Veredito Histórico\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "📢 PARTICIPE DA COMUNIDADE CÓDICE:\n"
        "👍 Deixe o seu like se esta investigação revelou novos bastidores para você.\n"
        "💬 Comente abaixo dizendo o que achou: você teria aceitado os 2 bilhões ou arriscaria tudo como Strauss Zelnick?\n"
        "🔔 Inscreva-se no Códice Corporativo e ative as notificações para acompanhar os próximos dossiês semanais!\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "📌 SOBRE O CÓDICE CORPORATIVO:\n"
        "Dossiês de investigação cinematográfica sobre os maiores impérios, quedas, guerras comerciais e escândalos corporativos da história mundial.\n\n"
        "#GTA #GTA4 #RockstarGames #ElectronicArts #TakeTwo #GTA6 #Documentario #Curiosidades #HistoriasDeEmpresas #WallStreet #CodiceCorporativo"
    )
    
    tags = [
        "GTA", "GTA 4", "GTA IV", "Rockstar Games", "Electronic Arts", "EA Games", "Take Two Interactive",
        "Strauss Zelnick", "John Riccitiello", "GTA 6", "Grand Theft Auto", "Sam Houser", "Dan Houser",
        "Documentario Games", "Guerra das Empresas", "Codice Corporativo", "Historia dos Negocios",
        "Wall Street", "FTC", "Aquisicao Hostil", "Curiosidades Games"
    ]
    
    # Agendamento oficial: Segunda-feira, 23/11/2026 às 18:00 BRT (21:00 UTC)
    publish_at = "2026-11-23T21:00:00.000Z"
    print(f"📅 Horário de Estreia Agendada: Segunda-feira, 23/11/2026 às 18:00 BRT (UTC: {publish_at})")
    print(f"🖼️ Thumbnail Oficial: {thumbnail_path.name}")
    print(f"📦 Arquivo de Vídeo: {video_path.name} ({video_path.stat().st_size / (1024*1024):.2f} MB)")
    
    res = uploader.upload_video(
        file_path=video_path,
        title=title,
        description=description,
        tags=tags,
        category_id="27",  # Educação / Documentários
        privacy_status="private",
        thumbnail_path=thumbnail_path,
        publish_at=publish_at
    )
    
    # Salva dados do upload para vincular ao Short
    upload_info_path = BASE_DIR / "producao" / "ep07" / "youtube_upload_ep07.json"
    upload_info = {
        "video_id": res["video_id"],
        "url": res["url"],
        "studio_url": res["studio_url"],
        "publish_at": publish_at,
        "title": title
    }
    with open(upload_info_path, "w", encoding="utf-8") as f:
        json.dump(upload_info, f, indent=2, ensure_ascii=False)
        
    print("\n=======================================================")
    print(f"🎉 EPISÓDIO 07 ENVIADO E AGENDADO COM SUCESSO!")
    print(f"🆔 ID do Vídeo: {res['video_id']}")
    print(f"🔗 Link Direto: {res['url']}")
    print(f"⚙️ Painel do YouTube Studio: {res['studio_url']}")
    print(f"📅 Estreia Agendada: 23/11/2026 às 18:00 BRT")
    print(f"📁 Metadados salvos em: {upload_info_path}")
    print("=======================================================")
    return res

if __name__ == "__main__":
    main()
