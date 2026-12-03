import urllib.request
import re

tracks_to_check = [
    # Whooshes
    "c36576a8-64a0-4596-bca2-24986e848295",
    "670ef60d-d379-4b2f-9b69-fb01c6532c33",
    "4aef897c-4e57-4776-9aed-04eaea6ee374",
    "f38e41df-ba86-4377-9eff-0830f0b3c2c6",
    "bf1e97b7-996e-4b60-9306-d595088f9b9c",
    # Office
    "d68b5419-0ee6-4347-8787-d56d58abbe1e",
    "dbf6dfc7-6c06-4dd0-9f26-b40e7b67eef8",
    "edfbe8a5-c4b4-4af0-879f-cddd7bea480c",
    "bf593c47-125c-4fef-b15b-bb3dce5a3002",
    "73ce077d-2167-4777-9efa-d9d9b91579f7",
]

for tid in tracks_to_check:
    url = f"https://www.epidemicsound.com/sound-effects/tracks/{tid}/"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req) as resp:
            html = resp.read().decode('utf-8')
            m_t = re.search(r'<title>(.*?)</title>', html)
            title = m_t.group(1).replace(' | Epidemic Sound', '') if m_t else "Unknown"
            print(f"{tid}: {title}")
    except Exception as e:
        print(f"Error {tid}: {e}")
