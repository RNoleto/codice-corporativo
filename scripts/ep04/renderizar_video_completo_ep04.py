"""
Motor Avançado de Renderização Audiovisual (1080p 24fps) · Códice Corporativo
Episódio 04: Netflix vs. Blockbuster: A Soberba de US$ 50 Milhões que Destruiu um Império

Esteira Completa:
1. Síntese neural de voz de todos os 32 cortes (Edge-TTS pt-BR-AntonioNeural).
2. Renderização de cada corte com Ken Burns sutil (zoom-in / zoom-out 1.00x a 1.04x).
3. HUDs táticos animados (Lower Thirds cinematográficos) e marca d'água Códice Corporativo.
4. Capas Capitulares Oficiais de transição para cada um dos 5 Atos (3.5s).
5. Capa de Conclusão / CTA Oficial com Bend Oregon ao final do Ato 5 (5.0s).
6. Síntese de trilha sonora ambiente (drone cinematográfico calibrated at 0.16) e mixagem com locução (1.0).
7. Concatenação dos 5 atos no Master Final 1080p do episódio.
"""

import os
import sys
import asyncio
import subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import imageio_ffmpeg
import edge_tts

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR / "scripts" / "ep04"))
from gerar_html_para_pdf_ep04 import EPISODE_DATA

EP_DIR = BASE_DIR / "producao" / "ep04"
AUDIO_DIR = EP_DIR / "audio"
VIDEO_DIR = EP_DIR / "video"
CLIPS_DIR = VIDEO_DIR / "clips"

AUDIO_DIR.mkdir(parents=True, exist_ok=True)
VIDEO_DIR.mkdir(parents=True, exist_ok=True)
CLIPS_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1920
HEIGHT = 1080
FPS = 24
VOICE = "pt-BR-AntonioNeural"

COLOR_CARMINE = (220, 38, 38)
COLOR_GOLD = (212, 175, 55)
COLOR_AMBER = (252, 165, 165)
COLOR_WHITE = (248, 250, 252)
COLOR_GRAY = (148, 163, 184)
COLOR_CARD_BG = (10, 14, 22, 235)
COLOR_BADGE_BG = (22, 28, 38, 245)

def get_font(size, bold=False):
    font_paths = [
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
        r"C:\Windows\Fonts\georgiab.ttf" if bold else r"C:\Windows\Fonts\georgia.ttf",
    ]
    for p in font_paths:
        p_obj = Path(p)
        if p_obj.exists():
            try:
                return ImageFont.truetype(str(p_obj), size)
            except Exception:
                pass
    return ImageFont.load_default()

def get_audio_duration(path):
    cmd = [FFMPEG, "-i", str(path)]
    res = subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    for line in res.stderr.splitlines():
        if "Duration:" in line:
            dur_str = line.split("Duration:")[1].split(",")[0].strip()
            h, m, s = dur_str.split(":")
            return float(h)*3600 + float(m)*60 + float(s)
    return 10.0

async def synthesize_one(text, out_path):
    if out_path.exists() and out_path.stat().st_size > 5000:
        return
    tmp_path = out_path.with_suffix(".tmp.mp3")
    communicate = edge_tts.Communicate(text, VOICE)
    await communicate.save(str(tmp_path))
    # Normalizar para 44100Hz stereo com 0.25s de silêncio no final para pausa natural
    cmd = [
        FFMPEG, "-y", "-i", str(tmp_path),
        "-af", "apad=pad_dur=0.25",
        "-ar", "44100", "-ac", "2", "-b:a", "192k",
        str(out_path)
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if tmp_path.exists():
        tmp_path.unlink()

async def synthesize_all_audios():
    print("🎙️ Iniciando síntese neural de todos os 32 cortes de áudio (Edge-TTS)...")
    tasks = []
    cut_map = {}
    for act in EPISODE_DATA["acts"]:
        for sc in act["scenes"]:
            for cut in sc["cuts"]:
                cid = cut["id"]
                out_p = AUDIO_DIR / f"{cid}.mp3"
                tasks.append(synthesize_one(cut["narration"], out_p))
                cut_map[cid] = out_p
    await asyncio.gather(*tasks)
    print("✓ Todos os 32 áudios foram sintetizados com perfeição!")
    return cut_map

def compute_motion(t, in_start, in_dur, hold_dur, out_dur, slide_dist=30, direction="x"):
    t_in_end = in_start + in_dur
    t_hold_end = t_in_end + hold_dur
    t_out_end = t_hold_end + out_dur
    
    if t < in_start:
        ox = -slide_dist if direction == "x" else 0
        oy = slide_dist if direction == "y" else 0
        return 0.0, ox, oy
    elif t < t_in_end:
        p = (t - in_start) / in_dur
        eased = 1.0 - (1.0 - p) ** 3
        ox = int(-slide_dist * (1.0 - eased)) if direction == "x" else 0
        oy = int(slide_dist * (1.0 - eased)) if direction == "y" else 0
        return eased, ox, oy
    elif t < t_hold_end:
        return 1.0, 0, 0
    elif t < t_out_end:
        p = (t - t_hold_end) / out_dur
        eased = p * p
        ox = int(slide_dist * eased) if direction == "x" else 0
        oy = int(slide_dist * eased) if direction == "y" else 0
        return 1.0 - eased, ox, oy
    else:
        ox = slide_dist if direction == "x" else 0
        oy = slide_dist if direction == "y" else 0
        return 0.0, ox, oy

def paste_animated_patch(canvas_rgba, patch_rgba, x, y, opacity, offset_x=0, offset_y=0):
    if opacity <= 0.005:
        return
    pos_x = x + offset_x
    pos_y = y + offset_y
    if opacity >= 0.995:
        canvas_rgba.alpha_composite(patch_rgba, (pos_x, pos_y))
    else:
        lut = [int(i * opacity) for i in range(256)]
        r, g, b, a = patch_rgba.split()
        a_faded = a.point(lut)
        patch_faded = Image.merge("RGBA", (r, g, b, a_faded))
        canvas_rgba.alpha_composite(patch_faded, (pos_x, pos_y))

def create_hud_card_patch(title, subtitle=None, tag="DOSSIÊ INVESTIGATIVO"):
    f_badge = get_font(13, bold=True)
    f_title = get_font(22, bold=True)
    f_sub = get_font(15, bold=False)
    
    dummy = Image.new("RGBA", (10, 10))
    d_dummy = ImageDraw.Draw(dummy)
    
    w_title = d_dummy.textbbox((0, 0), title, font=f_title)[2]
    w_sub = d_dummy.textbbox((0, 0), subtitle, font=f_sub)[2] if subtitle else 0
    w_badge = d_dummy.textbbox((0, 0), tag, font=f_badge)[2] + 24
    
    content_w = max(w_title, w_sub, w_badge)
    box_w = max(content_w + 50, 520)
    box_h = 104 if subtitle else 74
    
    patch = Image.new("RGBA", (box_w + 10, box_h + 10), (0, 0, 0, 0))
    draw = ImageDraw.Draw(patch)
    
    draw.rectangle([3, 3, box_w + 3, box_h + 3], fill=(0, 0, 0, 140))
    draw.rectangle([0, 0, box_w, box_h], fill=COLOR_CARD_BG, outline=(*COLOR_CARMINE, 140), width=1)
    draw.rectangle([0, 0, 5, box_h], fill=(*COLOR_CARMINE, 255))
    
    cur_y = 14
    draw.rectangle([18, cur_y, 18 + w_badge, cur_y + 22], fill=COLOR_BADGE_BG, outline=(*COLOR_CARMINE, 200), width=1)
    draw.text((18 + w_badge // 2, cur_y + 11), tag, fill=(*COLOR_AMBER, 255), font=f_badge, anchor="mm")
    cur_y += 32
    
    draw.text((18, cur_y), title, fill=(*COLOR_WHITE, 255), font=f_title)
    if subtitle:
        cur_y += 26
        draw.text((18, cur_y), subtitle, fill=(*COLOR_GOLD, 240), font=f_sub)
        
    return patch

def create_watermark_patch():
    wm_w, wm_h = 460, 60
    patch = Image.new("RGBA", (wm_w, wm_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(patch)
    
    f_wm = get_font(18, bold=True)
    f_sub = get_font(12, bold=False)
    
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1), (1, 1), (2, 2)]:
        draw.text((wm_w - 45 + dx, 10 + dy), "CÓDICE CORPORATIVO", fill=(0, 0, 0, 210), font=f_wm, anchor="rm")
        draw.text((wm_w - 45 + dx, 31 + dy), "DOSSIÊ DE INVESTIGAÇÃO · EP 04", fill=(0, 0, 0, 190), font=f_sub, anchor="rm")
        
    draw.text((wm_w - 45, 10), "CÓDICE CORPORATIVO", fill=(*COLOR_WHITE, 255), font=f_wm, anchor="rm")
    draw.text((wm_w - 45, 31), "DOSSIÊ DE INVESTIGAÇÃO · EP 04", fill=(*COLOR_GRAY, 240), font=f_sub, anchor="rm")
    draw.ellipse([wm_w - 35, 5, wm_w - 27, 13], fill=(*COLOR_CARMINE, 255))
    return patch

def render_clip(base_img, duration_sec, output_path, hud_data=None,
                zoom_in=True, fade_in=False, fade_out=False, show_wm=True):
    num_frames = int(duration_sec * FPS)
    hud_patch = None
    if hud_data:
        hud_patch = create_hud_card_patch(
            title=hud_data.get("title", ""),
            subtitle=hud_data.get("subtitle"),
            tag=hud_data.get("tag", "DOSSIÊ INVESTIGATIVO")
        )
    wm_patch = create_watermark_patch()
    
    in_start = 0.5
    in_dur = 0.5
    out_dur = 0.5
    hold_dur = max(2.0, min(duration_sec - 1.5, 6.0))
    hud_timing = {"in_start": in_start, "in_dur": in_dur, "hold_dur": hold_dur, "out_dur": out_dur}
    
    cmd = [
        FFMPEG, "-y",
        "-f", "rawvideo",
        "-vcodec", "rawvideo",
        "-s", f"{WIDTH}x{HEIGHT}",
        "-pix_fmt", "rgb24",
        "-r", str(FPS),
        "-i", "-",
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-preset", "veryfast",
        "-crf", "18",
        str(output_path)
    ]
    
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    base_rgba = base_img.convert("RGBA")
    black_frame = Image.new("RGB", (WIDTH, HEIGHT), (0, 0, 0))
    
    for f in range(num_frames):
        t = f / FPS
        progress = f / num_frames
        
        # Ken Burns suave: 1.00 a 1.04
        if zoom_in:
            scale = 1.0 + 0.04 * progress
        else:
            scale = 1.04 - 0.04 * progress
            
        crop_w = int(WIDTH / scale)
        crop_h = int(HEIGHT / scale)
        crop_x = (WIDTH - crop_w) // 2
        crop_y = (HEIGHT - crop_h) // 2
        
        frame = base_rgba.crop((crop_x, crop_y, crop_x + crop_w, crop_y + crop_h))
        frame = frame.resize((WIDTH, HEIGHT), Image.Resampling.BILINEAR)
        
        if show_wm:
            paste_animated_patch(frame, wm_patch, WIDTH - 460 - 45, 16, 0.35)
            
        if hud_patch:
            h_op, h_ox, _ = compute_motion(t, hud_timing["in_start"], hud_timing["in_dur"],
                                           hud_timing["hold_dur"], hud_timing["out_dur"],
                                           slide_dist=30, direction="x")
            paste_animated_patch(frame, hud_patch, 45, 26, h_op, offset_x=h_ox, offset_y=0)
            
        frame_rgb = frame.convert("RGB")
        if fade_in and f < 14:
            frame_rgb = Image.blend(black_frame, frame_rgb, f / 14.0)
        if fade_out and f >= num_frames - 12:
            frame_rgb = Image.blend(black_frame, frame_rgb, (num_frames - 1 - f) / 12.0)
            
        proc.stdin.write(frame_rgb.tobytes())
        
    proc.stdin.close()
    proc.wait()

def generate_ambient_audio(total_dur, out_path):
    sr = 44100
    t = np.linspace(0, total_dur, int(sr * total_dur), False)
    f1 = 55.0 + 0.3 * np.sin(2 * np.pi * 0.08 * t)
    f2 = 82.4 + 0.2 * np.sin(2 * np.pi * 0.06 * t)
    f3 = 110.0 + 0.4 * np.cos(2 * np.pi * 0.1 * t)
    drone = (0.35 * np.sin(2 * np.pi * f1 * t) + 0.25 * np.sin(2 * np.pi * f2 * t) + 0.18 * np.sin(2 * np.pi * f3 * t))
    drone = drone / np.max(np.abs(drone)) * 0.16
    fade_len = int(sr * 2.0)
    drone[:fade_len] *= np.linspace(0, 1, fade_len)
    drone[-fade_len:] *= np.linspace(1, 0, fade_len)
    raw_path = out_path.with_suffix(".raw")
    with open(raw_path, "wb") as f:
        f.write((drone * 32767).astype(np.int16).tobytes())
    cmd = [
        FFMPEG, "-y", "-f", "s16le", "-ar", "44100", "-ac", "1",
        "-i", str(raw_path), "-c:a", "libmp3lame", "-b:a", "192k", str(out_path)
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if raw_path.exists():
        raw_path.unlink()

def render_act(act_data):
    act_num = act_data["num"]
    print(f"\n=======================================================")
    print(f"🎬 RENDERIZANDO ATO {act_num}: {act_data['title'].upper()}")
    print(f"=======================================================")
    
    act_dir = VIDEO_DIR / f"ato{act_num}"
    act_dir.mkdir(parents=True, exist_ok=True)
    
    clips = []
    audios = []
    
    # 1. Capa Capitular Oficial do Ato (3.5s)
    capa_path = BASE_DIR / act_data["cover"]
    capa_clip = act_dir / f"clip_capa_ato{act_num}.mp4"
    if not (capa_clip.exists() and abs(get_audio_duration(capa_clip) - 3.5) < 0.4):
        print(f" ▸ Capa Capitular Oficial do Ato {act_num} (3.5s)...")
        im_capa = Image.open(capa_path).convert("RGB")
        render_clip(im_capa, 3.5, capa_clip, hud_data=None, zoom_in=True, fade_in=(act_num == 1), fade_out=False, show_wm=False)
    else:
        print(f" ▸ Capa Capitular Ato {act_num} já em cache.")
    clips.append(capa_clip)
    
    capa_silence = act_dir / f"silence_capa_ato{act_num}.mp3"
    subprocess.run([
        FFMPEG, "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
        "-t", "3.5", "-c:a", "libmp3lame", "-b:a", "192k", str(capa_silence)
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    audios.append(capa_silence)
    
    # 2. Cenas e cortes do ato
    cut_counter = 0
    for sc in act_data["scenes"]:
        for cut in sc["cuts"]:
            cut_counter += 1
            cid = cut["id"]
            img_path = BASE_DIR / cut["img"]
            aud_path = AUDIO_DIR / f"{cid}.mp3"
            
            dur = get_audio_duration(aud_path)
            clip_path = act_dir / f"clip_{cid}.mp4"
            
            # Reutilizar clipe se já renderizado com a mesma duração
            if clip_path.exists() and abs(get_audio_duration(clip_path) - dur) < 0.4:
                print(f"   [{cut_counter}] Corte {cid} já em cache ({dur:.1f}s), reutilizando...")
                clips.append(clip_path)
                audios.append(aud_path)
                continue
                
            print(f"   [{cut_counter}] Corte {cid} · {cut['title']} ({dur:.1f}s)...")
            
            im = Image.open(img_path).convert("RGB")
            zoom_in = (cut_counter % 2 == 1)
            
            hud_info = {
                "title": cut["title"],
                "subtitle": cut.get("hud"),
                "tag": cut.get("tag", "DOSSIÊ INVESTIGATIVO")
            }
            
            render_clip(
                im, dur, clip_path,
                hud_data=hud_info,
                zoom_in=zoom_in,
                fade_in=False,
                fade_out=False,
                show_wm=True
            )
            clips.append(clip_path)
            audios.append(aud_path)
            
    # 3. Se for o Ato 5, acrescentar a Capa de Conclusão / CTA Oficial (5.0s)
    if act_num == 5:
        concl_path = BASE_DIR / EPISODE_DATA["conclusion_image"]
        concl_clip = act_dir / "clip_capa_conclusao_cta.mp4"
        if not (concl_clip.exists() and abs(get_audio_duration(concl_clip) - 5.0) < 0.4):
            print(" ▸ Adicionando Capa de Conclusão / CTA Oficial (5.0s)...")
            im_concl = Image.open(concl_path).convert("RGB")
            render_clip(im_concl, 5.0, concl_clip, hud_data=None, zoom_in=False, fade_in=False, fade_out=True, show_wm=False)
        else:
            print(" ▸ Capa de Conclusão já em cache.")
        clips.append(concl_clip)
        
        concl_silence = act_dir / "silence_conclusao.mp3"
        subprocess.run([
            FFMPEG, "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
            "-t", "5.0", "-c:a", "libmp3lame", "-b:a", "192k", str(concl_silence)
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        audios.append(concl_silence)

    # 4. Concatenação de vídeo e áudio do ato
    concat_txt_v = act_dir / "concat_v.txt"
    with open(concat_txt_v, "w", encoding="utf-8") as f:
        for c in clips:
            f.write(f"file '{c.resolve()}'\n")
            
    video_concat = act_dir / "video_raw.mp4"
    subprocess.run([
        FFMPEG, "-y", "-f", "concat", "-safe", "0",
        "-i", str(concat_txt_v), "-c", "copy", str(video_concat)
    ], check=True, stdout=subprocess.DEVNULL)
    
    concat_txt_a = act_dir / "concat_a.txt"
    with open(concat_txt_a, "w", encoding="utf-8") as f:
        for a in audios:
            f.write(f"file '{a.resolve()}'\n")
            
    audio_concat = act_dir / "voice_raw.mp3"
    subprocess.run([
        FFMPEG, "-y", "-f", "concat", "-safe", "0",
        "-i", str(concat_txt_a), "-c", "copy", str(audio_concat)
    ], check=True, stdout=subprocess.DEVNULL)
    
    # 5. Trilha sonora ambiente drone contínua
    total_dur = get_audio_duration(audio_concat)
    ambient_mp3 = act_dir / "ambient_drone.mp3"
    generate_ambient_audio(total_dur, ambient_mp3)
    
    # 6. Muxing final do ato
    final_act_video = act_dir / f"video_ato{act_num}.mp4"
    print(f" ▸ Mixando áudio e exportando Ato {act_num} ({total_dur/60:.2f} min)...")
    cmd_mux = [
        FFMPEG, "-y",
        "-i", str(video_concat),
        "-i", str(audio_concat),
        "-i", str(ambient_mp3),
        "-filter_complex", "[1:a]volume=1.0[v1];[2:a]volume=0.16[v2];[v1][v2]amix=inputs=2:duration=first:dropout_transition=2[aout]",
        "-map", "0:v",
        "-map", "[aout]",
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        str(final_act_video)
    ]
    subprocess.run(cmd_mux, check=True, stdout=subprocess.DEVNULL)
    print(f"✓ Ato {act_num} finalizado: {final_act_video.name}")
    return final_act_video

def concatenate_master(act_videos):
    print("\n=======================================================")
    print("🎬 CONCATENANDO TODOS OS 5 ATOS NO VÍDEO MASTER FINAL")
    print("=======================================================")
    
    master_txt = VIDEO_DIR / "master_concat.txt"
    with open(master_txt, "w", encoding="utf-8") as f:
        for v in act_videos:
            f.write(f"file '{v.resolve()}'\n")
            
    master_out_ep = EP_DIR / "A_Guerra_do_Streaming_Netflix_vs_Blockbuster_Master_1080p.mp4"
    master_out_root = BASE_DIR / "A_Guerra_do_Streaming_Netflix_vs_Blockbuster_Master_1080p.mp4"
    
    cmd = [
        FFMPEG, "-y", "-f", "concat", "-safe", "0",
        "-i", str(master_txt), "-c", "copy", str(master_out_ep)
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
    
    # Copiar para raiz do canal
    import shutil
    shutil.copy2(master_out_ep, master_out_root)
    
    dur = get_audio_duration(master_out_ep)
    size_mb = master_out_ep.stat().st_size / (1024 * 1024)
    print(f"🎉 VÍDEO MASTER CONCLUÍDO COM SUCESSO!")
    print(f" ▸ Arquivo: {master_out_root}")
    print(f" ▸ Duração Total: {int(dur // 60)}m {int(dur % 60):02d}s ({dur:.1f} segundos)")
    print(f" ▸ Tamanho: {size_mb:.2f} MB")
    return master_out_root

async def main():
    await synthesize_all_audios()
    
    act_videos = []
    for act in EPISODE_DATA["acts"]:
        act_vid = render_act(act)
        act_videos.append(act_vid)
        
    master = concatenate_master(act_videos)
    print(f"\n🚀 Tudo pronto para publicação: {master}")

if __name__ == "__main__":
    asyncio.run(main())
