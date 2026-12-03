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

files_to_download = [
    ("File:Dallas Skyline at Dusk.jpg", "dallas_skyline.jpg"),
    ("File:Blockbuster VHS tape with a reminder to rewind the tape.jpg", "blockbuster_vhs_tape_real.jpg"),
    ("File:Anchorage Blockbuster video store (41894010352).jpg", "blockbuster_store_interior_aisles.jpg"),
    ("File:Blockbuster Video, Addison Illinois, April 2009.jpg", "blockbuster_store_2009.jpg"),
    ("File:Blockbuster Video Rental Store Minneapolis.jpg", "blockbuster_store_minneapolis.jpg"),
    ("File:Reed Hastings 2010 A.jpg", "reed_hastings_2010.jpg"),
    ("File:Netflixenvelope.jpg", "netflix_dvd_envelope_real.jpg"),
    ("File:Carl Icahn, 1980s.jpg", "carl_icahn_wall_street.jpg"),
]

for title, out_name in files_to_download:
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
                    print(f"Baixando {title} de {img_url}...")
                    r_img = urllib.request.Request(img_url, headers=headers)
                    with urllib.request.urlopen(r_img, context=ctx) as r_in, open(dest, 'wb') as f_out:
                        f_out.write(r_in.read())
                    print(f"✓ {out_name} salvo ({dest.stat().st_size} bytes)")
                    time.sleep(1)
                    break
    except Exception as e:
        print(f"Erro em {title}: {e}")
