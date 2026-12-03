import os
import shutil
from pathlib import Path

BRAIN_DIR = Path.home() / ".gemini" / "antigravity-cli" / "brain" / "53da6a4b-cc3e-412d-aeae-bfa9a561e4d9"
DEST_DIR = Path(__file__).resolve().parent.parent / "producao" / "ato4" / "imagens"
DEST_DIR.mkdir(parents=True, exist_ok=True)

targets = [
    ("capa_ato4_arte_pura", "capa_ato4_arte_pura.jpg"),
    ("cena_01_apartheid_dos_sapatos", "cena_01_apartheid_dos_sapatos.jpg"),
    ("cena_02_soberba_herberger_adi", "cena_02_soberba_herberger_adi.jpg"),
    ("cena_03_diluvio_berna_travas", "cena_03_diluvio_berna_travas.jpg"),
    ("cena_04_milagre_berna_consagracao", "cena_04_milagre_berna_consagracao.jpg"),
    ("cena_05_segunda_geracao_pacto_pele", "cena_05_segunda_geracao_pacto_pele.jpg"),
    ("cena_06_traicao_mexico_1970", "cena_06_traicao_mexico_1970.jpg"),
]

def organize():
    for prefix, dst_name in targets:
        matching = sorted(BRAIN_DIR.glob(f"{prefix}*.jpg"), key=os.path.getmtime, reverse=True)
        if matching:
            src = matching[0]
            dst = DEST_DIR / dst_name
            shutil.copy(src, dst)
            print(f"✓ Copiado: {src.name} -> {dst_name} ({dst.stat().st_size / 1024:.1f} KB)")
        else:
            print(f"⚠️ Ainda aguardando: {prefix}")

if __name__ == "__main__":
    organize()
