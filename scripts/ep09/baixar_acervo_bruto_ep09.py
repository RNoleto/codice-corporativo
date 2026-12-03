"""
Download e coleta de fotos históricas autênticas para o Episódio 09:
A Morte da Kodak (A Invenção Proibida da Câmera Digital)
Códice Corporativo
"""

import urllib.request
import urllib.parse
import json
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep09"
RAW_DIR = EP_DIR / "acervo_bruto"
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

# Arquivos Wikimedia Commons a baixar
files_to_download = [
    # Ato I: O Império da Prata
    ("Kodak Tower Rochester NY.jpg", RAW_DIR / "kodak_tower_rochester.jpg"),
    ("Kodacolor-X 35mm Film Cassette & Box.jpg", RAW_DIR / "kodacolor_film_box.jpg"),
    ("Pellicola in rullino 35mm per diapositive a colori - Museo scienza tecnologia Milano 15508.jpg", RAW_DIR / "kodak_35mm_film_roll.jpg"),
    ("Kodak Park from Seneca Park.JPG", RAW_DIR / "kodak_park_aerial.jpg"),
    ("2016 Kodak 355 X Instamatic 1.jpg", RAW_DIR / "kodak_instamatic_camera.jpg"),
    
    # Ato II: A Invenção Proibida
    ("Kodak Sasson BL.jpg", RAW_DIR / "steve_sasson_camera_proto.jpg"),
    ("Steve sasson.jpg", RAW_DIR / "steve_sasson_portrait.jpg"),
    
    # Ato III: A Sala do Conselho & O Relatório Secreto
    ("Eastman Kodak HQ 1900.jpg", RAW_DIR / "kodak_boardroom_vintage.jpg"),
    ("Ponting Developing a Plate in the Dark Room.jpg", RAW_DIR / "darkroom_film_chemicals.jpg"),
    
    # Ato IV: A Invasão Japonesa e o iPhone
    ("SONY Cyber-shot DSC W530.JPG", RAW_DIR / "sony_cybershot_camera.jpg"),
    ("Canon PowerShot S30-ar 4to3-fs PNr°0269a.jpg", RAW_DIR / "canon_powershot_camera.jpg"),
    ("Kodak Advantix 4100ix Zoom.jpg", RAW_DIR / "kodak_advantix_camera.jpg"),
    ("Kodak photo cd package.jpg", RAW_DIR / "kodak_photo_cd_package.jpg"),
    ("Steve Jobs presents iPhone.jpg", RAW_DIR / "steve_jobs_iphone_2007.jpg"),
    ("Steve Jobs (352583119).jpg", RAW_DIR / "steve_jobs_keynote.jpg"),
    
    # Ato V: Falência e Instagram
    ("Kevin Systrom 2018 (40980041741) (cropped).jpg", RAW_DIR / "kevin_systrom_instagram.jpg"),
    ("National Medal of Technology and Innovation.jpg", RAW_DIR / "national_medal_technology.jpg"),
    ("Dr. John Warnock Receives National Medal of Technology & Innovation from Barack Obama 2009.jpg", RAW_DIR / "obama_medal_ceremony_2009.jpg")
]

print("=======================================================")
print("🌐 BAIXANDO ACERVO HISTÓRICO WIKIMEDIA COMMONS (EP 09)")
print("=======================================================")

for wiki_name, out_path in files_to_download:
    print(f"🔎 Buscando: {wiki_name}...")
    url = get_wikimedia_image_url(wiki_name)
    if url:
        download_file(url, out_path)
    time.sleep(0.4)

print("\n✓ Varredura e download do Wikimedia concluídos.")
