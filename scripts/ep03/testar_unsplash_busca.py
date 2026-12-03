import urllib.request
import json
import ssl
from pathlib import Path

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
ctx = ssl._create_unverified_context()

# We can query Unsplash's public search endpoint:
# https://unsplash.com/napi/search/photos?query=...&per_page=5
def search_unsplash(query):
    url = f"https://unsplash.com/napi/search/photos?query={urllib.parse.quote(query)}&per_page=3"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, context=ctx) as r:
            data = json.loads(r.read().decode('utf-8'))
            results = []
            for item in data.get('results', []):
                results.append({
                    'id': item['id'],
                    'desc': item.get('alt_description') or item.get('description'),
                    'url': item['urls']['regular']
                })
            return results
    except Exception as e:
        print(f"Erro ao buscar '{query}': {e}")
        return []

queries = [
    "biometric fingerprint scanner",
    "modern tech corporate office building exterior",
    "empty corporate office abandoned",
    "stock market financial chart screen"
]

for q in queries:
    res = search_unsplash(q)
    print(f"\nQuery: {q} ({len(res)} results)")
    for r in res:
        print(f"  • [{r['id']}] {r['desc']} -> {r['url'][:70]}...")
