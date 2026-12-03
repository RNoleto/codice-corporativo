import urllib.request
import json
import ssl
import time
from pathlib import Path

headers = {
    'User-Agent': 'CodiceCorporativoDocApp/1.0 (https://codicecorporativo.com; contact@codicecorporativo.com)'
}
ctx = ssl._create_unverified_context()
acervo = Path(__file__).resolve().parent.parent.parent / "producao" / "ep04" / "acervo_bruto"
acervo.mkdir(parents=True, exist_ok=True)

files = [
    ("File:Blockbuster membership card.jpg", "blockbuster_membership_card.jpg"),
    ("File:Blockbuster Store Closing, Ypsilanti Township, Michigan.JPG", "blockbuster_store_closing_liquidation.jpg"),
    ("File:Blockbuster Video store Closing, Miami Beach Florida, November 2013.jpg", "blockbuster_closing_miami.jpg"),
    ("File:DVD-Video bottom-side.jpg", "dvd_disc_bottom.jpg"),
]

for title, out_name in files:
    dest = acervo / out_name
    if dest.exists() and dest.stat().st_size > 5000:
        print(f"✓ {out_name} já existe ({dest.stat().st_size} bytes)")
        continue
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
                    with urllib.request.urlopen(r_img, context=ctx) as r_in, open(dest, 'wb') as f_out:
                        f_out.write(r_in.read())
                    print(f"✓ {out_name} salvo ({dest.stat().st_size} bytes)")
                    time.sleep(1)
                    break
    except Exception as e:
        print(f"Erro em {title}: {e}")
