import urllib.request
import re

categories = [
    "https://www.epidemicsound.com/sound-effects/categories/designed/whoosh/",
    "https://www.epidemicsound.com/sound-effects/categories/objects/office/",
    "https://www.epidemicsound.com/sound-effects/categories/objects/paper/",
    "https://www.epidemicsound.com/sound-effects/categories/designed/transition/",
]

for cat_url in categories:
    req = urllib.request.Request(cat_url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
    try:
        with urllib.request.urlopen(req) as resp:
            html = resp.read().decode('utf-8')
            tracks = re.findall(r'href="/sound-effects/tracks/([a-f0-9\-]{36})/"', html)
            print(f"Category: {cat_url.split('/')[-2]} -> Found {len(set(tracks))} tracks")
            for t_id in list(set(tracks))[:5]:
                # find title in html if possible
                m_t = re.search(rf'{t_id}.*?\"title\":\"([^\"]+)\"', html)
                title = m_t.group(1) if m_t else "Track"
                print(f"   • {t_id}: {title}")
    except Exception as e:
        print(f"Error for {cat_url}: {e}")
