import json
import time
import urllib.request
import urllib.parse
from pathlib import Path

OUT_DIR = Path("producao/ato2/imagens")
OUT_DIR.mkdir(parents=True, exist_ok=True)

TARGETS = {
    "Spikes_from_Jesse_Owens,_1936.jpg": "jesse_owens_spikes_1936.jpg",
    "Jesse_Owens_1936.jpg": "jesse_owens_1936.jpg",
    "Bundesarchiv_Bild_183-G00630,_Sommerolympiade,_Siegerehrung_Weitsprung.jpg": "jesse_owens_podio_1936.jpg",
    "Bundesarchiv_B_145_Bild-P017073,_Berlin,_Olympische_Spiele_im_Olympiastadion.jpg": "berlim_estadio_olimpico_1936.jpg",
    "Adidas_shoe_factory_1928.jpg": "fabrica_dassler_1928.jpg",
    "Adi_dassler_running_athlete.jpg": "adi_dassler_atleta.jpg",
    "Adi_dassler_young.jpg": "adi_dassler_jovem.jpg",
}

HEADERS = {
    "User-Agent": "CodiceCorporativoDocBot/1.0 (https://youtube.com/@codicecorporativo; contact@codicecorporativo.com) Python/3.12"
}

def main():
    files = ["File:" + k for k in TARGETS.keys()]
    query_str = urllib.parse.quote("|".join(files))
    api_url = f"https://commons.wikimedia.org/w/api.php?action=query&titles={query_str}&prop=imageinfo&iiprop=url&format=json"

    req = urllib.request.Request(api_url, headers=HEADERS)
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    pages = data.get("query", {}).get("pages", {})
    for p in pages.values():
        title = p.get("title", "").replace("File:", "").replace(" ", "_")
        dest_filename = TARGETS.get(title)
        image_info = p.get("imageinfo", [{}])[0]
        url = image_info.get("url")

        if dest_filename and url:
            dest_path = OUT_DIR / dest_filename
            if dest_path.exists() and dest_path.stat().st_size > 1000:
                print(f"✓ Já existe: {dest_filename}")
                continue

            print(f"Baixando: {dest_filename}...")
            time.sleep(2.5)  # Respeita o rate limit da Wikimedia
            req_img = urllib.request.Request(url, headers=HEADERS)
            try:
                with urllib.request.urlopen(req_img) as img_resp:
                    content = img_resp.read()
                    dest_path.write_bytes(content)
                    print(f"✓ Salvo: {dest_filename} ({len(content):,} bytes)")
            except Exception as e:
                print(f"✗ Erro ao baixar {dest_filename}: {e}")

if __name__ == "__main__":
    main()
