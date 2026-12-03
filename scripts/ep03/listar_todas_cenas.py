import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR / "scripts" / "ep03"))
from gerar_html_para_pdf_ep03 import EPISODE_DATA

print("=== LISTAGEM COMPLETA DAS CENAS E CORTES (EP03) ===")
for act in EPISODE_DATA["acts"]:
    print(f"\n--- ATO {act['num']}: {act['title']} ---")
    for sc in act["scenes"]:
        for cut in sc["cuts"]:
            print(f"[{cut['id']}] Arquivo: {cut['img']}")
            print(f"  Título: {cut['title']}")
            print(f"  Texto: {cut['narration']}")
