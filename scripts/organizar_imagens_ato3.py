import shutil
from pathlib import Path

BRAIN_DIR = Path.home() / ".gemini" / "antigravity-cli" / "brain" / "a96f7912-b15f-44aa-bf5e-921c271b12e5"
DEST_DIR = Path(__file__).resolve().parent.parent / "producao" / "ato3" / "imagens"
DEST_DIR.mkdir(parents=True, exist_ok=True)

files = [
    ("ato3_falha_oculta_incendio_guerra_1795028079242.jpg", "capa_ato3_arte_pura.jpg"),
    ("dassler_mansion_tension_1939_1795028251552.jpg", "cena_01_mansao_conflito.jpg"),
    ("dassler_bunker_1943_1795028103326.jpg", "cena_02_abrigo_antiaereo.jpg"),
    ("dassler_panzerschreck_factory_1795028126672.jpg", "cena_03_panzerschreck_fabrica.jpg"),
    ("dassler_denazification_hammelburg_1795028295392.jpg", "cena_04_hammelburg_tribunal.jpg"),
    ("dassler_split_1948_1795028330320.jpg", "cena_05_partilha_1948.jpg"),
]

for src_name, dst_name in files:
    src_path = BRAIN_DIR / src_name
    if src_path.exists():
        dst_path = DEST_DIR / dst_name
        shutil.copy(src_path, dst_path)
        print(f"✓ Copiado: {src_name} -> {dst_name}")
    else:
        print(f"⚠️ Não encontrado: {src_name}")
