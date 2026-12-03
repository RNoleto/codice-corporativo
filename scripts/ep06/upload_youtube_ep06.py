"""
Upload & Agendamento do Episódio 06 no YouTube · Códice Corporativo
Episódio 06: A Espiã que Derrubou a Nvidia: Como o Homem de 3 Trilhões de Dólares Caiu em Uma Armadilha Chinesa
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
    print("🚀 INICIANDO UPLOAD E AGENDAMENTO MASTER NO YOUTUBE (EP 06)")
    print("=======================================================")
    
    uploader = YouTubeUploader()
    uploader.authenticate()
    
    info = uploader.get_channel_info()
    print(f"🎬 Canal Conectado: {info['title']} ({info['custom_url']}) · ID: {info['id']}")
    
    video_path = BASE_DIR / "A_Espia_Que_Derrubou_a_Nvidia_Master_1080p.mp4"
    if not video_path.exists():
        video_path = BASE_DIR / "producao" / "ep06" / "A_Espia_Que_Derrubou_a_Nvidia_Master_1080p.mp4"
        
    thumbnail_path = BASE_DIR / "thumbnail_ep06_youtube.jpg"
    if not thumbnail_path.exists():
        thumbnail_path = BASE_DIR / "producao" / "ep06" / "thumbnails" / "thumb_opcao1_a_espia_que_derrubou_a_nvidia.jpg"
        
    title = "A ESPIÃ QUE DERRUBOU A NVIDIA: Como o Homem de 3 Trilhões Caiu em Uma Armadilha Chinesa"
    
    description = (
        "No auge absoluto da revolução da inteligência artificial, Jensen Huang levou a Nvidia a uma valorização histórica "
        "de 3 trilhões de dólares. Ele era o homem mais poderoso do Vale do Silício, o fornecedor exclusivo dos chips que "
        "alimentam o futuro do planeta. Mas nos bastidores do poder global, uma operação secreta de contraespionagem estava em andamento.\n\n"
        "Através de uma rede opaca em Cingapura e de um relacionamento íntimo e sigiloso com a executiva Alice Huang, bilhões de dólares "
        "em superprocessadores H100 e Blackwell sob embargo tecnológico foram desviados diretamente para os laboratórios militares de Pequim.\n\n"
        "Quando o FBI e o Departamento de Justiça fecharam o cerco e o The New York Times publicou a denúncia, o império tremeu. "
        "Esta é a história investigativa completa de como a maior potência dos semicondutores caiu na mais sofisticada armadilha de mel "
        "da era da IA, culminando na renúncia histórica de um líder após 33 anos no comando.\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "⏱️ CAPÍTULOS & LINHA DO TEMPO:\n"
        "00:00 — O Imperador de 3 Trilhões & O Auge Absoluto da Nvidia\n"
        "02:25 — A Conexão de Cingapura & A Fachada da Megaspeed\n"
        "04:50 — A Armadilha de Mel & O Contrabando Clandestino Para Pequim\n"
        "07:15 — O Cerco do FBI & O Bombardeio do The New York Times\n"
        "09:30 — A Queda Histórica de Jensen Huang & A Lição do Códice\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "📢 PARTICIPE DA COMUNIDADE CÓDICE:\n"
        "👍 Deixe o seu like se este dossiê revelou novos fatos e bastidores para você.\n"
        "💬 Comente abaixo dizendo o que achou: até onde a geopolítica e as fraquezas humanas podem derrubar gigantes de trilhões?\n"
        "🔔 Inscreva-se no Códice Corporativo e ative o sininho para acompanhar as investigações semanais!\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "📌 SOBRE O CÓDICE CORPORATIVO:\n"
        "Dossiês cinematográficos e investigações profundas sobre os maiores impérios, escândalos, guerras comerciais e bastidores corporativos do mundo.\n\n"
        "#Nvidia #JensenHuang #InteligenciaArtificial #Espionagem #Semicondutores #H100 #WallStreet #CodiceCorporativo #Documentario #Curiosidades"
    )
    
    tags = [
        "Nvidia", "Jensen Huang", "Alice Huang", "H100", "Blackwell", "Inteligencia Artificial",
        "Espionagem Chinesa", "Honeytrap", "Megaspeed", "Semicondutores", "Guerra Fria Tecnologica",
        "Vale do Silicio", "Wall Street", "FBI", "DOJ", "The New York Times", "Codice Corporativo",
        "Documentario", "Historia dos Negocios", "Curiosidades Mercado"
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
    
    # Salva dados do upload
    upload_info_path = BASE_DIR / "producao" / "ep06" / "youtube_upload_ep06.json"
    upload_info = {
        "video_id": res["video_id"],
        "url": res["url"],
        "studio_url": res["studio_url"],
        "publish_at": publish_at,
        "title": title
    }
    with open(upload_info_path, "w", encoding="utf-8") as f:
        json.dump(upload_info, f, indent=2, ensure_ascii=False)
        
    print("\n🎉 Episódio 06 agendado no YouTube com sucesso absoluto!")
    print(f"🔗 Link do Vídeo: {res['url']}")
    print(f"⚙️ YouTube Studio: {res['studio_url']}")
    return res

if __name__ == "__main__":
    main()
