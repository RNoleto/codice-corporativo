import sys
import json
import urllib.parse
from pathlib import Path
from google_auth_oauthlib.flow import InstalledAppFlow

BASE_DIR = Path(__file__).resolve().parent.parent
SECRETS_FILE = BASE_DIR / "client_secrets.json"
STATE_FILE = BASE_DIR / "tools" / "oauth_state" / "youtube_flow.json"
TOKEN_FILE = BASE_DIR / "token.json"

def process_code_or_url(input_str: str):
    input_str = input_str.strip()
    
    # Se for uma URL completa, extrai o parâmetro 'code'
    if "code=" in input_str:
        parsed = urllib.parse.urlparse(input_str)
        qs = urllib.parse.parse_qs(parsed.query)
        if "code" in qs:
            code = qs["code"][0]
        else:
            # Fallback regex/split
            code = input_str.split("code=")[1].split("&")[0]
    else:
        code = input_str

    code = urllib.parse.unquote(code)
    print(f"🔑 Código extraído: {code[:15]}... (len={len(code)})")

    with open(STATE_FILE, "r", encoding="utf-8") as f:
        flow_data = json.load(f)

    flow = InstalledAppFlow.from_client_secrets_file(
        str(SECRETS_FILE),
        scopes=flow_data["scopes"],
        redirect_uri="http://localhost:8080/"
    )
    
    # Restaura o code_verifier do PKCE
    if flow_data.get("code_verifier"):
        flow.code_verifier = flow_data["code_verifier"]

    flow.fetch_token(code=code)
    creds = flow.credentials

    with open(TOKEN_FILE, "w", encoding="utf-8") as f:
        f.write(creds.to_json())

    print(f"✅ Token salvo com sucesso em {TOKEN_FILE}!")
    
    # Testa canal do YouTube
    from googleapiclient.discovery import build
    service = build("youtube", "v3", credentials=creds)
    resp = service.channels().list(mine=True, part="snippet,statistics").execute()
    if resp.get("items"):
        ch = resp["items"][0]
        print(f"🎉 Conectado ao canal: {ch['snippet']['title']} (ID: {ch['id']})")
    else:
        print("⚠️ Conectado, mas nenhum canal retornado em mine=True.")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        process_code_or_url(sys.argv[1])
    else:
        print("Uso: python process_oauth_callback.py <code_ou_url>")
