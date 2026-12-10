"""
YouTube Uploader & Channel Manager · Códice Corporativo
Automação de upload, definição de metadados, thumbnails e verificação de canal.
"""

import os
import sys
import json
import time
import shutil
import tempfile
from pathlib import Path
import google.auth.exceptions
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload

BASE_DIR = Path(__file__).resolve().parent.parent

def _resolve_cred(name):
    for p in [
        BASE_DIR.parent / name,
        BASE_DIR.parent / "config" / "credentials" / name,
        BASE_DIR / "config" / "credentials" / name,
        BASE_DIR / "config" / name,
        BASE_DIR / name,
    ]:
        if p.exists():
            return p
    return BASE_DIR / "config" / "credentials" / name

CLIENT_SECRETS_FILE = _resolve_cred("client_secrets.json")
TOKEN_FILE = _resolve_cred("token.json")

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube",
    "https://www.googleapis.com/auth/youtube.force-ssl"
]

class YouTubeUploader:
    def __init__(self, client_secrets_path=CLIENT_SECRETS_FILE, token_path=TOKEN_FILE, channel: str | None = None):
        self.client_secrets_path = Path(client_secrets_path)
        self.token_path = Path(token_path)
        self.service = None
        self._tmp_dir: Path | None = None
        if channel is not None:
            self._load_from_vault(channel)

    def _load_from_vault(self, channel: str) -> None:
        from secrets_manager import CredentialStore

        store = CredentialStore(channel)
        client_secret = store.get_secret("drive.client_secrets")
        token = store.get_secret("youtube.token")
        tmp_dir = Path(tempfile.mkdtemp(prefix=f"youtube-{channel}-"))
        secret_path = tmp_dir / "client_secrets.json"
        token_path = tmp_dir / "token.json"
        secret_path.write_text(client_secret, encoding="utf-8")
        token_path.write_text(token, encoding="utf-8")
        self.client_secrets_path = secret_path
        self.token_path = token_path
        self._tmp_dir = tmp_dir

    @classmethod
    def from_vault(cls, channel: str):
        """Cria um uploader usando o Windows Credential Manager para as credenciais do canal."""
        from secrets_manager import CredentialStore

        store = CredentialStore(channel)
        client_secret = store.get_secret("drive.client_secrets")
        token = store.get_secret("youtube.token")
        tmp_dir = Path(tempfile.mkdtemp(prefix=f"youtube-{channel}-"))
        secret_path = tmp_dir / "client_secrets.json"
        token_path = tmp_dir / "token.json"
        secret_path.write_text(client_secret, encoding="utf-8")
        token_path.write_text(token, encoding="utf-8")
        manager = cls(secret_path, token_path)
        manager._tmp_dir = tmp_dir
        return manager

    def close(self) -> None:
        if self._tmp_dir is not None:
            shutil.rmtree(self._tmp_dir, ignore_errors=True)
            self._tmp_dir = None

    def authenticate(self):
        """Autentica o canal via OAuth 2.0 salvando o token.json para execuções futuras."""
        creds = None
        try:
            if self.token_path.exists():
                try:
                    creds = Credentials.from_authorized_user_file(str(self.token_path), SCOPES)
                except Exception as e:
                    print(f"[Aviso] Falha ao ler token existente: {e}")
                    creds = None

            if not creds or not creds.valid:
                if creds and creds.expired and creds.refresh_token:
                    try:
                        print("🔄 Renovando token de acesso do YouTube...")
                        creds.refresh(Request())
                    except Exception as e:
                        print(f"[Aviso] Erro ao renovar token: {e}. Solicitando novo login...")
                        creds = None

                if not creds:
                    if not self.client_secrets_path.exists():
                        raise FileNotFoundError(
                            f"Arquivo '{self.client_secrets_path.name}' não encontrado em {self.client_secrets_path.parent}."
                        )
                    print("\n=======================================================")
                    print("🔑 INICIANDO AUTORIZAÇÃO DO CANAL NO YOUTUBE (OAUTH 2.0)")
                    print("Uma janela/aba do seu navegador será aberta para você aprovar o acesso.")
                    print("=======================================================\n", flush=True)
                    flow = InstalledAppFlow.from_client_secrets_file(str(self.client_secrets_path), SCOPES)
                    creds = flow.run_local_server(port=0, prompt="consent", access_type="offline", open_browser=True)

                if self._tmp_dir is not None:
                    self.token_path.write_text(creds.to_json(), encoding="utf-8")
                else:
                    with open(self.token_path, "w", encoding="utf-8") as token_file:
                        token_file.write(creds.to_json())
                    print("✓ Token de acesso salvo com sucesso em 'token.json'.")
        finally:
            self.close()

        self.service = build("youtube", "v3", credentials=creds)
        return self.service

    def get_channel_info(self):
        """Retorna detalhes do canal autenticado para conferência."""
        if not self.service:
            self.authenticate()

        request = self.service.channels().list(
            mine=True,
            part="snippet,contentDetails,statistics"
        )
        response = request.execute()

        if not response.get("items"):
            return None

        channel = response["items"][0]
        snippet = channel.get("snippet", {})
        stats = channel.get("statistics", {})

        return {
            "id": channel.get("id"),
            "title": snippet.get("title"),
            "description": snippet.get("description"),
            "custom_url": snippet.get("customUrl", ""),
            "subscribers": stats.get("subscriberCount", "0"),
            "videos": stats.get("videoCount", "0"),
            "views": stats.get("viewCount", "0"),
            "published_at": snippet.get("publishedAt", "")
        }

    def update_channel_description(self, new_description):
        """Atualiza a descrição oficial (Sobre) do canal via YouTube Data API v3 (limite 1000 caracteres)."""
        if not self.service:
            self.authenticate()

        res = self.service.channels().list(mine=True, part="brandingSettings").execute()
        if not res.get("items"):
            raise ValueError("Canal não encontrado.")

        channel_id = res["items"][0]["id"]
        # Limite rígido da API do YouTube para descrição do canal é de 1000 caracteres
        clean_desc = new_description[:1000]

        update_res = self.service.channels().update(
            part="brandingSettings",
            body={
                "id": channel_id,
                "brandingSettings": {
                    "channel": {
                        "description": clean_desc
                    }
                }
            }
        ).execute()

        print("✓ Descrição do canal atualizada com sucesso no YouTube!")
        return update_res.get("brandingSettings", {}).get("channel", {}).get("description", "")

    def update_channel_banner(self, banner_path):
        """Faz o upload do banner oficial (2560x1440) e atualiza o canal via YouTube Data API v3."""
        if not self.service:
            self.authenticate()

        banner_path = Path(banner_path)
        if not banner_path.exists():
            raise FileNotFoundError(f"Banner não encontrado: {banner_path}")

        print(f"🖼️ Fazendo upload do Banner do Canal: {banner_path.name}...")
        media = MediaFileUpload(str(banner_path), mimetype="image/jpeg", resumable=True)
        banner_res = self.service.channelBanners().insert(media_body=media).execute()
        banner_url = banner_res.get("url")

        res = self.service.channels().list(mine=True, part="brandingSettings").execute()
        if not res.get("items"):
            raise ValueError("Canal não encontrado.")
        channel_id = res["items"][0]["id"]
        current_title = res["items"][0].get("brandingSettings", {}).get("channel", {}).get("title", "Códice Corporativo")

        self.service.channels().update(
            part="brandingSettings",
            body={
                "id": channel_id,
                "brandingSettings": {
                    "channel": {
                        "title": current_title
                    },
                    "image": {
                        "bannerExternalUrl": banner_url
                    }
                }
            }
        ).execute()

        print(f"✓ Banner atualizado com sucesso no YouTube! (URL: {banner_url})")
        return banner_url

    def set_channel_watermark(self, watermark_path):
        """Define a marca-d'água oficial (150x150 PNG) em todos os vídeos do canal."""
        if not self.service:
            self.authenticate()

        watermark_path = Path(watermark_path)
        if not watermark_path.exists():
            raise FileNotFoundError(f"Marca-d'água não encontrada: {watermark_path}")

        res = self.service.channels().list(mine=True, part="id").execute()
        if not res.get("items"):
            raise ValueError("Canal não encontrado.")
        channel_id = res["items"][0]["id"]

        print(f"🔘 Enviando Marca-d'água oficial para o canal: {watermark_path.name}...")
        media = MediaFileUpload(str(watermark_path), mimetype="image/png", resumable=False)
        body = {
            "timing": {
                "type": "offsetFromStart",
                "offsetMs": "0"
            },
            "position": {
                "type": "corner",
                "cornerPosition": "bottomRight"
            }
        }
        try:
            req = self.service.watermarks().set(channelId=channel_id, body=body, media_body=media)
            req.headers["accept-encoding"] = "identity"
            req.execute()
        except ValueError as e:
            if "range() arg 3 must not be zero" in str(e):
                pass
            else:
                raise

        print("✓ Marca-d'água oficial ativada com sucesso em todos os vídeos do canal!")
        return True

    def upload_video(self, file_path, title, description, tags=None, category_id="27",
                     privacy_status="unlisted", thumbnail_path=None, publish_at=None):
        """
        Faz o upload de um vídeo completo para o YouTube com suporte a resumo,
        status de privacidade, agendamento (publishAt), tags, descrição e thumbnail opcional.
        
        category_id padrão: 27 (Educação / Documentários)
        privacy_status padrão: 'unlisted'
        publish_at: Timestamp ISO 8601 UTC (ex: '2026-11-20T21:00:00Z'). 
                    Se informado, o privacyStatus é forçado para 'private' conforme exigido pela API do YouTube.
        """
        if not self.service:
            self.authenticate()

        file_path = Path(file_path)
        if not file_path.exists():
            raise FileNotFoundError(f"Vídeo não encontrado: {file_path}")

        if tags is None:
            tags = [
                "Códice Corporativo", "História dos Negócios", "Documentário",
                "Adidas vs Puma", "Irmãos Dassler", "Corporações", "Empreendedorismo",
                "Adolf Dassler", "Rudolf Dassler", "Pacto Pelé", "Milagre de Berna"
            ]

        # Configuração de status e agendamento
        effective_privacy = "private" if publish_at else privacy_status
        status_body = {
            "privacyStatus": effective_privacy,
            "selfDeclaredMadeForKids": False
        }
        if publish_at:
            status_body["publishAt"] = publish_at

        body = {
            "snippet": {
                "title": title[:100],
                "description": description,
                "tags": tags,
                "categoryId": str(category_id)
            },
            "status": status_body
        }

        media = MediaFileUpload(
            str(file_path),
            mimetype="video/mp4",
            chunksize=5 * 1024 * 1024,
            resumable=True
        )

        request = self.service.videos().insert(
            part="snippet,status",
            body=body,
            media_body=media
        )

        print(f"\n🚀 Iniciando upload para o YouTube: '{title}'")
        print(f"📦 Arquivo: {file_path.name} ({file_path.stat().st_size / (1024*1024):.1f} MB)")
        print(f"🔒 Privacidade inicial: {effective_privacy.upper()}")
        if publish_at:
            print(f"📅 Agendamento de estreia: {publish_at} (UTC)")

        response = None
        while response is None:
            status, response = request.next_chunk()
            if status:
                progress = int(status.progress() * 100)
                print(f"   [Upload] Progresso: {progress}%", end="\r", flush=True)

        video_id = response.get("id")
        video_url = f"https://youtu.be/{video_id}"
        studio_url = f"https://studio.youtube.com/video/{video_id}/edit"
        print(f"\n🎉 VÍDEO ENVIADO COM SUCESSO!")
        print(f"🔗 Link Direto: {video_url}")
        print(f"⚙️ YouTube Studio: {studio_url}")

        if thumbnail_path:
            self.set_thumbnail(video_id, thumbnail_path)

        return {
            "video_id": video_id,
            "url": video_url,
            "studio_url": studio_url,
            "response": response
        }

    def update_video_schedule(self, video_id, publish_at):
        """Atualiza a data/hora agendada de publicação (publishAt UTC) de um vídeo existente no YouTube."""
        if not self.service:
            self.authenticate()

        body = {
            "id": video_id,
            "status": {
                "privacyStatus": "private",
                "publishAt": publish_at,
                "selfDeclaredMadeForKids": False
            }
        }

        # Tentar com retry em caso de 503 / Backend Error
        max_retries = 3
        for attempt in range(max_retries):
            try:
                updated = self.service.videos().update(part="status", body=body).execute()
                print(f"✓ Agendamento do vídeo {video_id} atualizado com sucesso para: {publish_at} (UTC)")
                return updated
            except HttpError as e:
                if e.resp.status in [500, 502, 503, 504] and attempt < max_retries - 1:
                    print(f"[Aviso] Tentativa {attempt + 1} falhou com {e.resp.status} (Backend Error). Aguardando 3s...")
                    time.sleep(3)
                else:
                    raise

    def set_thumbnail(self, video_id, thumbnail_path):
        """Define a miniatura / capa de um vídeo."""
        if not self.service:
            self.authenticate()

        thumbnail_path = Path(thumbnail_path)
        if not thumbnail_path.exists():
            print(f"[Aviso] Thumbnail não encontrada: {thumbnail_path}")
            return False

        print(f"🖼️ Enviando Thumbnail: {thumbnail_path.name}...")
        try:
            self.service.thumbnails().set(
                videoId=video_id,
                media_body=MediaFileUpload(str(thumbnail_path), mimetype="image/jpeg")
            ).execute()
            print("✓ Thumbnail definida com sucesso!")
            return True
        except HttpError as e:
            print(f"❌ Erro ao enviar thumbnail: {e}")
            return False

def main():
    import argparse
    parser = argparse.ArgumentParser(description="YouTube Uploader - Códice Corporativo")
    parser.add_argument("--verify", action="store_true", help="Autentica e exibe dados do canal conectado")
    parser.add_argument("--upload", type=str, help="Caminho do arquivo de vídeo para upload")
    parser.add_argument("--title", type=str, help="Título do vídeo")
    parser.add_argument("--desc", type=str, default="", help="Descrição do vídeo")
    parser.add_argument("--thumb", type=str, help="Caminho da imagem de miniatura")
    parser.add_argument("--privacy", type=str, default="unlisted", choices=["private", "unlisted", "public"], help="Privacidade do vídeo")
    parser.add_argument("--schedule", "--publish-at", dest="publish_at", type=str, help="Data/hora UTC em formato ISO 8601 (ex: 2026-11-20T21:00:00Z) para agendamento")
    parser.add_argument("--video-id", type=str, help="ID de um vídeo existente para atualizar agendamento ou thumbnail")
    parser.add_argument("--tags", type=str, help="Tags separadas por vírgula para o vídeo")
    parser.add_argument("--update-channel-desc", type=str, help="Novo texto para a descrição oficial do canal")
    parser.add_argument("--desc-file", type=str, help="Arquivo com o texto para a descrição (do vídeo se --upload, ou do canal se --update-channel-desc)")
    parser.add_argument("--video-desc-file", type=str, help="Arquivo específico com a descrição do vídeo")
    parser.add_argument("--banner", type=str, help="Caminho do banner (2560x1440) para definir no canal")
    parser.add_argument("--watermark", type=str, help="Caminho da marca-d'água (PNG) para definir no canal")
    args = parser.parse_args()

    uploader = YouTubeUploader()

    if args.banner:
        uploader.update_channel_banner(args.banner)
        if not args.watermark and not args.upload:
            return

    if args.watermark:
        uploader.set_channel_watermark(args.watermark)
        if not args.upload:
            return

    if args.update_channel_desc or (args.desc_file and not args.upload):
        if args.desc_file:
            with open(args.desc_file, "r", encoding="utf-8") as f:
                new_desc = f.read().strip()
        else:
            new_desc = args.update_channel_desc.strip()
        uploader.update_channel_description(new_desc)
        return

    if args.verify or len(sys.argv) == 1:
        info = uploader.get_channel_info()
        if info:
            print("\n================ CANAL CONECTADO ================")
            print(f"📺 Nome: {info['title']}")
            print(f"🆔 ID: {info['id']}")
            print(f"🌐 URL Personalizada: {info['custom_url'] or 'Nenhuma'}")
            print(f"👥 Inscritos: {info['subscribers']}")
            print(f"🎬 Vídeos Públicos: {info['videos']}")
            print(f"👁️ Visualizações Totais: {info['views']}")
            print("=================================================\n")
        else:
            print("❌ Nenhum canal encontrado para as credenciais fornecidas.")
        return

    if args.video_id:
        if args.publish_at:
            uploader.update_video_schedule(args.video_id, args.publish_at)
        if args.thumb:
            uploader.set_thumbnail(args.video_id, args.thumb)
        return

    if args.upload:
        title = args.title or Path(args.upload).stem
        video_desc = args.desc
        desc_file_to_use = args.video_desc_file or args.desc_file
        if desc_file_to_use:
            with open(desc_file_to_use, "r", encoding="utf-8") as f:
                video_desc = f.read().strip()

        tags_list = None
        if args.tags:
            tags_list = [t.strip() for t in args.tags.split(",") if t.strip()]

        uploader.upload_video(
            file_path=args.upload,
            title=title,
            description=video_desc,
            tags=tags_list,
            privacy_status=args.privacy,
            thumbnail_path=args.thumb,
            publish_at=args.publish_at
        )

if __name__ == "__main__":
    main()
