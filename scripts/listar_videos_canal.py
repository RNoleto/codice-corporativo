import sys
from pathlib import Path
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials

base = Path(__file__).resolve().parent.parent
token_path = next((p for p in [base / "config" / "credentials" / "token.json", base / "token.json", base.parent / "token.json"] if p.exists()), base / "token.json")
creds = Credentials.from_authorized_user_file(str(token_path))
yt = build("youtube", "v3", credentials=creds)

ch = yt.channels().list(mine=True, part="contentDetails").execute()
upl_id = ch["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
vids = yt.playlistItems().list(playlistId=upl_id, part="snippet,status", maxResults=20).execute()

print("=== VÍDEOS NO CANAL CÓDICE CORPORATIVO ===")
for item in vids.get("items", []):
    snip = item["snippet"]
    stat = item.get("status", {})
    vid_id = snip["resourceId"]["videoId"]
    print(f"• ID: {vid_id} | Título: {snip['title']} | Status: {stat.get('privacyStatus')} | Publicado: {snip.get('publishedAt')}")
