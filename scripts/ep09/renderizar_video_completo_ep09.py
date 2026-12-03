"""
Motor Audiovisual Avançado (1080p 24fps) · Códice Corporativo
Episódio 09: A AUDÁCIA DO MEDO: Como a Kodak Inventou a Câmera Digital e a Escondeu Para Não Matar o Filme

Recursos Audiovisuais Integrados:
1. Documentary Ambient Canvas (1920x1080) com cantoneiras duplas táticas em 90°
2. Transição Flash Fotográfico Kodak (Camera Flash Strobe de 0.20s com decaimento exponencial)
3. Efeito Parallax 2.5D para retratos e fotos de estúdio (Steve Sasson, Joy Marshall, Steve Jobs)
4. Marcador de Texto Animado (Animated Highlighter) sobre a patente da primeira câmera digital (c2_d)
5. Sound Design Ativo Epidemic Sound (Obturadores de câmera, sub-bass booms, papel e máquina de escrever)
6. Trilha Sonora Dinâmica por Ato (5 estágios harmônicos exclusivos da ascensão ao colapso)
7. Capas Capitulares Oficiais com Hierarquia Rígida (Zero Text Collision) e Impacto Sonoro Washy Boom
8. Alinhamento Milimétrico Mandatório da Marca D'água Oficial com logo circular 46x46 e amarelo Kodak (#FFC72C)
"""

import os
import sys
import subprocess
import shutil
import wave
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
import imageio_ffmpeg

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR / "scripts" / "ep09"))
sys.path.insert(0, str(BASE_DIR))
from gerar_html_para_pdf_ep09 import EPISODE_DATA
from tools.google_drive_manager import GoogleDriveManager

EP_DIR = BASE_DIR / "producao" / "ep09"
AUDIO_DIR = EP_DIR / "audio"
VIDEO_DIR = EP_DIR / "video"
CLIPS_DIR = VIDEO_DIR / "clips"
IMG_DIR = EP_DIR / "imagens"
CAPAS_DIR = EP_DIR / "capas"

AUDIO_DIR.mkdir(parents=True, exist_ok=True)
VIDEO_DIR.mkdir(parents=True, exist_ok=True)
CLIPS_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1920
HEIGHT = 1080
FPS = 24
SR = 44100

# Paleta Kodak & Códice Corporativo
COLOR_KODAK_YELLOW = (255, 199, 44)
COLOR_KODAK_RED = (227, 24, 55)
COLOR_CARMINE = (220, 38, 38)
COLOR_GOLD = (255, 234, 0)
COLOR_AMBER = (252, 165, 165)
COLOR_WHITE = (248, 250, 252)
COLOR_GRAY = (148, 163, 184)
COLOR_CARD_BG = (10, 14, 22, 240)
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
    f_title = get_font(21, bold=True)
    f_sub = get_font(14, bold=False)
    
    dummy = Image.new("RGBA", (10, 10))
    d_dummy = ImageDraw.Draw(dummy)
    
    w_title = d_dummy.textbbox((0, 0), title, font=f_title)[2]
    w_sub = d_dummy.textbbox((0, 0), subtitle, font=f_sub)[2] if subtitle else 0
    w_badge = d_dummy.textbbox((0, 0), tag, font=f_badge)[2] + 24
    
    content_w = max(w_title, w_sub, w_badge)
    box_w = max(content_w + 50, 520)
    box_h = 100 if subtitle else 72
    
    patch = Image.new("RGBA", (box_w + 10, box_h + 10), (0, 0, 0, 0))
    draw = ImageDraw.Draw(patch)
    
    draw.rectangle([3, 3, box_w + 3, box_h + 3], fill=(0, 0, 0, 140))
    draw.rectangle([0, 0, box_w, box_h], fill=COLOR_CARD_BG, outline=(*COLOR_KODAK_RED, 160), width=1)
    draw.rectangle([0, 0, 5, box_h], fill=(*COLOR_KODAK_YELLOW, 255))
    
    cur_y = 12
    draw.rectangle([18, cur_y, 18 + w_badge, cur_y + 22], fill=COLOR_BADGE_BG, outline=(*COLOR_KODAK_RED, 200), width=1)
    draw.text((18 + w_badge // 2, cur_y + 11), tag, fill=(*COLOR_AMBER, 255), font=f_badge, anchor="mm")
    cur_y += 30
    
    draw.text((18, cur_y), title, fill=(*COLOR_WHITE, 255), font=f_title)
    if subtitle:
        cur_y += 25
        draw.text((18, cur_y), subtitle, fill=(*COLOR_KODAK_YELLOW, 240), font=f_sub)
        
    return patch

def create_watermark_patch():
    """Cria patch oficial da marca d'água com alinhamento milimétrico (Regra 20)."""
    wm_w, wm_h = 490, 70
    patch = Image.new("RGBA", (wm_w, wm_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(patch)
    
    # Carrega o logo oficial em 46x46
    logo_p = BASE_DIR / "assets" / "logo" / "logo_wm_64.png"
    if not logo_p.exists():
        logo_p = BASE_DIR / "assets" / "logo" / "logo_oficial.png"
    if logo_p.exists():
        logo_im = Image.open(logo_p).convert("RGBA").resize((46, 46), Image.Resampling.LANCZOS)
        patch.paste(logo_im, (wm_w - 56, 12), logo_im)
    else:
        draw.ellipse([wm_w - 56, 12, wm_w - 10, 58], fill=(*COLOR_KODAK_RED, 255))
        
    f_wm = get_font(18, bold=True)
    f_sub = get_font(12, bold=True)
    
    text_x = wm_w - 68
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1), (1, 1), (2, 2)]:
        draw.text((text_x + dx, 23 + dy), "CÓDICE CORPORATIVO", fill=(0, 0, 0, 210), font=f_wm, anchor="rm")
        draw.text((text_x + dx, 47 + dy), "DOSSIÊ DE INVESTIGAÇÃO · EP 09", fill=(0, 0, 0, 190), font=f_sub, anchor="rm")
        
    draw.text((text_x, 23), "CÓDICE CORPORATIVO", fill=(*COLOR_WHITE, 255), font=f_wm, anchor="rm")
    draw.text((text_x, 47), "DOSSIÊ DE INVESTIGAÇÃO · EP 09", fill=(*COLOR_KODAK_YELLOW, 240), font=f_sub, anchor="rm")
    return patch

# ==============================================================================
# SOUND DESIGN ATIVO (CATÁLOGO OFICIAL EPIDEMIC SOUND)
# ==============================================================================

def load_sfx_from_file(file_path, target_vol=0.7):
    if file_path.exists():
        cmd = [FFMPEG, "-i", str(file_path), "-f", "s16le", "-acodec", "pcm_s16le", "-ac", "1", "-ar", str(SR), "-"]
        proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        raw_pcm = proc.stdout.read()
        if raw_pcm:
            arr = np.frombuffer(raw_pcm, dtype=np.int16).astype(np.float32) / 32768.0
            return arr * target_vol
    return None

def get_sub_bass_hit():
    dur = 1.3
    t = np.linspace(0, dur, int(dur * SR), endpoint=False)
    f_inst = 85.0 * (32.0 / 85.0) ** (t / dur)
    phase = 2 * np.pi * np.cumsum(f_inst) / SR
    env = np.exp(-3.2 * t)
    return np.sin(phase) * env * 0.40

def get_whoosh_sfx():
    dur = 0.45
    t = np.linspace(0, dur, int(dur * SR), endpoint=False)
    env = np.sin(np.pi * (t / dur)) ** 2
    noise = np.convolve(np.random.normal(0, 1, len(t)), np.ones(18)/18, mode='same')
    return noise * env * 0.22

def load_single_paper_slide_sfx(file_path, target_vol=0.60):
    """Extrai exatamente uma única passada rápida de papel (~0.35s) com fade suave."""
    if file_path.exists():
        cmd = [FFMPEG, "-i", str(file_path), "-f", "s16le", "-acodec", "pcm_s16le", "-ac", "1", "-ar", str(SR), "-"]
        proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        raw_pcm = proc.stdout.read()
        if raw_pcm:
            arr = np.frombuffer(raw_pcm, dtype=np.int16).astype(np.float32) / 32768.0
            # Extrai uma passada limpa e única de papel (0.70s a 1.05s = 0.35s)
            s_start = int(0.70 * SR)
            s_len = int(0.35 * SR)
            if len(arr) >= s_start + s_len:
                single_pass = arr[s_start : s_start + s_len].copy()
                fade_in = int(0.010 * SR)
                fade_out = int(0.040 * SR)
                single_pass[:fade_in] *= np.linspace(0, 1, fade_in)
                single_pass[-fade_out:] *= np.linspace(1, 0, fade_out)
                return single_pass * target_vol
    return get_paper_slide_sfx()

def get_paper_slide_sfx():
    """Fallback sintetizado de uma única passada rápida de papel (0.35s)."""
    dur = 0.35
    t = np.linspace(0, dur, int(dur * SR), endpoint=False)
    env = np.sin(np.pi * (t / dur)) ** 1.5 * np.exp(-4.0 * t)
    noise = np.convolve(np.random.normal(0, 1, len(t)), np.array([1, -0.6, 0.3, -0.1]), mode='same')
    return noise * env * 0.22

def get_camera_shutter_sfx():
    """Gera som seco e mecânico de obturador de câmera analógica vintage."""
    dur = 0.35
    t = np.linspace(0, dur, int(dur * SR), endpoint=False)
    click1 = np.sin(2 * np.pi * 1400.0 * t) * np.exp(-30.0 * t) * 0.5
    click2 = np.sin(2 * np.pi * 950.0 * t) * np.exp(-22.0 * t) * 0.4
    noise = np.convolve(np.random.normal(0, 1, len(t)), np.array([1, -0.5, 0.3]), mode='same') * np.exp(-18.0 * t) * 0.25
    return click1 + click2 + noise

# Carrega SFX de estúdio oficiais
SFX_DIR = BASE_DIR / "assets" / "sfx"
SFX_SUB = load_sfx_from_file(SFX_DIR / "sfx_boom_low_hit_sub.mp3", target_vol=0.85)
if SFX_SUB is None: SFX_SUB = get_sub_bass_hit()

SFX_WHOOSH = load_sfx_from_file(SFX_DIR / "sfx_whoosh_medium_transition.mp3", target_vol=0.65)
if SFX_WHOOSH is None: SFX_WHOOSH = get_whoosh_sfx()

SFX_PAPER = load_single_paper_slide_sfx(SFX_DIR / "sfx_paper_slide_handle_movement.mp3", target_vol=0.60)
if SFX_PAPER is None: SFX_PAPER = get_paper_slide_sfx()

SFX_SHUTTER = load_sfx_from_file(SFX_DIR / "sfx_camera_shutter_click.mp3", target_vol=0.85)
if SFX_SHUTTER is None: SFX_SHUTTER = get_camera_shutter_sfx()

SFX_BOOM_WASHY = load_sfx_from_file(SFX_DIR / "sfx_boom_washy_attack.mp3", target_vol=0.85)
if SFX_BOOM_WASHY is None:
    t_w = np.linspace(0, 2.5, int(2.5 * SR), endpoint=False)
    SFX_BOOM_WASHY = np.sin(2 * np.pi * 48.0 * t_w) * np.exp(-1.8 * t_w) * 0.55

def create_enhanced_audio_track(mp3_path, out_wav_path, cid, duration_sec):
    total_samples = int(duration_sec * SR)
    track = np.zeros(total_samples, dtype=np.float32)
    
    if mp3_path and mp3_path.exists():
        cmd = [FFMPEG, "-i", str(mp3_path), "-f", "s16le", "-acodec", "pcm_s16le", "-ac", "1", "-ar", str(SR), "-"]
        proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        raw_pcm = proc.stdout.read()
        if raw_pcm:
            voice_arr = np.frombuffer(raw_pcm, dtype=np.int16).astype(np.float32) / 32768.0
            n_copy = min(len(voice_arr), total_samples)
            track[:n_copy] = voice_arr[:n_copy]
            
    # REGRAS DE ALTERNÂNCIA DE SFX (ZERO SOBREPOSIÇÃO):
    # Cada corte possui NO MÁXIMO UM efeito sonoro de entrada, garantindo alternância limpa.
    camera_cuts = ["c1_b", "c1_c", "c2_a", "c2_b", "c2_c", "c4_c"]
    paper_cuts = ["c2_d", "c3_d", "c5_a"]
    
    if cid in camera_cuts:
        # Disparo único de obturador de câmera vintage (Flash Strobe)
        # NUNCA insere whoosh nem papel aqui (alternância limpa conforme solicitado pelo usuário)
        idx_shut = int(0.08 * SR)
        if idx_shut + len(SFX_SHUTTER) <= total_samples:
            track[idx_shut:idx_shut+len(SFX_SHUTTER)] += SFX_SHUTTER
    elif cid in paper_cuts:
        # Passada rápida única de documento/relatório/patente (~0.35s)
        # NUNCA insere whoosh nem click de câmera aqui
        idx_p = int(0.20 * SR)
        if idx_p + len(SFX_PAPER) <= total_samples:
            track[idx_p:idx_p+len(SFX_PAPER)] += SFX_PAPER
    else:
        # Transição padrão suave (Whoosh sutil)
        idx_w = int(0.15 * SR)
        if idx_w + len(SFX_WHOOSH) <= total_samples:
            track[idx_w:idx_w+len(SFX_WHOOSH)] += SFX_WHOOSH * 0.50
            
    # Impactos dramáticos narrativos / financeiros (espaçados >= 2.0s para NUNCA colidir com entrada)
    if cid == "c1_a":
        idx_rev = int(2.20 * SR)
        if idx_rev + len(SFX_SUB) <= total_samples:
            track[idx_rev:idx_rev+len(SFX_SUB)] += SFX_SUB * 0.70
    elif cid == "c3_e":
        idx_rev = int(1.80 * SR)
        if idx_rev + len(SFX_SUB) <= total_samples:
            track[idx_rev:idx_rev+len(SFX_SUB)] += SFX_SUB * 0.65
    elif cid == "c4_d":
        idx_rev = int(2.40 * SR)
        if idx_rev + len(SFX_SUB) <= total_samples:
            track[idx_rev:idx_rev+len(SFX_SUB)] += SFX_SUB * 0.75
    elif cid == "c5_e":
        idx_rev = int(2.00 * SR)
        if idx_rev + len(SFX_SUB) <= total_samples:
            track[idx_rev:idx_rev+len(SFX_SUB)] += SFX_SUB * 0.70
            
    track = np.clip(track, -0.98, 0.98)
    int16_track = (track * 32767).astype(np.int16)
    
    with wave.open(str(out_wav_path), "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(int16_track.tobytes())

# ==============================================================================
# TRILHA SONORA DINÂMICA POR ATO (5 ESTÁGIOS HARMÔNICOS)
# ==============================================================================

def generate_dynamic_drone_for_act(act_num, duration_sec, out_path):
    total_samples = int(duration_sec * SR)
    t = np.linspace(0, duration_sec, total_samples, endpoint=False)
    
    if act_num == 1:
        # Ato 1: O Monopólio da Prata (52Hz + 78Hz solene industrial)
        lfo = 0.5 + 0.5 * np.sin(2 * np.pi * 0.05 * t)
        s1 = np.sin(2 * np.pi * 52.0 * t) * 0.50
        s2 = np.sin(2 * np.pi * 78.0 * t) * 0.25 * (0.8 + 0.2 * lfo)
        drone = (s1 + s2) * 0.16
    elif act_num == 2:
        # Ato 2: A Invenção Proibida (65.4Hz C2 + 98Hz G2 + pulso curioso 1.2Hz)
        pulse = 0.8 + 0.2 * np.sin(2 * np.pi * 1.2 * t)
        s1 = np.sin(2 * np.pi * 65.4 * t) * 0.45 * pulse
        s2 = np.sin(2 * np.pi * 98.0 * t) * 0.25
        drone = (s1 + s2) * 0.16
    elif act_num == 3:
        # Ato 3: A Sentença do Conselho (58.3Hz + 87.3Hz tenso)
        pulse = 0.85 + 0.15 * np.sin(2 * np.pi * 1.3 * t)
        s1 = np.sin(2 * np.pi * 58.3 * t) * 0.50 * pulse
        s2 = np.sin(2 * np.pi * 87.3 * t) * 0.25
        drone = (s1 + s2) * 0.16
    elif act_num == 4:
        # Ato 4: A Queda Inevitável (49Hz G1 + 58.3Hz Bb1 tom menor)
        s1 = np.sin(2 * np.pi * 49.0 * t) * 0.55
        s2 = np.sin(2 * np.pi * 58.3 * t) * 0.35
        drone = (s1 + s2) * 0.16
    else:
        # Ato 5: A Falência do Capítulo 11 (65.4Hz C2 + 82.4Hz E2 + 98Hz G2 resolução)
        s1 = np.sin(2 * np.pi * 65.4 * t) * 0.45
        s2 = np.sin(2 * np.pi * 82.4 * t) * 0.25
        s3 = np.sin(2 * np.pi * 98.0 * t) * 0.20
        drone = (s1 + s2 + s3) * 0.16
        
    int16_d = (np.clip(drone, -0.98, 0.98) * 32767).astype(np.int16)
    with wave.open(str(out_path), "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(int16_d.tobytes())

# ==============================================================================
# RENDERIZADOR DE CLIPES INDIVIDUAIS COM KEN BURNS, PARALLAX & FLASH
# ==============================================================================

def render_clip(base_img, duration_sec, output_path, hud_data=None,
                zoom_in=True, fade_in=False, fade_out=False, show_wm=True,
                is_parallax=False, is_flash=False, highlighter_config=None):
    num_frames = max(1, int(duration_sec * FPS))
    hud_timing = {
        "in_start": 0.45,
        "in_dur": 0.35,
        "hold_dur": max(1.5, duration_sec - 1.5),
        "out_dur": 0.35
    }
    
    hud_patch = None
    if hud_data:
        hud_patch = create_hud_card_patch(
            title=hud_data.get("title", ""),
            subtitle=hud_data.get("subtitle"),
            tag=hud_data.get("tag", "DOSSIÊ INVESTIGATIVO")
        )
        
    wm_patch = create_watermark_patch()
    
    cmd = [
        FFMPEG, "-y",
        "-f", "rawvideo",
        "-vcodec", "rawvideo",
        "-s", f"{WIDTH}x{HEIGHT}",
        "-pix_fmt", "rgb24",
        "-r", str(FPS),
        "-i", "-",
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "18",
        "-pix_fmt", "yuv420p",
        str(output_path)
    ]
    
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    base_rgba = base_img.convert("RGBA")
    black_frame = Image.new("RGB", (WIDTH, HEIGHT), (0, 0, 0))
    white_flash_frame = Image.new("RGBA", (WIDTH, HEIGHT), (255, 255, 255, 255))
    
    # Prepara camadas de Parallax se aplicável
    if is_parallax:
        bg_img = base_rgba.copy().filter(ImageFilter.GaussianBlur(radius=8))
        fg_box = (360, 60, 1560, 1020)
        fg_crop = base_rgba.crop(fg_box)
        
    for f in range(num_frames):
        t = f / FPS
        progress = f / num_frames
        
        if is_parallax:
            if zoom_in:
                scale_bg = 1.00 + 0.05 * progress
                scale_fg = 1.00 + 0.018 * progress
                drift_y = int(16 * progress)
            else:
                scale_bg = 1.05 - 0.05 * progress
                scale_fg = 1.018 - 0.018 * progress
                drift_y = int(16 * (1.0 - progress))
                
            crop_w = int(WIDTH / scale_bg)
            crop_h = int(HEIGHT / scale_bg)
            crop_x = (WIDTH - crop_w) // 2
            crop_y = (HEIGHT - crop_h) // 2
            frame = bg_img.crop((crop_x, crop_y, crop_x + crop_w, crop_y + crop_h)).resize((WIDTH, HEIGHT), Image.Resampling.BILINEAR)
            
            new_fg_w = int((fg_box[2] - fg_box[0]) * scale_fg)
            new_fg_h = int((fg_box[3] - fg_box[1]) * scale_fg)
            fg_scaled = fg_crop.resize((new_fg_w, new_fg_h), Image.Resampling.BILINEAR)
            
            fg_pos_x = (WIDTH - new_fg_w) // 2
            fg_pos_y = (HEIGHT - new_fg_h) // 2 - drift_y
            frame.alpha_composite(fg_scaled, (fg_pos_x, fg_pos_y))
        else:
            # Aplica Marcador de Texto Animado sobre a imagem base antes do crop/zoom (Lockstep perfeito)
            if highlighter_config:
                hl_box = highlighter_config["box"]
                t_start = highlighter_config.get("t_start", 1.0)
                t_end = highlighter_config.get("t_end", 2.4)
                color = highlighter_config.get("color", (255, 235, 59, 140))
                if t >= t_start:
                    p_hl = min(1.0, (t - t_start) / (t_end - t_start))
                    curr_w = int((hl_box[2] - hl_box[0]) * p_hl)
                    if curr_w > 4:
                        hl_patch = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
                        d_hl = ImageDraw.Draw(hl_patch)
                        d_hl.rounded_rectangle([hl_box[0], hl_box[1], hl_box[0] + curr_w, hl_box[3]], radius=5, fill=color)
                        base_frame = base_rgba.copy()
                        base_frame.alpha_composite(hl_patch)
                    else:
                        base_frame = base_rgba
                else:
                    base_frame = base_rgba
            else:
                base_frame = base_rgba

            if zoom_in:
                scale = 1.00 + 0.04 * progress
            else:
                scale = 1.04 - 0.04 * progress
                
            crop_w = int(WIDTH / scale)
            crop_h = int(HEIGHT / scale)
            crop_x = (WIDTH - crop_w) // 2
            crop_y = (HEIGHT - crop_h) // 2
            frame = base_frame.crop((crop_x, crop_y, crop_x + crop_w, crop_y + crop_h))
            frame = frame.resize((WIDTH, HEIGHT), Image.Resampling.BILINEAR)
                    
        # FLASH FOTOGRÁFICO KODAK (0.20s nos primeiros 5 frames)
        if is_flash and f < 5:
            flash_alpha = int(255 * (1.0 - (f / 5.0) ** 1.5))
            flash_overlay = Image.new("RGBA", (WIDTH, HEIGHT), (255, 255, 255, flash_alpha))
            frame.alpha_composite(flash_overlay)
            
        # Marca d'água oficial no canto superior direito
        if show_wm:
            paste_animated_patch(frame, wm_patch, WIDTH - 490 - 45, 16, 0.40)
            
        # Lower Third (HUD animado)
        if hud_patch:
            h_op, h_ox, _ = compute_motion(t, hud_timing["in_start"], hud_timing["in_dur"],
                                           hud_timing["hold_dur"], hud_timing["out_dur"],
                                           slide_dist=30, direction="x")
            paste_animated_patch(frame, hud_patch, 45, 26, h_op, offset_x=h_ox, offset_y=0)
            
        frame_rgb = frame.convert("RGB")
        if fade_in and f < 14:
            frame_rgb = Image.blend(black_frame, frame_rgb, f / 14.0)
        if fade_out and f >= num_frames - 14:
            frame_rgb = Image.blend(black_frame, frame_rgb, (num_frames - 1 - f) / 14.0)
            
        proc.stdin.write(frame_rgb.tobytes())
        
    proc.stdin.close()
    proc.wait()

# ==============================================================================
# PIPELINE DE ATOS E CONCATENAÇÃO MASTER
# ==============================================================================

def render_episode_act(act):
    act_num = act["num"]
    print(f"\n==========================================")
    print(f"🎬 Renderizando ATO {act_num}: {act['title']}")
    print(f"==========================================")
    
    act_clips = []
    
    # 1. Capa Capitular Oficial do Ato (3.5 segundos com Impacto Sonoro Capitular)
    capa_img_path = CAPAS_DIR / f"capa_ato{act_num}.jpg"
    if not capa_img_path.exists():
        capa_img_path = IMG_DIR / f"capa_ato{act_num}.jpg"
        
    capa_clip_path = CLIPS_DIR / f"act{act_num}_cover.mp4"
    capa_audio_path = CLIPS_DIR / f"act{act_num}_cover_audio.wav"
    
    if capa_img_path.exists():
        if not capa_clip_path.exists() or capa_clip_path.stat().st_size == 0:
            capa_img = Image.open(capa_img_path)
            render_clip(capa_img, 3.5, capa_clip_path, hud_data=None,
                        zoom_in=True, fade_in=(act_num == 1), fade_out=False, show_wm=False)
            print(f"✓ Capa capitular Ato {act_num} renderizada (3.5s)")
        else:
            print(f"⚡ Capa visual Ato {act_num} já existe e está íntegra (3.5s)")
                    
        total_samples_capa = int(3.5 * SR)
        capa_track = np.zeros(total_samples_capa, dtype=np.float32)
        idx_c = int(0.35 * SR)
        if idx_c < total_samples_capa:
            n_cp = min(len(SFX_BOOM_WASHY), total_samples_capa - idx_c)
            capa_track[idx_c:idx_c+n_cp] += SFX_BOOM_WASHY[:n_cp]
        int16_c = (np.clip(capa_track, -0.98, 0.98) * 32767).astype(np.int16)
        with wave.open(str(capa_audio_path), "w") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(SR)
            wf.writeframes(int16_c.tobytes())
            
        act_clips.append((capa_clip_path, capa_audio_path))
        print(f"✓ Áudio da Capa Ato {act_num} mixado com Washy Boom Epidemic Sound")
        
    # 2. Cenas e Cortes do Ato
    zoom_toggle = True
    for sc in act["scenes"]:
        for cut in sc["cuts"]:
            cid = cut["id"]
            img_path = IMG_DIR / f"{cid}.jpg"
            audio_path = AUDIO_DIR / f"{cid}.mp3"
            
            if not img_path.exists():
                print(f"⚠️ Imagem {img_path.name} não encontrada, pulando...")
                continue
                
            dur = get_audio_duration(audio_path) if audio_path.exists() else 10.0
            clip_path = CLIPS_DIR / f"clip_{cid}.mp4"
            enhanced_audio_path = CLIPS_DIR / f"enhanced_{cid}.wav"
            
            create_enhanced_audio_track(audio_path, enhanced_audio_path, cid, dur)
            
            hud_info = {
                "title": cut.get("title", ""),
                "subtitle": cut.get("hud", ""),
                "tag": cut.get("tag", "DOSSIÊ INVESTIGATIVO")
            }
            
            # Configuração de Parallax 2.5D
            is_par = cid in ["c1_a", "c1_d", "c2_a", "c2_c", "c3_a", "c4_d", "c5_d"]
            # Configuração de Flash Fotográfico Kodak (apenas fotos de pessoas e câmeras, NÃO em patentes/documentos)
            is_fl = cut.get("flash", False) or cid in ["c1_b", "c1_c", "c2_a", "c2_b", "c2_c", "c4_c"]
            
            # Configuração de Marcador Animado (c2_d: Patente US 4.131.919)
            # Enquadramento milimétrico estrito sobre '[54] ELECTRONIC STILL CAMERA' (Zero vazamento)
            hl_cfg = None
            if cid == "c2_d":
                hl_cfg = {"box": [544, 258, 1070, 295], "t_start": 1.2, "t_end": 2.6, "color": (255, 235, 59, 140)}
                
            if not clip_path.exists() or clip_path.stat().st_size == 0:
                img = Image.open(img_path)
                render_clip(
                    img, dur, clip_path,
                    hud_data=hud_info,
                    zoom_in=zoom_toggle,
                    fade_in=False,
                    fade_out=(cid == "c5_f"),
                    show_wm=True,
                    is_parallax=is_par,
                    is_flash=is_fl,
                    highlighter_config=hl_cfg
                )
                print(f"✓ Corte visual {cid} ({dur:.1f}s) renderizado (Parallax={is_par}, Flash={is_fl})")
            else:
                print(f"⚡ Corte visual {cid} ({dur:.1f}s) reutilizado (vídeo 1080p íntegro)")
                
            zoom_toggle = not zoom_toggle
            act_clips.append((clip_path, enhanced_audio_path))
            
    # Concatenação do Ato com a Trilha Sonora Dinâmica
    concat_list = CLIPS_DIR / f"act{act_num}_video_list.txt"
    with open(concat_list, "w") as f:
        for v_path, _ in act_clips:
            clean_path = str(v_path).replace("\\", "/")
            f.write(f"file '{clean_path}'\n")
            
    act_video_raw = CLIPS_DIR / f"act{act_num}_raw.mp4"
    subprocess.run([
        FFMPEG, "-y", "-f", "concat", "-safe", "0", "-i", str(concat_list),
        "-c", "copy", str(act_video_raw)
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    # Concatena os áudios do ato
    act_total_samples = 0
    audio_data_list = []
    for _, a_path in act_clips:
        with wave.open(str(a_path), "r") as wf:
            n = wf.getnframes()
            data = wf.readframes(n)
            audio_data_list.append(data)
            act_total_samples += n
            
    act_voice_track = np.frombuffer(b"".join(audio_data_list), dtype=np.int16).astype(np.float32) / 32768.0
    act_duration = act_total_samples / SR
    
    # Gera drone exclusivo para o ato
    drone_path = CLIPS_DIR / f"act{act_num}_drone.wav"
    generate_dynamic_drone_for_act(act_num, act_duration, drone_path)
    
    with wave.open(str(drone_path), "r") as wf:
        n = wf.getnframes()
        d_data = wf.readframes(n)
        drone_track = np.frombuffer(d_data, dtype=np.int16).astype(np.float32) / 32768.0
        
    n_mix = min(len(act_voice_track), len(drone_track))
    act_mixed = act_voice_track[:n_mix] + drone_track[:n_mix]
    act_mixed = np.clip(act_mixed, -0.98, 0.98)
    int16_act = (act_mixed * 32767).astype(np.int16)
    
    act_final_audio = CLIPS_DIR / f"act{act_num}_final_audio.wav"
    with wave.open(str(act_final_audio), "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(int16_act.tobytes())
        
    act_output_mp4 = VIDEO_DIR / f"Ato_{act_num}_{act['title'].replace(' ', '_').replace('&', 'e')}.mp4"
    subprocess.run([
        FFMPEG, "-y",
        "-i", str(act_video_raw),
        "-i", str(act_final_audio),
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "192k",
        str(act_output_mp4)
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    print(f"🎉 ATO {act_num} CONCLUÍDO: {act_output_mp4.name} ({act_duration:.1f}s)")
    return act_output_mp4

def main():
    print("=======================================================")
    print("🎬 INICIANDO RENDERIZAÇÃO MASTER · EPISÓDIO 09 (KODAK)")
    print("=======================================================")
    
    act_outputs = []
    for act in EPISODE_DATA["acts"]:
        act_file = render_episode_act(act)
        act_outputs.append(act_file)
        
    # Unificação Master Final
    master_concat_list = VIDEO_DIR / "master_concat_list.txt"
    with open(master_concat_list, "w") as f:
        for a_file in act_outputs:
            clean_path = str(a_file).replace("\\", "/")
            f.write(f"file '{clean_path}'\n")
            
    master_ep_path = EP_DIR / "A_Morte_da_Kodak_Master_1080p.mp4"
    master_root_path = BASE_DIR / "A_Morte_da_Kodak_Master_1080p.mp4"
    
    print(f"\n⚡ Concatenando Master Final de 1080p (5 Atos)...")
    subprocess.run([
        FFMPEG, "-y", "-f", "concat", "-safe", "0", "-i", str(master_concat_list),
        "-c", "copy", str(master_ep_path)
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    shutil.copy2(master_ep_path, master_root_path)
    
    dur_total = get_audio_duration(master_ep_path)
    sz_mb = master_ep_path.stat().st_size / (1024 * 1024)
    
    print("\n=======================================================")
    print("🎉 MASTER 1080p DO EPISÓDIO 09 CONCLUÍDO COM SUCESSO!")
    print(f"📁 Arquivo Master: {master_ep_path.name}")
    print(f"📦 Tamanho: {sz_mb:.2f} MB")
    print(f"⏱️ Duração Final: {dur_total:.2f}s ({dur_total/60:.2f} minutos)")
    print("=======================================================")

if __name__ == "__main__":
    main()
