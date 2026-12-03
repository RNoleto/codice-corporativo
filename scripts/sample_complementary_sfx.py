import urllib.request
import re
import json

target_categories = [
    ("whoosh", "https://www.epidemicsound.com/sound-effects/categories/designed/whoosh/"),
    ("camera", "https://www.epidemicsound.com/sound-effects/categories/communications/camera/"),
    ("typewriter", "https://www.epidemicsound.com/sound-effects/categories/communications/typewriter/"),
    ("paper_handle", "https://www.epidemicsound.com/sound-effects/categories/paper/handle/"),
    ("paper_impact", "https://www.epidemicsound.com/sound-effects/categories/paper/impact/"),
    ("clock_tick", "https://www.epidemicsound.com/sound-effects/categories/clocks/tick/"),
    ("heartbeat", "https://www.epidemicsound.com/sound-effects/categories/human/heartbeat/"),
    ("ui_glitch", "https://www.epidemicsound.com/sound-effects/categories/user-interface/glitch/"),
]

for tag, cat_url in target_categories:
    req = urllib.request.Request(cat_url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req) as resp:
            html = resp.read().decode('utf-8')
            tracks = list(set(re.findall(r'href="/sound-effects/tracks/([a-f0-9\-]{36})/"', html)))
            print(f"\n📁 [{tag.upper()}] {cat_url} ({len(tracks)} tracks):")
            for tid in tracks[:4]:
                # Fetch track title
                t_url = f"https://www.epidemicsound.com/sound-effects/tracks/{tid}/"
                try:
                    t_req = urllib.request.Request(t_url, headers={'User-Agent': 'Mozilla/5.0'})
                    with urllib.request.urlopen(t_req) as t_resp:
                        t_html = t_resp.read().decode('utf-8')
                        m = re.search(r'<title>(.*?)</title>', t_html)
                        title = m.group(1).replace(' | Epidemic Sound', '') if m else "Unknown"
                        print(f"   • ID: {tid} | {title} | URL: {t_url}")
                except Exception as te:
                    print(f"   • ID: {tid} (Erro ao ler: {te})")
    except Exception as e:
        print(f"Erro na categoria {tag}: {e}")
