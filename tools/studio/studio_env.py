#!/usr/bin/env python3
"""
Helpers portáteis de ambiente · DevNoleto YouTube Studio.
Resolve dinamicamente raiz do estúdio, FFmpeg, navegador Chromium, fontes e credenciais
em qualquer computador (Windows, Linux ou macOS) e qualquer diretório de clone.
"""

import os
import shutil
from pathlib import Path

FONT_CANDIDATES = {
    "impact": [
        r"C:\Windows\Fonts\impact.ttf",
        "/System/Library/Fonts/Supplemental/Impact.ttf",
        "/usr/share/fonts/truetype/msttcorefonts/Impact.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ],
    "bold": [
        r"C:\Windows\Fonts\segoeuib.ttf",
        r"C:\Windows\Fonts\arialbd.ttf",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ],
    "regular": [
        r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arial.ttf",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ],
    "serif": [
        r"C:\Windows\Fonts\georgiab.ttf",
        r"C:\Windows\Fonts\georgia.ttf",
        r"C:\Windows\Fonts\timesbd.ttf",
        "/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    ],
    "mono": [
        r"C:\Windows\Fonts\consola.ttf",
        r"C:\Windows\Fonts\courbd.ttf",
        "/System/Library/Fonts/Menlo.ttc",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf",
    ],
}


def get_studio_root(start: str | Path | None = None) -> Path:
    """Encontra a raiz do repositório do canal procurando '.git' ou o legacy '_studio/config/studio.json'."""
    if env_root := os.environ.get("YOUTUBE_STUDIO_ROOT"):
        p = Path(env_root).expanduser().resolve()
        if p.exists():
            return p

    cur = Path(start or __file__).resolve()
    if cur.is_file():
        cur = cur.parent

    for parent in [cur, *cur.parents]:
        if (parent / "_studio" / "config" / "studio.json").exists():
            return parent
    for parent in [cur, *cur.parents]:
        if (parent / ".git").exists():
            return parent
    return Path(__file__).resolve().parent.parent.parent


def get_ffmpeg() -> str:
    """Retorna o executável FFmpeg (via imageio_ffmpeg ou PATH do sistema)."""
    try:
        import imageio_ffmpeg
        exe = imageio_ffmpeg.get_ffmpeg_exe()
        if exe and Path(exe).exists():
            return exe
    except Exception:
        pass
    if found := shutil.which("ffmpeg"):
        return found
    raise FileNotFoundError("FFmpeg não encontrado. Instale 'imageio-ffmpeg' ou adicione 'ffmpeg' ao PATH.")


def find_browser_executable() -> str:
    """Localiza Chrome, Edge, Brave ou Chromium em Windows, macOS ou Linux."""
    if env_bin := os.environ.get("CHROME_PATH"):
        if Path(env_bin).exists():
            return env_bin

    for cmd in ("google-chrome", "chromium", "chromium-browser", "msedge", "chrome", "brave"):
        if found := shutil.which(cmd):
            return found

    local_app = os.environ.get("LOCALAPPDATA", "")
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
        "/usr/bin/google-chrome",
        "/usr/bin/chromium",
        "/usr/bin/chromium-browser",
    ]
    if local_app:
        candidates.insert(2, str(Path(local_app) / "Google" / "Chrome" / "Application" / "chrome.exe"))

    for c in candidates:
        if Path(c).exists():
            return c
    raise FileNotFoundError("Nenhum navegador Chromium (Chrome/Edge/Brave) encontrado. Defina CHROME_PATH.")


def find_font(kind: str = "bold") -> str:
    """Retorna o caminho de fonte existente compatível com o sistema operacional atual."""
    key = kind.lower()
    win_dir = Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts"
    extra = []
    for cand in FONT_CANDIDATES.get(key, FONT_CANDIDATES["bold"]):
        if cand.startswith(r"C:\Windows\Fonts"):
            extra.append(str(win_dir / Path(cand).name))
        extra.append(cand)
    for c in extra:
        if Path(c).exists():
            return c
    # Fallback genérico em qualquer sistema
    for fallback in FONT_CANDIDATES["regular"]:
        if Path(fallback).exists():
            return fallback
    raise FileNotFoundError(f"Nenhuma fonte '{kind}' encontrada no sistema.")


def resolve_drive_credentials(studio_root: Path | None = None) -> tuple[Path, Path]:
    """Localiza client_secrets.json e token_drive.json no próprio repositório do canal.

    Um fallback legado opcional só é aceito quando YOUTUBE_LEGACY_STUDIO_ROOT estiver
    definido, para migração explícita do monorepo antigo.
    """
    root = studio_root or get_studio_root()
    search_dirs = [
        root / "config" / "credentials",
        root,
    ]
    if legacy_root := os.environ.get("YOUTUBE_LEGACY_STUDIO_ROOT"):
        legacy = Path(legacy_root)
        search_dirs.extend([
            legacy / "codice-corporativo" / "config" / "credentials",
            legacy / "fora-do-roteiro" / "config" / "credentials",
        ])
    cs = next((d / "client_secrets.json" for d in search_dirs if (d / "client_secrets.json").exists()), search_dirs[0] / "client_secrets.json")
    td = next((d / "token_drive.json" for d in search_dirs if (d / "token_drive.json").exists()), search_dirs[0] / "token_drive.json")
    return cs, td
