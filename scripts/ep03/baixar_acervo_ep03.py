"""
Download e Curadoria de Acervo Histórico e Fotográfico Real · Episódio 03: A Queda da Theranos
Busca fotografias autênticas via Wikimedia Commons API com conformidade e cabeçalho oficial.
"""

import os
import json
import time
import urllib.request
import urllib.parse
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
OUT_DIR = BASE_DIR / "producao" / "ep03" / "acervo_bruto"
OUT_DIR.mkdir(parents=True, exist_ok=True)

USER_AGENT = "CodiceCorporativoBot/1.0 (https://github.com/RNoleto/Codice-Corporativo; ramonnoleto@gmail.com)"

SEARCH_QUERIES = {
    # Protagonistas
    "elizabeth_holmes": "Elizabeth Holmes 2014 cropped",
    "steve_jobs": "Steve Jobs Headshot 2010",
    "george_shultz": "George P. Shultz 2018",
    "henry_kissinger": "Henry A. Kissinger, U.S. Secretary of State",
    "james_mattis": "James Mattis official photo",
    "rupert_murdoch": "Murdoch at World Economic Forum 2009",
    "david_boies": "David Boies 2011 Shankbone",
    "amanda_seyfried": "Amanda Seyfried 2019",
    "alex_gibney": "Alex Gibney 2011",
    
    # Locais e Instituições
    "stanford_campus": "Stanford Oval panorama",
    "walgreens_store": "Local markets nlv walgreens storefront",
    "courtroom": "courtroom interior United States",
    "gavel": "gavel judge wood",
    "silicon_valley": "Palo Alto California downtown",
    "prison_fence": "barbed wire fence prison",
    
    # Tecnologia, Medicina e Ciência
    "automated_analyzer": "Automated hematology analyzer",
    "blood_sample": "vacutainer blood sample",
    "blood_drop": "Fingerprick blood glucose testing",
    "laboratory_technician": "medical laboratory technician",
    "pipette": "pipette laboratory microplate",
    "newspaper_press": "newspaper printing press"
}

def search_and_download(key, query):
    dest_path = OUT_DIR / f"{key}.jpg"
    if dest_path.exists() and dest_path.stat().st_size > 10000:
        print(f"✓ Já existe: {dest_path.name} ({dest_path.stat().st_size / 1024:.1f} KB)")
        return True

    params = {
        "action": "query",
        "format": "json",
        "generator": "search",
        "gsrsearch": query,
        "gsrnamespace": "6",
        "gsrlimit": 4,
        "prop": "imageinfo",
        "iiprop": "url|size|mime"
    }
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            pages = data.get("query", {}).get("pages", {})
            for pid, page in pages.items():
                title = page.get("title", "")
                ii = page.get("imageinfo", [{}])[0]
                img_url = ii.get("url")
                mime = ii.get("mime", "")
                if img_url and any(ext in mime for ext in ["jpeg", "jpg", "png"]):
                    dl_req = urllib.request.Request(img_url, headers={"User-Agent": USER_AGENT})
                    with urllib.request.urlopen(dl_req, timeout=25) as dl_resp, open(dest_path, "wb") as f:
                        f.write(dl_resp.read())
                    print(f"✓ Baixado: {dest_path.name} ({dest_path.stat().st_size / 1024:.1f} KB) - {title}")
                    return True
            print(f"⚠️ Nenhuma imagem válida encontrada para '{query}'")
            return False
    except Exception as e:
        print(f"❌ Erro na busca '{query}': {e}")
        return False

def main():
    print("=======================================================")
    print("🩸 BAIXANDO ACERVO HISTÓRICO REAL · THERANOS & ELIZABETH HOLMES")
    print("=======================================================\n")
    
    for key, query in SEARCH_QUERIES.items():
        search_and_download(key, query)
        time.sleep(1.0)
        
    print("\n🎉 Acervo bruto finalizado em:", OUT_DIR)

if __name__ == "__main__":
    main()
