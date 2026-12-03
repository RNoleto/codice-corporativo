import urllib.request
import json
import ssl
from pathlib import Path

headers = {
    'User-Agent': 'CodiceCorporativoDocApp/1.0 (https://codicecorporativo.com; contact@codicecorporativo.com)'
}
ctx = ssl._create_unverified_context()

def search_files(term):
    url = f"https://commons.wikimedia.org/w/api.php?action=query&list=search&srsearch={urllib.parse.quote(term)}&srnamespace=6&format=json"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, context=ctx) as r:
            data = json.loads(r.read().decode('utf-8'))
            print(f"\nSearch '{term}':")
            for item in data['query']['search'][:5]:
                print("  ", item['title'])
    except Exception as e:
        print("Erro:", e)

search_files("financial market trading screens")
search_files("empty office cubicles")
search_files("desktop medical analyzer laboratory")
