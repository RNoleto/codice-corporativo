"""
Envio Automatizado do Roteiro Visual em PDF para o Discord · Códice Corporativo
Envia o PDF completo do Episódio 04 (Netflix vs. Blockbuster) diretamente para o usuário via DM
e para os canais autorizados do servidor.
"""

import os
import sys
import asyncio
from pathlib import Path
import discord

BASE_DIR = Path(__file__).resolve().parent.parent.parent
ENV_FILE = BASE_DIR / ".env"
PDF_PATH = BASE_DIR / "A_Guerra_do_Streaming_Netflix_vs_Blockbuster_Roteiro_Visual.pdf"

def get_token():
    if not ENV_FILE.exists():
        raise FileNotFoundError(f"Arquivo .env não encontrado em: {ENV_FILE}")
    with open(ENV_FILE, "r", encoding="utf-8") as f:
        for line in f:
            if line.startswith("DISCORD_BOT_TOKEN="):
                return line.strip().split("=", 1)[1]
    return None

async def send_to_discord():
    token = get_token()
    if not token:
        print("❌ Token do Discord não encontrado no .env")
        return False
        
    if not PDF_PATH.exists():
        print(f"❌ Arquivo PDF não encontrado: {PDF_PATH}")
        return False

    size_mb = PDF_PATH.stat().st_size / (1024 * 1024)
    print(f"📄 Preparando envio do PDF: {PDF_PATH.name} ({size_mb:.2f} MB)...")

    intents = discord.Intents.default()
    client = discord.Client(intents=intents)

    caption = (
        "🎬 **ROTEIRO VISUAL EM PDF CONCLUÍDO COM SUCESSO**\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "🎬 **Episódio 04:** *Netflix vs. Blockbuster: A Soberba de US$ 50 Milhões que Destruiu um Império*\n"
        "📊 **Formato:** Roteiro Visual Cinematográfico em 5 Atos (32 Cortes Visuais)\n\n"
        "✅ **Destaques do Acervo e Direção de Arte:**\n"
        "• **Confronto Arquetípico 50/50:** Split-Screens de embate (Reed Hastings vs. John Antioco; Carl Icahn vs. Antioco).\n"
        "• **Regra 14 (Cinema & Streaming):** Pôster oficial do documentário *'The Last Blockbuster'* (Ato 5) e arte de *'Blockbuster'* com créditos completos.\n"
        "• **5 Capas Capitulares Oficiais** de transição e Capa de Conclusão / CTA Temática.\n"
        "• Diagramação de alta fidelidade 1080p Documentary Ambient Canvas.\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    )

    success_dm = False
    success_channel = False

    @client.event
    async def on_ready():
        nonlocal success_dm, success_channel
        print(f"✓ Bot conectado como: {client.user.name}#{client.user.discriminator}")
        
        # 1. Enviar DM para o Dono
        for guild in client.guilds:
            owner = guild.owner
            if not owner and guild.owner_id:
                owner = await client.fetch_user(guild.owner_id)
            if owner:
                try:
                    dm = await owner.create_dm()
                    discord_file = discord.File(str(PDF_PATH), filename=PDF_PATH.name)
                    await dm.send(content=caption, file=discord_file)
                    print(f"✓ PDF enviado com sucesso por DM para o proprietário ({owner.name})!")
                    success_dm = True
                except Exception as e:
                    print(f"⚠️ Erro ao enviar por DM: {e}")

            # 2. Enviar no canal de anotações ou dark-channel
            for ch in guild.text_channels:
                ch_name = ch.name.lower()
                if "anota" in ch_name or "dark-chanel" in ch_name:
                    try:
                        discord_file = discord.File(str(PDF_PATH), filename=PDF_PATH.name)
                        await ch.send(content=caption, file=discord_file)
                        print(f"✓ PDF enviado com sucesso no canal #{ch.name}!")
                        success_channel = True
                    except Exception as e:
                        print(f"⚠️ Erro ao enviar no #{ch.name}: {e}")

        await client.close()

    await client.start(token)
    return success_dm or success_channel

if __name__ == "__main__":
    asyncio.run(send_to_discord())
