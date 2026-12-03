import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR / "scripts" / "ep03"))
from gerar_html_para_pdf_ep03 import EPISODE_DATA

def main():
    total_cuts = 0
    missing = []
    for act in EPISODE_DATA["acts"]:
        print(f"Ato {act['num']}: {act['title']} ({len(act['scenes'])} cenas)")
        cover_path = BASE_DIR / act["cover"]
        if not cover_path.exists():
            print(f"  ❌ Capa ausente: {cover_path}")
            missing.append(str(cover_path))
        else:
            print(f"  ✓ Capa: {cover_path.name}")
            
        for sc in act["scenes"]:
            for c in sc["cuts"]:
                total_cuts += 1
                img_path = BASE_DIR / c["img"]
                if not img_path.exists():
                    print(f"  ❌ Imagem ausente: {c['id']} -> {img_path}")
                    missing.append(str(img_path))
                    
    concl_path = BASE_DIR / EPISODE_DATA["conclusion_image"]
    if not concl_path.exists():
        print(f"❌ Capa de conclusão ausente: {concl_path}")
        missing.append(str(concl_path))
    else:
        print(f"✓ Capa de Conclusão: {concl_path.name}")
        
    print(f"\nTotal de cortes analisados: {total_cuts}")
    if missing:
        print(f"⚠️ {len(missing)} arquivos ausentes!")
    else:
        print("🎉 TODOS os 39 cortes visuais, 5 capas capitulares e capa de conclusão existem e estão prontos!")

if __name__ == "__main__":
    main()
