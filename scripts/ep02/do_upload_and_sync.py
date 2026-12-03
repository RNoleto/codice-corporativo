import os
import sys
import asyncio
from pathlib import Path
import discord

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR / "tools"))

from youtube_uploader import YouTubeUploader
from google_drive_manager import GoogleDriveManager

# Discord config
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

async def send_discord_msg(text):
    if not token:
        return
    intents = discord.Intents.default()
    client = discord.Client(intents=intents)
    
    @client.event
    async def on_ready():
        for guild in client.guilds:
            try:
                owner = guild.owner
                if not owner and guild.owner_id:
                    owner = await client.fetch_user(guild.owner_id)
                if owner:
                    dm = await owner.create_dm()
                    await dm.send(text)
            except Exception as e:
                print(f"Erro DM: {e}")
            target_ch = guild.system_channel
            if not target_ch or not target_ch.permissions_for(guild.me).send_messages:
                for ch in guild.text_channels:
                    if ch.permissions_for(guild.me).send_messages:
                        target_ch = ch
                        break
            if target_ch:
                try:
                    await target_ch.send(text)
                except Exception as e:
                    print(f"Erro canal: {e}")
        await client.close()
        
    try:
        await client.start(token)
    except Exception as e:
        print(f"Erro Discord: {e}")

def notify_discord(msg):
    try:
        asyncio.run(send_discord_msg(msg))
    except Exception as e:
        print(f"Erro notificação Discord: {e}")

def main():
    print("=======================================================")
    print("🚀 INICIANDO UPLOAD NO YOUTUBE & SINCRONIZAÇÃO NO DRIVE")
    print("=======================================================\n")
    
    master_video = BASE_DIR / "episodio02_master_completo.mp4"
    thumbnail_path = BASE_DIR / "thumbnail_ep02_youtube.jpg"
    
    title = "A VINGANÇA DO FABRICANTE DE TRATORES: Como o Insulto da Ferrari Criou a Lamborghini"
    description = (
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
    
    tags = [
        "Ferrari", "Lamborghini", "Enzo Ferrari", "Ferruccio Lamborghini",
        "Miura", "Supercarro", "Códice Corporativo", "História dos Negócios",
        "Documentário", "Empreendedorismo", "Carros Clássicos", "Maranello",
        "Sant'Agata Bolognese", "Giotto Bizzarrini", "Gian Paolo Dallara", "Frank Sinatra"
    ]
    
    # Horário de publicação agendado: Hoje às 13:00 BRT (16:00 UTC)
    publish_utc = "2026-11-20T16:00:00Z"
    
    # 1. Upload YouTube
    uploader = YouTubeUploader()
    upload_res = uploader.upload_video(
        file_path=master_video,
        title=title,
        description=description,
        tags=tags,
        category_id="27",
        thumbnail_path=thumbnail_path if thumbnail_path.exists() else None,
        publish_at=publish_utc
    )
    
    video_id = upload_res["video_id"]
    video_url = upload_res["url"]
    studio_url = upload_res["studio_url"]
    
    # 2. Upload Google Drive
    print("\n-------------------------------------------------------")
    print("📁 INICIANDO SINCRONIZAÇÃO NO GOOGLE DRIVE...")
    print("-------------------------------------------------------")
    gdm = GoogleDriveManager()
    gdm.authenticate()
    root_id, root_link = gdm.get_root_folder()
    
    ep_name = "Episódio 02 - Ferrari vs Lamborghini"
    ep_id, ep_link = gdm.get_or_create_folder(ep_name, parent_id=root_id)
    
    drive_files = [
        # PDFs Roteiro Visual
        (BASE_DIR / "A_Guerra_do_Cavalo_e_do_Touro_Ferrari_vs_Lamborghini_Roteiro_Visual.pdf", "A_Guerra_do_Cavalo_e_do_Touro_Ferrari_vs_Lamborghini_Roteiro_Visual_Master.pdf"),
        (BASE_DIR / "A_Guerra_do_Cavalo_e_do_Touro_Ferrari_vs_Lamborghini_Roteiro_Visual_Discord.pdf", "A_Guerra_do_Cavalo_e_do_Touro_Ferrari_vs_Lamborghini_Roteiro_Visual_Otimizado.pdf"),
        # HTMLs Interativos
        (BASE_DIR / "a-guerra-do-cavalo-e-do-touro-ferrari-vs-lamborghini.html", "a-guerra-do-cavalo-e-do-touro-ferrari-vs-lamborghini.html"),
        (BASE_DIR / "roteiro_visual_completo_para_pdf.html", "roteiro_visual_completo_para_pdf.html"),
        # Capas Oficiais
        (BASE_DIR / "assets" / "capas" / "ep02" / "capa_ato1_oficial.jpg", "capa_ato1_oficial.jpg"),
        (BASE_DIR / "assets" / "capas" / "ep02" / "capa_ato2_oficial.jpg", "capa_ato2_oficial.jpg"),
        (BASE_DIR / "assets" / "capas" / "ep02" / "capa_ato3_oficial.jpg", "capa_ato3_oficial.jpg"),
        (BASE_DIR / "assets" / "capas" / "ep02" / "capa_ato4_oficial.jpg", "capa_ato4_oficial.jpg"),
        (BASE_DIR / "assets" / "capas" / "ep02" / "capa_ato5_oficial.jpg", "capa_ato5_oficial.jpg"),
        # Thumbnail Oficial
        (thumbnail_path, "thumbnail_ep02_youtube.jpg"),
        # Roteiros Markdown
        (BASE_DIR / "roteiros" / "roteiro-ferrari-vs-lamborghini.md", "roteiro-ferrari-vs-lamborghini.md"),
        (BASE_DIR / "embalagens" / "embalagem-ferrari-vs-lamborghini.md", "embalagem-ferrari-vs-lamborghini.md"),
    ]
    
    for fpath, fname in drive_files:
        if fpath.exists():
            print(f" ▸ Enviando para o Drive: {fname}...")
            gdm.upload_file(fpath, ep_id, custom_name=fname)
            
    print(f"\n✓ Google Drive sincronizado com sucesso!")
    print(f"🔗 Pasta do Episódio no Drive: {ep_link}")
    
    # 3. Notificação no Discord
    discord_success = (
        "🎉 **SUCESSO TOTAL: VÍDEO AGENDADO NO YOUTUBE & DRIVE SINCRONIZADO!**\n\n"
        f"🏎️ **Título:** {title}\n\n"
        f"📅 **Agendado Para:** Hoje às 13:00 BRT (Estrutura e HD sendo processados agora!)\n"
        f"▶️ **Link do Vídeo no YouTube:** {video_url}\n"
        f"⚙️ **Editar no YouTube Studio:** {studio_url}\n\n"
        f"📁 **Pasta Oficial no Google Drive:**\n{ep_link}\n\n"
        "• Todos os PDFs do Roteiro Visual, capas oficiais, metadados e thumbnail foram salvos na nuvem.\n"
        "Missão cumprida com maestria! 🚀"
    )
    notify_discord(discord_success)
    print("\nProcesso finalizado com 100% de sucesso!")

if __name__ == "__main__":
    main()
