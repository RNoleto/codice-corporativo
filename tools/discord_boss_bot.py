#!/usr/bin/env python3
"""
🤖 Boss Discord Bot — Antigravity & Maestri Bridge
Permite conversar com o Boss (Antigravity) diretamente pelo Discord.
"""

import os
import sys
import asyncio
import shutil
import subprocess
from pathlib import Path
import discord
from discord.ext import commands

# Caminhos dos workspaces vinculados com fallback automático
BASE_DIR = Path(__file__).resolve().parent.parent
STUDIO_ROOT = BASE_DIR.parent
WORKSPACE_STUDIO = os.getenv("WORKSPACE_STUDIO", str(STUDIO_ROOT))
WORKSPACE_CODICE = os.getenv("WORKSPACE_CODICE", str(BASE_DIR))
WORKSPACE_FORA = os.getenv("WORKSPACE_FORA", str(STUDIO_ROOT / "fora-do-roteiro"))

# Carrega variáveis de ambiente de .env se existir
env_path = BASE_DIR / "config" / ".env"
if not env_path.exists():
    env_path = BASE_DIR / ".env"
if not env_path.exists():
    env_path = STUDIO_ROOT / ".env"
if env_path.exists():
    with open(env_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if "=" in line and not line.startswith("#"):
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip())

# Token fornecido pelo usuário (via variável de ambiente ou .env)
DISCORD_TOKEN = os.getenv("DISCORD_BOT_TOKEN")

# Configuração de Intents
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

async def run_antigravity_query(prompt: str) -> str:
    """Executa a query no Antigravity CLI mantendo contexto."""
    agy_default = Path.home() / "AppData" / "Local" / "agy" / "bin" / "agy.exe"
    agy_bin = shutil.which("agy") or shutil.which("agy.exe") or (str(agy_default) if agy_default.exists() else "agy")
    cmd = [
        agy_bin,
        "--add-dir", WORKSPACE_STUDIO,
        "--dangerously-skip-permissions",
        "--continue",
        "-p", prompt
    ]

    try:
        kwargs = {
            "cwd": WORKSPACE_STUDIO,
            "stdin": asyncio.subprocess.DEVNULL,
            "stdout": asyncio.subprocess.PIPE,
            "stderr": asyncio.subprocess.PIPE,
        }
        if sys.platform == "win32":
            kwargs["creationflags"] = subprocess.CREATE_NO_WINDOW

        proc = await asyncio.create_subprocess_exec(*cmd, **kwargs)
        stdout, stderr = await proc.communicate()

        output = stdout.decode("utf-8", errors="replace").strip()
        if not output and stderr:
            output = f"⚠️ [Antigravity STDERR]:\n{stderr.decode('utf-8', errors='replace').strip()}"

        return output or "Boss não retornou texto."
    except Exception as e:
        return f"❌ Erro ao invocar Antigravity: {e}"

def split_message(text: str, max_length: int = 1950):
    chunks = []
    while len(text) > max_length:
        split_idx = text.rfind("\n", 0, max_length)
        if split_idx == -1:
            split_idx = max_length
        chunks.append(text[:split_idx])
        text = text[split_idx:].lstrip()
    if text:
        chunks.append(text)
    return chunks

@bot.event
async def on_ready():
    print("=" * 60, flush=True)
    print(f"🎩 Boss Discord Bot online como: {bot.user} (ID: {bot.user.id})", flush=True)
    print(f"Servidores conectados: {len(bot.guilds)}", flush=True)
    for g in bot.guilds:
        print(f" - {g.name} (ID: {g.id})", flush=True)
    print("=" * 60, flush=True)

    await bot.change_presence(
        activity=discord.Activity(type=discord.ActivityType.listening, name="ordens do Criador | @Boss")
    )

    greeting = (
        "🎬 **DevNoleto YouTube Studio · Serviços Operacionais Iniciados!** 🚀\n\n"
        "Olá Ramon! Serviços iniciados com sucesso aqui em casa:\n\n"
        "🟢 **Boss Discord Bot:** Online e conectado (ouvindo em tempo real via DM e canal dark).\n"
        "🏛️ **Códice Corporativo:** 24 episódios mapeados · Ep 10 *A Dinastia Gucci* com roteiro visual, capas de atos e assets organizados.\n"
        "🎭 **Fora do Roteiro:** Hub de Cultura Pop & Séries estruturado no monorepo.\n"
        "☁️ **Google Drive & GitHub:** Estrutura unificada e sincronizada.\n\n"
        "💬 **Pronto para os trabalhos:** Pode enviar roteiros, dúvidas, disparar renderizações ou me passar ordens por aqui marcando `@Boss` ou direto na DM!"
    )

    sent = False
    for guild in bot.guilds:
        # 1. Envia no canal #dark-chanel🥸 se existir
        target_channel = None
        for ch in guild.text_channels:
            if "dark" in ch.name.lower():
                target_channel = ch
                break

        if not target_channel:
            target_channel = guild.system_channel
        if not target_channel or not target_channel.permissions_for(guild.me).send_messages:
            for ch in guild.text_channels:
                if ch.permissions_for(guild.me).send_messages:
                    target_channel = ch
                    break

        if target_channel:
            try:
                await target_channel.send(greeting)
                print(f"📢 Mensagem de boas-vindas enviada no canal: #{target_channel.name} ({guild.name})", flush=True)
                sent = True
            except Exception as e:
                print(f"⚠️ Não foi possível enviar no canal #{target_channel.name}: {e}", flush=True)

        # 2. Envia DM direta para o Dono do Servidor (você)
        try:
            owner = guild.owner
            if not owner and guild.owner_id:
                owner = await bot.fetch_user(guild.owner_id)
            if owner:
                dm = await owner.create_dm()
                await dm.send(greeting)
                print(f"📩 Mensagem direta (DM) enviada para o Dono: {owner.name} ({owner.id})", flush=True)
                sent = True
        except Exception as e:
            print(f"ℹ️ Não foi possível enviar DM para o dono: {e}", flush=True)

    if not sent:
        print("ℹ️ O bot ainda não está em nenhum servidor ou não tem canal com permissão de envio.", flush=True)

@bot.event
async def on_guild_join(guild: discord.Guild):
    print(f"🎉 O bot acabou de entrar no servidor: {guild.name} (ID: {guild.id})", flush=True)
    greeting = (
        "🎩 **Boss (Antigravity) Online!**\n\n"
        "Conexão com o servidor estabelecida com sucesso.\n"
        "Estou conectado aos projetos `Codice-Corporativo` e `Canal Dark`.\n"
        "Pode me enviar suas ordens marcando `@Boss` ou diretamente por Mensagem Direta (DM)!"
    )
    target_channel = guild.system_channel
    if not target_channel or not target_channel.permissions_for(guild.me).send_messages:
        for ch in guild.text_channels:
            if ch.permissions_for(guild.me).send_messages:
                target_channel = ch
                break

    if target_channel:
        try:
            await target_channel.send(greeting)
            print(f"📢 Mensagem de boas-vindas enviada no canal: #{target_channel.name} ({guild.name})", flush=True)
        except Exception as e:
            print(f"⚠️ Erro ao enviar mensagem no #{target_channel.name}: {e}", flush=True)

    try:
        owner = guild.owner
        if not owner and guild.owner_id:
            owner = await bot.fetch_user(guild.owner_id)
        if owner:
            dm = await owner.create_dm()
            await dm.send(greeting)
            print(f"📩 Mensagem direta (DM) enviada para o Dono: {owner.name}", flush=True)
    except Exception as e:
        print(f"ℹ️ Erro ao enviar DM para o dono no join: {e}", flush=True)

@bot.event
async def on_message(message: discord.Message):
    if message.author == bot.user:
        return

    # Processa comandos prefixados como !status, !ep02, !sync
    if message.content.startswith(bot.command_prefix):
        await bot.process_commands(message)
        return

    is_dm = isinstance(message.channel, discord.DMChannel)
    is_mentioned = bot.user in message.mentions

    if is_dm or is_mentioned:
        user_prompt = message.content.replace(f"<@{bot.user.id}>", "").strip()
        if not user_prompt:
            await message.reply("🎩 Sim? Pode enviar sua ordem ou dúvida, o Boss está ouvindo.")
            return

        print(f"📩 [{message.author.name}]: {user_prompt}", flush=True)

        async with message.channel.typing():
            response = await run_antigravity_query(user_prompt)

        chunks = split_message(response)
        for i, chunk in enumerate(chunks):
            if i == 0:
                await message.reply(chunk)
            else:
                await message.channel.send(chunk)

@bot.command(name="status")
async def cmd_status(ctx):
    try:
        status_script = STUDIO_ROOT / "_studio" / "scripts" / "studio_status.py"
        res = subprocess.check_output([sys.executable, str(status_script)], stderr=subprocess.STDOUT).decode("utf-8")
        await ctx.reply(f"```{res}```")
    except Exception as e:
        await ctx.reply(f"Erro ao obter status: {e}")

@bot.command(name="sync")
async def cmd_sync(ctx):
    async with ctx.typing():
        proc = await asyncio.create_subprocess_shell(
            f'git -C "{STUDIO_ROOT}" pull origin dev',
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )
        stdout, stderr = await proc.communicate()
        out = stdout.decode("utf-8", errors="replace").strip() or stderr.decode("utf-8", errors="replace").strip()
        await ctx.reply(f"🔄 **Sincronização com GitHub executada:**\n```{out}```")

if __name__ == "__main__":
    if not DISCORD_TOKEN:
        print("❌ ERRO: DISCORD_BOT_TOKEN não encontrado! Defina no arquivo .env ou como variável de ambiente.", file=sys.stderr)
        sys.exit(1)
    bot.run(DISCORD_TOKEN)
