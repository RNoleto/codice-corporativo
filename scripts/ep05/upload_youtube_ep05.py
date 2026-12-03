"""
Upload & Agendamento do Episódio 05 no YouTube · Códice Corporativo
Episódio 05: O Hack do Século: Grand Theft Auto VI (Rockstar Games)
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
    print("🚀 INICIANDO UPLOAD E AGENDAMENTO MASTER NO YOUTUBE (EP 05)")
    print("=======================================================")
    
    uploader = YouTubeUploader()
    uploader.authenticate()
    
    info = uploader.get_channel_info()
    print(f"🎬 Canal Conectado: {info['title']} ({info['custom_url']}) · ID: {info['id']}")
    
    # Remover agendamento anterior caso exista para substituir pela versão com CTA atualizada
    upload_info_path = BASE_DIR / "producao" / "ep05" / "youtube_upload.json"
    if upload_info_path.exists():
        try:
            with open(upload_info_path, "r", encoding="utf-8") as f:
                prev_data = json.load(f)
            prev_id = prev_data.get("video_id")
            if prev_id:
                print(f"🗑️ Removendo agendamento anterior no YouTube (ID: {prev_id}) para substituição pela versão com CTA...")
                uploader.service.videos().delete(id=prev_id).execute()
                print("✓ Agendamento anterior removido com sucesso!")
        except Exception as e:
            print(f"[Aviso] Falha ao remover agendamento anterior: {e}")
    
    video_path = BASE_DIR / "O_Hack_do_Seculo_GTA_6_Rockstar_Games_Master_1080p.mp4"
    if not video_path.exists():
        video_path = BASE_DIR / "producao" / "ep05" / "O_Hack_do_Seculo_GTA_6_Rockstar_Games_Master_1080p.mp4"
        
    thumbnail_path = BASE_DIR / "thumbnail_ep05_youtube.jpg"
    if not thumbnail_path.exists():
        thumbnail_path = BASE_DIR / "producao" / "ep05" / "thumbnails" / "thumb_sinistra_opcao1_o_hack_do_seculo.jpg"
        
    title = "O HACK DO SÉCULO: Como um Garoto de 17 Anos Roubou o GTA 6 com um Fire Stick de US$ 40"
    
    description = (
        "Na indústria do entretenimento global, não existe fortaleza mais impenetrável do que a Rockstar Games. "
        "Para cruzar as portas dos seus estúdios em Edimburgo e Nova York, funcionários lacram celulares em sacolas blindadas, "
        "assinam termos de confidencialidade milionários e trabalham em redes fisicamente isoladas da internet.\n\n"
        "Ali, ao longo de quase uma década, estava sendo criado o projeto mais confidencial e caro da história humana: "
        "Grand Theft Auto VI, orçado em quase dois bilhões de dólares.\n\n"
        "Mas em um domingo chuvoso de setembro de 2022, todo esse sigilo virou pó. Um adolescente britânico de 17 anos chamado Arion Kurtaj, "
        "membro da gangue caótica Lapsus$, trancado em um quarto de hotel barato em Bicester e terminantemente proibido pela justiça de encostar em computadores, "
        "realizou o impensável. Com um Amazon Fire TV Stick de US$ 40 plugado na televisão do hotel, um teclado barato e o 4G de um celular, "
        "ele invadiu o Slack corporativo da Rockstar, roubou 90 vídeos confidenciais e parte do código-fonte de GTA VI.\n\n"
        "Neste dossiê cinematográfico do Códice Corporativo, investigamos todos os detalhes da maior invasão da história do entretenimento: "
        "o pânico na Nasdaq com a queda de US$ 600 milhões nas ações da Take-Two, o ataque de fadiga MFA na madrugada, a caçada conjunta "
        "entre a Cyber Crime Unit da polícia britânica e o FBI, o flagrante com a porta do hotel arrombada e a inédita condenação à internação perpétua "
        "de segurança máxima.\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "⏱️ CAPÍTULOS & LINHA DO TEMPO:\n"
        "00:00 — A Fortaleza Mais Secreta do Mundo & O Alerta Vermelho\n"
        "01:15 — O Domingo do Apocalipse no GTAForums (90 Vídeos Vazados)\n"
        "02:20 — Pânico em Wall Street: Queda de 6% nas Ações da Take-Two\n"
        "03:10 — A Gangue Caótica Lapsus$: Os Hackers Adolescentes sem Limites\n"
        "04:20 — A Custódia no Travelodge & A Proibição Judicial de Usar a Internet\n"
        "05:15 — O Arsenal Improvável: O Amazon Fire Stick de 40 Dólares\n"
        "06:30 — O Ataque de Fadiga MFA às 03h da Madrugada\n"
        "07:45 — \"I Am An Attacker\": O Pânico no Slack da Rockstar North\n"
        "08:50 — A Caçada Internacional: A Força-Tarefa da NCA com o FBI\n"
        "10:00 — A Batida no Quarto de Hotel & O Flagrante do Hardware\n"
        "11:15 — O Veredito de Southwark: Condenação à Internação Perpétua\n"
        "12:00 — A Fênix de Vice City: O Trailer Recordista Mundial do Guinness\n"
        "12:30 — A Lição Final do Códice Corporativo: A Fragilidade do Clique\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "📌 SOBRE O CÓDICE CORPORATIVO:\n"
        "Dossiês de investigação cinematográfica sobre os maiores impérios, quedas, guerras comerciais e escândalos corporativos da história mundial.\n\n"
        "Inscreva-se no canal e ative as notificações para novos episódios semanais.\n\n"
        "#GTA6 #GTAVI #RockstarGames #GrandTheftAuto #HackGTA6 #Lapsus #ArionKurtaj #TakeTwo #CodiceCorporativo #Documentario #Cibercrime #ViceCity"
    )
    
    tags = [
        "GTA 6", "GTA VI", "Grand Theft Auto VI", "Rockstar Games", "Take Two Interactive",
        "Hack GTA 6", "Vazamento GTA 6", "Arion Kurtaj", "Lapsus$", "Teapotuberhacker",
        "Vice City", "Trailer GTA 6", "Strauss Zelnick", "Amazon Fire Stick", "Cybercrime",
        "Documentario GTA", "Codice Corporativo", "Historia dos Negocios", "Grandes Escandalos", "Hacker"
    ]
    
    # Agendamento estratégico: Quarta-feira, 25/11/2026 às 18h00 BRT (21h00 UTC)
    publish_at = "2026-11-25T21:00:00.000Z"
    print(f"📅 Horário Oficial de Estreia Agendada: Quarta-feira às 18:00 BRT (UTC: {publish_at})")
    print(f"🖼️ Thumbnail Sinistra GTA VI: {thumbnail_path.name}")
    print(f"📦 Arquivo de Vídeo: {video_path.name} ({video_path.stat().st_size / (1024*1024):.2f} MB)")
    
    res = uploader.upload_video(
        file_path=video_path,
        title=title,
        description=description,
        tags=tags,
        category_id="27",
        privacy_status="private",
        thumbnail_path=thumbnail_path,
        publish_at=publish_at
    )
    
    print("\n=======================================================")
    print(f"🎉 VÍDEO DO EPISÓDIO 05 AGENDADO COM SUCESSO!")
    print(f"🔗 Link do Vídeo: {res['url']}")
    print(f"⚙️ Painel do YouTube Studio: {res['studio_url']}")
    print("=======================================================")
    
    upload_info_path = BASE_DIR / "producao" / "ep05" / "youtube_upload.json"
    with open(upload_info_path, "w", encoding="utf-8") as f:
        json.dump({
            "video_id": res["video_id"],
            "url": res["url"],
            "studio_url": res["studio_url"],
            "publish_at": publish_at,
            "title": title
        }, f, indent=2)
    print(f"✓ Metadados salvos em: {upload_info_path.name}")

if __name__ == "__main__":
    main()
