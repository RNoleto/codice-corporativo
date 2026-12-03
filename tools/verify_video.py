import json
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from tools.youtube_uploader import YouTubeUploader

uploader = YouTubeUploader()
service = uploader.authenticate()

# Checar lista de uploads recentes do canal
ch_res = service.channels().list(mine=True, part="contentDetails").execute()
uploads_playlist_id = ch_res["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]

pl_items = service.playlistItems().list(
    playlistId=uploads_playlist_id,
    part="snippet,status",
    maxResults=5
).execute()

print("UPLOADS RECENTES NA PLAYLIST DO CANAL:")
for item in pl_items.get("items", []):
    print(" - ID:", item["snippet"]["resourceId"]["videoId"], "| Título:", item["snippet"]["title"], "| Privacy:", item["status"].get("privacyStatus"))

vid_id = "_QXRHMA6U5I"

# Remover vídeo anterior kauOH6clzGQ para não duplicar no canal
try:
    service.videos().delete(id="kauOH6clzGQ").execute()
    print("✓ Vídeo anterior (kauOH6clzGQ) removido com sucesso!")
except Exception as e:
    print("Aviso ao remover vídeo anterior:", e)

try:
    res = service.videos().list(part="snippet,status,processingDetails", id=vid_id).execute()
    print("Novo Vídeo Details:")
    print(json.dumps(res, indent=2))
except Exception as e:
    print("Erro ao consultar vídeo:", e)




# Let's also check if there are other videos or if we can see the playlistItem details
for item in pl_items.get("items", []):
    print("PlaylistItem full:")
    print(json.dumps(item, indent=2))


