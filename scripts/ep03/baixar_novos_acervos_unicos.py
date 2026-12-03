import urllib.request
import urllib.parse
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
ACERVO_DIR = BASE_DIR / "producao" / "ep03" / "acervo_bruto"
ACERVO_DIR.mkdir(parents=True, exist_ok=True)

import time

HEADERS = {
    "User-Agent": "CodiceCorporativoApp/1.0 (contact@codicecorporativo.com; automated research)"
}

def download_url(url, dest_path):
    print(f"Baixando: {dest_path.name}...")
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req) as resp, open(dest_path, "wb") as f:
        f.write(resp.read())
    print(f"✓ Salvo: {dest_path.name} ({dest_path.stat().st_size / 1024:.1f} KB)")

def get_commons_url(title):
    api_url = f"https://commons.wikimedia.org/w/api.php?action=query&titles={urllib.parse.quote(title)}&prop=imageinfo&iiprop=url&format=json"
    req = urllib.request.Request(api_url, headers=HEADERS)
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode())
        pages = data["query"]["pages"]
        for pid in pages:
            info = pages[pid].get("imageinfo", [])
            if info:
                return info[0]["url"]
    return None

def main():
    commons_files = [
        ("File:Theranos Chairman, CEO and Founder Elizabeth Holmes speaks onstage at TechCrunch Disrupt at Pier 48 on September 8, 2014 (14996937900) (cropped).jpg", "elizabeth_holmes_stage_2014.jpg"),
        ('File:Ramesh "Sunny" Balwani (SEC testimony, August 10, 2017).jpg', "sunny_balwani_sec_deposition.jpg"),
        ("File:Elizabeth Holmes at a Nuclear nonproliferation discussion in 2013 - 130417-D-NI589-107.jpg", "elizabeth_holmes_dod_generals.jpg"),
        ("File:FPC Bryan.jpg", "fpc_bryan_texas_prison.jpg"),
    ]

    for title, fname in commons_files:
        dest = ACERVO_DIR / fname
        if dest.exists() and dest.stat().st_size > 10000:
            print(f"✓ Já existe: {fname}")
            continue
        time.sleep(2)
        try:
            url = get_commons_url(title)
            if url:
                time.sleep(2)
                download_url(url, dest)
            else:
                print(f"❌ Não foi possível encontrar URL para: {title}")
        except Exception as e:
            print(f"⚠️ Erro ao baixar {title}: {e}")

if __name__ == "__main__":
    main()
