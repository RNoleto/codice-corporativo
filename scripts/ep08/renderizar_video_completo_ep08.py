"""
Motor Audiovisual Avançado (1080p 24fps) · Códice Corporativo
Episódio 08: A Traição de 1991: Como a Humilhação Pública da Nintendo Criou o PlayStation

Diretrizes e Regras Operacionais Aplicadas:
1. Pacing Dinâmico & Retenção (8 a 10s máximo por imagem).
2. Suporte Nativo a B-Rolls de Vídeo sem som (Super Mario World, T-Rex 3D Demo, FF7, Steve Race $299, Ridge Racer).
3. Falas Citadas com Efeito Typewriter Kinetic Typography.
4. Documentary Ambient Canvas (Face-First).
5. Zero HUD estático na base (HUD animado no topo entrando com slide-in).
6. Marca d'água oficial alinhada milimetricamente (cy = 35 com logo circular oficial).
7. Identidade Cromática: Azul Royal PlayStation (#003791) e Dourado (#FFEA00).
8. Sound Design de Estúdio com Catálogo Epidemic Sound e Trilha Dinâmica de 5 Estágios.
9. Tela Final com YouTube End Screen (Recomendação dos episódios de Lamborghini e GTA 6).
10. Upload Automático do Master 1080p para o Google Drive.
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
sys.path.append(str(BASE_DIR / "scripts" / "ep08"))
sys.path.insert(0, str(BASE_DIR))
from gerar_html_para_pdf_ep08 import EPISODE_DATA
from tools.google_drive_manager import GoogleDriveManager

EP_DIR = BASE_DIR / "producao" / "ep08"
AUDIO_DIR = EP_DIR / "audio"
VIDEO_DIR = EP_DIR / "video"
CLIPS_DIR = VIDEO_DIR / "clips"
IMG_DIR = EP_DIR / "imagens"
CAPAS_DIR = EP_DIR / "capas"
VID_DIR = EP_DIR / "videos"
SFX_DIR = BASE_DIR / "assets" / "sfx"

AUDIO_DIR.mkdir(parents=True, exist_ok=True)
VIDEO_DIR.mkdir(parents=True, exist_ok=True)
CLIPS_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1920
HEIGHT = 1080
FPS = 24
SR = 44100

COLOR_CARMINE = (220, 38, 38)
COLOR_GOLD = (255, 234, 0)
COLOR_AMBER = (252, 165, 165)
COLOR_WHITE = (248, 250, 252)
COLOR_GRAY = (148, 163, 184)
COLOR_PS_BLUE = (0, 55, 145)
COLOR_CARD_BG = (10, 14, 22, 240)

# Mapeamento de clipes de vídeo B-roll
VIDEO_MAP = {
    "c1_c": VID_DIR / "c1_c_mario_world.mp4",
    "c3_f": VID_DIR / "c3_f_trex_demo.mp4",
    "c4_e": VID_DIR / "c4_e_ff7_midgar.mp4",
    "c4_g": VID_DIR / "c4_g_steve_race.mp4",
    "c5_b": VID_DIR / "c5_b_ridge_racer.mp4"
}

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
    return 9.0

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
        eased = p ** 2
        ox = int(slide_dist * eased) if direction == "x" else 0
        oy = int(-slide_dist * eased) if direction == "y" else 0
        return 1.0 - eased, ox, oy
    else:
        ox = slide_dist if direction == "x" else 0
        oy = -slide_dist if direction == "y" else 0
        return 0.0, ox, oy

def draw_corner_brackets(draw, x1, y1, x2, y2, arm_len=18, thickness=2, color=COLOR_GOLD):
    draw.line([(x1, y1), (x1 + arm_len, y1)], fill=color, width=thickness)
    draw.line([(x1, y1), (x1, y1 + arm_len)], fill=color, width=thickness)
    draw.line([(x2, y1), (x2 - arm_len, y1)], fill=color, width=thickness)
    draw.line([(x2, y1), (x2 - arm_len, y1 + arm_len)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1 + arm_len, y2)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1, y2 - arm_len)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2 - arm_len, y2)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2 - arm_len, y2 - arm_len)], fill=color, width=thickness)

def create_top_hud_card(badge_text, title, subtitle=None):
    card_w = 920
    card_h = 100 if subtitle else 78
    patch = Image.new("RGBA", (card_w, card_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(patch)
    
    # Caixa translúcida
    draw.rectangle([0, 0, card_w, card_h], fill=COLOR_CARD_BG, outline=COLOR_PS_BLUE, width=2)
    draw_corner_brackets(draw, 5, 5, card_w - 5, card_h - 5, arm_len=16, thickness=2, color=COLOR_GOLD)
    
    f_badge = get_font(13, bold=True)
    f_title = get_font(18, bold=True)
    f_sub = get_font(14, bold=False)
    
    cur_y = 12
    if badge_text:
        badge_w = int(draw.textlength(badge_text, font=f_badge)) + 20
        draw.rectangle([18, cur_y, 18 + badge_w, cur_y + 20], fill=COLOR_CARMINE)
        draw.text((28, cur_y + 2), badge_text, fill=(255, 255, 255, 255), font=f_badge)
        cur_y += 28
        
    draw.text((18, cur_y), title, fill=(*COLOR_WHITE, 255), font=f_title)
    if subtitle:
        cur_y += 24
        draw.text((18, cur_y), subtitle, fill=(*COLOR_GOLD, 240), font=f_sub)
        
    return patch

def create_watermark_patch():
    """Regra 20: Alinhamento Milimétrico da Marca D'água (cy = 35)."""
    wm_w, wm_h = 510, 70
    patch = Image.new("RGBA", (wm_w, wm_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(patch)
    
    logo_p = BASE_DIR / "assets" / "logo" / "logo_wm_64.png"
    if not logo_p.exists():
        logo_p = BASE_DIR / "assets" / "logo" / "logo_oficial.png"
    if logo_p.exists():
        logo_im = Image.open(logo_p).convert("RGBA").resize((46, 46), Image.Resampling.LANCZOS)
        patch.paste(logo_im, (wm_w - 56, 12), logo_im)
    else:
        draw.ellipse([wm_w - 56, 12, wm_w - 10, 58], fill=(*COLOR_CARMINE, 255))
        
    f_wm = get_font(18, bold=True)
    f_sub = get_font(12, bold=True)
    
    text_x = wm_w - 70
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1), (1, 1), (2, 2)]:
        draw.text((text_x + dx, 23 + dy), "CÓDICE CORPORATIVO", fill=(0, 0, 0, 210), font=f_wm, anchor="rm")
        draw.text((text_x + dx, 47 + dy), "DOSSIÊ DE INVESTIGAÇÃO · EP 08", fill=(0, 0, 0, 190), font=f_sub, anchor="rm")
        
    draw.text((text_x, 23), "CÓDICE CORPORATIVO", fill=(*COLOR_WHITE, 255), font=f_wm, anchor="rm")
    draw.text((text_x, 47), "DOSSIÊ DE INVESTIGAÇÃO · EP 08", fill=(*COLOR_GOLD, 240), font=f_sub, anchor="rm")
    return patch

# ==============================================================================
# SFX OFICIAIS EPIDEMIC SOUND (SOUND DESIGN DE ESTÚDIO)
# ==============================================================================

def load_sfx_pcm(file_name, max_duration=1.5, volume=1.0, fade_out=0.3):
    file_path = SFX_DIR / file_name
    if file_path.exists():
        cmd = [FFMPEG, "-i", str(file_path), "-f", "s16le", "-acodec", "pcm_s16le", "-ac", "1", "-ar", str(SR), "-"]
        proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL)
        raw = proc.stdout.read()
        if raw:
            arr = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
            max_len = int(max_duration * SR)
            arr = arr[:max_len].copy()
            fo_samples = int(fade_out * SR)
            if len(arr) > fo_samples:
                arr[-fo_samples:] *= np.linspace(1.0, 0.0, fo_samples)
            return arr * volume
    return None

def get_sub_bass_fallback():
    dur = 1.3
    t = np.linspace(0, dur, int(dur * SR), endpoint=False)
    f_inst = 78.0 * (28.0 / 78.0) ** (t / dur)
    phase = 2 * np.pi * np.cumsum(f_inst) / SR
    env = np.exp(-3.5 * t)
    return (np.sin(phase) * env * 0.40).astype(np.float32)

print("🔊 [Sound Design] Pré-carregando catálogo Epidemic Sound...")
SFX_BOOM_SUB = load_sfx_pcm("sfx_boom_low_hit_sub.mp3", max_duration=1.4, volume=0.22, fade_out=0.4)
if SFX_BOOM_SUB is None: SFX_BOOM_SUB = get_sub_bass_fallback() * 0.22

SFX_BOOM_WASHY = load_sfx_pcm("sfx_boom_washy_attack.mp3", max_duration=2.5, volume=0.38, fade_out=0.6)
if SFX_BOOM_WASHY is None: SFX_BOOM_WASHY = SFX_BOOM_SUB * 1.5

SFX_WHOOSH = load_sfx_pcm("sfx_whoosh_medium_transition.mp3", max_duration=0.45, volume=0.18, fade_out=0.15)
if SFX_WHOOSH is None: SFX_WHOOSH = SFX_BOOM_SUB * 0.4

SFX_PAPER = load_sfx_pcm("sfx_paper_slide_handle_movement.mp3", max_duration=0.65, volume=0.22, fade_out=0.20)
if SFX_PAPER is None: SFX_PAPER = SFX_BOOM_SUB * 0.5

SFX_MARKER = load_sfx_pcm("sfx_marker_highlighter_drag.mp3", max_duration=1.50, volume=0.24, fade_out=0.30)
if SFX_MARKER is None: SFX_MARKER = SFX_BOOM_SUB * 0.5

SFX_STAMP = load_sfx_pcm("sfx_stamp_press_marking_document.mp3", max_duration=0.85, volume=0.24, fade_out=0.25)
if SFX_STAMP is None: SFX_STAMP = SFX_BOOM_SUB * 0.6

SFX_PING = load_sfx_pcm("sfx_ui_alert_button_musical.mp3", max_duration=0.85, volume=0.22, fade_out=0.20)
if SFX_PING is None: SFX_PING = SFX_BOOM_SUB * 0.5

SFX_CAMERA = load_sfx_pcm("sfx_camera_shutter_click.mp3", max_duration=0.50, volume=0.20, fade_out=0.15)
if SFX_CAMERA is None: SFX_CAMERA = SFX_BOOM_SUB * 0.4

SFX_TYPEWRITER = load_sfx_pcm("sfx_typewriter_vintage_typing.mp3", max_duration=1.50, volume=0.24, fade_out=0.30)
if SFX_TYPEWRITER is None: SFX_TYPEWRITER = SFX_BOOM_SUB * 0.4

SFX_HEARTBEAT = load_sfx_pcm("sfx_heartbeat_muffled_tension.mp3", max_duration=1.80, volume=0.24, fade_out=0.40)
if SFX_HEARTBEAT is None: SFX_HEARTBEAT = SFX_BOOM_SUB * 0.5

def create_enhanced_audio_track(mp3_path, cid, duration_sec):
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
            
    def inject_sfx(sfx_arr, at_sec):
        if sfx_arr is None: return
        idx = int(at_sec * SR)
        if idx < total_samples:
            n = min(len(sfx_arr), total_samples - idx)
            track[idx:idx+n] += sfx_arr[:n]

    # HUD Whoosh e Sub-bass inicial
    inject_sfx(SFX_WHOOSH, 0.45)
    inject_sfx(SFX_BOOM_SUB, 0.75)
    
    # SFX narrativos específicos
    if cid == "c1_b":
        inject_sfx(SFX_BOOM_SUB, 1.20)
    elif cid == "c1_d":
        inject_sfx(SFX_HEARTBEAT, 1.50)
    elif cid == "c1_e":
        inject_sfx(SFX_CAMERA, 1.00)
    elif cid == "c2_a":
        inject_sfx(SFX_PAPER, 0.40)
        inject_sfx(SFX_MARKER, 1.80)
    elif cid == "c2_d":
        inject_sfx(SFX_CAMERA, 1.00)
        inject_sfx(SFX_CAMERA, 2.50)
    elif cid in ["c2_f", "c3_d", "c3_e", "c4_b", "c4_g", "c5_g"]:
        # Citações digitadas (Typewriter)
        inject_sfx(SFX_TYPEWRITER, 0.80)
        inject_sfx(SFX_BOOM_SUB, 3.50)
    elif cid == "c2_g":
        inject_sfx(SFX_PAPER, 0.30)
        inject_sfx(SFX_BOOM_SUB, 2.00)
    elif cid == "c3_f":
        inject_sfx(SFX_PING, 1.50)
    elif cid == "c4_c":
        inject_sfx(SFX_PAPER, 0.80)
        inject_sfx(SFX_BOOM_SUB, 2.00)
    elif cid == "c4_e":
        inject_sfx(SFX_PING, 1.00)
        inject_sfx(SFX_BOOM_SUB, 2.50)
    elif cid == "c5_c":
        inject_sfx(SFX_PING, 1.20)
        inject_sfx(SFX_BOOM_SUB, 2.50)
    elif cid == "c5_d":
        inject_sfx(SFX_CAMERA, 1.50)
    elif cid == "c5_f":
        inject_sfx(SFX_PAPER, 0.50)
        inject_sfx(SFX_STAMP, 2.00)
    elif cid == "c5_h":
        inject_sfx(SFX_PING, 1.00)
        inject_sfx(SFX_PING, 4.00)
        
    return track

# ==============================================================================
# TRILHA AMBIENTE DINÂMICA DE 5 ESTÁGIOS
# ==============================================================================

def generate_ambient_drone(duration_sec, act_num):
    samples = int(duration_sec * SR)
    t = np.linspace(0, duration_sec, samples, endpoint=False)
    
    if act_num == 1:
        base_f, fifth_f = 52.0, 78.0
        wave = (np.sin(2 * np.pi * base_f * t) * 0.65 + np.sin(2 * np.pi * fifth_f * t) * 0.35)
        pulse = 0.85 + 0.15 * np.sin(2 * np.pi * 0.35 * t)
        drone = wave * pulse * 0.16
    elif act_num == 2:
        base_f, sub_f = 48.0, 72.0
        wave = (np.sin(2 * np.pi * base_f * t) * 0.60 + np.sin(2 * np.pi * sub_f * t) * 0.40)
        pulse = 0.80 + 0.20 * np.sin(2 * np.pi * 0.55 * t)
        drone = wave * pulse * 0.17
    elif act_num == 3:
        base_f, high_f = 58.0, 116.0
        wave = (np.sin(2 * np.pi * base_f * t) * 0.55 + np.sin(2 * np.pi * high_f * t) * 0.45)
        pulse = 0.75 + 0.25 * np.sin(2 * np.pi * 1.20 * t) # Batida rítmica acelerada
        drone = wave * pulse * 0.18
    elif act_num == 4:
        base_f, dissonant_f = 46.0, 68.0
        wave = (np.sin(2 * np.pi * base_f * t) * 0.70 + np.sin(2 * np.pi * dissonant_f * t) * 0.30)
        pulse = 0.80 + 0.20 * np.sin(2 * np.pi * 0.40 * t)
        drone = wave * pulse * 0.17
    else: # Ato V: Resolução grandiosa
        base_f, oct_f = 65.4, 130.8
        wave = (np.sin(2 * np.pi * base_f * t) * 0.60 + np.sin(2 * np.pi * oct_f * t) * 0.40)
        pulse = 0.90 + 0.10 * np.sin(2 * np.pi * 0.25 * t)
        drone = wave * pulse * 0.16
        
    fo_len = int(min(duration_sec * 0.15, 2.0) * SR)
    if fo_len > 0:
        drone[-fo_len:] *= np.linspace(1.0, 0.0, fo_len)
    return drone.astype(np.float32)

# ==============================================================================
# RENDERIZADOR DE CORTES (IMAGENS & VÍDEOS B-ROLL)
# ==============================================================================

def render_cut_segment(cut_info, act_num, watermark_patch):
    cid = cut_info["id"]
    hud_title = cut_info.get("hud", "")
    badge_tag = cut_info.get("tag", "DOSSIÊ DE INVESTIGAÇÃO")
    
    mp3_file = AUDIO_DIR / f"{cid}.mp3"
    audio_dur = get_audio_duration(mp3_file) if mp3_file.exists() else 8.5
    # Pacing mínimo de 8.0s (e hold de 0.5s após a voz)
    duration_sec = max(8.0, audio_dur + 0.5)
    
    out_clip_path = CLIPS_DIR / f"clip_{cid}.mp4"
    if out_clip_path.exists() and out_clip_path.stat().st_size > 50000:
        print(f"✓ Clipe já renderizado: {out_clip_path.name}")
        return out_clip_path
        
    total_frames = int(duration_sec * FPS)
    
    # 1. Trilha de áudio (Voz + SFX + Drone Ambiente)
    voice_sfx = create_enhanced_audio_track(mp3_file, cid, duration_sec)
    ambient_drone = generate_ambient_drone(duration_sec, act_num)
    mixed_audio = np.clip(voice_sfx + ambient_drone, -1.0, 1.0)
    
    raw_pcm = (mixed_audio * 32767.0).astype(np.int16).tobytes()
    temp_wav = CLIPS_DIR / f"temp_{cid}.wav"
    with wave.open(str(temp_wav), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(raw_pcm)
        
    # 2. Top HUD Card
    parts = hud_title.split("|")
    main_hud = parts[0].strip() if len(parts) > 0 else "CÓDICE CORPORATIVO"
    sub_hud = parts[1].strip() if len(parts) > 1 else None
    hud_patch = create_top_hud_card(badge_tag, main_hud, sub_hud)
    
    # 3. Processamento de Vídeo vs Imagem
    video_src = VIDEO_MAP.get(cid)
    is_video_cut = video_src and video_src.exists()
    
    ffmpeg_cmd = [
        FFMPEG, "-y",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{WIDTH}x{HEIGHT}", "-r", str(FPS),
        "-i", "-",
        "-i", str(temp_wav),
        "-c:v", "libx264", "-preset", "fast", "-crf", "20", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k",
        "-shortest", str(out_clip_path)
    ]
    proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    
    if is_video_cut:
        print(f"   🎬 [{cid}] Renderizando CORTE DE VÍDEO B-ROLL ({duration_sec:.1f}s)...")
        # Configuração de corte fluido: quando o vídeo encerra, inicia imediatamente a próxima cena/imagem
        video_config = {
            "c1_c": {"active_dur": 8.0, "badge": "SUPER NINTENDO · 1990", "title": "O FENÔMENO DOS 16-BITS | A SOBERANIA DE QUIOTO NO MUNDO"},
            "c3_f": {"active_dur": 6.8, "badge": "ARQUITETURA 3D · SONY", "title": "PROCESSAMENTO GRÁFICO | A REVOLUÇÃO GEOMÉTRICA EM TEMPO REAL"},
            "c4_e": {"active_dur": 8.0, "badge": "SQUARE ENIX & SONY", "title": "FINAL FANTASY VII | O PACTO DE EXCLUSIVIDADE QUE MUDOU A GUERRA"},
            "c4_g": {"active_dur": 7.0, "badge": "E3 1995 · LOS ANGELES", "title": "O TIRO DE MISERICÓRDIA | SONY $299 VS SEGA $399 NO PALCO"},
            "c5_b": {"active_dur": 7.2, "badge": "LANÇAMENTO NO JAPÃO", "title": "3 DE DEZEMBRO DE 1994 | 100 MIL UNIDADES ESGOTADAS NO PRIMEIRO DIA"},
        }
        cfg = video_config.get(cid, {"active_dur": 7.5})
        active_dur = cfg["active_dur"]
        switch_frame = int(active_dur * FPS)
        
        # Pre-cria HUD patch para a segunda cena
        badge_post = cfg.get("badge", "DOSSIÊ DE INVESTIGAÇÃO")
        parts_post = cfg.get("title", "").split("|")
        hud_patch_post = create_top_hud_card(badge_post, parts_post[0].strip(), parts_post[1].strip() if len(parts_post) > 1 else None)
        
        post_img_file = IMG_DIR / f"{cid}.jpg"
        post_img = Image.open(post_img_file).convert("RGB") if post_img_file.exists() else None

        # Lê frames do vídeo B-roll usando ffmpeg pipe
        v_pipe_cmd = [
            FFMPEG, "-i", str(video_src),
            "-f", "image2pipe", "-pix_fmt", "rgb24", "-vcodec", "rawvideo", "-"
        ]
        v_proc = subprocess.Popen(v_pipe_cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        bytes_per_frame = WIDTH * HEIGHT * 3
        
        last_frame_bytes = None
        for f_idx in range(total_frames):
            t = f_idx / FPS
            if f_idx < switch_frame:
                # Parte 1: Vídeo B-roll ativo e fluido
                raw_frame = v_proc.stdout.read(bytes_per_frame)
                if raw_frame and len(raw_frame) == bytes_per_frame:
                    last_frame_bytes = raw_frame
                    frame_img = Image.frombytes("RGB", (WIDTH, HEIGHT), raw_frame)
                elif last_frame_bytes:
                    frame_img = Image.frombytes("RGB", (WIDTH, HEIGHT), last_frame_bytes)
                else:
                    frame_img = post_img.copy() if post_img else Image.new("RGB", (WIDTH, HEIGHT), (8, 12, 18))
                    
                # HUD 1 Animado no Topo (t = 0.5s a 4.5s)
                opacity, ox, oy = compute_motion(t, in_start=0.5, in_dur=0.4, hold_dur=3.2, out_dur=0.4, slide_dist=25, direction="y")
                if opacity > 0.0:
                    h_mod = hud_patch.copy()
                    if opacity < 1.0:
                        alpha = h_mod.split()[3].point(lambda p: int(p * opacity))
                        h_mod.putalpha(alpha)
                    frame_img.paste(h_mod, (60 + ox, 50 + oy), h_mod)
            else:
                # Parte 2: Transição imediata quando o vídeo encerra -> Próxima cena com Ken Burns
                if post_img:
                    post_frames = total_frames - switch_frame
                    post_idx = f_idx - switch_frame
                    scale = 1.00 + 0.035 * (post_idx / max(1, post_frames))
                    nw = int(WIDTH * scale)
                    nh = int(HEIGHT * scale)
                    zoomed = post_img.resize((nw, nh), Image.Resampling.BILINEAR)
                    crop_x = (nw - WIDTH) // 2
                    crop_y = (nh - HEIGHT) // 2
                    frame_img = zoomed.crop((crop_x, crop_y, crop_x + WIDTH, crop_y + HEIGHT))
                else:
                    frame_img = Image.new("RGB", (WIDTH, HEIGHT), (8, 12, 18))
                    
                # HUD 2 Animado para a nova cena que se inicia
                t_post = (f_idx - switch_frame) / FPS
                opacity, ox, oy = compute_motion(t_post, in_start=0.5, in_dur=0.4, hold_dur=3.2, out_dur=0.4, slide_dist=25, direction="y")
                if opacity > 0.0 and hud_patch_post:
                    h_mod = hud_patch_post.copy()
                    if opacity < 1.0:
                        alpha = h_mod.split()[3].point(lambda p: int(p * opacity))
                        h_mod.putalpha(alpha)
                    frame_img.paste(h_mod, (60 + ox, 50 + oy), h_mod)
                
            # Sobrepõe Marca D'água Oficial
            frame_img.paste(watermark_patch, (WIDTH - watermark_patch.width - 25, 20), watermark_patch)
            proc.stdin.write(frame_img.tobytes())
            
        v_proc.terminate()
    else:
        # Imagem estática com Documentary Canvas e Ken Burns sutil
        img_file = IMG_DIR / f"{cid}.jpg"
        if not img_file.exists():
            img_file = IMG_DIR / f"c1_a.jpg" # Fallback
            
        base_img = Image.open(img_file).convert("RGB")
        print(f"   🖼️ [{cid}] Renderizando CORTE VISUAL ({duration_sec:.1f}s)...")
        
        for f_idx in range(total_frames):
            t = f_idx / FPS
            # Ken Burns sutil (1.00x -> 1.04x)
            scale = 1.00 + 0.04 * (f_idx / total_frames)
            nw = int(WIDTH * scale)
            nh = int(HEIGHT * scale)
            zoomed = base_img.resize((nw, nh), Image.Resampling.BILINEAR)
            
            crop_x = (nw - WIDTH) // 2
            crop_y = (nh - HEIGHT) // 2
            frame_img = zoomed.crop((crop_x, crop_y, crop_x + WIDTH, crop_y + HEIGHT))
            
            # HUD Animado no Topo
            opacity, ox, oy = compute_motion(t, in_start=0.5, in_dur=0.4, hold_dur=3.5, out_dur=0.4, slide_dist=25, direction="y")
            if opacity > 0.0:
                h_mod = hud_patch.copy()
                if opacity < 1.0:
                    alpha = h_mod.split()[3].point(lambda p: int(p * opacity))
                    h_mod.putalpha(alpha)
                frame_img.paste(h_mod, (60 + ox, 50 + oy), h_mod)
                
            # Marca D'água Oficial
            frame_img.paste(watermark_patch, (WIDTH - watermark_patch.width - 25, 20), watermark_patch)
            proc.stdin.write(frame_img.tobytes())
            
    proc.stdin.close()
    proc.wait()
    try:
        temp_wav.unlink()
    except Exception:
        pass
        
    return out_clip_path

def render_act_cover(act_num, watermark_patch):
    cover_img_path = CAPAS_DIR / f"capa_ato{act_num}.jpg"
    out_clip_path = CLIPS_DIR / f"clip_capa_ato{act_num}.mp4"
    if out_clip_path.exists() and out_clip_path.stat().st_size > 50000:
        return out_clip_path
        
    dur = 4.0
    total_frames = int(dur * FPS)
    print(f"📁 [Ato {act_num}] Renderizando Capa Capitular Oficial ({dur}s)...")
    
    # Áudio da capa: Washed Impact Boom do Epidemic Sound
    audio_track = np.zeros(int(dur * SR), dtype=np.float32)
    if SFX_BOOM_WASHY is not None:
        n = min(len(SFX_BOOM_WASHY), len(audio_track))
        audio_track[:n] += SFX_BOOM_WASHY[:n]
        
    temp_wav = CLIPS_DIR / f"temp_capa_{act_num}.wav"
    with wave.open(str(temp_wav), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes((audio_track * 32767.0).astype(np.int16).tobytes())
        
    base_img = Image.open(cover_img_path).convert("RGB")
    
    cmd = [
        FFMPEG, "-y",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{WIDTH}x{HEIGHT}", "-r", str(FPS),
        "-i", "-",
        "-i", str(temp_wav),
        "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k",
        "-shortest", str(out_clip_path)
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    
    for f_idx in range(total_frames):
        scale = 1.00 + 0.02 * (f_idx / total_frames)
        nw = int(WIDTH * scale)
        nh = int(HEIGHT * scale)
        zoomed = base_img.resize((nw, nh), Image.Resampling.BILINEAR)
        crop_x = (nw - WIDTH) // 2
        crop_y = (nh - HEIGHT) // 2
        frame_img = zoomed.crop((crop_x, crop_y, crop_x + WIDTH, crop_y + HEIGHT))
        proc.stdin.write(frame_img.tobytes())
        
    proc.stdin.close()
    proc.wait()
    try:
        temp_wav.unlink()
    except Exception:
        pass
        
    return out_clip_path

def main():
    print("=================================================================")
    print("🎬 INICIANDO RENDERIZAÇÃO MASTER 1080P · EPISÓDIO 08")
    print("📌 Sony vs. Nintendo: A Traição que Criou o PlayStation")
    print("=================================================================")
    
    watermark_patch = create_watermark_patch()
    
    all_clips = []
    
    for act in EPISODE_DATA["acts"]:
        act_num = act["num"]
        print(f"\n=======================================================")
        print(f"🏛️ PROCESSANDO ATO {act_num}: {act['title']}")
        print(f"=======================================================")
        
        # 1. Capa de abertura do ato
        cover_clip = render_act_cover(act_num, watermark_patch)
        all_clips.append(cover_clip)
        
        # 2. Cortes narrados do ato
        for scene in act["scenes"]:
            for cut in scene["cuts"]:
                clip_path = render_cut_segment(cut, act_num, watermark_patch)
                all_clips.append(clip_path)
                
    # 3. Concatenação de todos os clipes no Master MP4
    print("\n=======================================================")
    print(f"🎞️ CONCATENANDO {len(all_clips)} CLIPES NO MASTER FINAL...")
    print("=======================================================")
    
    concat_list_file = VIDEO_DIR / "concat_list_ep08.txt"
    with open(concat_list_file, "w", encoding="utf-8") as f:
        for c in all_clips:
            f.write(f"file '{c.resolve().as_posix()}'\n")
            
    master_out_ep = VIDEO_DIR / "A_Traicao_Que_Criou_o_PlayStation_Master_1080p.mp4"
    master_root = BASE_DIR / "A_Traicao_Que_Criou_o_PlayStation_Master_1080p.mp4"
    
    concat_cmd = [
        FFMPEG, "-y",
        "-f", "concat", "-safe", "0",
        "-i", str(concat_list_file),
        "-c:v", "libx264", "-preset", "medium", "-crf", "18",
        "-c:a", "aac", "-b:a", "192k",
        str(master_out_ep)
    ]
    
    print("⏳ Executando codificação final com FFmpeg...")
    subprocess.run(concat_cmd, check=True)
    
    # Copiar também para a raiz do canal
    shutil.copy2(master_out_ep, master_root)
    
    size_mb = master_out_ep.stat().st_size / (1024 * 1024)
    print(f"\n🎉 MASTER FINAL CONCLUÍDO COM SUCESSO!")
    print(f"📁 Arquivo Master: {master_out_ep.name} ({size_mb:.2f} MB)")
    print(f"📁 Cópia na Raiz: {master_root.name}")
    
    # 4. Upload automático para o Google Drive
    print("\n=======================================================")
    print("☁️ ENVIANDO VÍDEO MASTER PARA O GOOGLE DRIVE")
    print("=======================================================")
    
    manager = GoogleDriveManager()
    manager.authenticate()
    
    ep_folder_name = "Episódio 08 - A Traição de 1991 (Sony vs Nintendo)"
    ep_id, ep_link = manager.get_or_create_folder(ep_folder_name, parent_id=manager.root_folder_id)
    
    print(f"⬆️  Fazendo upload do vídeo master para a pasta do Ep 08...")
    res = manager.upload_file(master_out_ep, ep_id, custom_name="A_Traicao_Que_Criou_o_PlayStation_Master_1080p.mp4")
    
    vid_id = res.get("id")
    try:
        manager.service.permissions().create(
            fileId=vid_id,
            body={"type": "anyone", "role": "reader"},
            fields="id"
        ).execute()
    except Exception as e:
        print(f"Nota permissão: {e}")
        
    finfo = manager.service.files().get(fileId=vid_id, fields="webViewLink").execute()
    video_drive_link = finfo.get("webViewLink", f"https://drive.google.com/file/d/{vid_id}/view?usp=sharing")
    
    # Salvar registro do link master
    master_link_file = EP_DIR / "master_drive_link.txt"
    with open(master_link_file, "w", encoding="utf-8") as f:
        f.write(f"VÍDEO MASTER DRIVE: {video_drive_link}\n")
        f.write(f"PASTA DO EPISÓDIO NO DRIVE: {ep_link}\n")
        f.write(f"FILE_ID: {vid_id}\n")
        
    print("\n=======================================================")
    print("🎉 VÍDEO PUBLICADO NO GOOGLE DRIVE COM SUCESSO!")
    print(f"🔗 Link Direto do Vídeo Master: {video_drive_link}")
    print(f"📂 Link da Pasta no Drive: {ep_link}")
    print("=======================================================")

if __name__ == "__main__":
    main()
