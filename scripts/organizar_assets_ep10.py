import shutil
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
CODICE_DIR = BASE_DIR / "codice-corporativo"

# 1. Rename ep10_openai_vs_elon_musk to ep11_openai_vs_elon_musk if exists
old_ep10 = CODICE_DIR / "episodios" / "ep10_openai_vs_elon_musk"
new_ep11 = CODICE_DIR / "episodios" / "ep11_openai_vs_elon_musk"
if old_ep10.exists() and not new_ep11.exists():
    print(f"Renomeando {old_ep10.name} para {new_ep11.name}...")
    old_ep10.rename(new_ep11)

# 2. Setup ep10_a_dinastia_gucci
ep10_dir = CODICE_DIR / "episodios" / "ep10_a_dinastia_gucci"
for sub in ["pdf", "roteiros", "showcase", "thumbnails"]:
    (ep10_dir / sub).mkdir(parents=True, exist_ok=True)

# 3. Setup producao/ep10
for base in [BASE_DIR, CODICE_DIR]:
    (base / "producao" / "ep10" / "imagens").mkdir(parents=True, exist_ok=True)
    (base / "producao" / "ep10" / "capas").mkdir(parents=True, exist_ok=True)

assets_dir = BASE_DIR / "producao" / "ep10" / "assets_pdf"

# Image mapping from extracted PDF
mapping = {
    # Hero & Covers
    "page_1_img_1_23.jpeg": [("capas", "hero_gucci.jpg"), ("capas", "capa_oficial.jpg")],
    "page_2_img_1_57.jpeg": [("capas", "capa_ato1.jpg")],
    "page_4_img_1_124.jpeg": [("capas", "capa_ato2.jpg")],
    "page_6_img_1_170.jpeg": [("capas", "capa_ato3.jpg")],
    "page_8_img_1_214.jpeg": [("capas", "capa_ato4.jpg")],
    "page_10_img_1_257.jpeg": [("capas", "capa_ato5.jpg")],
    # Act 1 cuts
    "page_2_img_2_82.jpeg": [("imagens", "c1_a.jpg")],
    "page_2_img_3_90.jpeg": [("imagens", "c1_b.jpg")],
    "page_2_img_4_96.jpeg": [("imagens", "c1_c.jpg")],
    "page_3_img_1_104.jpeg": [("imagens", "c1_d.jpg")],
    "page_3_img_2_112.jpeg": [("imagens", "c1_e.jpg")],
    # Act 2 cuts
    "page_4_img_2_130.png": [("imagens", "c2_a.png"), ("imagens", "c2_a.jpg")],
    "page_4_img_3_137.jpeg": [("imagens", "c2_b.jpg")],
    "page_5_img_1_145.jpeg": [("imagens", "c2_c.jpg")],
    "page_5_img_2_152.jpeg": [("imagens", "c2_d.jpg")],
    "page_5_img_3_158.jpeg": [("imagens", "c2_e.jpg")],
    # Act 3 cuts
    "page_6_img_2_176.png": [("imagens", "c3_a.png"), ("imagens", "c3_a.jpg")],
    "page_6_img_3_182.jpeg": [("imagens", "c3_b.jpg")],
    "page_7_img_1_190.jpeg": [("imagens", "c3_c.jpg")],
    "page_7_img_2_196.jpeg": [("imagens", "c3_d.jpg")],
    "page_7_img_3_202.jpeg": [("imagens", "c3_e.jpg")],
    # Act 4 cuts
    "page_8_img_2_220.jpeg": [("imagens", "c4_a.jpg")],
    "page_8_img_3_226.jpeg": [("imagens", "c4_b.jpg")],
    "page_8_img_4_232.jpeg": [("imagens", "c4_c.jpg")],
    "page_9_img_1_240.jpeg": [("imagens", "c4_d.jpg")],
    "page_9_img_2_246.jpeg": [("imagens", "c4_e.jpg")],
    # Act 5 cuts
    "page_10_img_2_263.jpeg": [("imagens", "c5_a.jpg")],
    "page_10_img_3_269.jpeg": [("imagens", "c5_b.jpg")],
    "page_10_img_4_275.jpeg": [("imagens", "c5_c.jpg")],
    "page_11_img_1_283.jpeg": [("imagens", "c5_d.jpg")],
    "page_11_img_2_289.jpeg": [("imagens", "c5_e.jpg")],
    # Endscreen / CTA
    "page_12_img_1_299.jpeg": [("imagens", "c5_f.jpg"), ("capas", "tela_final_outro.jpg")]
}

for src_name, targets in mapping.items():
    src_file = assets_dir / src_name
    if not src_file.exists():
        print(f"Aviso: {src_name} não encontrado")
        continue
    for folder, dest_name in targets:
        for base in [BASE_DIR, CODICE_DIR]:
            dest_file = base / "producao" / "ep10" / folder / dest_name
            shutil.copy2(src_file, dest_file)

print("✓ Organização de pastas e assets do Episódio 10 concluída com sucesso!")
