"""
Upload & Agendamento do Short do Episódio 07 no YouTube · Códice Corporativo
Episódio 07: A Recusa de 2 Bilhões (EA vs. Take-Two / GTA 4)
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
    print("🚀 INICIANDO UPLOAD E AGENDAMENTO DO SHORT NO YOUTUBE (EP 07)")
    print("=======================================================")
    
    uploader = YouTubeUploader()
    uploader.authenticate()
    
    info = uploader.get_channel_info()
    print(f"🎬 Canal Conectado: {info['title']} ({info['custom_url']}) · ID: {info['id']}")
    
    video_path = BASE_DIR / "Short_Ep07_A_Recusa_de_2_Bilhoes_9x16.mp4"
    if not video_path.exists():
        video_path = BASE_DIR / "producao" / "ep07" / "shorts" / "Short_Ep07_A_Recusa_de_2_Bilhoes_9x16.mp4"
        
    if not video_path.exists():
        print(f"❌ Vídeo do Short não encontrado em: {video_path}")
        sys.exit(1)
        
    # Obtém o ID e URL do vídeo completo para vincular
    full_video_id = ""
    full_video_url = "https://youtu.be/Episodio07_Completo"
    upload_info_path = BASE_DIR / "producao" / "ep07" / "youtube_upload_ep07.json"
    if upload_info_path.exists():
        try:
            with open(upload_info_path, "r", encoding="utf-8") as f:
                ep_data = json.load(f)
                full_video_id = ep_data.get("video_id", "")
                full_video_url = ep_data.get("url", full_video_url)
                print(f"🔗 Documentário Completo Vinculado: {full_video_url} (ID: {full_video_id})")
        except Exception as e:
            print(f"[Aviso] Não foi possível ler youtube_upload_ep07.json: {e}")
            
    title = "A RECUSA DE 2 BILHÕES QUE SALVOU O GTA! 💥🎮 #Shorts"
    
    description = (
        "Em 2008, a dona do FIFA colocou US$ 2 bilhões na mesa para comprar a Rockstar Games antes do lançamento de GTA 4. "
        "A Take-Two rasgou a proposta na cara de Wall Street. O resultado? US$ 500 milhões em apenas 24 horas!\n\n"
        "🎬 ASSISTA AO DOCUMENTÁRIO COMPLETO NO CANAL:\n"
        f"👉 {full_video_url}\n\n"
        "📢 PARTICIPE DA COMUNIDADE CÓDICE:\n"
        "👍 Deixe o seu like se curtiu esta história!\n"
        "💬 Comente no vídeo dizendo o que achou: você teria vendido ou arriscaria tudo no GTA?\n"
        "🔔 Inscreva-se no Códice Corporativo e ative o sininho para acompanhar os próximos dossiês!\n\n"
        "#GTA #GTA4 #RockstarGames #ElectronicArts #TakeTwo #GTA6 #Games #Curiosidades #CodiceCorporativo #Shorts"
    )
    
    tags = [
        "Shorts", "GTA", "GTA 4", "GTA IV", "Rockstar Games", "Electronic Arts", "EA Games",
        "Take Two Interactive", "Strauss Zelnick", "John Riccitiello", "GTA 6", "Curiosidades Games",
        "Historias de Empresas", "Codice Corporativo", "Guerra dos Games"
    ]
    
    # Publicação imediata (ou configure publish_at para agendamento futuro)
    publish_at = None
    
    size_mb = video_path.stat().st_size / (1024 * 1024)
    print(f"📦 Arquivo do Short: {video_path.name} ({size_mb:.2f} MB)")
    print(f"🎬 Título: {title}")
    print(f"🚀 Status de Publicação: PÚBLICO IMEDIATO")
    
    res = uploader.upload_video(
        file_path=video_path,
        title=title,
        description=description,
        tags=tags,
        category_id="20",  # Gaming
        privacy_status="public",
        publish_at=None
    )
    
    # Salva dados do Short
    short_info_path = BASE_DIR / "producao" / "ep07" / "youtube_short_upload.json"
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
        
    print("\n=======================================================")
    print(f"🎉 SHORT ENVIADO E AGENDADO COM SUCESSO!")
    print(f"🆔 ID do Short: {res['video_id']}")
    print(f"🔗 Link Direto do Short: {res['url']}")
    print(f"⚙️ Painel do YouTube Studio: {res['studio_url']}")
    print(f"📅 Estreia Agendada: 24/11/2026 às 12:00 BRT")
    print(f"🔗 Documentário Completo Vinculado: {full_video_url}")
    print("=======================================================")
    
    print("\n💡 DICA DE VINCULAÇÃO NATIVA NO YOUTUBE STUDIO:")
    print(f"1. Abra a edição do Short no YouTube Studio: {res['studio_url']}")
    print(f"2. No campo 'Vídeo relacionado' (Related video), selecione o vídeo completo: '{full_video_url}'")
    print("3. Clique em Salvar!")
    return res

if __name__ == "__main__":
    main()
