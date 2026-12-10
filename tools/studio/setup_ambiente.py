#!/usr/bin/env python3

"""
Bootstrap de Ambiente do Canal · YouTube Studio
Prepara um computador novo para o canal em que o script está localizado:
1. Verifica dependências Python (requirements.txt) e instala se solicitado (--install).
2. Valida FFmpeg, navegador Chromium e fontes do sistema.
3. Verifica se os segredos estão no Windows Credential Manager (sem cópias locais).
4. Exibe o status do canal.

Uso:
    python tools/studio/setup_ambiente.py
    python tools/studio/setup_ambiente.py --install
"""

import argparse
import importlib.util
import subprocess
import sys
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent.parent
CHANNEL_ID = "fora-do-roteiro" if "fora-do-roteiro" in REPO_DIR.name else "codice-corporativo"
REQ_FILE = REPO_DIR / "requirements.txt"
DRIVE_REG_FILE = REPO_DIR / "config" / "drive_registry.json"

sys.path.insert(0, str(REPO_DIR / "tools" / "studio"))
from studio_env import find_browser_executable, find_font, get_ffmpeg  # noqa: E402


def check_python_packages(auto_install: bool = False):
    print("\n1. Verificando dependências Python...")
    required = [
        ("googleapiclient", "google-api-python-client"),
        ("google.oauth2", "google-auth"),
        ("google_auth_oauthlib", "google-auth-oauthlib"),
        ("PIL", "pillow"),
        ("numpy", "numpy"),
        ("imageio_ffmpeg", "imageio-ffmpeg"),
        ("edge_tts", "edge-tts"),
        ("requests", "requests"),
        ("dotenv", "python-dotenv"),
    ]
    missing = [pkg for mod, pkg in required if importlib.util.find_spec(mod) is None]
    if not missing:
        print("  ✓ Todas as dependências Python essenciais estão instaladas.")
        return True

    print(f"  ⚠️ Pacotes ausentes: {', '.join(missing)}")
    if auto_install and REQ_FILE.exists():
        print("  ▶ Instalando dependências de requirements.txt...")
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", str(REQ_FILE)], check=True)
        print("  ✓ Dependências instaladas com sucesso.")
        return True
    print(f"  💡 Execute: pip install -r \"{REQ_FILE}\"")
    return False


def check_system_tools():
    print("\n2. Verificando FFmpeg, Navegador Chromium e Fontes...")
    try:
        ff = get_ffmpeg()
        print(f"  ✓ FFmpeg: {ff}")
    except Exception as e:
        print(f"  ❌ FFmpeg: {e}")

    try:
        br = find_browser_executable()
        print(f"  ✓ Navegador PDF: {br}")
    except Exception as e:
        print(f"  ⚠️ Navegador PDF: {e}")

    for kind in ("impact", "bold", "regular", "serif", "mono"):
        try:
            fp = find_font(kind)
            print(f"  ✓ Fonte ({kind}): {Path(fp).name}")
        except Exception as e:
            print(f"  ⚠️ Fonte ({kind}): {e}")


def check_secrets():
    print("\n3. Verificando segredos no Windows Credential Manager...")
    try:
        import keyring
        backend = keyring.get_keyring()
        print(f"  • Backend keyring: {backend.__class__.__name__}")
        print(f"  • Segredos de {CHANNEL_ID} devem estar no cofre local (sem cópias no Drive).")
        print("  • Use: python tools/import_secrets.py --channel " + CHANNEL_ID + " --apply")
    except Exception as e:
        print(f"  ⚠️ keyring indisponível: {e}")
        print("  Instale com: pip install keyring")


def check_drive_config():
    print("\n4. Verificando configuração de Drive...")
    if DRIVE_REG_FILE.exists():
        print(f"  ✓ drive_registry.json encontrado: {DRIVE_REG_FILE}")
    else:
        print(f"  ℹ️ drive_registry.json não encontrado em {DRIVE_REG_FILE}.")
        print("  Crie com os IDs das pastas do Drive deste canal antes de enviar arquivos.")


def main():
    parser = argparse.ArgumentParser(description="Bootstrap de Ambiente do Canal")
    parser.add_argument("--install", action="store_true", help="Instala dependências ausentes")
    args = parser.parse_args()

    print("\n" + "=" * 70)
    print(f"🎬 BOOTSTRAP DE AMBIENTE · {CHANNEL_ID.upper()}")
    print("=" * 70)
    print(f"📍 Repositório: {REPO_DIR}")

    check_python_packages(args.install)
    check_system_tools()
    check_secrets()
    check_drive_config()

    print("\n" + "=" * 70)
    print("✅ Bootstrap concluído. Execute: python tools/studio/studio_status.py")
    print("=" * 70 + "\n")


if __name__ == "__main__":
    main()