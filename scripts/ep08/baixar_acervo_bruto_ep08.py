"""
Download de fotos e referências históricas autênticas para o Episódio 08:
Sony vs. Nintendo (CES 1991: A Traição que Criou o PlayStation)
"""

import urllib.request
import json
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
RAW_DIR = BASE_DIR / "producao" / "ep08" / "acervo_bruto"
RAW_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "CodiceCorporativoBot/1.0 (https://youtube.com/@codicecorporativo; contact@codicecorporativo.com)"
}

def get_wikimedia_image_url(file_title):
    api_url = f"https://commons.wikimedia.org/w/api.php?action=query&titles=File:{urllib.parse.quote(file_title)}&prop=imageinfo&iiprop=url&format=json"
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
    if out_path.exists() and out_path.stat().st_size > 1000:
        print(f"Já existe: {out_path.name} ({out_path.stat().st_size} bytes)")
        return True
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            content = resp.read()
            with open(out_path, "wb") as f:
                f.write(content)
            print(f"✓ Salvo: {out_path.name} ({len(content)} bytes)")
            return True
    except Exception as e:
        print(f"Erro baixando {url}: {e}")
        return False

# Lista de arquivos oficiais Wikimedia Commons para download
files_to_download = [
    ("Nintendo Playstation Prototype (26398118438).jpg", RAW_DIR / "nintendo_playstation_prototype.jpg"),
    ("Nintendo Playstation Prototype (38460196990).jpg", RAW_DIR / "nintendo_playstation_closeup.jpg"),
    ("Nintendo-Super-Famicom-Set-FL.jpg", RAW_DIR / "snes_super_famicom_set.jpg"),
    ("Nintendo-Super-NES-Console-101-FL.jpg", RAW_DIR / "snes_console.jpg"),
    ("SNES-CPU-RGB-01 motherboard.jpg", RAW_DIR / "snes_motherboard_spc700.jpg"),
    ("Hiroshi Yamauchi.png", RAW_DIR / "hiroshi_yamauchi.png"),
    ("Ken Kutaragi - Game Developers Choice Awards 2014 (cropped).jpg", RAW_DIR / "ken_kutaragi_gdc.jpg"),
    ("Ken kutaragi.jpg", RAW_DIR / "ken_kutaragi_portrait.jpg"),
    ("PlayStation-SCPH-1000-with-Controller.jpg", RAW_DIR / "playstation_original_console.jpg"),
    ("Nintendo-64-wController-L.jpg", RAW_DIR / "nintendo_64_console.jpg"),
    ("CD-i-910-Console-Set.jpg", RAW_DIR / "philips_cdi_console.jpg"),
    ("Sega-Saturn-Console-Set-Mk2.jpg", RAW_DIR / "sega_saturn_console.jpg"),
    ("Sony old headquarters in Gotenyama, Oct 2005.jpg", RAW_DIR / "sony_headquarters_gotenyama.jpg"),
    ("SGI-onyx.jpg", RAW_DIR / "sgi_onyx_workstation.jpg"),
    ("Hironobu Sakaguchi in 2015 (16102150083) (cropped).jpg", RAW_DIR / "hironobu_sakaguchi.jpg"),
    ("Satoru Iwata - Game Developers Conference 2011 - Day 2 (1).jpg", RAW_DIR / "satoru_iwata.jpg"),
    ("Ridge racer full scale stockton.jpg", RAW_DIR / "ridge_racer_arcade.jpg"),
    ("N64 Clear Blue with Super Mario 64 20100603.jpg", RAW_DIR / "mario_64_n64.jpg")
]

print("=======================================================")
print("🌐 BAIXANDO ACERVO HISTÓRICO WIKIMEDIA COMMONS (EP 08)")
print("=======================================================")

for wiki_name, out_path in files_to_download:
    print(f"🔎 Buscando: {wiki_name}...")
    url = get_wikimedia_image_url(wiki_name)
    if url:
        download_file(url, out_path)
    time.sleep(0.5)

print("\n✓ Varredura e download do Wikimedia concluídos.")
