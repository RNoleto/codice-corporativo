import urllib.request
import re
import json

def get_track_title(uuid):
    url = f"https://www.epidemicsound.com/sound-effects/tracks/{uuid}/"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
    try:
        with urllib.request.urlopen(req) as resp:
            html = resp.read().decode('utf-8')
            m_title = re.search(r'<title>(.*?)</title>', html)
            t = m_title.group(1).replace(' | Epidemic Sound', '') if m_title else 'Unknown'
            # find mp3
            m_mp3 = re.findall(r'https://audiocdn\.epidemicsound\.com/lqmp3/[A-Za-z0-9]+\.mp3', html)
            mp3 = m_mp3[0] if m_mp3 else None
            return t, mp3, html
    except Exception as e:
        return str(e), None, ""

test_uuids = [
    "02caa2ac-4f9d-47df-8fce-77d4f8f0389c",
    "240e5b47-f13f-49e8-a66a-75720e0a2428",
    "3819ef1d-3800-43e4-96b1-f7fa0d0c3c10",
    "4f86e21f-48ab-4c19-b723-5d08361aaf0b",
    "54205daa-5627-4409-a4b9-1a974374ec71",
    "8b884170-f07c-4bc7-96a5-c03b7e7286b5",
    "a31824a4-5471-4106-959a-0e5bbe9f0a62",
    "d0ba83c3-79f2-4fd0-aa3b-6bf95f741f2a",
    "d106e784-e06e-4673-ae48-a36e145a715d",
    "e618c885-981a-4516-ba89-c3a61f29e9b1",
]

for u in test_uuids:
    t, mp3, _ = get_track_title(u)
    print(f"{u}: {t} | MP3: {bool(mp3)}")
