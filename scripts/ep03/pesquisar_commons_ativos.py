import urllib.request
import json
import ssl
import time
from pathlib import Path

headers = {
    'User-Agent': 'CodiceCorporativoDocApp/1.0 (https://codicecorporativo.com; contact@codicecorporativo.com)'
}
ctx = ssl._create_unverified_context()

def search_commons(query, limit=5):
    url = f"https://commons.wikimedia.org/w/api.php?action=query&generator=search&gsrsearch={urllib.parse.quote(query)}&gsrlimit={limit}&prop=imageinfo&iiprop=url|size&format=json"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, context=ctx) as r:
            data = json.loads(r.read().decode('utf-8'))
            results = []
            if 'query' in data and 'pages' in data['query']:
                for pid, p in data['query']['pages'].items():
                    if 'imageinfo' in p:
                        info = p['imageinfo'][0]
                        results.append({
                            'title': p['title'],
                            'url': info['url'],
                            'width': info.get('width', 0),
                            'height': info.get('height', 0),
                        })
            return results
    except Exception as e:
        print(f"Erro ao buscar '{query}': {e}")
        return []

queries = [
    "Stanford Research Park",
    "fingerprint scanner access control",
    "biometric door access",
    "empty modern office abandoned",
    "financial stock chart ticker",
    "Wall Street trading screen",
]

for q in queries:
    res = search_commons(q, 3)
    print(f"\nQuery: {q} ({len(res)} results)")
    for r in res:
        print(f"  • {r['title']} ({r['width']}x{r['height']}) -> {r['url']}")
    time.sleep(1)
