"""
Servidor MCP Oficial · Códice Corporativo (codice-studio)
Expõe ferramentas nativas para síntese de voz (Edge-TTS), upload e gestão no Google Drive,
agendamento no YouTube e consulta de memória/status do canal.
"""

import os
import sys
import json
import asyncio
from pathlib import Path

# Garante que o diretório base do projeto e tools estão no sys.path
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
sys.path.insert(0, str(BASE_DIR / "tools"))

from mcp.server.mcpserver import MCPServer
import edge_tts
from google_drive_manager import GoogleDriveManager
from youtube_uploader import YouTubeUploader

# Inicializa o servidor MCP
mcp = MCPServer(
    name="codice-studio",
    version="1.0.0",
    description="Servidor de ferramentas e esteira de produção audiovisual do canal Códice Corporativo"
)

# ----------------------------------------------------------------------
# 1. Ferramenta: Síntese Neural de Voz (Edge-TTS)
# ----------------------------------------------------------------------
@mcp.tool()
async def tts_synthesize(
    text: str,
    output_path: str,
    voice: str = "pt-BR-AntonioNeural",
    rate: str = "+0%",
    pitch: str = "+0Hz"
) -> str:
    """
    Sintetiza narração neural investigativa usando Edge-TTS (pt-BR-AntonioNeural).
    
    Args:
        text: Texto integral a ser narrado.
        output_path: Caminho completo de destino do arquivo de áudio (.mp3 ou .wav).
        voice: Voz neural (padrão oficial: pt-BR-AntonioNeural).
        rate: Ajuste de velocidade (ex: '+0%', '-5%').
        pitch: Ajuste de tom (ex: '+0Hz', '-2Hz').
    """
    try:
        out_file = Path(output_path)
        if not out_file.is_absolute():
            out_file = BASE_DIR / output_path
        out_file.parent.mkdir(parents=True, exist_ok=True)

        communicate = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch)
        await communicate.save(str(out_file))

        size_kb = out_file.stat().st_size / 1024
        return f"✓ Áudio sintetizado com sucesso: {out_file} ({size_kb:.1f} KB, voz: {voice})"
    except Exception as e:
        return f"❌ Erro ao sintetizar áudio: {str(e)}"

# ----------------------------------------------------------------------
# 2. Ferramenta: Upload e Organização no Google Drive
# ----------------------------------------------------------------------
@mcp.tool()
def drive_upload_file(
    file_path: str,
    episode_subfolder: str = "",
    custom_name: str = ""
) -> str:
    """
    Envia um arquivo diretamente para o Google Drive oficial do canal Códice Corporativo.
    
    Args:
        file_path: Caminho local do arquivo a ser enviado.
        episode_subfolder: Subpasta de destino dentro do episódio (ex: '01_MASTER_FINAL_1080P', '02_ROTEIRO_VISUAL_PDF', '03_THUMBNAILS_OFICIAIS').
        custom_name: Nome customizado do arquivo no Drive (opcional).
    """
    try:
        p = Path(file_path)
        if not p.is_absolute():
            p = BASE_DIR / file_path

        if not p.exists():
            return f"❌ Arquivo não encontrado: {p}"

        gdm = GoogleDriveManager()
        gdm.authenticate()
        root_id, _ = gdm.get_root_folder()

        target_parent_id = root_id
        if episode_subfolder:
            # Cria ou busca a subpasta
            target_parent_id = gdm.get_or_create_subfolder(root_id, episode_subfolder)

        file_id = gdm.upload_file(p, target_parent_id, custom_name=custom_name or p.name)
        return f"✓ Arquivo enviado com sucesso para o Drive!\nNome: {custom_name or p.name}\nID: {file_id}\nPasta ID: {target_parent_id}"
    except Exception as e:
        return f"❌ Erro no upload para o Google Drive: {str(e)}"

# ----------------------------------------------------------------------
# 3. Ferramenta: Status do Canal no YouTube
# ----------------------------------------------------------------------
@mcp.tool()
def youtube_get_channel_status() -> str:
    """
    Consulta o status oficial do canal Códice Corporativo no YouTube (inscritos, views, vídeos recentes e cota).
    """
    try:
        yt = YouTubeUploader()
        yt.authenticate()

        res = yt.service.channels().list(
            part="snippet,statistics,contentDetails",
            mine=True
        ).execute()

        items = res.get("items", [])
        if not items:
            return "⚠️ Nenhum canal encontrado para as credenciais ativas."

        ch = items[0]
        title = ch["snippet"]["title"]
        handle = ch["snippet"].get("customUrl", "")
        stats = ch.get("statistics", {})
        subscribers = stats.get("subscriberCount", "N/A")
        total_views = stats.get("viewCount", "N/A")
        total_videos = stats.get("videoCount", "N/A")

        return (
            f"🏛️ Canal: {title} ({handle})\n"
            f"👥 Inscritos: {subscribers}\n"
            f"👀 Visualizações Totais: {total_views}\n"
            f"🎬 Total de Vídeos: {total_videos}\n"
            f"✓ Autenticação YouTube OAuth: 100% Operacional!"
        )
    except Exception as e:
        return f"❌ Erro ao consultar canal no YouTube: {str(e)}"

# ----------------------------------------------------------------------
# 4. Ferramenta: Consulta da Memória e Grade de Publicação
# ----------------------------------------------------------------------
@mcp.tool()
def memory_get_status() -> str:
    """
    Lê o documento mestre de acompanhamento do canal (docs/MEMORY_CRONOGRAMA_E_STATUS.md)
    e retorna o catálogo consolidado de episódios produzidos e grade de agendamento.
    """
    try:
        mem_path = BASE_DIR / "docs" / "MEMORY_CRONOGRAMA_E_STATUS.md"
        if not mem_path.exists():
            return "⚠️ Arquivo de memória docs/MEMORY_CRONOGRAMA_E_STATUS.md não encontrado."

        content = mem_path.read_text(encoding="utf-8")
        lines = content.splitlines()

        # Extrai as seções de catálogo e grade
        resumo = []
        capturing = False
        for line in lines:
            if "## 📊 Catálogo de Episódios Produzidos" in line or "## 📅 Grade de Publicação" in line:
                capturing = True
            elif line.startswith("## ") and capturing and not ("Catálogo" in line or "Grade" in line):
                capturing = False
            
            if capturing:
                resumo.append(line)

        if not resumo:
            # Retorna as primeiras 60 linhas
            return "\n".join(lines[:60])

        return "\n".join(resumo)
    except Exception as e:
        return f"❌ Erro ao ler memória: {str(e)}"

# ----------------------------------------------------------------------
# 5. Ferramenta: Busca no Catálogo de SFX e Áudio
# ----------------------------------------------------------------------
@mcp.tool()
def sfx_search(query: str) -> str:
    """
    Busca efeitos sonoros (SFX) e faixas no catálogo oficial do canal (assets/sfx/catalogo_sfx_codice.json).
    
    Args:
        query: Termo de busca (ex: 'whoosh', 'bass', 'paper', 'dramatic', 'typewriter', 'hit').
    """
    try:
        cat_path = BASE_DIR / "assets" / "sfx" / "catalogo_sfx_codice.json"
        if not cat_path.exists():
            return "⚠️ Catálogo assets/sfx/catalogo_sfx_codice.json não encontrado."

        data = json.loads(cat_path.read_text(encoding="utf-8"))
        items = data if isinstance(data, list) else data.get("tracks", data.get("sfx", []))

        query_lower = query.lower()
        matches = []
        for item in items:
            name = item.get("slug", "") or item.get("name", "") or item.get("raw_title", "")
            cat = item.get("category", "")
            use_case = item.get("use_case", "")
            tags = " ".join(item.get("tags", []))
            full_str = f"{name} {cat} {use_case} {tags}".lower()
            if query_lower in full_str:
                fn = item.get("filename") or Path(item.get("file_path", "")).name
                matches.append(f"• [{cat}] {name} (Arquivo: {fn})\n  Uso: {use_case}")

        if not matches:
            return f"Nenhum SFX encontrado para a busca '{query}'."

        return f"Encontrados {len(matches)} SFX para '{query}':\n" + "\n".join(matches[:15])
    except Exception as e:
        return f"❌ Erro ao buscar SFX: {str(e)}"

# ----------------------------------------------------------------------
# Ponto de Entrada Stdio
# ----------------------------------------------------------------------
if __name__ == "__main__":
    mcp.run(transport="stdio")
