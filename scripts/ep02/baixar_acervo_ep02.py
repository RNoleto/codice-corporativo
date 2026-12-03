"""
Downloader e Catalogador de Acervo Histórico Autêntico (Wikimedia Commons)
Episódio 02 · Ferrari vs. Lamborghini · Códice Corporativo
"""

import os
import json
import urllib.request
import urllib.parse
from pathlib import Path
from PIL import Image

BASE_DIR = Path(__file__).resolve().parent.parent.parent / "producao" / "ep02" / "acervo_bruto"
BASE_DIR.mkdir(parents=True, exist_ok=True)

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) CodiceCorporativo/2.0"

QUERIES = {
    # Ato 1: A Ofensa
    "ferrari_250gt_berlinetta": "Ferrari 250 GT Berlinetta",
    "clutch_plate": "clutch friction plate",
    "ferrari_v12_engine": "Ferrari 250 GT Ellena Engine",
    "enzo_ferrari_portrait": "Enzo Ferrari Monza 1967",
    
    # Ato 2: O Fabricante de Tratores
    "ferruccio_portrait": "1963 Lamborghini 350 GTV Ferruccio",
    "lamborghini_tractor": "Lamborghini tractor",
    "lamborghini_carioca": "Lamborghini trattori",
    
    # Ato 3: A Vingança de Sangue Quente
    "sant_agata_factory": "Lamborghini factory Sant'Agata Bolognese",
    "giotto_bizzarrini": "1953 Giotto Bizzarrini and Fiat 500 Machinetta",
    "lamborghini_350gtv": "Lamborghini 350 GTV Ferruccio",
    "lamborghini_350gt": "1965 Lamborghini 350 GT",
    
    # Ato 4: A Revolução do Miura
    "marcello_gandini": "Marcello Gandini in 1976",
    "lamborghini_miura": "Lamborghini Miura P400 S (1970)",
    "frank_sinatra": "Frank Sinatra '57",
    
    # Ato 5: O Legado do Touro
    "lamborghini_countach": "Lamborghini Countach BAS 24 Brussels",
    "umbria_vineyard": "Umbria vineyards",
    "lago_trasimeno": "Castiglione del Lago Lago Trasimeno",
}

def search_image(query):
    params = {
        "action": "query",
        "format": "json",
        "generator": "search",
        "gsrsearch": query,
        "gsrnamespace": "6",
        "gsrlimit": 5,
        "prop": "imageinfo",
        "iiprop": "url|size|mime"
    }
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            pages = data.get("query", {}).get("pages", {})
            results = []
            for pid, page in pages.items():
                title = page.get("title", "")
                ii = page.get("imageinfo", [{}])[0]
                img_url = ii.get("url")
                mime = ii.get("mime", "")
                if img_url and ("jpeg" in mime or "png" in mime or "jpg" in mime):
                    results.append((title, img_url))
            return results
    except Exception as e:
        print(f"Erro na busca '{query}': {e}")
        return []

def download_file(url, dest_path):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=25) as resp, open(dest_path, "wb") as f:
            f.write(resp.read())
        return True
    except Exception as e:
        print(f"Erro no download {url}: {e}")
        return False

def clean_old():
    for f in BASE_DIR.glob("*"):
        if ".org" in f.name:
            try:
                f.unlink()
            except Exception:
                pass

def main():
    print("=======================================================")
    print("🏛️ BAIXANDO ACERVO HISTÓRICO · FERRARI VS. LAMBORGHINI")
    print("=======================================================\n")
    clean_old()
    
    catalog = {}
    for key, query in QUERIES.items():
        print(f"🔎 Pesquisando acervo para: '{key}' ({query})...")
        results = search_image(query)
        if results:
            title, url = results[0]
            clean_url = url.split("?")[0]
            ext = os.path.splitext(clean_url)[1] or ".jpg"
            dest = BASE_DIR / f"{key}{ext}"
            print(f"   Baixando: {title} -> {dest.name}")
            ok = download_file(url, dest)
            if ok and dest.exists():
                try:
                    with Image.open(dest) as img:
                        w, h = img.size
                        catalog[key] = {
                            "path": str(dest),
                            "filename": dest.name,
                            "width": w,
                            "height": h,
                            "format": img.format
                        }
                        print(f"   ✓ Salvo e Validado ({w}x{h}, {dest.stat().st_size / 1024:.1f} KB)")
                except Exception as e:
                    print(f"   ✗ Imagem corrompida: {e}")
        else:
            print(f"   [Aviso] Nenhum resultado direto para '{query}'")

    catalog_path = BASE_DIR / "catalogo_acervo.json"
    with open(catalog_path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2)
    print(f"\n✓ Catálogo de acervo salvo em: {catalog_path} ({len(catalog)} imagens prontas)")

if __name__ == "__main__":
    main()
