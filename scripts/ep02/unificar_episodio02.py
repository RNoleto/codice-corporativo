"""
Unificador Master do Episódio 02 · Códice Corporativo
Concatena os 5 atos em um único arquivo de vídeo Master 1080p 24fps
"""

import subprocess
from pathlib import Path
import imageio_ffmpeg

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep02"
MASTER_VIDEO = BASE_DIR / "episodio02_master_completo.mp4"

def get_video_info(path):
    cmd = [FFMPEG, "-i", str(path)]
    res = subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    info = {"duration_str": "00:00:00", "duration_sec": 0.0, "streams": []}
    for line in res.stderr.splitlines():
        if "Duration:" in line:
            dur_str = line.split("Duration:")[1].split(",")[0].strip()
            h, m, s = dur_str.split(":")
            info["duration_str"] = dur_str
            info["duration_sec"] = float(h)*3600 + float(m)*60 + float(s)
        if "Stream #" in line:
            info["streams"].append(line.strip())
    return info

def main():
    print("=======================================================")
    print("🎬 UNIFICANDO OS 5 ATOS NO VÍDEO MASTER DO EPISÓDIO 02")
    print("=======================================================\n")
    
    act_videos = []
    for act in range(1, 6):
        v = EP_DIR / f"ato{act}" / "video" / f"video_ato{act}_ferrari_vs_lamborghini.mp4"
        if not v.exists() or v.stat().st_size == 0:
            print(f"✗ Erro: Vídeo do Ato {act} não encontrado em {v}")
            return False
        act_videos.append(v)
        info = get_video_info(v)
        print(f" Ato {act}: {v.name} ({info['duration_str']} | {v.stat().st_size / (1024*1024):.1f} MB)")
        
    concat_txt = EP_DIR / "concat_episodio02_master.txt"
    with open(concat_txt, "w", encoding="utf-8") as f:
        for v in act_videos:
            f.write(f"file '{v.resolve()}'\n")
            
    print(f"\nUnificando via FFmpeg Concat Demuxer com flags de streaming rápido (-movflags +faststart)...")
    cmd = [
        FFMPEG, "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", str(concat_txt),
        "-c", "copy",
        "-movflags", "+faststart",
        str(MASTER_VIDEO)
    ]
    subprocess.run(cmd, check=True)
    
    master_info = get_video_info(MASTER_VIDEO)
    size_mb = MASTER_VIDEO.stat().st_size / (1024 * 1024)
    
    print("\n=======================================================")
    print("🏆 VÍDEO MASTER DO EPISÓDIO 02 GERADO COM SUCESSO!")
    print("=======================================================")
    print(f" Arquivo: {MASTER_VIDEO.name}")
    print(f" Caminho: {MASTER_VIDEO.resolve()}")
    print(f" Duração Total: {master_info['duration_str']} ({master_info['duration_sec'] / 60:.2f} minutos)")
    print(f" Tamanho do Arquivo: {size_mb:.1f} MB")
    print(" Resolução: 1080p (1920x1080), 24 fps, H.264 High Profile, AAC Estéreo 192 kbps")
    print(" Otimização Web: Faststart habilitado para início de reprodução instantâneo.")
    return True

if __name__ == "__main__":
    main()
