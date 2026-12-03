"""
Preflight Check Único · Códice Corporativo
Valida FFmpeg, pastas essenciais, Google Drive (token_drive.json) e YouTube Brand Account (token.json).
Restaura automaticamente token.json do backup oficial do Drive caso tenha expirado ou sido revogado.
"""

import io
import json
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

import imageio_ffmpeg
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload
from tools.google_drive_manager import GoogleDriveManager
from tools.youtube_uploader import SCOPES as YT_SCOPES, YouTubeUploader

EXPECTED_CHANNEL_ID = "UCh0XXlS1_w84DDPtSw47ctQ"
DRIVE_BACKUP_TOKEN_ID = "14h5Br4SiEOJdNJPE7IMAXS7jWp6mPHnz"


def check_ffmpeg() -> str:
    exe = imageio_ffmpeg.get_ffmpeg_exe()
    if not Path(exe).exists():
        raise FileNotFoundError(f"FFmpeg não encontrado: {exe}")
    return exe


def check_drive() -> GoogleDriveManager:
    dm = GoogleDriveManager()
    dm.authenticate()
    return dm


def check_youtube(dm: GoogleDriveManager | None = None) -> dict:
    yt = YouTubeUploader()
    tok_path = yt.token_path

    def _try_existing(path: Path) -> Credentials | None:
        if not path.exists():
            return None
        creds = Credentials.from_authorized_user_file(str(path), YT_SCOPES)
        if not creds.valid and creds.expired and creds.refresh_token:
            creds.refresh(Request())
            path.write_text(creds.to_json(), encoding="utf-8")
        return creds if creds.valid else None

    creds = None
    try:
        creds = _try_existing(tok_path)
    except Exception as exc:
        print(f"[Preflight] token.json local inválido ({exc}); tentando backup do Drive...")

    if not creds and dm is not None:
        req = dm.service.files().get_media(fileId=DRIVE_BACKUP_TOKEN_ID)
        buf = io.BytesIO()
        dl = MediaIoBaseDownload(buf, req)
        done = False
        while not done:
            _, done = dl.next_chunk()
        data = json.loads(buf.getvalue().decode("utf-8"))
        creds = Credentials.from_authorized_user_info(data, YT_SCOPES)
        creds.refresh(Request())
        tok_path.write_text(creds.to_json(), encoding="utf-8")
        print(f"✓ token.json restaurado do Drive em {tok_path}")

    if not creds:
        raise RuntimeError("Não foi possível validar token.json nem restaurar do Drive; execute autenticação manual.")

    service = build("youtube", "v3", credentials=creds)
    ch = service.channels().list(mine=True, part="snippet,statistics").execute().get("items", [])
    if not ch:
        raise RuntimeError("Nenhum canal retornado pelo token do YouTube.")
    info = {
        "id": ch[0]["id"],
        "title": ch[0]["snippet"]["title"],
        "subscribers": ch[0]["statistics"].get("subscriberCount", "0"),
        "videos": ch[0]["statistics"].get("videoCount", "0"),
    }
    if info["id"] != EXPECTED_CHANNEL_ID:
        raise RuntimeError(f"Canal incorreto autenticado: {info['title']} ({info['id']})")
    return info


def main():
    print("=======================================================")
    print("🛫 PREFLIGHT CHECK · CÓDICE CORPORATIVO")
    print("=======================================================")
    ff = check_ffmpeg()
    print(f"✓ FFmpeg OK: {ff}")
    dm = check_drive()
    print("✓ Google Drive autenticado (token_drive.json)")
    yt_info = check_youtube(dm)
    print(f"✓ YouTube autenticado: {yt_info['title']} ({yt_info['id']}) | Vídeos públicos: {yt_info['videos']} | Inscritos: {yt_info['subscribers']}")
    print("✓ Tudo pronto para produção e publicação!")


if __name__ == "__main__":
    main()
