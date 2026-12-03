"""
Upload & Agendamento do Short do Episódio 06 no YouTube · Códice Corporativo
Episódio 06: A Espiã que Derrubou a Nvidia (A Queda de Jensen Huang)
Canal Oficial @codicecorporativo
Vinculação com o Documentário Completo de Longa Duração
"""

import sys
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR / "tools"))
from youtube_uploader import YouTubeUploader

def main():
    print("=======================================================")
    print("🚀 INICIANDO UPLOAD E AGENDAMENTO DO SHORT NO YOUTUBE (EP 06)")
    print("=======================================================")
    
    uploader = YouTubeUploader()
    uploader.authenticate()
    
    info = uploader.get_channel_info()
    print(f"🎬 Canal Conectado: {info['title']} ({info['custom_url']}) · ID: {info['id']}")
    
    video_path = BASE_DIR / "Short_Ep06_A_Espia_Que_Derrubou_a_Nvidia_9x16.mp4"
    if not video_path.exists():
        video_path = BASE_DIR / "producao" / "ep06" / "shorts" / "Short_Ep06_A_Espia_Que_Derrubou_a_Nvidia_9x16.mp4"
        
    if not video_path.exists():
        print(f"❌ Vídeo do Short não encontrado em: {video_path}")
        sys.exit(1)
        
    full_video_id = "eCY7bcGsqLs"
    full_video_url = f"https://youtu.be/{full_video_id}"
    upload_info_path = BASE_DIR / "producao" / "ep06" / "youtube_upload_ep06.json"
    if upload_info_path.exists():
        try:
            with open(upload_info_path, "r", encoding="utf-8") as f:
                ep_data = json.load(f)
                full_video_id = ep_data.get("video_id", full_video_id)
                full_video_url = ep_data.get("url", full_video_url)
                print(f"🔗 Documentário Completo Vinculado: {full_video_url} (ID: {full_video_id})")
        except Exception as e:
            print(f"[Aviso] Não foi possível ler youtube_upload_ep06.json: {e}")
            
    title = "A ESPIÃ QUE DERRUBOU O DONO DA NVIDIA! 💥🇨🇳 #Shorts"
    
    description = (
        "Em 2024, a Nvidia valia US$ 3 trilhões de dólares e controlava todos os chips de IA do planeta. "
        "Mas um relacionamento secreto e uma rede em Cingapura causaram a maior queda corporativa da história!\n\n"
        "🎬 ASSISTA AO DOCUMENTÁRIO COMPLETO NO CANAL:\n"
        f"👉 {full_video_url}\n\n"
        "📢 PARTICIPE DA COMUNIDADE CÓDICE:\n"
        "👍 Deixe o seu like se curtiu esta investigação!\n"
        "💬 Comente no vídeo dizendo o que achou desta história!\n"
        "🔔 Inscreva-se no Códice Corporativo e ative o sininho para acompanhar os próximos dossiês semanais!\n\n"
        "#Nvidia #JensenHuang #InteligenciaArtificial #Espionagem #Semicondutores #Curiosidades #CodiceCorporativo #Shorts"
    )
    
    tags = [
        "Shorts", "Nvidia", "Jensen Huang", "Alice Huang", "Inteligencia Artificial",
        "Espionagem Chinesa", "Honeytrap", "Semicondutores", "H100", "Vale do Silicio",
        "Wall Street", "Curiosidades Mercado", "Codice Corporativo", "Historia das Empresas"
    ]
    
    # Agendamento estratégico: Terça-feira, 24/11/2026 às 12:00 BRT (15:00 UTC)
    # (Captura o topo de funil no almoço seguinte à estreia do documentário completo)
    publish_at = "2026-11-24T15:00:00.000Z"
    
    size_mb = video_path.stat().st_size / (1024 * 1024)
    print(f"📦 Arquivo do Short: {video_path.name} ({size_mb:.2f} MB)")
    print(f"🎬 Título: {title}")
    print(f"📅 Horário de Estreia Agendada: Terça-feira, 24/11/2026 às 12:00 BRT (UTC: {publish_at})")
    
    res = uploader.upload_video(
        file_path=video_path,
        title=title,
        description=description,
        tags=tags,
        category_id="27",  # Educação / Documentários
        privacy_status="private",
        publish_at=publish_at
    )
    
    # Salva dados do Short
    short_info_path = BASE_DIR / "producao" / "ep06" / "youtube_short_upload.json"
    short_info = {
        "video_id": res["video_id"],
        "url": res["url"],
        "studio_url": res["studio_url"],
        "publish_at": publish_at,
        "title": title,
        "linked_full_video_id": full_video_id,
        "linked_full_video_url": full_video_url
    }
    with open(short_info_path, "w", encoding="utf-8") as f:
        json.dump(short_info, f, indent=2, ensure_ascii=False)
        
    print("\n🎉 Short do Episódio 06 agendado no YouTube com sucesso absoluto!")
    print(f"🔗 Link do Short: {res['url']}")
    print(f"⚙️ YouTube Studio: {res['studio_url']}")
    print(f"🔗 Vinculado ao Documentário: {full_video_url}")
    return res

if __name__ == "__main__":
    main()
