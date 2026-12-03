"""
Upload & Agendamento do Episódio 04 no YouTube · Códice Corporativo
Episódio 04: Netflix vs. Blockbuster: A Soberba de US$ 50 Milhões que Destruiu um Império
Agendamento Oficial para Domingo (22/11/2026) às 18h00 BRT (21h00 UTC)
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
    print("🚀 INICIANDO UPLOAD E AGENDAMENTO MASTER NO YOUTUBE (EP 04)")
    print("=======================================================")
    
    uploader = YouTubeUploader()
    uploader.authenticate()
    
    info = uploader.get_channel_info()
    print(f"🎬 Canal Conectado: {info['title']} ({info['custom_url']}) · ID: {info['id']}")
    
    video_path = BASE_DIR / "A_Guerra_do_Streaming_Netflix_vs_Blockbuster_Master_1080p.mp4"
    if not video_path.exists():
        video_path = BASE_DIR / "producao" / "ep04" / "A_Guerra_do_Streaming_Netflix_vs_Blockbuster_Master_1080p.mp4"
        
    thumbnail_path = BASE_DIR / "thumbnail_ep04_youtube.jpg"
    if not thumbnail_path.exists():
        thumbnail_path = BASE_DIR / "producao" / "ep04" / "thumbnails" / "thumbnail_confronto.jpg"
        
    title = "VISÃO VS SOBERBA: A Recusa de 50 Milhões Que Destruiu a Blockbuster (Netflix vs Blockbuster)"
    
    description = (
        "No início do outono do ano 2000, dois homens exaustos entraram na sede espelhada de um dos maiores impérios do varejo mundial, "
        "em Dallas, no Texas. Reed Hastings e Marc Randolph estavam com as contas bancárias no vermelho, sangrando no estouro da bolha pontocom. "
        "Do outro lado da mesa de mogno, o todo-poderoso CEO da Blockbuster, John Antioco, reinava soberano com mais de 9.000 lojas e 65 milhões de clientes.\n\n"
        "Ali, ocorreu a proposta mais humilde da história dos negócios: a venda integral da Netflix por míseros 50 milhões de dólares. "
        "A resposta de Antioco foi um sorriso de escárnio e uma recusa implacável: \"Vocês não valem cinquenta milhões de dólares\".\n\n"
        "Vinte anos depois, o valor de mercado da Netflix superava os 300 bilhões de dólares, aniquilando os gigantes do entretenimento mundial. "
        "A Blockbuster, por outro lado, declarou uma das maiores e mais vergonhosas falências da história corporativa americana, deixando para trás "
        "mais de um bilhão de dólares em dívidas e apenas uma única loja solitária sobrevivendo no deserto de Bend, no Oregon.\n\n"
        "Neste dossiê cinematográfico do Códice Corporativo, investigamos os bastidores cruéis da maior guerra do entretenimento moderno: "
        "a obsessão pelas taxas de atraso (late fees) que rendiam 800 milhões de dólares por ano, o envelope vermelho que desafiou a conveniência, "
        "a revolução dos algoritmos matemáticos do Cinematch, a guerra civil no conselho entre Carl Icahn e John Antioco, o contragolpe tardio da Total Access "
        "e o enterro final de uma era com o streaming global.\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "⏱️ CAPÍTULOS & LINHA DO TEMPO:\n"
        "00:00 — A Reunião de 300 Bilhões no 27º Andar\n"
        "01:30 — O Império das 9.000 Lojas e a Fita Amarela\n"
        "02:45 — Apollo 13 e a Multa de 40 Dólares\n"
        "04:00 — A Fórmula do Vício: 800 Milhões em Late Fees\n"
        "05:30 — A Revolução Silenciosa do Envelope Vermelho\n"
        "07:15 — Cinematch: Quando o Algoritmo Bateu o Varejo\n"
        "08:45 — O Ataque Final: Blockbuster Total Access\n"
        "10:15 — O Tubarão de Wall Street: A Sabotagem de Carl Icahn\n"
        "11:45 — O Enterro do Gigante & A Última Loja em Bend, Oregon\n"
        "13:00 — A Era do Streaming: A Lição Final da Soberba\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "📌 SOBRE O CÓDICE CORPORATIVO:\n"
        "Investigações profundas, cinematográficas e implacáveis sobre os maiores impérios, quedas e escândalos corporativos que moldaram a economia mundial.\n\n"
        "Inscreva-se no canal e ative o sino para acompanhar novos dossiês toda semana.\n\n"
        "#Netflix #Blockbuster #GuerraDoStreaming #ReedHastings #GrandesNegocios #CodiceCorporativo #Documentario #Inovacao"
    )
    
    tags = [
        "Netflix", "Blockbuster", "Netflix vs Blockbuster", "Historia da Netflix", "Falencia Blockbuster",
        "Reed Hastings", "Marc Randolph", "John Antioco", "Carl Icahn", "The Last Blockbuster",
        "Bend Oregon", "Late Fees", "Total Access", "Streaming de Video", "Guerra do Streaming",
        "Codice Corporativo", "Documentario Negocios", "Grandes Falencias", "Empreendedorismo",
        "Gestao Empresarial", "Inovacao Disruptiva"
    ]
    
    # Agendamento nativo: Domingo, 22/11/2026 às 18h00 BRT (21h00 UTC)
    publish_at = "2026-11-22T21:00:00.000Z"
    print(f"📅 Horário Oficial de Estreia Agendada: Domingo às 18:00 BRT (UTC: {publish_at})")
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
    print(f"🎉 VÍDEO DO EPISÓDIO 04 AGENDADO COM SUCESSO!")
    print(f"🔗 Link do Vídeo: {res['url']}")
    print(f"⚙️ Painel do YouTube Studio: {res['studio_url']}")
    print("=======================================================")
    
    import json
    upload_info_path = BASE_DIR / "producao" / "ep04" / "youtube_upload.json"
    with open(upload_info_path, "w", encoding="utf-8") as f:
        json.dump({
            "video_id": res["video_id"],
            "url": res["url"],
            "studio_url": res["studio_url"],
            "publish_at": publish_at,
            "title": title
        }, f, indent=2)
    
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
                        f"⏱️ **Estreia Agendada:** Domingo (22/11) às 18:00 BRT\n"
                        f"🔗 **Link Direto:** {res['url']}\n"
                        f"⚙️ **YouTube Studio:** {res['studio_url']}\n"
                        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                        "• Master 1080p completo com todos os 5 atos e 32 cortes narrados.\n"
                        "• Pôsteres oficiais de *The Last Blockbuster* integrados.\n"
                        "• Miniatura de confronto *Visão vs Soberba* aplicada com sucesso!"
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
                                path_thumb = thumbnail_path
                                try:
                                    with open(path_thumb, "rb") as f_thumb:
                                        await ch.send(content=msg, file=discord.File(f_thumb, filename=path_thumb.name))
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
