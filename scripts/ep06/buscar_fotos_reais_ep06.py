import json
import urllib.parse
import urllib.request
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent.parent.parent / "producao" / "ep06" / "acervo_bruto"
OUT_DIR.mkdir(parents=True, exist_ok=True)

USER_AGENT = "CodiceCorporativoEducationalResearch/1.0 (contact: admin@codicecorporativo.com)"

def search_wikimedia(query, limit=5):
    encoded = urllib.parse.quote(query)
    url = f"https://commons.wikimedia.org/w/api.php?action=query&generator=search&gsrsearch={encoded}&gsrnamespace=6&gsrlimit={limit}&prop=imageinfo&iiprop=url|size|mime&format=json"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    results = []
    try:
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            pages = data.get("query", {}).get("pages", {})
            for pid, p in pages.items():
                title = p.get("title", "")
                ii = p.get("imageinfo", [{}])[0]
                img_url = ii.get("url")
                width = ii.get("width", 0)
                height = ii.get("height", 0)
                mime = ii.get("mime", "")
                if img_url and ("image/jpeg" in mime or "image/png" in mime or "image/webp" in mime):
                    results.append({"title": title, "url": img_url, "w": width, "h": height})
    except Exception as e:
        print(f"Erro ao buscar {query}: {e}")
    return results

def download_file(url, out_path):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req) as resp:
            data = resp.read()
            with open(out_path, "wb") as f:
                f.write(data)
            print(f"✓ Baixado: {out_path.name} ({len(data)/1024:.1f} KB)")
            return True
    except Exception as e:
        print(f"❌ Falha ao baixar {url}: {e}")
        return False

queries = {
    "jensen_huang_leather": "Jensen Huang leather jacket",
    "jensen_huang_stanford": "Jensen Huang Stanford",
    "nvidia_building": "Nvidia headquarters Santa Clara",
    "nvidia_campus": "Nvidia Voyager building",
    "nvidia_chip_die": "Nvidia GPU die",
    "h100_board": "Nvidia Hopper",
    "singapore_marina": "Marina Bay Singapore skyline",
    "singapore_port_dock": "Port of Singapore containers",
    "fbi_building": "J. Edgar Hoover Building Washington",
    "doj_building": "Department of Justice building Washington",
    "times_square_nasdaq": "Nasdaq MarketSite Times Square",
    "new_york_times_building": "The New York Times Building",
    "colette_kress": "Colette Kress Nvidia",
    "us_commerce_dept": "Herbert C. Hoover Building Department of Commerce"
}

print("🔍 Buscando fotos reais e históricas no Wikimedia Commons...")
for key, q in queries.items():
    res = search_wikimedia(q, limit=4)
    print(f"\n--- {key} ({q}) ---")
    if res:
        res.sort(key=lambda x: x["w"] * x["h"], reverse=True)
        for r in res[:2]:
            print(f"  [{r['w']}x{r['h']}] {r['title']}")
        best = res[0]
        ext = ".jpg" if "jpg" in best["url"].lower() or "jpeg" in best["url"].lower() else ".png"
        download_file(best["url"], OUT_DIR / f"{key}{ext}")
    else:
        print("  (Nenhum resultado direto)")
