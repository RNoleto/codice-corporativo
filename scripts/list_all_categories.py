import urllib.request
import re

url = "https://www.epidemicsound.com/sound-effects/"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req) as resp:
    html = resp.read().decode('utf-8')

cats = re.findall(r'href="(/sound-effects/categories/[^"]+)"', html)
print(f"Total categories on Epidemic Sound: {len(set(cats))}")
for c in sorted(set(cats)):
    print(c)
