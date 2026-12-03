import urllib.request
import re
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SFX_DIR = BASE_DIR / "assets" / "sfx"
SFX_DIR.mkdir(parents=True, exist_ok=True)

TRACK_URLS = [
    "https://www.epidemicsound.com/sound-effects/tracks/6d82b75c-2d2f-40b3-9e1b-4d822c1173d5/",
    "https://www.epidemicsound.com/sound-effects/tracks/03557098-1363-4bf2-933e-8a40e9efd66b/",
    "https://www.epidemicsound.com/sound-effects/tracks/e2b2e819-5682-4de2-a1ca-e4951017f12e/",
    "https://www.epidemicsound.com/sound-effects/tracks/7aa69876-60e5-4d60-a1c6-dd48ce5edcc7/",
    "https://www.epidemicsound.com/sound-effects/tracks/c6e54f57-7077-498e-9fbd-f431582b69c3/",
    "https://www.epidemicsound.com/sound-effects/tracks/94b33f4d-8b03-49c3-8f28-ac3485d70e1a/",
    "https://www.epidemicsound.com/sound-effects/tracks/f26907ce-119c-4de5-b8c1-4c8171f800e2/",
    "https://www.epidemicsound.com/sound-effects/tracks/87fddb71-8128-45ce-bd48-2809b5486f1d/",
]

def inspect_track(url):
    track_uuid = url.strip("/").split("/")[-1]
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}
    )
    with urllib.request.urlopen(req) as resp:
        html = resp.read().decode("utf-8")
        
    title = ""
    desc = ""
    # Schema.org
    m_schema = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.DOTALL)
    for s in m_schema:
        try:
            d = json.loads(s)
            if "name" in d:
                title = d["name"]
            if "description" in d:
                desc = d["description"]
        except Exception:
            pass
            
    if not title:
        m_title = re.search(r"<title>(.*?)</title>", html)
        if m_title:
            title = m_title.group(1).replace(" | Epidemic Sound", "").strip()

    # Look for the exact mp3 audio file for this track in Next.js data push
    # Epidemic sound pages push track data with track uuid and lqmp3 url
    audio_url = ""
    # In self.__next_f.push lines:
    # Look for track_uuid in chunks
    chunks = re.findall(r'self\.__next_f\.push\(\[1,"(.*?)"\]\)', html, re.DOTALL)
    for c in chunks:
        c_unesc = c.replace('\\"', '"').replace('\\/', '/')
        if track_uuid in c_unesc:
            # find lqmp3 nearby
            m_mp3 = re.findall(r'https://audiocdn\.epidemicsound\.com/lqmp3/[A-Za-z0-9]+\.mp3', c_unesc)
            if m_mp3:
                audio_url = m_mp3[0]
                break
                
    if not audio_url:
        # Fallback to first lqmp3 match in html that appears near track_uuid
        # or search for all lqmp3
        all_mp3 = re.findall(r'https://audiocdn\.epidemicsound\.com/lqmp3/[A-Za-z0-9]+\.mp3', html)
        if all_mp3:
            audio_url = all_mp3[0]

    return {
        "uuid": track_uuid,
        "url": url,
        "title": title,
        "desc": desc,
        "audio_url": audio_url
    }

for u in TRACK_URLS:
    info = inspect_track(u)
    print(f"UUID: {info['uuid']}")
    print(f"  Title: {info['title']}")
    print(f"  Desc:  {info['desc']}")
    print(f"  Audio: {info['audio_url']}")
    print("-" * 50)
