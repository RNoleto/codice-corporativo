"""
Unificador Longform · Códice Corporativo
Episódio 01 · A Guerra dos Irmãos Dassler: Adidas vs. Puma
Gera o vídeo master final contínuo (~16 min) para publicação no YouTube.
"""

import os
import subprocess
from pathlib import Path
import imageio_ffmpeg

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_MASTER = BASE_DIR / "episodio01_master_completo.mp4"
CONCAT_FILE = BASE_DIR / "producao" / "concat_episodio01_master.txt"

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

ACTS = [
    BASE_DIR / "video_ato1_adidas_vs_puma.mp4",
    BASE_DIR / "video_ato2_adidas_vs_puma.mp4",
    BASE_DIR / "video_ato3_adidas_vs_puma.mp4",
    BASE_DIR / "video_ato4_adidas_vs_puma.mp4",
    BASE_DIR / "video_ato5_adidas_vs_puma.mp4",
]

CHAPTERS = [
    ("00:00", "Ato 1: O Gancho Fatal & Herzogenaurach"),
    ("01:37", "Ato 2: A Gênese & A Audácia de Berlim"),
    ("05:01", "Ato 3: A Fratura da Guerra & O Bunker"),
    ("08:45", "Ato 4: Guerras Globais & O Milagre de Berna"),
    ("13:04", "Ato 5: O Desfecho & A Lição Moral"),
]

def unificar():
    print("=== UNIFICANDO O EPISÓDIO 01 COMPLETO (LONGFORM) ===")
    
    # 1. Verificar se todos os atos existem
    for act in ACTS:
        if not act.exists():
            raise FileNotFoundError(f"Arquivo não encontrado: {act}")
        print(f"✓ Ato encontrado: {act.name} ({act.stat().st_size / (1024*1024):.1f} MB)")
        
    # 2. Criar lista de concatenação
    with open(CONCAT_FILE, "w", encoding="utf-8") as f:
        for act in ACTS:
            f.write(f"file '{act.resolve()}'\n")
            
    # 3. Concatenar lossless com bitstream filter h264_mp4toannexb para garantir timestamps contínuos
    cmd = [
        FFMPEG, "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", str(CONCAT_FILE),
        "-c", "copy",
        "-movflags", "+faststart",
        str(OUTPUT_MASTER)
    ]
    
    print("\nIniciando concatenação master...")
    res = subprocess.run(cmd, stderr=subprocess.PIPE, text=True)
    if res.returncode != 0:
        print("Erro no concat:", res.stderr)
        raise RuntimeError("Falha ao unificar o episódio master")
        
    print(f"🎉 EPISÓDIO MASTER CRIADO COM SUCESSO: {OUTPUT_MASTER}")
    size_mb = OUTPUT_MASTER.stat().st_size / (1024 * 1024)
    print(f"Tamanho Total: {size_mb:.1f} MB")
    
    # 4. Salvar arquivo de metadados / descrição com capítulos
    meta_path = BASE_DIR / "assets" / "descricao_episodio01_com_capitulos.txt"
    desc_content = [
        "🎬 CÓDICE CORPORATIVO · EPISÓDIO 01",
        "A GUERRA DOS IRMÃOS DASSLER: ADIDAS VS. PUMA",
        "",
        "Existe uma pacata cidade na Alemanha onde ninguém olhava nos olhos antes de olhar para os pés. Esta é a anatomia da rivalidade fraternal mais destrutiva e lucrativa da história do capitalismo moderno.",
        "",
        "⏱️ CAPÍTULOS / TIMESTAMPS:",
    ]
    for ts, title in CHAPTERS:
        desc_content.append(f"{ts} - {title}")
        
    desc_content.extend([
        "",
        "🔔 Inscreva-se no Códice Corporativo para acompanhar os bastidores dos maiores impérios corporativos do mundo.",
        "#CodiceCorporativo #Adidas #Puma #Documentario #Storytelling"
    ])
    
    with open(meta_path, "w", encoding="utf-8") as f:
        f.write("\n".join(desc_content))
    print(f"✓ Descrição e Capítulos salvos em: {meta_path}")

if __name__ == "__main__":
    unificar()
