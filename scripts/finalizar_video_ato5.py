"""
Finalizador e Concat do Vídeo do Ato 5 · Códice Corporativo
Episódio 01 · A Guerra dos Irmãos Dassler (Adidas vs Puma)
"""

import shutil
import subprocess
from pathlib import Path
import numpy as np
import imageio_ffmpeg

BASE_DIR = Path(__file__).resolve().parent.parent
VIDEO_DIR = BASE_DIR / "producao" / "ato5" / "video"
AUDIO_DIR = BASE_DIR / "producao" / "ato5" / "audio"
FINAL_VIDEO = BASE_DIR / "video_ato5_adidas_vs_puma.mp4"

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

def finalize():
    print("=== FINALIZANDO VÍDEO DO ATO 5 ===")
    
    # 1. Substituir v_cena_03 pelo test_c3 validado
    test_c3 = VIDEO_DIR / "test_c3.mp4"
    v_c3 = VIDEO_DIR / "v_cena_03.mp4"
    if test_c3.exists():
        shutil.copy(test_c3, v_c3)
        print("✓ v_cena_03.mp4 atualizado com sucesso a partir de test_c3.mp4")
        
    clips = [
        VIDEO_DIR / "v_capa_ato5.mp4",
        VIDEO_DIR / "v_cena_01.mp4",
        VIDEO_DIR / "v_cena_02.mp4",
        v_c3,
        VIDEO_DIR / "v_cena_04.mp4",
    ]
    
    for c in clips:
        res = subprocess.run([FFMPEG, "-i", str(c)], stderr=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
        dur = "desconhecido"
        for line in res.stderr.splitlines():
            if "Duration:" in line:
                dur = line.split("Duration:")[1].split(",")[0].strip()
        print(f"Clip: {c.name} -> Duração: {dur} ({c.stat().st_size / 1024:.1f} KB)")
        
    # 2. Concat de Vídeo
    concat_list = VIDEO_DIR / "concat_list.txt"
    with open(concat_list, "w") as f:
        for c in clips:
            f.write(f"file '{c.resolve()}'\n")
            
    video_only = VIDEO_DIR / "video_raw_concat.mp4"
    cmd_cat = [
        FFMPEG, "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", str(concat_list),
        "-c", "copy",
        str(video_only)
    ]
    subprocess.run(cmd_cat, check=True)
    print("✓ Vídeo bruto concatenado com sucesso.")
    
    # 3. Concat de Narração
    dur_capa = 3.5
    audio_capa = VIDEO_DIR / "silence_capa.mp3"
    cmd_silence = [
        FFMPEG, "-y",
        "-f", "lavfi",
        "-i", f"anullsrc=r=24000:cl=mono",
        "-t", str(dur_capa),
        "-q:a", "9",
        "-acodec", "libmp3lame",
        str(audio_capa)
    ]
    subprocess.run(cmd_silence, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    
    audio_concat_list = VIDEO_DIR / "audio_concat_list.txt"
    audios = [
        audio_capa,
        AUDIO_DIR / "cena_01_mortes_sepulturas_opostas.mp3",
        AUDIO_DIR / "cena_02_perda_controle_paz_2009.mp3",
        AUDIO_DIR / "cena_03_caso_nas_telas_filme_livro.mp3",
        AUDIO_DIR / "cena_04_licao_moral_encerramento.mp3",
    ]
    with open(audio_concat_list, "w") as f:
        for a in audios:
            f.write(f"file '{a.resolve()}'\n")
            
    voice_full = VIDEO_DIR / "voice_full.mp3"
    cmd_audio_cat = [
        FFMPEG, "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", str(audio_concat_list),
        "-c", "copy",
        str(voice_full)
    ]
    subprocess.run(cmd_audio_cat, check=True)
    print("✓ Narração completa concatenada com sucesso.")
    
    # 4. Trilha Sonora e Efeitos
    # Calcular duração total do vídeo
    res_dur = subprocess.run([FFMPEG, "-i", str(video_only)], stderr=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    total_dur = 172.0
    for line in res_dur.stderr.splitlines():
        if "Duration:" in line:
            dur_str = line.split("Duration:")[1].split(",")[0].strip()
            h, m, s = dur_str.split(":")
            total_dur = float(h)*3600 + float(m)*60 + float(s)
            break
            
    print(f"Duração total do vídeo bruto: {total_dur:.2f}s")
    
    ambient_audio = VIDEO_DIR / "ambient_drone.mp3"
    sr = 44100
    t = np.linspace(0, total_dur, int(sr * total_dur), False)
    
    # Frequências graves fúnebres e meditativas (D menor)
    f1 = 48.0 + 0.20 * np.sin(2 * np.pi * 0.05 * t)
    f2 = 72.0 + 0.15 * np.sin(2 * np.pi * 0.04 * t)
    f3 = 114.0 + 0.25 * np.cos(2 * np.pi * 0.07 * t)
    drone = (0.38 * np.sin(2 * np.pi * f1 * t) + 0.28 * np.sin(2 * np.pi * f2 * t) + 0.16 * np.sin(2 * np.pi * f3 * t))
    drone = drone / np.max(np.abs(drone)) * 0.18
    
    # Impacto Sub-bass cinematográfico na capa
    boom_mask = t < dur_capa
    t_boom = t[boom_mask]
    f_boom = 50.0 * np.exp(-0.35 * t_boom)
    boom_env = np.exp(-0.90 * t_boom)
    drone[boom_mask] += 0.40 * np.sin(2 * np.pi * f_boom * t_boom) * boom_env
    
    # Sino fúnebre ressoando suavemente na cena 1 (t=5s) e cena 4 (t = total_dur - 35s)
    for t_bell_start in [5.0, total_dur - 35.0]:
        bell_mask = (t >= t_bell_start) & (t < t_bell_start + 12.0)
        t_bell = t[bell_mask] - t_bell_start
        bell_env = np.exp(-0.45 * t_bell)
        bell_sig = (0.15 * np.sin(2 * np.pi * 216.0 * t_bell) + 0.08 * np.sin(2 * np.pi * 432.0 * t_bell)) * bell_env
        drone[bell_mask] += bell_sig
        
    fade_len = int(sr * 2.5)
    drone[:fade_len] *= np.linspace(0, 1, fade_len)
    drone[-fade_len:] *= np.linspace(1, 0, fade_len)
    raw_path = VIDEO_DIR / "temp_drone.raw"
    with open(raw_path, "wb") as f:
        f.write((drone * 32767).astype(np.int16).tobytes())
    cmd_drone = [
        FFMPEG, "-y", "-f", "s16le", "-ar", "44100", "-ac", "1",
        "-i", str(raw_path), "-c:a", "libmp3lame", "-b:a", "192k", str(ambient_audio)
    ]
    subprocess.run(cmd_drone, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if raw_path.exists():
        raw_path.unlink()
        
    # 5. Mixagem Final
    cmd_final = [
        FFMPEG, "-y",
        "-i", str(video_only),
        "-i", str(voice_full),
        "-i", str(ambient_audio),
        "-filter_complex", "[1:a]volume=1.0[v1];[2:a]volume=0.22[v2];[v1][v2]amix=inputs=2:duration=first:dropout_transition=2[aout]",
        "-map", "0:v",
        "-map", "[aout]",
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        str(FINAL_VIDEO)
    ]
    print("Renderizando mixagem final com áudio sincronizado...")
    subprocess.run(cmd_final, check=True)
    
    # 6. Verificação do Vídeo Final
    res_final = subprocess.run([FFMPEG, "-i", str(FINAL_VIDEO)], stderr=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    dur_final = "desconhecido"
    for line in res_final.stderr.splitlines():
        if "Duration:" in line:
            dur_final = line.split("Duration:")[1].split(",")[0].strip()
            
    size_mb = FINAL_VIDEO.stat().st_size / (1024*1024)
    print(f"🎉 SUCESSO ABSOLUTO! Vídeo final exportado em: {FINAL_VIDEO}")
    print(f"📊 Tamanho: {size_mb:.1f} MB | Duração: {dur_final}")

if __name__ == "__main__":
    finalize()
