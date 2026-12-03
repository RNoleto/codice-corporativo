import sys
import os
import asyncio
from pathlib import Path
from googleapiclient.discovery import build

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR / "tools"))
from youtube_uploader import YouTubeUploader

def publish_video(video_id="AzJNQW17pvE"):
    print(f"🚀 Publicando vídeo {video_id} no YouTube...")
    uploader = YouTubeUploader()
    service = uploader.authenticate()

    resp = service.videos().update(
        part="status",
        body={
            "id": video_id,
            "status": {
                "privacyStatus": "public"
            }
        }
    ).execute()
    print(f"✅ Vídeo {video_id} publicado com sucesso! Novo status: {resp['status']['privacyStatus']}")

    # Notifica no Discord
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
                        "🎉 **Episódio 03 (Theranos) Publicado com Sucesso no YouTube!**\n"
                        f"• Título: A Mulher Que Enganou o Mundo com Uma Gota de Sangue e 9 Bilhões\n"
                        f"• Link Oficial: https://youtu.be/{video_id}\n"
                        "• Status: Público (18:00 BRT)"
                    )
                    for guild in client.guilds:
                        owner = guild.owner
                        if not owner and guild.owner_id:
                            owner = await client.fetch_user(guild.owner_id)
                        if owner:
                            try:
                                dm = await owner.create_dm()
                                await dm.send(content=msg)
                            except Exception:
                                pass
                        for ch in guild.text_channels:
                            if "anota" in ch.name.lower():
                                await ch.send(content=msg)
                    await client.close()
                await client.start(token)
            asyncio.run(notify())
            print("📢 Notificação de publicação enviada no Discord!")
    except Exception as e:
        print(f"⚠️ Erro ao notificar no Discord: {e}")

if __name__ == "__main__":
    publish_video()
