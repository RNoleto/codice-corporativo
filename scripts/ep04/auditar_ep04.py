import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR / "scripts" / "ep04"))
from gerar_html_para_pdf_ep04 import EPISODE_DATA

print("=== AUDITORIA DE CORTES E IMAGENS · EP04 ===")
img_cuts = {}
for act in EPISODE_DATA["acts"]:
    print(f"\n--- Ato {act['num']}: {act['title']} ---")
    for sc in act["scenes"]:
        for cut in sc["cuts"]:
            print(f"[{cut['id']}] img: {cut['img']}")
            print(f"   Title: {cut['title']}")
            print(f"   Text: {cut['narration'][:70]}...")
            img_cuts.setdefault(cut["img"], []).append(cut["id"])

print("\n=== CONTAGEM DE USO DE ARQUIVOS ===")
for img, cuts in img_cuts.items():
    print(f"{img:45s} : usado em {len(cuts)} cortes -> {cuts}")
