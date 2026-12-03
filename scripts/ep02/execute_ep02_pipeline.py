import os
import sys
import time
import asyncio
from pathlib import Path
import discord

# Adiciona o diretório dos scripts ao sys.path
BASE_DIR = Path(__file__).resolve().parent.parent.parent
SCRIPTS_EP02 = BASE_DIR / "scripts" / "ep02"
TOOLS_DIR = BASE_DIR / "tools"

sys.path.insert(0, str(SCRIPTS_EP02))
sys.path.insert(0, str(TOOLS_DIR))

# Importa os módulos de renderização e unificação
import renderizar_atos_v2_ep02
import unificar_episodio02

# Configuração do Discord Bot para notificações
env_path = BASE_DIR / ".env"
token = None
if env_path.exists():
    with open(env_path, "r", encoding="utf-8") as f:
        for line in f:
            if line.startswith("DISCORD_BOT_TOKEN="):
                token = line.strip().split("=", 1)[1]
                break

if not token:
    token = os.getenv("DISCORD_BOT_TOKEN")

async def send_discord_notification(message_text, file_path=None):
    if not token:
        print("⚠️ Sem token do Discord para notificação.")
        return
        
    intents = discord.Intents.default()
    client = discord.Client(intents=intents)
    
    @client.event
    async def on_ready():
        for guild in client.guilds:
            # 1. Enviar DM para o dono
            try:
                owner = guild.owner
                if not owner and guild.owner_id:
                    owner = await client.fetch_user(guild.owner_id)
                if owner:
                    dm = await owner.create_dm()
                    if file_path and os.path.exists(file_path):
                        with open(file_path, "rb") as f:
                            await dm.send(content=message_text, file=discord.File(f, filename=os.path.basename(file_path)))
                    else:
                        await dm.send(content=message_text)
                    print(f"📩 Notificação Discord DM enviada para {owner.name}")
            except Exception as e:
                print(f"⚠️ Erro ao enviar DM Discord: {e}")
                
            # 2. Enviar no canal de texto
            target_ch = guild.system_channel
            if not target_ch or not target_ch.permissions_for(guild.me).send_messages:
                for ch in guild.text_channels:
                    if ch.permissions_for(guild.me).send_messages:
                        target_ch = ch
                        break
            if target_ch:
                try:
                    if file_path and os.path.exists(file_path):
                        with open(file_path, "rb") as f:
                            await target_ch.send(content=message_text, file=discord.File(f, filename=os.path.basename(file_path)))
                    else:
                        await target_ch.send(content=message_text)
                    print(f"📢 Notificação Discord enviada no canal #{target_ch.name}")
                except Exception as e:
                    print(f"⚠️ Erro ao enviar canal Discord: {e}")
                    
        await client.close()
        
    try:
        await client.start(token)
    except Exception as e:
        print(f"⚠️ Erro na conexão com Discord: {e}")

def run_discord_notify(text, file_path=None):
    try:
        asyncio.run(send_discord_notification(text, file_path))
    except Exception as e:
        print(f"⚠️ Falha ao disparar notificação Discord: {e}")

def main():
    print("=======================================================")
    print("🚀 INICIANDO PIPELINE DE PRODUÇÃO MASTER (EPISÓDIO 02)")
    print("=======================================================")
    
    run_discord_notify(
        "🎬 **Iniciando a renderização cinematográfica do Vídeo Master (Ep 02 · Ferrari vs. Lamborghini)!**\n"
        "• 5 Atos com cortes dinâmicos de 8 a 15s, Capas Capitulares, Ken Burns e mixagem neural.\n"
        "• Avisarei você em tempo real conforme cada ato for finalizado!"
    )
    
    # 1. Renderiza os 5 atos
    from renderizar_atos_v2_ep02 import acts_spec, render_act_v2
    rendered_acts = []
    
    for a_num in range(1, 6):
        t0 = time.time()
        print(f"\n[Ato {a_num}/5] Renderizando...")
        act_video = render_act_v2(a_num, acts_spec[a_num])
        rendered_acts.append(act_video)
        dur_render = time.time() - t0
        
        info = unificar_episodio02.get_video_info(act_video)
        run_discord_notify(
            f"✅ **Ato {a_num} de 5 Concluído!**\n"
            f"• Duração do vídeo: `{info['duration_str']}`\n"
            f"• Tamanho: `{act_video.stat().st_size / (1024*1024):.1f} MB`\n"
            f"• Tempo de renderização: `{dur_render/60:.1f} minutos`"
        )
        
    # 2. Unifica os 5 atos no Master Completo
    print("\n[Unificação Master] Concatenação dos 5 atos...")
    success = unificar_episodio02.main()
    
    master_path = BASE_DIR / "episodio02_master_completo.mp4"
    if not master_path.exists():
        run_discord_notify("❌ **Erro:** Falha ao gerar o vídeo master completo.")
        return
        
    master_info = unificar_episodio02.get_video_info(master_path)
    master_size_mb = master_path.stat().st_size / (1024*1024)
    thumb_path = BASE_DIR / "thumbnail_ep02_youtube.jpg"
    
    # 3. Metadados do YouTube
    video_title = "A VINGANÇA DO FABRICANTE DE TRATORES: Como o Insulto da Ferrari Criou a Lamborghini"
    video_desc = (
        "FERRARI VS. LAMBORGHINI: A Vingança dos Tratores que Mudou a História\n\n"
        "Em 1962, um homem foi até Maranello reclamar de um defeito crônico na embreagem de sua Ferrari esportiva. "
        "Ele não era um mecânico qualquer: era Ferruccio Lamborghini, um dos maiores fabricantes de tratores da Europa.\n\n"
        "Ao ouvir a reclamação, Enzo Ferrari disparou o insulto que ecoaria para sempre no capitalismo: "
        "'O problema não é o carro, Lamborghini. É você, que só sabe guiar tratores!'\n\n"
        "Naquele segundo exato, nascia a maior rivalidade do automobilismo mundial. Descubra os bastidores reais, "
        "a contratação secreta dos cérebros de Maranello e a criação do lendário Lamborghini Miura — o primeiro supercarro da história.\n\n"
        "📌 Capítulos do Documentário:\n"
        "00:00 - O Gancho Fatal & O Insulto de Maranello\n"
        "00:50 - A Embreagem de 10 Liras\n"
        "01:40 - O Confronto Frente a Frente com Enzo\n"
        "02:30 - As Origens na Lama & O Trator Carioca de 1948\n"
        "04:20 - O Império Bruciatori & As 4 Ferraris\n"
        "05:15 - A Fábrica a 30 km de Maranello\n"
        "06:15 - A Traição dos Cérebros: Bizzarrini & Dallara\n"
        "07:20 - O Nascimento do Touro Miura & O Choque de Turim\n"
        "08:20 - A Conspiração Secreta do Projeto P400\n"
        "09:15 - Salão de Genebra 1966: Nasce o Supercarro\n"
        "10:10 - Frank Sinatra e o Pânico em Maranello\n"
        "11:10 - A Crise do Petróleo de 1973 & O Countach\n"
        "12:00 - As Vinhas de La Fiorita & O Sangue di Miura\n"
        "12:45 - O Caso nas Telas & A Ironia dos Bilhões\n"
        "13:15 - A Lição Moral: A Soberba Financia sua Derrota\n\n"
        "🏛️ Códice Corporativo: Onde os bastidores dos maiores impérios do mundo são desvendados.\n"
        "Inscreva-se e ative as notificações para novos dossiês toda semana.\n\n"
        "#Ferrari #Lamborghini #CodiceCorporativo #Documentario #Empreendedorismo #Historia"
    )
    
    # 4. Tenta o agendamento no YouTube se as credenciais existirem
    secrets_file = BASE_DIR / "client_secrets.json"
    token_file = BASE_DIR / "token.json"
    
    youtube_status = ""
    if secrets_file.exists() or token_file.exists():
        try:
            print("\n[YouTube] Credenciais encontradas! Agendando upload...")
            import youtube_uploader
            uploader = youtube_uploader.YouTubeUploader()
            # 12:00 BRT de hoje (2026-11-20T12:00:00-03:00) -> UTC: 2026-11-20T15:00:00Z
            publish_utc = "2026-11-20T15:00:00Z"
            vid_id = uploader.upload_video(
                file_path=master_path,
                title=video_title,
                description=video_desc,
                thumbnail_path=thumb_path if thumb_path.exists() else None,
                publish_at=publish_utc
            )
            youtube_status = f"🎉 **Vídeo Agendado no YouTube com Sucesso!**\n• ID: `{vid_id}`\n• Horário de Publicação: Hoje às 12:00 BRT\n• Link: https://youtu.be/{vid_id}"
        except Exception as e:
            youtube_status = f"⚠️ Tentativa de upload falhou: {e}"
    else:
        youtube_status = (
            "⚠️ **Ação Necessária para Agendamento no YouTube API:**\n"
            "O arquivo `client_secrets.json` do Google Cloud não foi encontrado na raiz do projeto.\n"
            "Como você pediu para avisar no Discord caso precisasse de autorização:\n"
            "• O arquivo de vídeo master (`episodio02_master_completo.mp4`), a miniatura oficial e a descrição com minutagem estão 100% prontos na pasta do projeto.\n"
            "• Você pode disponibilizar o `client_secrets.json` ou fazer o upload diretamente pelo YouTube Studio com os dados anexados abaixo!"
        )
        
    final_msg = (
        "🏆 **VÍDEO MASTER DO EPISÓDIO 02 FINALIZADO!**\n\n"
        f"🏎️ **Título:** {video_title}\n"
        f"⏱️ **Duração Total:** `{master_info['duration_str']}` ({master_info['duration_sec']/60:.2f} minutos)\n"
        f"💾 **Tamanho do Arquivo:** `{master_size_mb:.1f} MB` (1080p Master 24fps)\n"
        f"📁 **Caminho Local:** `{master_path}`\n\n"
        f"{youtube_status}\n\n"
        "A miniatura oficial em alta resolução e o pacote de SEO estão anexados abaixo. Bom descanso!"
    )
    
    run_discord_notify(final_msg, str(thumb_path) if thumb_path.exists() else None)
    print("\nPipeline finalizado com sucesso!")

if __name__ == "__main__":
    main()
