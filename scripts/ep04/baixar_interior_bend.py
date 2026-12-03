import urllib.request
import json
import ssl
from pathlib import Path

headers = {'User-Agent': 'CodiceCorporativoDocApp/1.0 (https://codicecorporativo.com; contact@codicecorporativo.com)'}
ctx = ssl._create_unverified_context()
acervo = Path(__file__).resolve().parent.parent.parent / "producao" / "ep04" / "acervo_bruto"

files = [
    ("File:Interior of last Blockbuster Video.jpg", "last_blockbuster_bend_interior.jpg"),
    ("File:The Last Blockbuster storefront.jpg", "last_blockbuster_storefront_day.jpg"),
]

for title, out_name in files:
    url = f"https://commons.wikimedia.org/w/api.php?action=query&titles={urllib.parse.quote(title)}&prop=imageinfo&iiprop=url&format=json"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, context=ctx) as r:
            data = json.loads(r.read().decode('utf-8'))
            for pid, p in data['query']['pages'].items():
                if 'imageinfo' in p:
                    img_url = p['imageinfo'][0]['url']
                    print(f"Baixando {title}...")
                    r_img = urllib.request.Request(img_url, headers=headers)
                    dest = acervo / out_name
                    with urllib.request.urlopen(r_img, context=ctx) as r_in, open(dest, 'wb') as f_out:
                        f_out.write(r_in.read())
                    print(f"✓ {out_name} salvo ({dest.stat().st_size} bytes)")
                    break
    except Exception as e:
        print(f"Erro em {title}: {e}")
