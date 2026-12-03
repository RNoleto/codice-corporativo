"""
Upload & Agendamento do Episódio 03 no YouTube · Códice Corporativo
Episódio 03: A Queda da Theranos: A Farsa de 9 Bilhões de Elizabeth Holmes
Agendamento Oficial para Sábado (21/11) às 18h00 BRT (21h00 UTC)
Canal Oficial @codicecorporativo
"""

import os
import sys
import asyncio
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR / "tools"))
from youtube_uploader import YouTubeUploader

def main():
    print("=======================================================")
    print("🚀 INICIANDO UPLOAD E AGENDAMENTO MASTER NO YOUTUBE")
    print("=======================================================")
    
    uploader = YouTubeUploader()
    uploader.authenticate()
    
    info = uploader.get_channel_info()
    print(f"🎬 Canal Conectado: {info['title']} ({info['custom_url']}) · ID: {info['id']}")
    
    video_path = BASE_DIR / "A_Queda_da_Theranos_Master_1080p.mp4"
    if not video_path.exists():
        video_path = BASE_DIR / "producao" / "ep03" / "A_Queda_da_Theranos_Master_1080p.mp4"
        
    thumbnail_path = BASE_DIR / "thumbnail_ep03_youtube.jpg"
    if not thumbnail_path.exists():
        thumbnail_path = BASE_DIR / "producao" / "ep03" / "thumbnail_oficial.jpg"
        
    title = "GÊNIO VS GOLPISTA: A Farsa de 9 Bilhões de Elizabeth Holmes (A Queda da Theranos)"
    
    description = (
        "No Vale do Silício, há uma regra não escrita que rege quase todos os unicórnios de tecnologia: "
        "\"finja que funciona até que funcione de verdade\". Mas e quando a promessa não é um aplicativo de entrega "
        "ou uma rede social, e sim a linha tênue entre a vida e a morte de milhões de pessoas?\n\n"
        "Em 2014, Elizabeth Holmes era a mulher mais jovem do mundo a se tornar bilionária por esforço próprio. "
        "Aclamada como a \"versão feminina de Steve Jobs\", ela prometia revolucionar a medicina diagnóstica com o "
        "Nanotainer: uma microcápsula capaz de realizar mais de 200 exames com apenas uma única gota de sangue retirada "
        "da ponta do dedo.\n\n"
        "A empresa chegou a ser avaliada em US$ 9 bilhões (mais de 45 bilhões de reais). Mas por trás das portas "
        "blindadas e dos contratos com generais da Guerra Fria e magnatas globais, havia um segredo criminoso: a máquina "
        "batizada de \"Edison\" jamais funcionou.\n\n"
        "Neste dossiê investigativo completo do Códice Corporativo, desvendamos como a farsa foi montada, a dissecação técnica "
        "do equipamento, a fraude com analisadores comerciais no subsolo secreto, a coragem dos jovens delatores Tyler Shultz e "
        "Erika Cheung, a reportagem bombástica de John Carreyrou no The Wall Street Journal e o desfecho federal no tribunal de San Jose.\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "⏱️ CAPÍTULOS & LINHA DO TEMPO:\n"
        "00:00 — O Olhar Que Hipnotizou o Mundo (A Promessa de 9 Bilhões)\n"
        "01:25 — A Fortaleza do Medo em Palo Alto\n"
        "02:45 — A Menina de Ouro & O Culto de Steve Jobs\n"
        "04:10 — A Sedução dos Generais da Guerra Fria\n"
        "05:30 — O Monstro no Subsolo: A Falha Oculta do \"Edison\"\n"
        "06:50 — A Fraude da Siemens & A Diluição Criminosa com Salina\n"
        "07:40 — O Contrato do Walgreens & Pacientes em Risco Real\n"
        "08:30 — A Conspiração dos Justos: Tyler Shultz e Erika Cheung\n"
        "10:00 — A Bomba do The Wall Street Journal (John Carreyrou)\n"
        "11:30 — O Julgamento Federal & A Sentença de 11 Anos\n"
        "12:50 — O Caso nas Telas: The Dropout & A Inventora\n"
        "13:45 — A Lição Moral: A Verdade Não Pode Ser Diluída\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "📌 SOBRE O CÓDICE CORPORATIVO:\n"
        "Investigações profundas, cinematográficas e implacáveis sobre os maiores impérios, quedas e escândalos corporativos que moldaram a economia mundial.\n\n"
        "Inscreva-se no canal e ative o sino para acompanhar novos dossiês toda semana.\n\n"
        "#Theranos #ElizabethHolmes #FraudeBilionaria #ValeDoSilicio #SteveJobs #CodiceCorporativo #Documentario"
    )
    
    tags = [
        "Theranos", "Elizabeth Holmes", "A Queda da Theranos", "Escandalo Theranos",
        "Fraude Theranos", "Vale do Silicio", "Steve Jobs", "Sunny Balwani", "Nanotainer", "Edison Theranos",
        "John Carreyrou", "Bad Blood", "The Dropout", "Tyler Shultz", "George Shultz",
        "Walgreens Theranos", "Codice Corporativo", "Grandes Fraudes", "Escandalos Corporativos",
        "Documentario Negocios", "Crimes do Colarinho Branco"
    ]
    
    # Agendamento nativo: Sábado, 21/11/2026 às 18h00 BRT (21h00 UTC)
    publish_at = "2026-11-21T21:00:00.000Z"
    print(f"📅 Horário Oficial de Estreia Agendada: Sábado às 18:00 BRT (UTC: {publish_at})")
    print(f"🖼️ Thumbnail de Confronto: {thumbnail_path.name}")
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
    print(f"🎉 VÍDEO DO EPISÓDIO 03 AGENDADO COM SUCESSO!")
    print(f"🔗 Link do Vídeo: {res['url']}")
    print(f"⚙️ Painel do YouTube Studio: {res['studio_url']}")
    print("=======================================================")
    
    # Notificação no Discord
    try:
        import discord
        env_file = BASE_DIR / ".env"
        token = None
        if env_file.exists():
            with open(env_file, "r", encoding="utf-8") as f:
                for line in f:
                    if line.startswith("DISCORD_BOT_TOKEN="):
                        token = line.strip().split("=", 1)[1]
                        break
        if token:
            async def notify():
                client = discord.Client(intents=discord.Intents.default())
                @client.event
                async def on_ready():
                    msg = (
                        "🎉 **VÍDEO AGENDADO NO YOUTUBE COM SUCESSO!**\n"
                        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                        f"🎬 **Título:** {title}\n"
                        f"⏱️ **Estreia Agendada:** Sábado (21/11) às 18:00 BRT\n"
                        f"🔗 **Link Direto:** {res['url']}\n"
                        f"⚙️ **YouTube Studio:** {res['studio_url']}\n"
                        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                        "• Master 1080p completo com todos os 5 atos e cortes atualizados.\n"
                        "• Pôsteres oficiais de *The Dropout* e *A Inventora* integrados no Ato 5.\n"
                        "• Miniatura de confronto *Gênio vs Golpista* definida com sucesso!"
                    )
                    for guild in client.guilds:
                        owner = guild.owner
                        if not owner and guild.owner_id:
                            owner = await client.fetch_user(guild.owner_id)
                        if owner:
                            try:
                                dm = await owner.create_dm()
                                with open(thumbnail_path, "rb") as f_thumb:
                                    await dm.send(content=msg, file=discord.File(f_thumb, filename=thumbnail_path.name))
                            except Exception:
                                pass
                        for ch in guild.text_channels:
                            if "anota" in ch.name.lower() or "dark" in ch.name.lower():
                                try:
                                    with open(thumbnail_path, "rb") as f_thumb:
                                        await ch.send(content=msg, file=discord.File(f_thumb, filename=thumbnail_path.name))
                                except Exception:
                                    pass
                    await client.close()
                await client.start(token)
            asyncio.run(notify())
            print("📢 Notificação de agendamento enviada no Discord!")
    except Exception as e:
        print(f"⚠️ Erro ao notificar no Discord: {e}")

if __name__ == "__main__":
    main()
