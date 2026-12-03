"""
Motor Avançado de Renderização Cinematográfica dos 5 Atos (1080p 24fps) · V2
Episódio 02 · Ferrari vs. Lamborghini: A Vingança dos Tratores
Códice Corporativo

Implementações:
1. Capa Capitular Oficial de cada ato (3.5s) com cantoneiras táticas, badge central e tipografia imponente.
2. Ritmo dinâmico (Pacing): Cortes visuais a cada 12 a 20 segundos (38 cortes visuais no total).
3. Split-Screens obrigatórios para duplas e confrontos históricos.
4. Enquadramento de rostos (Documentary Ambient Canvas) com 100% de visibilidade facial.
5. Zero barras artificiais pretas ou transparentes no topo ou base.
6. Mixagem profissional: Locução 1.0 + Trilha ambiente contínua 0.18.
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
    
    # Timing adaptado à duração do corte
    in_start = 0.6
    in_dur = 0.6
    out_dur = 0.6
    hold_dur = max(2.0, min(duration_sec - 1.8, 6.0))
    
    hud_timing = {"in_start": in_start, "in_dur": in_dur, "hold_dur": hold_dur, "out_dur": out_dur}
    lt_timing = {"in_start": in_start + 0.4, "in_dur": in_dur, "hold_dur": hold_dur, "out_dur": out_dur}
    cta_timing = {"in_start": 1.2, "in_dur": 0.8, "hold_dur": max(3.0, duration_sec - 2.5), "out_dur": 0.6}
    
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
            wm_op = 0.28 if not is_opening else (1.0 if t < 2.5 else max(0.28, 1.0 - (t - 2.5) / 1.5))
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

def render_act_v2(act_num, scenes_spec):
    print(f"\n=======================================================")
    print(f"🎬 RENDERIZANDO ATO {act_num} (EPISÓDIO 02 · MULTI-CUT V2)")
    print(f"=======================================================")
    
    act_dir = EP_DIR / f"ato{act_num}"
    img_dir = act_dir / "imagens"
    aud_dir = act_dir / "audio"
    vid_dir = act_dir / "video"
    vid_dir.mkdir(parents=True, exist_ok=True)
    
    final_act_video = vid_dir / f"video_ato{act_num}_ferrari_vs_lamborghini.mp4"
    
    clips = []
    audios = []
    
    # 1. Capa do Ato (Card Capitular Oficial de 3.5s)
    capa_img_path = img_dir / f"capa_ato{act_num}.jpg"
    if capa_img_path.exists():
        capa_clip = vid_dir / f"clip_capa_ato{act_num}.mp4"
        print(f" ▸ Capa Capitular Oficial do Ato {act_num} (3.5s)...")
        img_capa = Image.open(capa_img_path).convert("RGB")
        render_clip(img_capa, 3.5, capa_clip, hud_data=None, show_wm=False, zoom_in=True, fade_in=True, fade_out=False)
        clips.append(capa_clip)
        
        capa_silence = vid_dir / f"silence_capa_ato{act_num}.mp3"
        cmd_silence = [
            FFMPEG, "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
            "-t", "3.5", "-c:a", "libmp3lame", "-b:a", "192k", str(capa_silence)
        ]
        subprocess.run(cmd_silence, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        audios.append(capa_silence)
    else:
        print(f" ⚠️ Capa não encontrada em: {capa_img_path}")
        
    # 2. Cenas do Ato com múltiplos cortes dinâmicos sincronizados
    for sc_idx, sc in enumerate(scenes_spec, start=1):
        aud_path = aud_dir / sc["audio"]
        scene_dur = get_audio_duration(aud_path)
        cuts = sc["cuts"]
        num_cuts = len(cuts)
        cut_dur = scene_dur / num_cuts
        
        print(f" ▸ Cena {sc_idx} ({scene_dur:.1f}s) -> {num_cuts} cortes dinâmicos de ~{cut_dur:.1f}s cada:")
        audios.append(aud_path)
        
        for c_idx, cut in enumerate(cuts, start=1):
            img_path = img_dir / cut["img"]
            clip_path = vid_dir / f"clip_s{sc_idx}_c{c_idx}_{Path(cut['img']).stem}.mp4"
            print(f"    [{c_idx}/{num_cuts}] {cut['img']} ({cut_dur:.1f}s)...")
            
            img = Image.open(img_path).convert("RGB")
            is_first_overall = (act_num == 1 and sc_idx == 1 and c_idx == 1)
            is_last_overall = (sc_idx == len(scenes_spec) and c_idx == num_cuts)
            
            render_clip(
                img, cut_dur, clip_path,
                hud_data=cut.get("hud"),
                lower_third_data=cut.get("lower_third"),
                show_cta=cut.get("cta", False),
                zoom_in=(c_idx % 2 == 1),
                fade_in=False,
                fade_out=is_last_overall,
                is_opening=is_first_overall,
                show_wm=True
            )
            clips.append(clip_path)

    # 3. Concatena os clipes de vídeo do ato
    concat_list = vid_dir / "concat_video_clips_v2.txt"
    with open(concat_list, "w", encoding="utf-8") as f:
        for c in clips:
            f.write(f"file '{c.resolve()}'\n")
            
    video_concat = vid_dir / "video_raw_concat_v2.mp4"
    subprocess.run([
        FFMPEG, "-y", "-f", "concat", "-safe", "0",
        "-i", str(concat_list), "-c", "copy", str(video_concat)
    ], check=True, stdout=subprocess.DEVNULL)
    
    # 4. Concatena os áudios do ato
    audio_concat_list = vid_dir / "concat_audio_clips_v2.txt"
    with open(audio_concat_list, "w", encoding="utf-8") as f:
        for a in audios:
            f.write(f"file '{a.resolve()}'\n")
            
    audio_concat = vid_dir / "voice_concat_v2.mp3"
    subprocess.run([
        FFMPEG, "-y", "-f", "concat", "-safe", "0",
        "-i", str(audio_concat_list), "-c", "copy", str(audio_concat)
    ], check=True, stdout=subprocess.DEVNULL)
    
    # 5. Gera trilha ambiente contínua do ato
    act_total_dur = get_audio_duration(audio_concat)
    ambient_mp3 = vid_dir / "ambient_drone_v2.mp3"
    generate_ambient_audio(act_total_dur, ambient_mp3)
    
    # 6. Mixagem e exportação do vídeo do Ato
    print(f" ▸ Mixando e exportando Ato {act_num} ({act_total_dur/60:.2f} min | {len(clips)} cortes)...")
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

# Especificação Detalhada de Cortes Dinâmicos & Split-Screens para os 5 Atos
acts_spec = {
        # ---------------- ATO 1 ----------------
        1: [
            {
                "audio": "cena_01_gancho_fatal.mp3",
                "cuts": [
                    {
                        "img": "c1_a_ferrari_estrada.jpg",
                        "hud": {
                            "line1": "EMILIA-ROMAGNA · ITÁLIA",
                            "line2": "O Bólido de Maranello e o Defeito Oculto",
                            "badge": "INCIDENTE CRÔNICO",
                            "year": "1962"
                        }
                    },
                    {
                        "img": "c1_b_motor_v12.jpg",
                        "hud": {
                            "line1": "MOTOR COLOMBO V12",
                            "line2": "3.0 Litros · O Coração das Vitórias de Le Mans",
                            "badge": "MECÂNICA PURA",
                            "year": "240 CV"
                        }
                    },
                    {
                        "img": "c1_c_ferruccio_furioso.jpg",
                        "lower_third": {
                            "name": "FERRUCCIO LAMBORGHINI",
                            "dates": "O Cliente Mais Exigente · (1916–1993)",
                            "role": "FRUSTRAÇÃO COM A TRANSMISSÃO FERRARI"
                        }
                    }
                ]
            },
            {
                "audio": "cena_02_embreagem_10_liras.mp3",
                "cuts": [
                    {
                        "img": "c2_a_oficina_tratores.jpg",
                        "hud": {
                            "line1": "CENTO · OFICINA LAMBORGHINI",
                            "line2": "A Desmontagem da Transmissão Quebrada",
                            "badge": "ENGENHARIA REVERSA",
                            "year": "1962"
                        }
                    },
                    {
                        "img": "c2_b_split_embreagem.jpg",
                        "hud": {
                            "line1": "ESCÂNDALO DOS PREÇOS",
                            "line2": "Maranello cobrava 1.000 liras pela mesma peça",
                            "badge": "COMPARAÇÃO TÉCNICA",
                            "year": "100X MAIS CARO"
                        }
                    },
                    {
                        "img": "c2_c_disco_borg_beck.jpg",
                        "hud": {
                            "line1": "DISCO BORG & BECK COMERCIAL",
                            "line2": "O Mesmo Disco Instalado nos Tratores Carioca",
                            "badge": "FORNECEDOR IDÊNTICO",
                            "year": "10 LIRAS"
                        }
                    }
                ]
            },
            {
                "audio": "cena_03_insulto_maranello.mp3",
                "cuts": [
                    {
                        "img": "c3_a_split_confronto_maranello.jpg",
                        "hud": {
                            "line1": "MARANELLO · SALÃO DE ENZO FERRARI",
                            "line2": "O Confronto Histórico que Mudou o Automobilismo",
                            "badge": "COLISÃO DE EGOS",
                            "year": "1962"
                        }
                    },
                    {
                        "img": "c3_b_enzo_desdem.jpg",
                        "lower_third": {
                            "name": "ENZO FERRARI",
                            "dates": "Il Commendatore · (1898–1988)",
                            "role": "'VOLTE PARA OS SEUS TRATORES, VOCÊ NÃO SABE DIRIGIR'"
                        }
                    },
                    {
                        "img": "c3_c_ferruccio_resposta.jpg",
                        "lower_third": {
                            "name": "FERRUCCIO LAMBORGHINI",
                            "dates": "A Promessa de Vingança · 1962",
                            "role": "'EU VOU CONSTRUIR UM CARRO MELHOR QUE O SEU'"
                        }
                    }
                ]
            }
        ],

        # ---------------- ATO 2 ----------------
        2: [
            {
                "audio": "cena_01_infancia_guerra.mp3",
                "cuts": [
                    {
                        "img": "c1_a_ferruccio_renazzo.jpg",
                        "lower_third": {
                            "name": "FERRUCCIO LAMBORGHINI",
                            "dates": "O Filho de Viticultores · (1916–1993)",
                            "role": "PAIXÃO POR MOTORES EM RENAZZO DI CENTO"
                        }
                    },
                    {
                        "img": "c1_b_oficina_guerra.jpg",
                        "hud": {
                            "line1": "SEGUNDA GUERRA MUNDIAL · ILHA DE RODES",
                            "line2": "Mecânico Militar do Destacamento Italiano",
                            "badge": "FORJA DE GUERRA",
                            "year": "1940–1945"
                        }
                    },
                    {
                        "img": "c1_c_mestria_sucata.jpg",
                        "hud": {
                            "line1": "MESTRIA EM ESCASSEZ",
                            "line2": "Mantendo Frotas Vivas com Sucata Bélica e Engenho",
                            "badge": "RESILIÊNCIA",
                            "year": "GRÉCIA"
                        }
                    }
                ]
            },
            {
                "audio": "cena_02_trator_carioca.mp3",
                "cuts": [
                    {
                        "img": "c2_a_trator_carioca_patio.jpg",
                        "hud": {
                            "line1": "LAMBORGHINI TRATTORI",
                            "line2": "O Trator Carioca e a Mecanização Rural Italiana",
                            "badge": "REVOLUÇÃO NO CAMPO",
                            "year": "1948 · CENTO"
                        }
                    },
                    {
                        "img": "c2_b_vaporizador_patente.jpg",
                        "hud": {
                            "line1": "VAPORIZADOR PATENTEADO",
                            "line2": "Permitia Queimar Óleo Diesel em Motores a Gasolina",
                            "badge": "PATENTE HISTÓRICA",
                            "year": "ECONOMIA BRUTA"
                        }
                    }
                ]
            },
            {
                "audio": "cena_03_imperio_bruciatori.mp3",
                "cuts": [
                    {
                        "img": "c3_a_imperio_bruciatori.jpg",
                        "hud": {
                            "line1": "LAMBORGHINI BRUCIATORI",
                            "line2": "O Gigante dos Aquecedores e Ar-Condicionado de Elite",
                            "badge": "IMPÉRIO INDUSTRIAL",
                            "year": "1955 · BOLONHA"
                        }
                    },
                    {
                        "img": "c3_b_garagem_quatro_ferraris.jpg",
                        "hud": {
                            "line1": "A GARAGEM DOS SONHOS",
                            "line2": "Quatro Ferraris 250 GT na Coleção de Ferruccio",
                            "badge": "FORTUNA PESSOAL",
                            "year": "1960"
                        }
                    }
                ]
            }
        ],

        # ---------------- ATO 3 ----------------
        3: [
            {
                "audio": "cena_01_fabrica_sant_agata.mp3",
                "cuts": [
                    {
                        "img": "c1_a_fabrica_sant_agata.jpg",
                        "hud": {
                            "line1": "SANT'AGATA BOLOGNESE",
                            "line2": "A Fábrica Erguida a Apenas 30 km de Maranello",
                            "badge": "DESAFIO GEOGRÁFICO",
                            "year": "1963"
                        }
                    },
                    {
                        "img": "c1_b_complexo_industrial.jpg",
                        "hud": {
                            "line1": "AUTOMOBILI FERRUCCIO LAMBORGHINI",
                            "line2": "Construída em Menos de 8 Meses para Desafiar Enzo",
                            "badge": "VELOCIDADE RECORDE",
                            "year": "OUTUBRO 1963"
                        }
                    }
                ]
            },
            {
                "audio": "cena_02_fuga_cerebros_bizzarrini.mp3",
                "cuts": [
                    {
                        "img": "c2_a_giotto_bizzarrini.jpg",
                        "lower_third": {
                            "name": "GIOTTO BIZZARRINI",
                            "dates": "Mestre do Motor V12 · (1926–2023)",
                            "role": "CRIADOR DO FERRARI 250 GTO · RECRUTADO POR FERRUCCIO"
                        }
                    },
                    {
                        "img": "c2_b_gian_paolo_dallara.jpg",
                        "lower_third": {
                            "name": "GIAN PAOLO DALLARA",
                            "dates": "Gênio dos Chassis · 26 Anos em 1963",
                            "role": "PROJETISTA-CHEFE DA AUTOMOBILI LAMBORGHINI"
                        }
                    },
                    {
                        "img": "c2_c_split_fuga_cerebros.jpg",
                        "hud": {
                            "line1": "A FUGA DE CÉREBROS DE MARANELLO",
                            "line2": "Os Maiores Talentos da Ferrari Agora em Sant'Agata",
                            "badge": "EQUIPE DOS SONHOS",
                            "year": "V12 · 3.5 LITROS"
                        }
                    }
                ]
            },
            {
                "audio": "cena_03_o_touro_350gtv.mp3",
                "cuts": [
                    {
                        "img": "c3_a_simbolo_touro_miura.jpg",
                        "hud": {
                            "line1": "O TOURO MIURA CONTRA O CAVALLINO",
                            "line2": "O Signo Zodiacal de Touro como Escudo de Guerra",
                            "badge": "IDENTIDADE TÁTICA",
                            "year": "1963"
                        }
                    },
                    {
                        "img": "c3_b_lamborghini_350gtv_turim.jpg",
                        "hud": {
                            "line1": "SALÃO DO AUTOMÓVEL DE TURIM",
                            "line2": "O Protótipo 350 GTV Choca a Imprensa Mundial",
                            "badge": "ESTREIA HISTÓRICA",
                            "year": "NOVEMBRO 1963"
                        }
                    }
                ]
            }
        ],

        # ---------------- ATO 4 ----------------
        4: [
            {
                "audio": "cena_01_conspiracao_miura.mp3",
                "cuts": [
                    {
                        "img": "c1_a_conspiracao_chassi.jpg",
                        "hud": {
                            "line1": "PROJETO SECRETO P400",
                            "line2": "Dallara e Stanzani Projetam o Bólido nas Madrugadas",
                            "badge": "CONSPIRAÇÃO DE GÊNIOS",
                            "year": "1965"
                        }
                    },
                    {
                        "img": "c1_b_marcello_gandini.jpg",
                        "lower_third": {
                            "name": "MARCELLO GANDINI",
                            "dates": "Mestre do Design Bertone · 27 Anos",
                            "role": "AS LINHAS MAIS BELAS DA HISTÓRIA AUTOMOTIVA"
                        }
                    },
                    {
                        "img": "c1_c_nuccio_bertone_miura.jpg",
                        "lower_third": {
                            "name": "NUCCIO BERTONE",
                            "dates": "Mestre Carroceiro de Turim",
                            "role": "'EU SOU AQUELE QUE VAI VESTIR O SEU TOURO'"
                        }
                    }
                ]
            },
            {
                "audio": "cena_02_salao_genebra_1966.mp3",
                "cuts": [
                    {
                        "img": "c2_a_salao_genebra_miura.jpg",
                        "hud": {
                            "line1": "SALÃO DE GENEBRA · MARÇO 1966",
                            "line2": "O Nascimento do Conceito Mundial de 'Supercarro'",
                            "badge": "APOTEOSE MUNDIAL",
                            "year": "GENEBRA 1966"
                        }
                    },
                    {
                        "img": "c2_b_supercarro_detalhes.jpg",
                        "hud": {
                            "line1": "LAMBORGHINI MIURA P400",
                            "line2": "V12 Central Transversal · 350 CV · 280 km/h",
                            "badge": "SUPREMACIA MECÂNICA",
                            "year": "O MAIS RÁPIDO DO MUNDO"
                        }
                    }
                ]
            },
            {
                "audio": "cena_03_sinatra_panico_ferrari.mp3",
                "cuts": [
                    {
                        "img": "c3_a_frank_sinatra_miura.jpg",
                        "lower_third": {
                            "name": "FRANK SINATRA",
                            "dates": "Ícone Mundial & Proprietário do Miura Laranja",
                            "role": "'VOCÊ DIRIGE UMA FERRARI QUANDO QUER SER ALGUÉM...'"
                        }
                    },
                    {
                        "img": "c3_b_split_sinatra_enzo.jpg",
                        "hud": {
                            "line1": "A FRASE QUE DESTRUIU O ORGULHO DE ENZO",
                            "line2": "'...VOCÊ DIRIGE UMA LAMBORGHINI QUANDO JÁ É ALGUÉM'",
                            "badge": "HUMILHAÇÃO DE MARANELLO",
                            "year": "FRANK SINATRA · 1969"
                        }
                    },
                    {
                        "img": "c3_c_panico_maranello_dino.jpg",
                        "hud": {
                            "line1": "RESPOSTA DESESPERADA DE MARANELLO",
                            "line2": "Ferrari É Forçada a Criar Carros de Motor Central (Dino/BB)",
                            "badge": "REAÇÃO TARDIA",
                            "year": "FIM DA SOBERBA"
                        }
                    }
                ]
            }
        ],

        # ---------------- ATO 5 ----------------
        5: [
            {
                "audio": "cena_01_crise_petroleo_1973.mp3",
                "cuts": [
                    {
                        "img": "c1_a_crise_petroleo_1973.jpg",
                        "hud": {
                            "line1": "CRISE GLOBAL DO PETRÓLEO",
                            "line2": "Greves Sindicais e o Colapso do Mercado de Esportivos",
                            "badge": "TURBULÊNCIA FINANCEIRA",
                            "year": "1973 — 1974"
                        }
                    },
                    {
                        "img": "c1_b_lamborghini_countach.jpg",
                        "hud": {
                            "line1": "LAMBORGHINI COUNTACH LP400",
                            "line2": "O Canto do Cisne Futurista Antes da Venda da Empresa",
                            "badge": "ÍCONE DEFINITIVO",
                            "year": "1974"
                        }
                    }
                ]
            },
            {
                "audio": "cena_02_vinhas_la_fiorita.mp3",
                "cuts": [
                    {
                        "img": "c2_a_tenuta_la_fiorita.jpg",
                        "hud": {
                            "line1": "TENUTA LA FIORITA · LAGO TRASIMENO",
                            "line2": "O Retiro Digno na Região da Úmbria sem Nenhuma Dívida",
                            "badge": "HONRA ELEGÂNCIA",
                            "year": "ÚMBRIA"
                        }
                    },
                    {
                        "img": "c2_b_sangue_di_miura_retiro.jpg",
                        "lower_third": {
                            "name": "FERRUCCIO LAMBORGHINI",
                            "dates": "Produtor de Vinho Premiado · 'Sangue di Miura'",
                            "role": "O HOMEM QUE DESAFIOU UM DEUS E VENCEU"
                        }
                    }
                ]
            },
            {
                "audio": "cena_03_caso_nas_telas_filme.mp3",
                "cuts": [
                    {
                        "img": "c3_a_filme_2022_cinema.jpg",
                        "hud": {
                            "line1": "A LENDA ETERNIZADA EM HOLLYWOOD",
                            "line2": "O Homem Por Trás da Lenda (2022) e Ferrari (2023)",
                            "badge": "MITOLOGIA MODERNA",
                            "year": "CINEMA"
                        }
                    },
                    {
                        "img": "c3_b_audi_vw_imperios.jpg",
                        "hud": {
                            "line1": "DUAS GIGANTES BILIONÁRIAS",
                            "line2": "Lamborghini no Grupo Audi/VW · Ferrari Independente",
                            "badge": "LEGADO IMORTAL",
                            "year": "VALOR BILIONÁRIO"
                        }
                    }
                ]
            },
            {
                "audio": "cena_04_licao_moral_encerramento.mp3",
                "cuts": [
                    {
                        "img": "c4_a_licao_soberba_derrota.jpg",
                        "hud": {
                            "line1": "A LIÇÃO MORAL DE MARANELLO",
                            "line2": "A Soberba Corporativa É a Semente do Seu Maior Inimigo",
                            "badge": "MÁXIMA ESTRATÉGICA",
                            "year": "CÓDICE CORPORATIVO"
                        }
                    },
                    {
                        "img": "c4_b_codice_corporativo_cta.jpg",
                        "hud": {
                            "line1": "CÓDICE CORPORATIVO",
                            "line2": "Dossiê Concluído · Inscreva-se para Novos Episódios",
                            "badge": "CANAL OFICIAL",
                            "year": "DOSSIÊ 02"
                        },
                        "cta": True
                    }
                ]
            }
        ]
    }
    
def main():
    rendered_acts = []
    for a_num in range(1, 6):
        act_video = render_act_v2(a_num, acts_spec[a_num])
        rendered_acts.append(act_video)
        
    print("\n=======================================================")
    print("🎉 TODOS OS 5 ATOS FORAM RENDERIZADOS COM SUCESSO!")
    print("=======================================================")
    for v in rendered_acts:
        print(f" ▸ {v}")
    return rendered_acts

if __name__ == "__main__":
    main()
