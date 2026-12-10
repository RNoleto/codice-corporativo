"""
Google Drive Manager · Códice Corporativo
Automação de upload, organização de pastas e backup na nuvem (Google Drive).
"""

import os
import shutil
import sys
import json
import mimetypes
import tempfile
from pathlib import Path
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
TOKEN_DRIVE_FILE = _resolve_cred("token_drive.json")

SCOPES = [
    "https://www.googleapis.com/auth/drive"
]

STUDIO_ROOT_ID = "1ufoVlHhIWPzewYaC6kKw58lPJCyRZaOC"
CHANNEL_ROOT_ID = "1CB3pXZOWVW8faF5M9o3l1RCDG5JxBVh8"
EPISODES_FOLDER_ID = "16GVisk3TuaSPfGjJGdyVSSLX_B6Xie0d"
ROOT_FOLDER_NAME = "Episodios"

class GoogleDriveManager:
    def __init__(self, client_secrets_path=CLIENT_SECRETS_FILE, token_path=TOKEN_DRIVE_FILE, root_id=EPISODES_FOLDER_ID):
        self.client_secrets_path = Path(client_secrets_path)
        self.token_path = Path(token_path)
        self.root_folder_id = root_id
        self.service = None
        self._tmp_dir: Path | None = None

    @classmethod
    def from_vault(cls, channel: str, *, root_id: str = EPISODES_FOLDER_ID):
        """Cria um manager usando o Windows Credential Manager para acesso e token."""
        from secrets_manager import CredentialStore

        store = CredentialStore(channel)
        client_secret = store.get_secret("drive.client_secrets")
        token = store.get_secret("drive.token")
        tmp_dir = Path(tempfile.mkdtemp(prefix=f"gdrive-{channel}-"))
        secret_path = tmp_dir / "client_secrets.json"
        token_path = tmp_dir / "token_drive.json"
        secret_path.write_text(client_secret, encoding="utf-8")
        token_path.write_text(token, encoding="utf-8")
        manager = cls(secret_path, token_path, root_id=root_id)
        manager.service = None
        manager._tmp_dir = tmp_dir
        manager._vault_store = store
        return manager

    def close(self) -> None:
        if self._tmp_dir is not None:
            shutil.rmtree(self._tmp_dir, ignore_errors=True)
            self._tmp_dir = None

    def authenticate(self):
        """Autentica a conta Google Drive via OAuth 2.0 salvando o token_drive.json."""
        creds = None
        try:
            if not self.token_path.exists() and hasattr(self, "_vault_context"):
                secret_path, token_path = self._vault_context
                token_path.write_text(
                    Credentials.from_authorized_user_info(json.loads(token_path.read_text(encoding="utf-8")), SCOPES).to_json(),
                    encoding="utf-8",
                )
            if self.token_path.exists():
                try:
                    creds = Credentials.from_authorized_user_file(str(self.token_path), SCOPES)
                except Exception as e:
                    print(f"[Aviso] Falha ao ler token existente: {e}")
                    creds = None

            if not creds or not creds.valid:
                if creds and creds.expired and creds.refresh_token:
                    try:
                        print("🔄 Renovando token de acesso do Google Drive...")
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
                    print("🔑 INICIANDO AUTORIZAÇÃO DO GOOGLE DRIVE (OAUTH 2.0)")
                    print("Uma janela/aba do seu navegador será aberta para você aprovar o acesso.")
                    print("=======================================================\n", flush=True)
                    if hasattr(sys.stdout, "reconfigure"):
                        sys.stdout.reconfigure(line_buffering=True)
                    flow = InstalledAppFlow.from_client_secrets_file(str(self.client_secrets_path), SCOPES)
                    open_browser = os.getenv("OAUTH_NO_BROWSER", "0") != "1"
                    creds = flow.run_local_server(port=0, prompt="consent", access_type="offline", open_browser=open_browser)

                if hasattr(self, "_vault_context"):
                    secret_path, token_path = self._vault_context
                    token_path.write_text(creds.to_json(), encoding="utf-8")
                else:
                    with open(self.token_path, "w", encoding="utf-8") as token_file:
                        token_file.write(creds.to_json())
                    print("✓ Token de acesso do Drive salvo com sucesso em 'token_drive.json'.")
            if getattr(self, "_vault_store", None) is not None:
                self._vault_store.set_secret("drive.token", creds.to_json())
        finally:
            self.close()

        self.service = build("drive", "v3", credentials=creds)
        return self.service

    def get_root_folder(self):
        """Obtém ou valida a pasta raiz oficial informada pelo usuário."""
        if not self.service:
            self.authenticate()

        if self.root_folder_id:
            try:
                folder = self.service.files().get(
                    fileId=self.root_folder_id,
                    fields="id, name, webViewLink"
                ).execute()
                print(f"📁 Pasta Raiz vinculada: '{folder.get('name')}' (ID: {self.root_folder_id})")
                return folder["id"], folder.get("webViewLink", f"https://drive.google.com/drive/folders/{self.root_folder_id}")
            except Exception as e:
                print(f"⚠️ Não foi possível recuperar a pasta pelo ID {self.root_folder_id}: {e}")

        return self.get_or_create_folder(ROOT_FOLDER_NAME)

    def get_or_create_folder(self, folder_name, parent_id=None):
        """Localiza ou cria uma pasta no Google Drive."""
        if not self.service:
            self.authenticate()

        query = f"mimeType = 'application/vnd.google-apps.folder' and name = '{folder_name}' and trashed = false"
        if parent_id:
            query += f" and '{parent_id}' in parents"
        else:
            query += " and 'root' in parents"

        results = self.service.files().list(
            q=query,
            spaces="drive",
            fields="files(id, name, webViewLink)"
        ).execute()

        files = results.get("files", [])
        if files:
            print(f"📁 Pasta encontrada no Drive: '{folder_name}'")
            return files[0]["id"], files[0].get("webViewLink", "")

        # Cria a pasta caso não exista
        file_metadata = {
            "name": folder_name,
            "mimeType": "application/vnd.google-apps.folder"
        }
        if parent_id:
            file_metadata["parents"] = [parent_id]

        folder = self.service.files().create(
            body=file_metadata,
            fields="id, name, webViewLink"
        ).execute()

        print(f"📁 Nova pasta criada no Drive: '{folder_name}'")
        return folder.get("id"), folder.get("webViewLink", "")

    def upload_file(self, file_path, folder_id, custom_name=None):
        """Faz o upload de um arquivo com barra de progresso para a pasta indicada."""
        if not self.service:
            self.authenticate()

        file_path = Path(file_path)
        if not file_path.exists():
            raise FileNotFoundError(f"Arquivo não encontrado: {file_path}")

        name = custom_name or file_path.name
        mime_type, _ = mimetypes.guess_type(str(file_path))
        if not mime_type:
            mime_type = "application/octet-stream"

        file_metadata = {
            "name": name,
            "parents": [folder_id]
        }

        media = MediaFileUpload(
            str(file_path),
            mimetype=mime_type,
            chunksize=5 * 1024 * 1024,
            resumable=True
        )

        request = self.service.files().create(
            body=file_metadata,
            media_body=media,
            fields="id, name, webViewLink, size"
        )

        size_mb = file_path.stat().st_size / (1024 * 1024)
        print(f"⬆️  Enviando para o Drive: {name} ({size_mb:.1f} MB)...")

        response = None
        while response is None:
            status, response = request.next_chunk()
            if status:
                progress = int(status.progress() * 100)
                print(f"   [Drive] Progresso: {progress}%", end="\r", flush=True)

        print(f"\n   ✓ Concluído: {name}")
        return response

    def upload_episode_package(self, episode_title, files_dict):
        """
        Faz o upload de um pacote completo do episódio para o Google Drive.
        
        files_dict = {
            "video": path_to_mp4,
            "capa": path_to_thumb,
            "roteiro": path_to_script,
            "metadados": path_to_metadata_txt
        }
        """
        if not self.service:
            self.authenticate()

        # 1. Obter ou validar a pasta raiz oficial "Códice Corporativo"
        root_id, root_link = self.get_root_folder()

        # 2. Criar a subpasta do episódio
        ep_id, ep_link = self.get_or_create_folder(episode_title, parent_id=root_id)

        print(f"\n🚀 Sincronizando pacote do episódio com o Google Drive...")
        print(f"📂 Pasta do Episódio: {ep_link}\n")

        uploaded = {}
        for role, fpath in files_dict.items():
            if fpath and Path(fpath).exists():
                res = self.upload_file(fpath, ep_id)
                uploaded[role] = res

        print(f"\n🎉 PACOTE DO EPISÓDIO SINCRONIZADO COM SUCESSO!")
        print(f"🔗 Link da Pasta no Drive: {ep_link}")
        return {
            "root_folder_link": root_link,
            "episode_folder_link": ep_link,
            "files": uploaded
        }

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Google Drive Manager - Códice Corporativo")
    parser.add_argument("--verify", action="store_true", help="Autentica e verifica a pasta raiz no Drive")
    parser.add_argument("--upload-episode", type=str, help="Nome da subpasta do episódio")
    parser.add_argument("--video", type=str, help="Caminho do vídeo (.mp4)")
    parser.add_argument("--thumb", type=str, help="Caminho da imagem de capa (.jpg)")
    parser.add_argument("--roteiro", type=str, help="Caminho do roteiro (.md/.html)")
    parser.add_argument("--meta", type=str, help="Caminho do arquivo de metadados (.txt/.json)")
    args = parser.parse_args()

    manager = GoogleDriveManager()

    if args.verify or len(sys.argv) == 1:
        manager.authenticate()
        root_id, root_link = manager.get_root_folder()
        print("\n================ GOOGLE DRIVE CONECTADO ================")
        print(f"📁 Pasta Raiz Oficial: '{ROOT_FOLDER_NAME}'")
        print(f"🆔 ID da Pasta: {root_id}")
        print(f"🔗 Link no Drive: {root_link}")
        print("========================================================\n")
        return

    if args.upload_episode:
        files = {
            "video": args.video,
            "capa": args.thumb,
            "roteiro": args.roteiro,
            "metadados": args.meta
        }
        manager.upload_episode_package(args.upload_episode, files)

if __name__ == "__main__":
    main()
