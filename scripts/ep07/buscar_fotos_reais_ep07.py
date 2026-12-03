"""
Download de fotos e referências históricas autênticas para o Episódio 07:
EA vs Take-Two (A Recusa de 2 Bilhões)
"""

import urllib.request
import json
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
RAW_DIR = BASE_DIR / "producao" / "ep07" / "acervo_bruto"
RAW_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "CodiceCorporativoBot/1.0 (https://youtube.com/@codicecorporativo; contact@codicecorporativo.com)"
}

def get_wikimedia_image_url(file_title):
    api_url = f"https://commons.wikimedia.org/w/api.php?action=query&titles=File:{file_title}&prop=imageinfo&iiprop=url&format=json"
    req = urllib.request.Request(api_url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode('utf-8'))
            pages = data['query']['pages']
            for k in pages:
                if 'imageinfo' in pages[k]:
                    return pages[k]['imageinfo'][0]['url']
    except Exception as e:
        print(f"Erro buscando {file_title}: {e}")
    return None

def download_file(url, out_path):
    if not url:
        return False
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            content = resp.read()
            with open(out_path, "wb") as f:
                f.write(content)
            print(f"Salvo: {out_path.name} ({len(content)} bytes)")
            return True
    except Exception as e:
        print(f"Erro baixando {url}: {e}")
        return False

# Lista de arquivos oficiais Wikimedia
files_to_download = [
    ("Strauss_Zelnick,_2015_(16339090774).jpg", RAW_DIR / "strauss_zelnick_portrait.jpg"),
    ("TechCrunch_Disrupt_San_Francisco_2018_-_day_1_(43587581665)_(cropped).jpg", RAW_DIR / "john_riccitiello_portrait.jpg"),
    ("Web_Summit_2017-_PlayerOne_DF2_4636_(26486427939).jpg", RAW_DIR / "john_riccitiello_stage.jpg"),
    ("Sam_Houser_and_Dan_Houser.png", RAW_DIR / "sam_and_dan_houser.png"),
    ("Federal_Trade_Commission_Building_2020.jpg", RAW_DIR / "ftc_building_washington.jpg"),
    ("New_York_Stock_Exchange_-_panoramio.jpg", RAW_DIR / "nyse_wall_street.jpg"),
    ("Electronic_Arts_Headquarters,_Redwood_Shores.jpg", RAW_DIR / "ea_headquarters.jpg"),
    ("Take-Two_Interactive_headquarters,_Broadway.jpg", RAW_DIR / "take_two_headquarters.jpg")
]

print("Iniciando busca e download de acervo no Wikimedia Commons...")
for title, dest in files_to_download:
    if dest.exists() and dest.stat().st_size > 10000:
        print(f"Já existe: {dest.name}")
        continue
    url = get_wikimedia_image_url(title)
    if url:
        download_file(url, dest)
    else:
        print(f"URL não encontrada para: {title}")

print("Download inicial concluído!")
