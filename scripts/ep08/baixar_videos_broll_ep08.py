"""
Download e Processamento de B-Rolls de Vídeo Históricos · Episódio 08 (Sony vs. Nintendo)
Códice Corporativo
Baixa clipes curtos de 8 a 10s de gameplay nostálgico e demos históricas,
remove áudio original (-an) e padroniza em 1080p 24fps.
"""

import os
import subprocess
from pathlib import Path
import imageio_ffmpeg
import yt_dlp

BASE_DIR = Path(__file__).resolve().parent.parent.parent
VID_DIR = BASE_DIR / "producao" / "ep08" / "videos"
VID_DIR.mkdir(parents=True, exist_ok=True)

ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
ffmpeg_dir = os.path.dirname(ffmpeg_exe)
os.environ["PATH"] = ffmpeg_dir + os.pathsep + os.environ.get("PATH", "")

CLIPS_TO_FETCH = [
    {
        "id": "c1_c",
        "name": "c1_c_mario_world.mp4",
        "query": "ytsearch1:Super Mario World SNES gameplay no commentary 1080p",
        "range": (25, 34)
    },
    {
        "id": "c3_f",
        "name": "c3_f_trex_demo.mp4",
        "query": "ytsearch1:PlayStation 1 Dinosaur demo 1994 60fps",
        "range": (15, 24)
    },
    {
        "id": "c4_e",
        "name": "c4_e_ff7_midgar.mp4",
        "query": "ytsearch1:Final Fantasy VII PS1 original opening cinematic train",
        "range": (132, 142)
    },
    {
        "id": "c5_b",
        "name": "c5_b_ridge_racer.mp4",
        "query": "ytsearch1:Ridge Racer PS1 gameplay 60fps no commentary",
        "range": (30, 39)
    }
]

def main():
    print("=======================================================")
    print("🎬 BAIXANDO E FORMATANDO B-ROLLS DE VÍDEO (EPISÓDIO 08)")
    print("=======================================================")
    
    for item in CLIPS_TO_FETCH:
        out_final = VID_DIR / item["name"]
        if out_final.exists() and out_final.stat().st_size > 50000:
            print(f"✓ Já existe e pronto: {item['name']} ({out_final.stat().st_size} bytes)")
            continue
            
        temp_dl = VID_DIR / f"temp_{item['id']}.mp4"
        out_tmpl = str(VID_DIR / f"temp_{item['id']}.%(ext)s")
        
        print(f"\n🔎 [{item['id']}] Buscando e baixando: {item['query']}...")
        ydl_opts = {
            "ffmpeg_location": ffmpeg_dir,
            "format": "bestvideo[height<=1080][ext=mp4]/best[ext=mp4]/best",
            "outtmpl": out_tmpl,
            "download_ranges": yt_dlp.utils.download_range_func(None, [item["range"]]),
            "force_keyframes_at_cuts": True,
            "quiet": True
        }
        
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.extract_info(item["query"], download=True)
                
            # Localizar arquivo baixado (pode ser .mp4 ou .mkv)
            downloaded = list(VID_DIR.glob(f"temp_{item['id']}.*"))
            if downloaded:
                src_dl = downloaded[0]
                print(f"   ⚙️ Formatando em 1080p 24fps sem som: {item['name']}...")
                # Padronizar para 1920x1080 24fps mudo (-an) com pillarbox/letterbox limpo
                subprocess.run([
                    ffmpeg_exe, "-y", "-i", str(src_dl), "-an",
                    "-vf", "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=black",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "24", str(out_final)
                ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                
                # Deletar temporário
                try:
                    src_dl.unlink()
                except Exception:
                    pass
                    
                print(f"   ✓ Clípe gerado com sucesso: {out_final.name} ({out_final.stat().st_size} bytes)")
        except Exception as e:
            print(f"   ⚠️ Erro ao processar {item['id']}: {e}")
            
    print("\n=======================================================")
    print("🎉 TODOS OS B-ROLLS DE VÍDEO FORAM BAIXADOS E FORMATADOS!")
    print("=======================================================")

if __name__ == "__main__":
    main()
