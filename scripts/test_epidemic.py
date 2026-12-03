import urllib.request
import json
import re

url = 'https://www.epidemicsound.com/sound-effects/tracks/6d82b75c-2d2f-40b3-9e1b-4d822c1173d5/'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'})
with urllib.request.urlopen(req) as resp:
    html = resp.read().decode('utf-8')

# Search for JSON blocks or scripts
scripts = re.findall(r'<script[^>]*>(.*?)</script>', html, re.DOTALL)
print(f'Total script tags: {len(scripts)}')

# Look for audiocdn links and their context
mp3_matches = re.findall(r'(https://audiocdn\.epidemicsound\.com/[^\s"\'<>]+)', html)
print(f'Audio CDN matches: {len(mp3_matches)}')
for m in set(mp3_matches):
    print('Audio URL:', m.rstrip('\\'))

# Search for track metadata in scripts
for s in scripts:
    if '6d82b75c-2d2f-40b3-9e1b-4d822c1173d5' in s or 'audiocdn' in s:
        print('Found script with track info, length:', len(s))
        if s.strip().startswith('{') or 'JSON.parse' in s or 'self.__next_f.push' in s:
            print('Script sample:', s[:300])
