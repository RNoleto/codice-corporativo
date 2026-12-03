import os
import asyncio
import discord
from pathlib import Path

env_file = next((p for p in [Path(__file__).resolve().parent.parent / "config" / ".env", Path(__file__).resolve().parent.parent / ".env", Path(__file__).resolve().parent.parent.parent / ".env"] if p.exists()), Path(__file__).resolve().parent.parent / ".env")
token = None
with open(env_file, "r", encoding="utf-8") as f:
    for line in f:
        if line.startswith("DISCORD_BOT_TOKEN="):
            token = line.strip().split("=", 1)[1]
            break

auth_url = "https://accounts.google.com/o/oauth2/auth?response_type=code&client_id=218824866443-m5f0ki9gd2eu62g4gu9bkiq4ft08o5mi.apps.googleusercontent.com&redirect_uri=http%3A%2F%2Flocalhost%3A8080%2F&scope=https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fyoutube.upload+https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fyoutube+https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fyoutube.force-ssl&state=9lnZQDtnyN1ZnNjotHMegPOnlgeoDn&code_challenge=vdQFh-h-VGT9n24DQVBLLDyrKR8O0ujsgpPdxYh7uIE&code_challenge_method=S256&prompt=consent&access_type=offline"

msg = (
    "🔍 **Identifiquei o motivo exato desse erro!**\n\n"
    "O canal **Códice Corporativo** é uma Conta de Marca (*Brand Account*). Contas de marca têm acesso ao YouTube, mas **não possuem Google Drive**.\n"
    "O link anterior tentava autorizar o YouTube e o Drive juntos, por isso o Google exibiu: *'Serviço indisponível para sua conta'*.\n\n"
    "✅ **Solução:** Isolei a autorização apenas para o **YouTube**!\n\n"
    "👉 **Toque no novo link abaixo (Exclusivo YouTube):**\n"
    f"{auth_url}\n\n"
    "1. Faça login e escolha **Códice Corporativo** (ou sua conta Google dona do canal).\n"
    "2. Toque em **Continuar / Permitir**.\n"
    "3. Copie o endereço que ficar na barra de navegação (`http://localhost:8080/?state=...&code=...`) e cole aqui!"
)

intents = discord.Intents.default()
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    for guild in client.guilds:
        owner = guild.owner
        if not owner and guild.owner_id:
            owner = await client.fetch_user(guild.owner_id)
        if owner:
            try:
                dm = await owner.create_dm()
                await dm.send(content=msg)
                print("DM enviada com sucesso!")
            except Exception as e:
                print("Erro DM:", e)
        for ch in guild.text_channels:
            if "anota" in ch.name.lower():
                await ch.send(content=msg)
                print(f"Enviado no #{ch.name}")
    await client.close()

asyncio.run(client.start(token))
