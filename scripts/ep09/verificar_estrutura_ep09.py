import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "scripts" / "ep09"))
from gerar_html_para_pdf_ep09 import EPISODE_DATA

BASE_DIR = Path(__file__).resolve().parent.parent.parent
IMG_DIR = BASE_DIR / "producao" / "ep09" / "imagens"
CAPAS_DIR = BASE_DIR / "producao" / "ep09" / "capas"

print("=======================================================")
print(f"🎬 {EPISODE_DATA['title']}")
print("=======================================================")

total_cuts = 0
missing_images = []

for act in EPISODE_DATA["acts"]:
    act_num = act["num"]
    cover_p = BASE_DIR / act["cover"]
    print(f"\n🏛️ ATO {act_num}: {act['title']} | Cover: {cover_p.exists()}")
    if not cover_p.exists():
        missing_images.append(str(cover_p))
        
    for scene in act["scenes"]:
        for cut in scene["cuts"]:
            cid = cut["id"]
            total_cuts += 1
            img_p = BASE_DIR / cut["img"]
            exists = img_p.exists()
            status = "✓" if exists else "❌ FALTANDO"
            print(f"  [{status}] {cid}: {cut['title']} ({img_p.name})")
            if not exists:
                missing_images.append(str(img_p))

print(f"\nTotal de cortes no episódio: {total_cuts}")
print(f"Imagens ausentes: {len(missing_images)}")
if missing_images:
    for m in missing_images:
        print(f"  ❌ {m}")
else:
    print("🎉 TODAS as imagens de cortes e capas existem e estão prontas!")
