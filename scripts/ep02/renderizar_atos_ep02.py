"""
Motor de Renderização Cinematográfica dos 5 Atos (1080p 24fps)
Episódio 02 · Ferrari vs. Lamborghini: A Vingança dos Tratores
Códice Corporativo
"""

import os
import sys
import subprocess
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import imageio_ffmpeg

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep02"

WIDTH = 1920
HEIGHT = 1080
FPS = 24

# Paleta Oficial Códice Corporativo
COLOR_CARMINE = (220, 38, 38)     # #DC2626 Vermelho Carimbo
COLOR_AMBER = (252, 165, 165)     # #FCA5A5 Alerta Suave
COLOR_GOLD = (212, 175, 55)       # #D4AF37 Ouro Envelhecido
COLOR_WHITE = (248, 250, 252)     # #F8FAFC Branco Platina
COLOR_GRAY = (148, 163, 184)      # #94A3B8 Cinza Dossiê
COLOR_CARD_BG = (12, 16, 24, 230) # Ônix Glassmorphism 90%
COLOR_BADGE_BG = (22, 28, 38, 245)# Fundo da Tag

def get_font(size, bold=False):
    font_paths = [
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
        r"C:\Windows\Fonts\georgiab.ttf" if bold else r"C:\Windows\Fonts\georgia.ttf",
    ]
    for p in font_paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except:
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

def create_hud_card_patch(hud_data):
    line1 = hud_data.get("line1", "")
    line2 = hud_data.get("line2", "")
    badge = hud_data.get("badge", "")
    year = hud_data.get("year", "")
    
    f_badge = get_font(11, bold=True)
    f_year = get_font(12, bold=True)
    f_main = get_font(21, bold=True)
    f_sub = get_font(15, bold=False)
    
    dummy = Image.new("RGBA", (10, 10))
    d_dummy = ImageDraw.Draw(dummy)
    
    w_l1 = d_dummy.textbbox((0, 0), line1, font=f_main)[2]
    w_l2 = d_dummy.textbbox((0, 0), line2, font=f_sub)[2]
    
    w_badge = d_dummy.textbbox((0, 0), badge, font=f_badge)[2] + 20 if badge else 0
    w_year = d_dummy.textbbox((0, 0), year, font=f_year)[2] + 15 if year else 0
    
    content_w = max(w_l1, w_l2, w_badge + w_year + 15)
    box_w = max(content_w + 48, 500)
    box_h = 104 if badge else 76
    
    patch = Image.new("RGBA", (box_w + 10, box_h + 10), (0, 0, 0, 0))
    draw = ImageDraw.Draw(patch)
    
    draw.rectangle([3, 3, box_w + 3, box_h + 3], fill=(0, 0, 0, 130))
    draw.rectangle([0, 0, box_w, box_h], fill=COLOR_CARD_BG, outline=(*COLOR_CARMINE, 120), width=1)
    draw.rectangle([0, 0, 5, box_h], fill=(*COLOR_CARMINE, 255))
    
    cur_y = 14
    if badge:
        draw.rectangle([18, cur_y, 18 + w_badge, cur_y + 20], fill=COLOR_BADGE_BG, outline=(*COLOR_CARMINE, 220), width=1)
        draw.text((18 + w_badge // 2, cur_y + 10), badge, fill=(*COLOR_AMBER, 255), font=f_badge, anchor="mm")
        if year:
            draw.text((18 + w_badge + 12, cur_y + 10), year, fill=(*COLOR_GOLD, 240), font=f_year, anchor="lm")
        cur_y += 30
    else:
        cur_y += 8
        
    draw.text((18, cur_y), line1, fill=(*COLOR_WHITE, 255), font=f_main)
    cur_y += 26
    draw.text((18, cur_y), line2, fill=(*COLOR_GRAY, 255), font=f_sub)
    
    return patch

def create_lower_third_patch(name, dates, role, width=540, height=115):
    patch = Image.new("RGBA", (width + 10, height + 10), (0, 0, 0, 0))
    draw = ImageDraw.Draw(patch)
    
    f_name = get_font(24, bold=True)
    f_desc = get_font(15, bold=False)
    f_role = get_font(16, bold=True)
    
    draw.rectangle([3, 3, width + 3, height + 3], fill=(0, 0, 0, 140))
    draw.rectangle([0, 0, width, height], fill=COLOR_CARD_BG, outline=(*COLOR_CARMINE, 140), width=1)
    draw.rectangle([0, 0, 5, height], fill=(*COLOR_CARMINE, 255))
    
    draw.text((22, 16), name, fill=(*COLOR_WHITE, 255), font=f_name)
    draw.text((22, 50), dates, fill=(*COLOR_GRAY, 255), font=f_desc)
    draw.text((22, 78), role, fill=(*COLOR_AMBER, 255), font=f_role)
    
    return patch

def create_watermark_patch():
    wm_w, wm_h = 440, 60
    patch = Image.new("RGBA", (wm_w, wm_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(patch)
    
    f_wm = get_font(18, bold=True)
    f_sub = get_font(12, bold=False)
    
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1), (1, 1), (2, 2)]:
        draw.text((wm_w - 45 + dx, 10 + dy), "CÓDICE CORPORATIVO", fill=(0, 0, 0, 210), font=f_wm, anchor="rm")
        draw.text((wm_w - 45 + dx, 31 + dy), "DOSSIÊ DE INVESTIGAÇÃO · EP 02", fill=(0, 0, 0, 190), font=f_sub, anchor="rm")
        
    draw.text((wm_w - 45, 10), "CÓDICE CORPORATIVO", fill=(*COLOR_WHITE, 255), font=f_wm, anchor="rm")
    draw.text((wm_w - 45, 31), "DOSSIÊ DE INVESTIGAÇÃO · EP 02", fill=(*COLOR_GRAY, 240), font=f_sub, anchor="rm")
    
    draw.ellipse([wm_w - 35, 5, wm_w - 27, 13], fill=(*COLOR_CARMINE, 255))
    return patch

def create_cta_patch():
    card_w, card_h = 560, 86
    patch = Image.new("RGBA", (card_w + 10, card_h + 10), (0, 0, 0, 0))
    draw = ImageDraw.Draw(patch)
    
    f_tag = get_font(10, bold=True)
    f_main = get_font(15, bold=True)
    f_sub = get_font(12, bold=False)
    f_btn = get_font(12, bold=True)
    
    draw.rectangle([3, 3, card_w + 3, card_h + 3], fill=(0, 0, 0, 140))
    draw.rectangle([0, 0, card_w, card_h], fill=COLOR_CARD_BG, outline=(*COLOR_CARMINE, 120), width=1)
    draw.rectangle([0, 0, 5, card_h], fill=(*COLOR_CARMINE, 255))
    
    b_w = 110
    draw.rectangle([18, 12, 18 + b_w, 30], fill=COLOR_BADGE_BG, outline=(*COLOR_CARMINE, 180), width=1)
    draw.text((18 + b_w // 2, 21), "CANAL OFICIAL", fill=(*COLOR_AMBER, 255), font=f_tag, anchor="mm")
    
    draw.ellipse([18 + b_w + 10, 17, 18 + b_w + 18, 25], fill=(*COLOR_CARMINE, 255))
    draw.text((18 + b_w + 24, 21), "DESCLASSIFIQUE NOVOS DOSSIÊS", fill=(*COLOR_GRAY, 220), font=f_tag, anchor="lm")
    
    draw.text((18, 42), "INSCREVA-SE NO CÓDICE CORPORATIVO", fill=(*COLOR_WHITE, 255), font=f_main)
    draw.text((18, 63), "Ative o sino para acompanhar novos impérios e quedas", fill=(*COLOR_GRAY, 230), font=f_sub)
    
    btn_w, btn_h = 125, 32
    btn_x = card_w - btn_w - 18
    btn_y = (card_h - btn_h) // 2
    draw.rectangle([btn_x, btn_y, btn_x + btn_w, btn_y + btn_h], fill=(160, 25, 25, 240), outline=(*COLOR_CARMINE, 255), width=1)
    draw.text((btn_x + btn_w // 2, btn_y + btn_h // 2), "INSCREVER-SE", fill=(*COLOR_WHITE, 255), font=f_btn, anchor="mm")
    
    return patch

def render_clip(base_img, duration_sec, output_path, hud_data=None, lower_third_data=None,
                show_cta=False, zoom_in=True, fade_in=False, fade_out=False,
                is_opening=False, show_wm=True):
    num_frames = int(duration_sec * FPS)
    hud_patch = create_hud_card_patch(hud_data) if hud_data else None
    lt_patch = create_lower_third_patch(**lower_third_data) if lower_third_data else None
    wm_patch = create_watermark_patch()
    cta_patch = create_cta_patch() if show_cta else None
    
    hud_timing = {"in_start": 0.8, "in_dur": 0.7, "hold_dur": 5.5, "out_dur": 0.7}
    lt_timing = {"in_start": 1.5, "in_dur": 0.8, "hold_dur": 6.0, "out_dur": 0.8}
    cta_timing = {"in_start": 2.0, "in_dur": 0.8, "hold_dur": 5.0, "out_dur": 0.8}
    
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
        
        if zoom_in:
            scale = 1.0 + 0.05 * progress
        else:
            scale = 1.05 - 0.05 * progress
            
        crop_w = int(WIDTH / scale)
        crop_h = int(HEIGHT / scale)
        crop_x = (WIDTH - crop_w) // 2
        crop_y = (HEIGHT - crop_h) // 2
        
        frame = base_rgba.crop((crop_x, crop_y, crop_x + crop_w, crop_y + crop_h))
        frame = frame.resize((WIDTH, HEIGHT), Image.Resampling.BILINEAR)
        
        if show_wm:
            wm_op = 0.28 if not is_opening else (1.0 if t < 3.0 else max(0.28, 1.0 - (t - 3.0) / 1.5))
            paste_animated_patch(frame, wm_patch, WIDTH - 440 - 45, 16, wm_op)
            
        if hud_patch:
            h_op, h_ox, _ = compute_motion(t, hud_timing["in_start"], hud_timing["in_dur"],
                                           hud_timing["hold_dur"], hud_timing["out_dur"],
                                           slide_dist=30, direction="x")
            paste_animated_patch(frame, hud_patch, 45, 26, h_op, offset_x=h_ox, offset_y=0)
            
        if lt_patch:
            lt_op, _, lt_oy = compute_motion(t, lt_timing["in_start"], lt_timing["in_dur"],
                                             lt_timing["hold_dur"], lt_timing["out_dur"],
                                             slide_dist=25, direction="y")
            paste_animated_patch(frame, lt_patch, 45, HEIGHT - 145, lt_op, offset_x=0, offset_y=lt_oy)
            
        if cta_patch:
            cta_op, _, cta_oy = compute_motion(t, cta_timing["in_start"], cta_timing["in_dur"],
                                               cta_timing["hold_dur"], cta_timing["out_dur"],
                                               slide_dist=25, direction="y")
            paste_animated_patch(frame, cta_patch, WIDTH - 560 - 45, HEIGHT - 86 - 38, cta_op, offset_x=0, offset_y=cta_oy)
            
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

def render_act(act_num, scenes_config):
    print(f"\n=======================================================")
    print(f"🎬 RENDERIZANDO ATO {act_num} (EPISÓDIO 02)")
    print(f"=======================================================")
    
    act_dir = EP_DIR / f"ato{act_num}"
    img_dir = act_dir / "imagens"
    aud_dir = act_dir / "audio"
    vid_dir = act_dir / "video"
    vid_dir.mkdir(parents=True, exist_ok=True)
    
    final_act_video = vid_dir / f"video_ato{act_num}_ferrari_vs_lamborghini.mp4"
    
    clips = []
    audios = []
    
    # 1. Capa do Ato (Intro Card de 3.2s)
    capa_img_path = img_dir / f"capa_ato{act_num}.jpg"
    if capa_img_path.exists():
        capa_clip = vid_dir / f"clip_capa_ato{act_num}.mp4"
        print(f" Renderizando Capa do Ato {act_num}...")
        img_capa = Image.open(capa_img_path).convert("RGB")
        render_clip(img_capa, 3.2, capa_clip, hud_data=None, show_wm=False, zoom_in=True, fade_in=True, fade_out=False)
        clips.append(capa_clip)
        
        # Áudio silencioso correspondente para a capa
        capa_silence = vid_dir / f"silence_capa_ato{act_num}.mp3"
        cmd_silence = [
            FFMPEG, "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
            "-t", "3.2", "-c:a", "libmp3lame", "-b:a", "192k", str(capa_silence)
        ]
        subprocess.run(cmd_silence, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        audios.append(capa_silence)
        
    # 2. Cenas do Ato
    for i, sc in enumerate(scenes_config, start=1):
        img_path = img_dir / sc["img"]
        aud_path = aud_dir / sc["audio"]
        clip_path = vid_dir / f"clip_cena_{i:02d}.mp4"
        
        dur = get_audio_duration(aud_path)
        print(f" Cena {i}: {sc['img']} | {dur:.1f}s...")
        
        img = Image.open(img_path).convert("RGB")
        render_clip(
            img, dur, clip_path,
            hud_data=sc.get("hud"),
            lower_third_data=sc.get("lower_third"),
            show_cta=sc.get("cta", False),
            zoom_in=(i % 2 == 1),
            fade_in=False,
            fade_out=(i == len(scenes_config)),
            is_opening=(act_num == 1 and i == 1),
            show_wm=True
        )
        clips.append(clip_path)
        audios.append(aud_path)
        
    # 3. Concatena os clipes de vídeo do ato
    concat_list = vid_dir / "concat_video_clips.txt"
    with open(concat_list, "w") as f:
        for c in clips:
            f.write(f"file '{c.resolve()}'\n")
            
    video_concat = vid_dir / "video_raw_concat.mp4"
    subprocess.run([
        FFMPEG, "-y", "-f", "concat", "-safe", "0",
        "-i", str(concat_list), "-c", "copy", str(video_concat)
    ], check=True, stdout=subprocess.DEVNULL)
    
    # 4. Concatena os áudios do ato
    audio_concat_list = vid_dir / "concat_audio_clips.txt"
    with open(audio_concat_list, "w") as f:
        for a in audios:
            f.write(f"file '{a.resolve()}'\n")
            
    audio_concat = vid_dir / "voice_concat.mp3"
    subprocess.run([
        FFMPEG, "-y", "-f", "concat", "-safe", "0",
        "-i", str(audio_concat_list), "-c", "copy", str(audio_concat)
    ], check=True, stdout=subprocess.DEVNULL)
    
    # 5. Gera trilha ambiente do ato
    act_total_dur = get_audio_duration(audio_concat)
    ambient_mp3 = vid_dir / "ambient_drone.mp3"
    generate_ambient_audio(act_total_dur, ambient_mp3)
    
    # 6. Mixagem e exportação do vídeo do Ato
    print(f" Mixando e exportando Ato {act_num} ({act_total_dur/60:.2f} min)...")
    cmd_mux = [
        FFMPEG, "-y",
        "-i", str(video_concat),
        "-i", str(audio_concat),
        "-i", str(ambient_mp3),
        "-filter_complex", "[1:a]volume=1.0[v1];[2:a]volume=0.18[v2];[v1][v2]amix=inputs=2:duration=first:dropout_transition=2[aout]",
        "-map", "0:v",
        "-map", "[aout]",
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        str(final_act_video)
    ]
    subprocess.run(cmd_mux, check=True, stdout=subprocess.DEVNULL)
    print(f"✓ Ato {act_num} concluído: {final_act_video.name}")
    return final_act_video

def main():
    # Configuração dos 5 Atos
    acts_config = {
        1: [
            {
                "img": "cena_01_gancho_fatal.jpg",
                "audio": "cena_01_gancho_fatal.mp3",
                "hud": {
                    "line1": "EMILIA-ROMAGNA · ITÁLIA",
                    "line2": "O Bólido de Maranello e o Defeito Oculto",
                    "badge": "INCIDENTE CRÔNICO",
                    "year": "1962"
                }
            },
            {
                "img": "cena_02_embreagem_10_liras.jpg",
                "audio": "cena_02_embreagem_10_liras.mp3",
                "hud": {
                    "line1": "CENTO · OFICINA LAMBORGHINI",
                    "line2": "A Descoberta da Embreagem de 10 Liras",
                    "badge": "ENGENHARIA REVERSA",
                    "year": "1962"
                }
            },
            {
                "img": "cena_03_insulto_maranello.jpg",
                "audio": "cena_03_insulto_maranello.mp3",
                "hud": {
                    "line1": "MARANELLO · SEDE DA FERRARI",
                    "line2": "O Insulto que Criou um Império",
                    "badge": "CONFRONTO DIRETO",
                    "year": "1962"
                },
                "lower_third": {
                    "name": "ENZO FERRARI",
                    "dates": "Il Commendatore · (1898–1988)",
                    "role": "FUNDADOR DA SCUDERIA FERRARI"
                }
            }
        ],
        2: [
            {
                "img": "cena_01_infancia_guerra.jpg",
                "audio": "cena_01_infancia_guerra.mp3",
                "hud": {
                    "line1": "RENAZZO DI CENTO · ILHA DE RODES",
                    "line2": "Das Oficinas da Guerra à Mestria Mecânica",
                    "badge": "FORJA DE GUERRA",
                    "year": "1916 · 1945"
                },
                "lower_third": {
                    "name": "FERRUCCIO LAMBORGHINI",
                    "dates": "O Industrial de Renazzo · (1916–1993)",
                    "role": "FUNDADOR DA LAMBORGHINI TRATTORI"
                }
            },
            {
                "img": "cena_02_trator_carioca.jpg",
                "audio": "cena_02_trator_carioca.mp3",
                "hud": {
                    "line1": "LAMBORGHINI TRATTORI",
                    "line2": "O Trator Carioca e a Mecanização da Itália",
                    "badge": "SUCESSO INDUSTRIAL",
                    "year": "1948 · CENTO"
                }
            },
            {
                "img": "cena_03_imperio_bruciatori.jpg",
                "audio": "cena_03_imperio_bruciatori.mp3",
                "hud": {
                    "line1": "LAMBORGHINI BRUCIATORI",
                    "line2": "O Império das Caldeiras e o Homem das Quatro Ferraris",
                    "badge": "FORTUNA PESSOAL",
                    "year": "1955 · BOLONHA"
                }
            }
        ],
        3: [
            {
                "img": "cena_01_fabrica_sant_agata.jpg",
                "audio": "cena_01_fabrica_sant_agata.mp3",
                "hud": {
                    "line1": "SANT'AGATA BOLOGNESE",
                    "line2": "A Fábrica Modelo a 30 km de Maranello",
                    "badge": "AFRONTA GEOGRÁFICA",
                    "year": "MAIO · 1963"
                }
            },
            {
                "img": "cena_02_fuga_cerebros_bizzarrini.jpg",
                "audio": "cena_02_fuga_cerebros_bizzarrini.mp3",
                "hud": {
                    "line1": "DEPARTAMENTO DE ENGENHARIA",
                    "line2": "A Fuga de Cérebros: Giotto Bizzarrini & Gian Paolo Dallara",
                    "badge": "PROJETO V12",
                    "year": "1963"
                },
                "lower_third": {
                    "name": "GIOTTO BIZZARRINI",
                    "dates": "Engenheiro Chefe (ex-Ferrari 250 GTO)",
                    "role": "CRIADOR DO V12 LAMBORGHINI"
                }
            },
            {
                "img": "cena_03_o_touro_350gtv.jpg",
                "audio": "cena_03_o_touro_350gtv.mp3",
                "hud": {
                    "line1": "SALÃO DO AUTOMÓVEL DE TURIM",
                    "line2": "A Estreia do Touro Miura: Lamborghini 350 GTV",
                    "badge": "O PRIMEIRO TOURO",
                    "year": "NOVEMBRO · 1963"
                }
            }
        ],
        4: [
            {
                "img": "cena_01_conspiracao_miura.jpg",
                "audio": "cena_01_conspiracao_miura.mp3",
                "hud": {
                    "line1": "ESTÚDIO BERTONE · TURIM",
                    "line2": "A Conspiração do Projeto 400 TP: Gandini & Dallara",
                    "badge": "PROJETO SECRETO",
                    "year": "1965"
                },
                "lower_third": {
                    "name": "MARCELLO GANDINI",
                    "dates": "Designer Chefe do Estúdio Bertone",
                    "role": "O ARQUITETO DO DESIGN DO MIURA"
                }
            },
            {
                "img": "cena_02_salao_genebra_1966.jpg",
                "audio": "cena_02_salao_genebra_1966.mp3",
                "hud": {
                    "line1": "SALÃO INTERNACIONAL DE GENEBRA",
                    "line2": "O Nascimento do Primeiro Supercarro da História",
                    "badge": "REVOLUÇÃO GLOBAL",
                    "year": "MARÇO · 1966"
                }
            },
            {
                "img": "cena_03_sinatra_panico_ferrari.jpg",
                "audio": "cena_03_sinatra_panico_ferrari.mp3",
                "hud": {
                    "line1": "HOLLYWOOD & MARANELLO",
                    "line2": "O Choque Cultural: 'Você compra um Lamborghini quando já é alguém'",
                    "badge": "ÍCONE POP",
                    "year": "1966 · 1970"
                },
                "lower_third": {
                    "name": "FRANK SINATRA",
                    "dates": "Astro Global & Proprietário do Miura Laranja",
                    "role": "LOS ANGELES · 1966"
                }
            }
        ],
        5: [
            {
                "img": "cena_01_crise_petroleo_1973.jpg",
                "audio": "cena_01_crise_petroleo_1973.mp3",
                "hud": {
                    "line1": "CRISE GLOBAL DO PETRÓLEO",
                    "line2": "O Nascimento do Countach e o Adeus Sem Dívidas",
                    "badge": "REVIRAVOLTA ECONÔMICA",
                    "year": "1973 · 1974"
                }
            },
            {
                "img": "cena_02_vinhas_la_fiorita.jpg",
                "audio": "cena_02_vinhas_la_fiorita.mp3",
                "hud": {
                    "line1": "TENUTA LA FIORITA · LAGO TRASIMENO",
                    "line2": "O Retorno à Terra: As Vinhas do 'Sangue di Miura'",
                    "badge": "PAZ DO PATRIARCA",
                    "year": "1974 · 1993"
                }
            },
            {
                "img": "cena_03_caso_nas_telas_filme.jpg",
                "audio": "cena_03_caso_nas_telas_filme.mp3",
                "hud": {
                    "line1": "CINEMA & INDÚSTRIA MODERNA",
                    "line2": "Do Filme de 2022 à Batalha Bilionária dos Grupos Globais",
                    "badge": "O CASO NAS TELAS",
                    "year": "2022 · HOJE"
                }
            },
            {
                "img": "cena_04_licao_moral_encerramento.jpg",
                "audio": "cena_04_licao_moral_encerramento.mp3",
                "hud": {
                    "line1": "CÓDICE CORPORATIVO · LIÇÃO FINAL",
                    "line2": "A Soberba que Criou o Touro: A Anatomia da Derrota",
                    "badge": "VEREDITO DO DOSSIÊ",
                    "year": "DOSSIÊ Nº 02"
                },
                "cta": True
            }
        ]
    }
    
    target_acts = range(1, 6)
    if len(sys.argv) > 1:
        target_acts = [int(a) for a in sys.argv[1:]]
        
    rendered_acts = []
    for act_idx in target_acts:
        v = render_act(act_idx, acts_config[act_idx])
        rendered_acts.append(v)
        
    print("\n=======================================================")
    print("🏆 TODOS OS ATOS FORAM RENDERIZADOS COM SUCESSO!")
    print("=======================================================")
    for v in rendered_acts:
        print(f" -> {v}")

if __name__ == "__main__":
    main()
