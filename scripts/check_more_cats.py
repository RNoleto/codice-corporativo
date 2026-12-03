import urllib.request
import re

cats = [
    "https://www.epidemicsound.com/sound-effects/categories/objects/camera/",
    "https://www.epidemicsound.com/sound-effects/categories/objects/clock/",
    "https://www.epidemicsound.com/sound-effects/categories/designed/glitch/",
    "https://www.epidemicsound.com/sound-effects/categories/designed/sub-bass/",
]

for c in cats:
    req = urllib.request.Request(c, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req) as resp:
            html = resp.read().decode('utf-8')
            tracks = re.findall(r'href="/sound-effects/tracks/([a-f0-9\-]{36})/"', html)
            print(f"Cat: {c.split('/')[-2]} -> {len(set(tracks))} tracks")
            for tid in list(set(tracks))[:3]:
                # find title in html
                m = re.search(r'<title>(.*?)</title>', html)
                print(f"  • {tid}")
    except Exception as e:
        print(f"Error {c}: {e}")
