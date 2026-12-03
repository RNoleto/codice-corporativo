"""
Atualizador e Baixador de Acervo Histórico Fino para Episódio 02
Ferrari vs. Lamborghini · Códice Corporativo
"""

import os
import json
import urllib.request
import urllib.parse
from pathlib import Path
from PIL import Image

ACERVO_DIR = Path(__file__).resolve().parent.parent.parent / "producao" / "ep02" / "acervo_bruto"
ACERVO_DIR.mkdir(parents=True, exist_ok=True)

USER_AGENT = "CodiceCorporativoDocumentary/2.0 (multimedia@codicecorporativo.com)"

ITEMS = {
    # Ato 1
    "ferrari_250gt_scene": "https://upload.wikimedia.org/wikipedia/commons/5/5c/1963_Ferrari_250_GT_Lusso.jpg",
    "clutch_friction_plate": "https://upload.wikimedia.org/wikipedia/commons/c/cf/Clutch-c.jpg",
    "ferrari_250gt_engine": "https://upload.wikimedia.org/wikipedia/commons/e/e8/Ferrari_250_GT_Ellena_Engine.jpg",
    "enzo_ferrari_portrait": "https://upload.wikimedia.org/wikipedia/commons/7/75/Enzo_Ferrari_Monza_1967.jpg",
    
    # Ato 2
    "ferruccio_portrait": "https://upload.wikimedia.org/wikipedia/commons/e/e9/1963_Lamborghini_350_GTV_Ferruccio_e_Canestrini.jpg",
    "lamborghini_tractor": "https://upload.wikimedia.org/wikipedia/commons/4/4c/1960_Lamborghini_2241R_Tractor_%28Ank_Kumar%29.jpg",
    
    # Ato 3
    "giotto_bizzarrini": "https://upload.wikimedia.org/wikipedia/commons/c/ce/1953_Giotto_Bizzarrini_and_Fiat_500_Machinetta.jpg",
    "lamborghini_350gt": "https://upload.wikimedia.org/wikipedia/commons/7/7b/1965_Lamborghini_350_GT_HCC24.jpg",
    "ferruccio_350gtv": "https://upload.wikimedia.org/wikipedia/commons/e/e9/1963_Lamborghini_350_GTV_Ferruccio_e_Canestrini.jpg",
    
    # Ato 4
    "marcello_gandini": "https://upload.wikimedia.org/wikipedia/commons/d/dc/Marcello_Gandini_in_1976.jpg",
    "lamborghini_miura": "https://upload.wikimedia.org/wikipedia/commons/e/ea/Lamborghini_Miura_P400_S_%281970%29_%2852865640512%29.jpg",
    "frank_sinatra": "https://upload.wikimedia.org/wikipedia/commons/a/af/Frank_Sinatra_%2757.jpg",
    
    # Ato 5
    "lamborghini_countach": "https://upload.wikimedia.org/wikipedia/commons/7/72/Lamborghini_Countach%2C_BAS_24%2C_Brussels_%28P1170237-RR%29.jpg",
    "umbria_vineyard": "https://upload.wikimedia.org/wikipedia/commons/2/25/Umbria_vineyards.jpg",
    "lago_trasimeno": "https://upload.wikimedia.org/wikipedia/commons/8/86/Castiglione_del_Lago%2C_Lago_Trasimeno.jpg",
}

def download_file(url, dest_path):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp, open(dest_path, "wb") as f:
            f.write(resp.read())
        return True
    except Exception as e:
        print(f"Erro ao baixar {url}: {e}")
        return False

def clean_old_files():
    # Remove arquivos com extensao .org...
    for f in ACERVO_DIR.glob("*"):
        if ".org" in f.name:
            try:
                f.unlink()
            except Exception:
                pass

def main():
    print("🧹 Limpando arquivos temporários do acervo...")
    clean_old_files()
    
    print("\n📥 Baixando acervo com resolução original...")
    catalog = {}
    for key, url in ITEMS.items():
        ext = ".jpg"
        if url.lower().endswith(".png"):
            ext = ".png"
        dest = ACERVO_DIR / f"{key}{ext}"
        print(f"Baixando: {key} -> {dest.name}")
        if not dest.exists() or dest.stat().st_size == 0:
            ok = download_file(url, dest)
        else:
            ok = True
            
        if ok and dest.exists():
            try:
                with Image.open(dest) as img:
                    w, h = img.size
                    catalog[key] = {
                        "path": str(dest),
                        "width": w,
                        "height": h,
                        "format": img.format
                    }
                    print(f"  ✓ Validado: {w}x{h} ({img.format})")
            except Exception as e:
                print(f"  ✗ Erro abrindo imagem {dest.name}: {e}")
        else:
            print(f"  ✗ Falha no download de {key}")
            
    cat_path = ACERVO_DIR / "catalogo_acervo.json"
    with open(cat_path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2)
    print(f"\n🎉 Catálogo atualizado com {len(catalog)} itens em {cat_path}")

if __name__ == "__main__":
    main()
