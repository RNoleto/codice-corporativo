import urllib.request
import json
import ssl
from pathlib import Path

headers = {
    'User-Agent': 'CodiceCorporativoDocApp/1.0 (https://codicecorporativo.com; contact@codicecorporativo.com)'
}
ctx = ssl._create_unverified_context()
acervo = Path(__file__).resolve().parent.parent.parent / "producao" / "ep03" / "acervo_bruto"

def download_commons_file(title, out_name):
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
                    dest = acervo / out_name
                    with urllib.request.urlopen(r_img, context=ctx) as r_in, open(dest, 'wb') as f_out:
                        f_out.write(r_in.read())
                    print(f"✓ {out_name} salvo com sucesso ({dest.stat().st_size} bytes)")
                    return True
    except Exception as e:
        print(f"Erro em {title}: {e}")
    return False

files = [
    ("File:Cleanroom (9150586502).jpg", "cleanroom_laboratory.jpg"),
    ("File:1601californiaavelobby.jpg", "palo_alto_tech_hq.jpg"),
    ("File:BioAffix Gate Extreme.png", "biometric_access_controller.png"),
]

for title, name in files:
    download_commons_file(title, name)
