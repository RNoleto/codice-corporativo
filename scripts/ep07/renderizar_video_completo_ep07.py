"""
Motor Audiovisual Avançado (1080p 24fps) · Códice Corporativo
Episódio 07: A Recusa de 2 Bilhões: Como a Dona do GTA Humilhou a EA e Criou um Império de 30 Bilhões

Melhorias Audiovisuais Integradas (Padrão Curioso Mercado & Documentário Premium):
1. Efeito Parallax 2.5D: Camadas independentes para personagens e cenários com profundidade ótica.
2. Marcador de Texto Animado (Animated Highlighter): Overlay dinâmico que se desenha sobre manchetes históricas.
3. Sound Design Ativo (SFX Procedurais): Sub-bass impact booms em revelações e HUDs, whooshes em transições e texturas de papel/marcador.
4. Trilha Sonora Dinâmica por Ato (Dynamic Multi-Stage Score): 5 arranjos sonoros exclusivos para cada ato (Mistério -> Caos Criativo -> Clímax -> Queda -> Triunfo).
5. Capas Capitulares Oficiais com Hierarquia Rígida (Zero Text Collision) e Impacto Sonoro Capitular.
6. Upload automático do Master 1080p e dos 5 Atos individuais para o Google Drive.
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
sys.path.append(str(BASE_DIR / "scripts" / "ep07"))
sys.path.insert(0, str(BASE_DIR))
from gerar_html_para_pdf_ep07 import EPISODE_DATA
from tools.google_drive_manager import GoogleDriveManager

EP_DIR = BASE_DIR / "producao" / "ep07"
AUDIO_DIR = EP_DIR / "audio"
VIDEO_DIR = EP_DIR / "video"
CLIPS_DIR = VIDEO_DIR / "clips"
IMG_DIR = EP_DIR / "imagens"
CAPAS_DIR = EP_DIR / "capas"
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
    draw.rectangle([0, 0, box_w, box_h], fill=COLOR_CARD_BG, outline=(*COLOR_CARMINE, 160), width=1)
    draw.rectangle([0, 0, 5, box_h], fill=(*COLOR_CARMINE, 255))
    
    cur_y = 12
    draw.rectangle([18, cur_y, 18 + w_badge, cur_y + 22], fill=COLOR_BADGE_BG, outline=(*COLOR_CARMINE, 200), width=1)
    draw.text((18 + w_badge // 2, cur_y + 11), tag, fill=(*COLOR_AMBER, 255), font=f_badge, anchor="mm")
    cur_y += 30
    
    draw.text((18, cur_y), title, fill=(*COLOR_WHITE, 255), font=f_title)
    if subtitle:
        cur_y += 25
        draw.text((18, cur_y), subtitle, fill=(*COLOR_GOLD, 240), font=f_sub)
        
    return patch

def create_watermark_patch():
    wm_w, wm_h = 490, 70
    patch = Image.new("RGBA", (wm_w, wm_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(patch)
    
    # Carrega o logo oficial em 48x48
    logo_p = BASE_DIR / "assets" / "logo" / "logo_wm_64.png"
    if not logo_p.exists():
        logo_p = BASE_DIR / "assets" / "logo" / "logo_oficial.png"
    if logo_p.exists():
        logo_im = Image.open(logo_p).convert("RGBA").resize((48, 48), Image.Resampling.LANCZOS)
        patch.paste(logo_im, (wm_w - 52, 10), logo_im)
    else:
        draw.ellipse([wm_w - 45, 15, wm_w - 25, 35], fill=(*COLOR_CARMINE, 255))
        
    f_wm = get_font(18, bold=True)
    f_sub = get_font(12, bold=False)
    
    text_x = wm_w - 65
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1), (1, 1), (2, 2)]:
        draw.text((text_x + dx, 16 + dy), "CÓDICE CORPORATIVO", fill=(0, 0, 0, 210), font=f_wm, anchor="rm")
        draw.text((text_x + dx, 38 + dy), "DOSSIÊ DE INVESTIGAÇÃO · EP 07", fill=(0, 0, 0, 190), font=f_sub, anchor="rm")
        
    draw.text((text_x, 16), "CÓDICE CORPORATIVO", fill=(*COLOR_WHITE, 255), font=f_wm, anchor="rm")
    draw.text((text_x, 38), "DOSSIÊ DE INVESTIGAÇÃO · EP 07", fill=(*COLOR_GOLD, 240), font=f_sub, anchor="rm")
    return patch

# ==============================================================================
# SFX OFICIAIS EPIDEMIC SOUND (SOUND DESIGN DE ESTÚDIO)
# ==============================================================================

def load_sfx_pcm(file_name, max_duration=1.5, volume=1.0, fade_out=0.3):
    """Carrega SFX do Epidemic Sound, apara para max_duration e aplica envelope suave."""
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

print("🔊 [Sound Design] Pré-carregando biblioteca oficial Epidemic Sound em memória...")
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

SFX_TYPEWRITER = load_sfx_pcm("sfx_typewriter_vintage_typing.mp3", max_duration=1.20, volume=0.20, fade_out=0.30)
if SFX_TYPEWRITER is None: SFX_TYPEWRITER = SFX_BOOM_SUB * 0.4

SFX_RISER = load_sfx_pcm("sfx_riser_reversed_no_hit.mp3", max_duration=1.40, volume=0.20, fade_out=0.30)
if SFX_RISER is None: SFX_RISER = SFX_BOOM_SUB * 0.5

def create_enhanced_audio_track(mp3_path, out_wav_path, cid, duration_sec):
    """
    Decodifica a locução neural MP3 e injeta os novos efeitos sonoros Epidemic Sound
    perfeitamente sincronizados com a narrativa e os acontecimentos da tela.
    """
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

    # SFX 1: Whoosh sutil na entrada do HUD card (t = 0.45s)
    inject_sfx(SFX_WHOOSH, 0.45)
        
    # SFX 2: Sub-bass Boom sutil na travação do HUD card (t = 0.75s)
    inject_sfx(SFX_BOOM_SUB, 0.75)
        
    # SFX 3: Efeitos sonoros narrativos específicos por corte de cena
    if cid == "c1_a":
        # Flash da foto de John Riccitiello em coletiva de imprensa
        inject_sfx(SFX_CAMERA, 1.20)
    elif cid == "c1_b":
        # Colisão no split-screen 50/50 Riccitiello vs Zelnick
        inject_sfx(SFX_BOOM_SUB * 0.9, 1.50)
    elif cid == "c1_c":
        # Grande número de Wall Street / $2 Bilhões em pânico
        inject_sfx(SFX_BOOM_SUB * 1.1, 2.80)
    elif cid == "c2_a":
        # Retrato rebelde dos irmãos Houser em Londres
        inject_sfx(SFX_CAMERA, 1.50)
    elif cid == "c2_d":
        # Riser de expectativa para o projeto histórico do GTA IV
        inject_sfx(SFX_RISER, 2.00)
    elif cid == "c3_a":
        # Ultimato de Riccitiello na CNBC
        inject_sfx(SFX_CAMERA, 1.20)
    elif cid == "c3_b":
        # Mesa Forense de Imprensa: papel deslizando + marcador animado + impacto da manchete
        inject_sfx(SFX_PAPER, 0.30)
        inject_sfx(SFX_MARKER, 1.00)
        inject_sfx(SFX_BOOM_SUB, 2.50)
    elif cid == "c3_c":
        # Declaração de recusa de Zelnick: carimbo firme / impacto
        inject_sfx(SFX_STAMP, 2.00)
    elif cid == "c3_e":
        # Recorde mundial Guinness: alerta musical cristalino + impacto de balanço financeiro
        inject_sfx(SFX_PING, 2.50)
        inject_sfx(SFX_BOOM_SUB, 3.50)
    elif cid == "c4_a":
        # Documentos antitruste da FTC em Washington
        inject_sfx(SFX_TYPEWRITER, 1.50)
    elif cid == "c4_c":
        # Capitulação e recuo da EA
        inject_sfx(SFX_BOOM_SUB, 2.80)
    elif cid == "c4_d":
        # Split-screen vitória da independência
        inject_sfx(SFX_RISER, 1.50)
    elif cid == "c5_a":
        # GTA V recorde de US$ 1 Bilhão em 72h
        inject_sfx(SFX_BOOM_SUB * 1.1, 2.80)
    elif cid == "c5_b":
        # Evolução para US$ 30 Bilhões
        inject_sfx(SFX_BOOM_SUB * 1.1, 3.00)
        inject_sfx(SFX_PING, 4.50)
    elif cid == "c5_e":
        # Dossiê Encerrado: manuseio de papel + carimbo oficial "CONFIDENCIAL"
        inject_sfx(SFX_PAPER, 0.50)
        inject_sfx(SFX_STAMP * 1.1, 2.20)
    elif cid == "c5_f":
        # Card final de encerramento / CTA
        inject_sfx(SFX_PING, 0.80)
            
    # Normalização com headroom e exportação
    track = np.clip(track, -0.98, 0.98)
    int16_track = (track * 32767).astype(np.int16)
    
    with wave.open(str(out_wav_path), "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(int16_track.tobytes())

# ==============================================================================
# TRILHA SONORA DINÂMICA POR ATO (DYNAMIC MULTI-STAGE SCORE)
# ==============================================================================

def generate_dynamic_drone_for_act(act_num, duration_sec, out_path):
    """
    Gera a trilha sonora orquestrada com energia e timbres dedicados para cada Ato:
    - Ato 1: Intriga & Conspiração (52Hz G#1 + 78Hz D#2 + respiração lenta)
    - Ato 2: Energia & Caos Criativo da Rockstar (65.4Hz C2 + 98Hz G2 + pulso rítmico 1.2Hz)
    - Ato 3: Aceleração & Clímax de Wall Street (58.3Hz Bb1 + 87.3Hz F2 + 116.5Hz + pulso 2.2Hz)
    - Ato 4: Capitulação & Derrota da EA (49Hz G1 + 58.3Hz Bb1 tom menor + 73.4Hz D2 soturno)
    - Ato 5: Triunfo & Império Bilionário (65.4Hz C2 + 82.4Hz E2 maior + 98Hz G2 + 130.8Hz grandioso)
    """
    total_samples = int(duration_sec * SR)
    t = np.linspace(0, duration_sec, total_samples, endpoint=False)
    
    if act_num == 1:
        # Ato 1: Intriga & Suspense
        lfo = 0.5 + 0.5 * np.sin(2 * np.pi * 0.05 * t)
        s1 = np.sin(2 * np.pi * 52.0 * t) * 0.50
        s2 = np.sin(2 * np.pi * 78.0 * t) * 0.25 * (0.8 + 0.2 * lfo)
        s3 = np.sin(2 * np.pi * 104.0 * t) * 0.15 * lfo
        drone = (s1 + s2 + s3) * 0.70
        
    elif act_num == 2:
        # Ato 2: Energia & Caos Criativo Rockstar
        pulse = 0.8 + 0.2 * np.sin(2 * np.pi * 1.2 * t)
        s1 = np.sin(2 * np.pi * 65.4 * t) * 0.45 * pulse
        s2 = np.sin(2 * np.pi * 98.0 * t) * 0.30
        s3 = np.sin(2 * np.pi * 130.8 * t) * 0.15 * pulse
        drone = (s1 + s2 + s3) * 0.72
        
    elif act_num == 3:
        # Ato 3: Tensão Acelerada & Clímax Wall Street (batimento cardíaco 2.2Hz)
        heartbeat = np.maximum(0, np.sin(2 * np.pi * 2.2 * t)) ** 4 * 0.20
        s1 = np.sin(2 * np.pi * 58.3 * t) * 0.45
        s2 = np.sin(2 * np.pi * 87.3 * t) * 0.30
        s3 = np.sin(2 * np.pi * 116.5 * t) * 0.15 + heartbeat
        drone = (s1 + s2 + s3) * 0.75
        
    elif act_num == 4:
        # Ato 4: Capitulação & Derrota Humilhante da EA (tom menor soturno)
        lfo_slow = 0.6 + 0.4 * np.sin(2 * np.pi * 0.04 * t)
        s1 = np.sin(2 * np.pi * 49.0 * t) * 0.50 * lfo_slow
        s2 = np.sin(2 * np.pi * 58.3 * t) * 0.30 # Terça menor
        s3 = np.sin(2 * np.pi * 73.4 * t) * 0.20
        drone = (s1 + s2 + s3) * 0.68
        
    else:
        # Ato 5: Triunfo Histórico & Império de US$ 30 Bilhões (Harmonia Maior Solene)
        s1 = np.sin(2 * np.pi * 65.4 * t) * 0.40
        s2 = np.sin(2 * np.pi * 82.4 * t) * 0.25 # Terça maior
        s3 = np.sin(2 * np.pi * 98.0 * t) * 0.25
        s4 = np.sin(2 * np.pi * 130.8 * t) * 0.15
        drone = (s1 + s2 + s3 + s4) * 0.72
        
    # Fade in / Fade out suaves de 2.5s
    fade_len = int(2.5 * SR)
    if total_samples > 2 * fade_len:
        drone[:fade_len] *= np.linspace(0, 1, fade_len)
        drone[-fade_len:] *= np.linspace(1, 0, fade_len)
        
    drone_int16 = (np.clip(drone, -1.0, 1.0) * 32767).astype(np.int16)
    
    tmp_wav = out_path.with_suffix(".tmp.wav")
    with wave.open(str(tmp_wav), "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(drone_int16.tobytes())
        
    cmd = [FFMPEG, "-y", "-i", str(tmp_wav), "-c:a", "aac", "-b:a", "192k", "-ar", "44100", str(out_path)]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if tmp_wav.exists():
        tmp_wav.unlink()

# ==============================================================================
# MOTOR VISUAL (RENDER_CLIP COM PARALLAX 2.5D E MARCADOR ANIMADO)
# ==============================================================================

def render_clip(base_img, duration_sec, output_path, hud_data=None,
                zoom_in=True, fade_in=False, fade_out=False, show_wm=True,
                is_parallax=False, highlighter_config=None):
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
    
    # Prepara camadas de Parallax se aplicável
    if is_parallax:
        # Fundo desfocado expandido
        bg_img = base_rgba.copy().filter(ImageFilter.GaussianBlur(radius=8))
        # Sujeito em primeiro plano (recorte central suave)
        fg_box = (360, 60, 1560, 1020)
        fg_crop = base_rgba.crop(fg_box)
        
    for f in range(num_frames):
        t = f / FPS
        progress = f / num_frames
        
        if is_parallax:
            # PARALLAX 2.5D: Fundo e Sujeito se movem em velocidades diferentes
            if zoom_in:
                scale_bg = 1.00 + 0.05 * progress
                scale_fg = 1.00 + 0.018 * progress
                drift_y = int(16 * progress)
            else:
                scale_bg = 1.05 - 0.05 * progress
                scale_fg = 1.018 - 0.018 * progress
                drift_y = int(16 * (1.0 - progress))
                
            # Renderiza fundo
            crop_w = int(WIDTH / scale_bg)
            crop_h = int(HEIGHT / scale_bg)
            crop_x = (WIDTH - crop_w) // 2
            crop_y = (HEIGHT - crop_h) // 2
            frame = bg_img.crop((crop_x, crop_y, crop_x + crop_w, crop_y + crop_h)).resize((WIDTH, HEIGHT), Image.Resampling.BILINEAR)
            
            # Aplica primeiro plano escalado e com drift suave
            new_fg_w = int((fg_box[2] - fg_box[0]) * scale_fg)
            new_fg_h = int((fg_box[3] - fg_box[1]) * scale_fg)
            fg_scaled = fg_crop.resize((new_fg_w, new_fg_h), Image.Resampling.BILINEAR)
            
            fg_pos_x = (WIDTH - new_fg_w) // 2
            fg_pos_y = (HEIGHT - new_fg_h) // 2 - drift_y
            frame.alpha_composite(fg_scaled, (fg_pos_x, fg_pos_y))
            
        else:
            # Ken Burns padrão suave: 1.00 a 1.04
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
            
        # MARCADOR DE TEXTO ANIMADO (ANIMATED HIGHLIGHTER)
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
                    d_hl.rounded_rectangle([hl_box[0], hl_box[1], hl_box[0] + curr_w, hl_box[3]], radius=6, fill=color)
                    frame.alpha_composite(hl_patch)
                    
        # Marca d'água oficial
        if show_wm:
            paste_animated_patch(frame, wm_patch, WIDTH - 460 - 45, 16, 0.35)
            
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
                    
        # Trilha sonoplastia da capa com SFX_BOOM_WASHY oficial Epidemic Sound (t=0.4s)
        total_samples_capa = int(3.5 * SR)
        capa_track = np.zeros(total_samples_capa, dtype=np.float32)
        idx_c = int(0.40 * SR)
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
            
            # Áudio com Sound Design ativo (Novos SFX Epidemic Sound)
            create_enhanced_audio_track(audio_path, enhanced_audio_path, cid, dur)
            
            hud_info = {
                "title": cut.get("title", ""),
                "subtitle": cut.get("hud", ""),
                "tag": cut.get("tag", "DOSSIÊ INVESTIGATIVO")
            }
            
            # Configuração de Parallax 2.5D para fotos e retratos principais
            is_par = cid in ["c1_a", "c1_d", "c2_a", "c3_a", "c3_c", "c4_b", "c5_d"]
            
            # Configuração de Marcador Animado para recortes de jornal
            hl_cfg = None
            if cid == "c3_b":
                # Marca-texto deslizando sobre a manchete do WSJ na mesa forense
                hl_cfg = {"box": [100, 265, 780, 335], "t_start": 1.0, "t_end": 2.4, "color": (255, 235, 59, 140)}
                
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
                    highlighter_config=hl_cfg
                )
                print(f"✓ Corte visual {cid} ({dur:.1f}s) renderizado (Parallax={is_par})")
            else:
                print(f"⚡ Corte visual {cid} ({dur:.1f}s) reutilizado (vídeo 1080p íntegro)")
                
            zoom_toggle = not zoom_toggle
            act_clips.append((clip_path, enhanced_audio_path))
            print(f"✓ Corte {cid} ({dur:.1f}s): áudio aprimorado com novos efeitos sonoros!")
            
    # Concatenação do Ato
    act_video_list = VIDEO_DIR / f"act{act_num}_list.txt"
    act_audio_list = VIDEO_DIR / f"act{act_num}_audio_list.txt"
    
    with open(act_video_list, "w", encoding="utf-8") as f_v, open(act_audio_list, "w", encoding="utf-8") as f_a:
        for c_video, c_audio in act_clips:
            f_v.write(f"file '{c_video.resolve()}'\n")
            f_a.write(f"file '{c_audio.resolve()}'\n")
                
    act_v_tmp = VIDEO_DIR / f"act{act_num}_video.mp4"
    cmd_v = [FFMPEG, "-y", "-f", "concat", "-safe", "0", "-i", str(act_video_list), "-c", "copy", str(act_v_tmp)]
    subprocess.run(cmd_v, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    act_a_tmp = VIDEO_DIR / f"act{act_num}_voice.aac"
    cmd_a = [FFMPEG, "-y", "-f", "concat", "-safe", "0", "-i", str(act_audio_list), "-c:a", "aac", "-b:a", "192k", str(act_a_tmp)]
    subprocess.run(cmd_a, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    # Trilha Sonora Dinâmica para o Ato (Dynamic Multi-Stage Score)
    act_dur = get_audio_duration(act_a_tmp)
    act_drone = VIDEO_DIR / f"act{act_num}_dynamic_score.aac"
    print(f"🎵 Gerando Trilha Dinâmica do Ato {act_num} ({act_dur:.1f}s)...")
    generate_dynamic_drone_for_act(act_num, act_dur, act_drone)
    
    # Mixagem de voz+SFX (1.0) e Trilha Sonora Dinâmica (0.16)
    act_mixed_audio = VIDEO_DIR / f"act{act_num}_mixed.aac"
    cmd_mix = [
        FFMPEG, "-y",
        "-i", str(act_a_tmp),
        "-i", str(act_drone),
        "-filter_complex", "[0:a]volume=1.0[v];[1:a]volume=0.16[d];[v][d]amix=inputs=2:duration=first:dropout_transition=2[a]",
        "-map", "[a]",
        "-c:a", "aac", "-b:a", "192k",
        str(act_mixed_audio)
    ]
    subprocess.run(cmd_mix, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    # Mux final do Ato
    act_final_mp4 = VIDEO_DIR / f"act{act_num}_final.mp4"
    cmd_mux = [
        FFMPEG, "-y",
        "-i", str(act_v_tmp),
        "-i", str(act_mixed_audio),
        "-c:v", "copy",
        "-c:a", "aac",
        "-shortest",
        str(act_final_mp4)
    ]
    subprocess.run(cmd_mux, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"🎉 ATO {act_num} CONCLUÍDO: {act_final_mp4.name} ({act_dur:.1f}s)")
    return act_final_mp4

def assemble_master_video(act_files):
    print("\n==========================================")
    print("🏆 CONCATENANDO MASTER FINAL 1080p")
    print("==========================================")
    
    concat_list = VIDEO_DIR / "master_acts_list.txt"
    with open(concat_list, "w", encoding="utf-8") as f:
        for act_p in act_files:
            f.write(f"file '{act_p.resolve()}'\n")
            
    master_ep_dir = EP_DIR / "A_Recusa_de_2_Bilhoes_Master_1080p.mp4"
    master_root = BASE_DIR / "A_Recusa_de_2_Bilhoes_Master_1080p.mp4"
    
    cmd = [
        FFMPEG, "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", str(concat_list),
        "-c", "copy",
        str(master_ep_dir)
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    if master_ep_dir.exists():
        shutil.copy2(master_ep_dir, master_root)
        size_mb = master_ep_dir.stat().st_size / (1024 * 1024)
        total_sec = get_audio_duration(master_ep_dir)
        mins = int(total_sec // 60)
        secs = int(total_sec % 60)
        print(f"🎉 VÍDEO MASTER 1080P CONCLUÍDO COM SUCESSO!")
        print(f"📁 Local: {master_root}")
        print(f"⏱️ Duração Total: {mins}m {secs}s ({total_sec:.1f}s)")
        print(f"📦 Tamanho: {size_mb:.2f} MB")
        return master_root
    return None

def main():
    print("🚀 Iniciando Motor Audiovisual Avançado do Episódio 07...")
    act_outputs = []
    for act in EPISODE_DATA["acts"]:
        act_file = render_episode_act(act)
        act_outputs.append(act_file)
        
    master = assemble_master_video(act_outputs)
    
    # Upload dos vídeos para o Google Drive
    if master and master.exists():
        print("\n☁️ Enviando os vídeos para o Google Drive...")
        manager = GoogleDriveManager()
        manager.authenticate()
        ep_folder_id = "1nREhEvIHee3FsZXsC2LqmbL6vxLg7YUu"
        
        # 1. Master Final na raiz do Episódio 07
        master_res = manager.upload_file(master, ep_folder_id, custom_name="A_Recusa_de_2_Bilhoes_Master_1080p.mp4")
        master_link = ""
        if master_res:
            master_link = master_res.get("webViewLink", "") or f"https://drive.google.com/file/d/{master_res.get('id')}/view"
            link_file = EP_DIR / "master_drive_link.txt"
            with open(link_file, "w", encoding="utf-8") as lf:
                lf.write(master_link)
            print(f"\n🔗 LINK DIRETO DO MASTER NO GOOGLE DRIVE:\n{master_link}\n")
        
        # 2. Subpasta com os 5 Atos individuais
        acts_folder_name = "02_Videos_e_Atos_Completos"
        acts_folder_id, acts_folder_link = manager.get_or_create_folder(acts_folder_name, parent_id=ep_folder_id)
        
        for idx, act_p in enumerate(act_outputs, start=1):
            if act_p and act_p.exists():
                custom_act_name = f"Ato_{idx}_{act_p.name}"
                manager.upload_file(act_p, acts_folder_id, custom_name=custom_act_name)
                
        print("\n🎉 Todos os vídeos foram renderizados e enviados para o Google Drive com sucesso!")
        print(f"🔗 Pasta do Episódio no Drive: https://drive.google.com/drive/folders/{ep_folder_id}")
        if acts_folder_link:
            print(f"🔗 Pasta dos Atos Individuais: {acts_folder_link}")

if __name__ == "__main__":
    main()
