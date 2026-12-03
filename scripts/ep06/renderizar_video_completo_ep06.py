"""
Motor Avançado de Renderização Audiovisual (1080p 24fps) · Códice Corporativo
Episódio 06: A Espiã que Derrubou a Nvidia: Como o Homem de 3 Trilhões de Dólares Caiu em Uma Armadilha Chinesa

Esteira Completa com Rigor Máximo:
1. Síntese neural de voz de todos os 30 cortes (Edge-TTS pt-BR-AntonioNeural, volume 1.0).
2. Sound Design Cinematográfico: Biblioteca oficial Epidemic Sound (Sub-Bass Hits, Whooshes, Papel, Marcador, Carimbo, Ping, Câmera, Máquina de Escrever).
3. Trilha Sonora Dinâmica por Ato (Dynamic Multi-Stage Score): Frequências harmônicas dedicadas por ato em 5 estágios narrativos.
4. Renderização Ken Burns sutil (zoom-in / zoom-out 1.00x a 1.04x).
5. HUDs táticos animados (Lower Thirds) com borda e badge em Verde Nvidia (#76B900) e fundo Charcoal Tech Black (#0B0F14).
6. Marca D'água Tática (Watermark): Alinhamento milimétrico estrito entre o logotipo oficial circular (logo_wm_64.png) e o texto no eixo central cy = 35.
7. Capas Capitulares Oficiais de transição para cada um dos 5 Atos com impacto sonoro Washy Boom (3.5s cada).
8. Capa de Conclusão / CTA Oficial com tríade completa de engajamento (c5_f).
9. Proibição absoluta de qualquer texto ou barra estática na base do vídeo.
10. Concatenação dos 5 atos no Master Final 1080p do episódio.
"""

import os
import sys
import wave
import asyncio
import subprocess
import shutil
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import imageio_ffmpeg
import edge_tts

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR / "scripts" / "ep06"))
from gerar_html_para_pdf_ep06 import EPISODE_DATA

EP_DIR = BASE_DIR / "producao" / "ep06"
AUDIO_DIR = EP_DIR / "audio"
VIDEO_DIR = EP_DIR / "video"
CLIPS_DIR = VIDEO_DIR / "clips"
SFX_DIR = BASE_DIR / "assets" / "sfx"

AUDIO_DIR.mkdir(parents=True, exist_ok=True)
VIDEO_DIR.mkdir(parents=True, exist_ok=True)
CLIPS_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1920
HEIGHT = 1080
FPS = 24
SR = 44100
VOICE = "pt-BR-AntonioNeural"

COLOR_NVIDIA_GREEN = (118, 185, 0)
COLOR_CARMINE = (220, 38, 38)
COLOR_GOLD = (255, 234, 0)
COLOR_AMBER = (252, 165, 165)
COLOR_CYAN = (56, 189, 248)
COLOR_WHITE = (248, 250, 252)
COLOR_GRAY = (148, 163, 184)
COLOR_CARD_BG = (11, 15, 20, 245)
COLOR_BADGE_BG = (18, 28, 20, 245)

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
    # Normalizar para 44100Hz stereo com 0.30s de silêncio no final para pausa natural de corte
    cmd = [
        FFMPEG, "-y", "-i", str(tmp_path),
        "-af", "apad=pad_dur=0.30",
        "-ar", "44100", "-ac", "2", "-b:a", "192k",
        str(out_path)
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if tmp_path.exists():
        tmp_path.unlink()

async def synthesize_all_audios():
    print("🎙️ [1/4] Verificando e sintetizando cortes de áudio neural (Edge-TTS)...")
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
    print("✓ Todos os 30 áudios neurais sincronizados com sucesso!")
    return cut_map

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

SFX_HEARTBEAT = load_sfx_pcm("sfx_heartbeat_muffled_tension.mp3", max_duration=2.0, volume=0.25, fade_out=0.40)
if SFX_HEARTBEAT is None: SFX_HEARTBEAT = SFX_BOOM_SUB * 0.5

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
        # Flash da câmera de Jensen Huang no palco do GTC
        inject_sfx(SFX_CAMERA, 1.20)
    elif cid == "c1_b":
        # Impacto do superchip H100 Tensor Core
        inject_sfx(SFX_BOOM_SUB * 1.1, 1.00)
    elif cid == "c1_c":
        # Transição imponente da Sede da Nvidia
        inject_sfx(SFX_WHOOSH, 1.50)
    elif cid == "c1_d":
        # Sub-bass no recorde de US$ 3 Trilhões da Nasdaq
        inject_sfx(SFX_BOOM_SUB * 1.2, 2.00)
    elif cid == "c1_e":
        # Máquina de escrever nas ordens de restrição do BIS / Washington
        inject_sfx(SFX_TYPEWRITER, 1.50)
    elif cid == "c1_f":
        # Embargo tecnológico e Guerra Fria de semicondutores
        inject_sfx(SFX_BOOM_SUB, 1.80)
    elif cid == "c2_a":
        # Ping tecnológico no hub logístico de Cingapura
        inject_sfx(SFX_PING, 1.20)
    elif cid == "c2_b":
        # Sede misteriosa da Megaspeed International
        inject_sfx(SFX_WHOOSH, 1.50)
    elif cid == "c2_c":
        # Batimento cardíaco sutil na apresentação de Alice Huang
        inject_sfx(SFX_HEARTBEAT, 1.50)
    elif cid == "c2_d":
        # Flash de foto de Jensen e executivos na Computex
        inject_sfx(SFX_CAMERA, 1.20)
    elif cid == "c2_e":
        # Impacto de grandes remessas no porto internacional
        inject_sfx(SFX_BOOM_SUB, 1.50)
    elif cid == "c2_f":
        # Alerta de prioridade aprovada em sistemas de alocação
        inject_sfx(SFX_PING, 1.80)
    elif cid == "c3_a":
        # Clima de suspense no jantar secreto em Taipei
        inject_sfx(SFX_HEARTBEAT, 1.20)
    elif cid == "c3_b":
        # Colisão brutal no split-screen 50/50 Jensen Huang vs Alice Huang
        inject_sfx(SFX_BOOM_SUB * 1.1, 1.20)
    elif cid == "c3_c":
        # Contêineres de transbordo e rota clandestina
        inject_sfx(SFX_WHOOSH, 1.50)
    elif cid == "c3_d":
        # Operação militar em data centers em Shenzhen
        inject_sfx(SFX_BOOM_SUB, 1.80)
    elif cid == "c3_e":
        # Impacto sombrio na sede do Ministério de Segurança do Estado (MSS)
        inject_sfx(SFX_BOOM_SUB * 1.2, 1.50)
    elif cid == "c3_f":
        # Telemetria e mapa de infiltração
        inject_sfx(SFX_PING, 1.50)
    elif cid == "c4_a":
        # Divisão de contraespionagem do FBI e abertura de inquérito
        inject_sfx(SFX_TYPEWRITER, 1.20)
    elif cid == "c4_b":
        # Disparo duplo de câmera fotográfica em fotos de vigilância
        inject_sfx(SFX_CAMERA, 1.00)
        inject_sfx(SFX_CAMERA, 2.50)
    elif cid == "c4_c":
        # Primeira página do The New York Times: papel + marca-texto deslizando
        inject_sfx(SFX_PAPER, 0.40)
        inject_sfx(SFX_MARKER, 1.80)
    elif cid == "c4_d":
        # Viralização de memes e capa paródia
        inject_sfx(SFX_PING, 1.20)
    elif cid == "c4_e":
        # Sub-bass pesado na reunião de crise e confissão do conselho
        inject_sfx(SFX_BOOM_SUB, 1.50)
    elif cid == "c4_f":
        # Subpoena judicial federal: papel batendo na mesa + carimbo oficial do DOJ
        inject_sfx(SFX_PAPER, 0.40)
        inject_sfx(SFX_STAMP * 1.2, 2.00)
    elif cid == "c5_a":
        # A queda solitária de Jensen Huang e renúncia de 33 anos
        inject_sfx(SFX_BOOM_SUB * 1.2, 1.80)
    elif cid == "c5_b":
        # Nomeação da nova gestão interina
        inject_sfx(SFX_PING, 1.50)
    elif cid == "c5_c":
        # Sangramento catastrófico na Nasdaq (-$200 Bilhões)
        inject_sfx(SFX_BOOM_SUB * 1.3, 2.20)
    elif cid == "c5_d":
        # Mesa de recortes de imprensa mundial: papel + marca-texto
        inject_sfx(SFX_PAPER, 0.50)
        inject_sfx(SFX_MARKER, 2.00)
    elif cid == "c5_e":
        # Split-screen final Império de 3 Trilhões vs Tribunal Federal
        inject_sfx(SFX_BOOM_SUB * 1.2, 1.50)
    elif cid == "c5_f":
        # Card oficial de encerramento / CTA Tríade
        inject_sfx(SFX_PING, 0.80)
            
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
    - Ato 1: Intriga Tech & O Auge de Jensen Huang (65.4Hz C2 + 98Hz G2 + pulso eletro)
    - Ato 2: Espionagem & A Conexão de Cingapura (58.3Hz Bb1 + 87.3Hz F2 + LFO móvel)
    - Ato 3: A Armadilha de Mel & Contrabando (48Hz G#1 + 72Hz D#2 + pulso cardíaco tenso)
    - Ato 4: Cerco do FBI & Bombardeio da Imprensa (52Hz G#1 + 78Hz D#2 + 156Hz alerta tenso)
    - Ato 5: A Queda Histórica & Lição do Códice (44Hz F1 + 66Hz C2 + resolução menor solene)
    """
    total_samples = int(duration_sec * SR)
    t = np.linspace(0, duration_sec, total_samples, endpoint=False)
    
    if act_num == 1:
        # Ato 1: Alta tecnologia, triunfo e ambição global da Nvidia
        pulse = 0.85 + 0.15 * np.sin(2 * np.pi * 1.1 * t)
        s1 = np.sin(2 * np.pi * 65.4 * t) * 0.45 * pulse
        s2 = np.sin(2 * np.pi * 98.0 * t) * 0.28
        s3 = np.sin(2 * np.pi * 130.8 * t) * 0.15 * pulse
        drone = (s1 + s2 + s3) * 0.70
        
    elif act_num == 2:
        # Ato 2: Intriga internacional, Cingapura e rotas opacas
        lfo = 0.6 + 0.4 * np.sin(2 * np.pi * 0.08 * t)
        s1 = np.sin(2 * np.pi * 58.3 * t) * 0.50
        s2 = np.sin(2 * np.pi * 87.3 * t) * 0.30 * lfo
        s3 = np.sin(2 * np.pi * 116.5 * t) * 0.18
        drone = (s1 + s2 + s3) * 0.72
        
    elif act_num == 3:
        # Ato 3: Tensão máxima, honeytrap e batimento cardíaco tenso
        heartbeat = np.maximum(0, np.sin(2 * np.pi * 1.8 * t)) ** 4 * 0.22
        s1 = np.sin(2 * np.pi * 48.0 * t) * 0.48
        s2 = np.sin(2 * np.pi * 72.0 * t) * 0.28
        s3 = np.sin(2 * np.pi * 96.0 * t) * 0.14 + heartbeat
        drone = (s1 + s2 + s3) * 0.74
        
    elif act_num == 4:
        # Ato 4: Cerco do FBI, investigações criminais e imprensa
        lfo_fast = 0.7 + 0.3 * np.sin(2 * np.pi * 0.25 * t)
        s1 = np.sin(2 * np.pi * 52.0 * t) * 0.50 * lfo_fast
        s2 = np.sin(2 * np.pi * 78.0 * t) * 0.32
        s3 = np.sin(2 * np.pi * 156.0 * t) * 0.16 * lfo_fast
        drone = (s1 + s2 + s3) * 0.70
        
    else:
        # Ato 5: A queda melancólica e a lição corporativa
        lfo_slow = 0.6 + 0.4 * np.sin(2 * np.pi * 0.04 * t)
        s1 = np.sin(2 * np.pi * 44.0 * t) * 0.50 * lfo_slow
        s2 = np.sin(2 * np.pi * 66.0 * t) * 0.30
        s3 = np.sin(2 * np.pi * 98.0 * t) * 0.18
        drone = (s1 + s2 + s3) * 0.68
        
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
# ELEMENTOS VISUAIS: HUD CARD ANIMADO & MARCA D'ÁGUA ALINHADA
# ==============================================================================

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
    """
    Card tático de Lower Third animado:
    Fundo Charcoal Tech Black (#0B0F14), bordas e badge em Verde Nvidia (#76B900).
    """
    f_badge = get_font(12, bold=True)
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
    
    # Sombra de profundidade tech
    draw.rectangle([4, 4, box_w + 4, box_h + 4], fill=(0, 0, 0, 160))
    # Caixa principal com contorno Verde Nvidia
    draw.rectangle([0, 0, box_w, box_h], fill=COLOR_CARD_BG, outline=(*COLOR_NVIDIA_GREEN, 210), width=2)
    # Linha vertical esquerda em Verde Nvidia
    draw.rectangle([0, 0, 5, box_h], fill=(*COLOR_NVIDIA_GREEN, 255))
    
    cur_y = 12
    draw.rectangle([18, cur_y, 18 + w_badge, cur_y + 22], fill=COLOR_BADGE_BG, outline=(*COLOR_NVIDIA_GREEN, 230), width=1)
    draw.text((18 + w_badge // 2, cur_y + 11), tag, fill=(*COLOR_NVIDIA_GREEN, 255), font=f_badge, anchor="mm")
    cur_y += 30
    
    draw.text((18, cur_y), title, fill=(*COLOR_WHITE, 255), font=f_title)
    if subtitle:
        cur_y += 25
        draw.text((18, cur_y), subtitle, fill=(*COLOR_GOLD, 240), font=f_sub)
        
    return patch

def create_watermark_patch():
    """
    Marca D'água Tática com alinhamento milimétrico rigoroso:
    Altura total 70px. Centro vertical exato cy = 35.
    - Logotipo Oficial 46x46 posicionado em y = 12 (centro 12 + 23 = 35).
    - Linha 1 ('CÓDICE CORPORATIVO') em y = 23 (anchor='rm').
    - Linha 2 ('DOSSIÊ DE INVESTIGAÇÃO · EP 06' em Verde Nvidia) em y = 47 (anchor='rm').
    Centro médio do texto: (23 + 47) / 2 = 35. Alinhamento perfeito com o logo!
    """
    wm_w, wm_h = 490, 70
    patch = Image.new("RGBA", (wm_w, wm_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(patch)
    
    logo_p = BASE_DIR / "assets" / "logo" / "logo_wm_64.png"
    if not logo_p.exists():
        logo_p = BASE_DIR / "assets" / "logo" / "logo_oficial.png"
        
    if logo_p.exists():
        logo_im = Image.open(logo_p).convert("RGBA").resize((46, 46), Image.Resampling.LANCZOS)
        patch.paste(logo_im, (wm_w - 58, 12), logo_im)
    else:
        draw.ellipse([wm_w - 58, 12, wm_w - 12, 58], fill=(*COLOR_NVIDIA_GREEN, 255))
        
    f_wm = get_font(18, bold=True)
    f_sub = get_font(12, bold=True)
    
    text_x = wm_w - 70
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1), (1, 1), (2, 2)]:
        draw.text((text_x + dx, 23 + dy), "CÓDICE CORPORATIVO", fill=(0, 0, 0, 220), font=f_wm, anchor="rm")
        draw.text((text_x + dx, 47 + dy), "DOSSIÊ DE INVESTIGAÇÃO · EP 06", fill=(0, 0, 0, 200), font=f_sub, anchor="rm")
        
    draw.text((text_x, 23), "CÓDICE CORPORATIVO", fill=(*COLOR_WHITE, 255), font=f_wm, anchor="rm")
    draw.text((text_x, 47), "DOSSIÊ DE INVESTIGAÇÃO · EP 06", fill=(*COLOR_NVIDIA_GREEN, 255), font=f_sub, anchor="rm")
    return patch

# ==============================================================================
# MOTOR VISUAL (RENDER_CLIP)
# ==============================================================================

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
        
        # 1. Marca D'água Tática (canto superior direito)
        if show_wm:
            paste_animated_patch(frame, wm_patch, WIDTH - 490 - 45, 18, 0.85)
            
        # 2. HUD animado no topo (canto superior esquerdo)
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
# PIPELINE POR ATO COM SOUND DESIGN COMPLETO
# ==============================================================================

def render_act(act_data):
    act_num = act_data["num"]
    print(f"\n=======================================================")
    print(f"🎬 RENDERIZANDO ATO {act_num}: {act_data['title'].upper()}")
    print(f"=======================================================")
    
    act_dir = VIDEO_DIR / f"ato{act_num}"
    act_dir.mkdir(parents=True, exist_ok=True)
    
    clips = []
    audios = []
    
    # 1. Capa Capitular Oficial do Ato (3.5s) com Washy Boom SFX
    capa_path = BASE_DIR / act_data["cover"]
    capa_clip = act_dir / f"clip_capa_ato{act_num}.mp4"
    print(f" ▸ Renderizando Capa Capitular Oficial do Ato {act_num} (3.5s)...")
    im_capa = Image.open(capa_path).convert("RGB")
    render_clip(im_capa, 3.5, capa_clip, hud_data=None, zoom_in=True, fade_in=(act_num == 1), fade_out=False, show_wm=False)
    clips.append(capa_clip)
    
    capa_sfx_path = act_dir / f"sfx_capa_ato{act_num}.wav"
    capa_samples = int(3.5 * SR)
    capa_track = np.zeros(capa_samples, dtype=np.float32)
    if SFX_BOOM_WASHY is not None:
        idx_sfx = int(0.20 * SR)
        n = min(len(SFX_BOOM_WASHY), capa_samples - idx_sfx)
        capa_track[idx_sfx:idx_sfx+n] += SFX_BOOM_WASHY[:n]
        
    capa_int16 = (np.clip(capa_track, -0.98, 0.98) * 32767).astype(np.int16)
    with wave.open(str(capa_sfx_path), "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(capa_int16.tobytes())
    audios.append(capa_sfx_path)
    
    # 2. Cenas e cortes do ato
    cut_counter = 0
    total_cuts_in_act = sum(len(sc["cuts"]) for sc in act_data["scenes"])
    
    for sc in act_data["scenes"]:
        for cut in sc["cuts"]:
            cut_counter += 1
            cid = cut["id"]
            img_path = BASE_DIR / cut["img"]
            raw_aud_path = AUDIO_DIR / f"{cid}.mp3"
            enhanced_wav_path = act_dir / f"{cid}_enhanced.wav"
            
            dur = get_audio_duration(raw_aud_path)
            clip_path = act_dir / f"clip_{cid}.mp4"
            
            print(f"   [{cut_counter}/{total_cuts_in_act}] Corte {cid} · {cut['title']} ({dur:.1f}s)...")
            
            # Gerar trilha com SFX Epidemic Sound sincronizados
            create_enhanced_audio_track(raw_aud_path, enhanced_wav_path, cid, dur)
            
            im = Image.open(img_path).convert("RGB")
            zoom_in = (cut_counter % 2 == 1)
            
            hud_info = None
            if cid != "c5_f":
                hud_info = {
                    "title": cut["title"],
                    "subtitle": cut.get("hud"),
                    "tag": cut.get("tag", "DOSSIÊ INVESTIGATIVO")
                }
                
            is_final_cut = (act_num == 5 and cid == "c5_f")
            
            render_clip(
                im, dur, clip_path,
                hud_data=hud_info,
                zoom_in=zoom_in,
                fade_in=False,
                fade_out=is_final_cut,
                show_wm=(cid != "c5_f")
            )
            clips.append(clip_path)
            audios.append(enhanced_wav_path)
            
    # 3. Concatenação de vídeo e áudio do ato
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
            
    audio_concat = act_dir / "voice_raw.wav"
    subprocess.run([
        FFMPEG, "-y", "-f", "concat", "-safe", "0",
        "-i", str(concat_txt_a), "-c", "pcm_s16le", str(audio_concat)
    ], check=True, stdout=subprocess.DEVNULL)
    
    # 4. Trilha sonora dinâmica por ato (Dynamic Multi-Stage Score) calibrada em 0.17
    total_dur = get_audio_duration(audio_concat)
    ambient_aac = act_dir / "ambient_drone.m4a"
    generate_dynamic_drone_for_act(act_num, total_dur, ambient_aac)
    
    # 5. Muxing final do ato
    final_act_video = act_dir / f"video_ato{act_num}.mp4"
    print(f" ▸ Mixando áudio e exportando Ato {act_num} ({total_dur/60:.2f} min)...")
    cmd_mux = [
        FFMPEG, "-y",
        "-i", str(video_concat),
        "-i", str(audio_concat),
        "-i", str(ambient_aac),
        "-filter_complex", "[1:a]volume=1.0[v1];[2:a]volume=0.17[v2];[v1][v2]amix=inputs=2:duration=first:dropout_transition=2[aout]",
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
            
    master_out_ep = EP_DIR / "A_Espia_Que_Derrubou_a_Nvidia_Master_1080p.mp4"
    master_out_root = BASE_DIR / "A_Espia_Que_Derrubou_a_Nvidia_Master_1080p.mp4"
    
    cmd = [
        FFMPEG, "-y", "-f", "concat", "-safe", "0",
        "-i", str(master_txt), "-c", "copy", str(master_out_ep)
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
    
    shutil.copy2(master_out_ep, master_out_root)
    
    dur = get_audio_duration(master_out_ep)
    size_mb = master_out_ep.stat().st_size / (1024 * 1024)
    print(f"\n🎉 VÍDEO MASTER CONCLUÍDO COM SUCESSO!")
    print(f" ▸ Arquivo na Raiz: {master_out_root}")
    print(f" ▸ Arquivo de Produção: {master_out_ep}")
    print(f" ▸ Duração Total: {int(dur // 60)}m {int(dur % 60):02d}s ({dur:.1f} segundos)")
    print(f" ▸ Tamanho: {size_mb:.2f} MB")
    return master_out_root

async def main():
    print("=======================================================")
    print("🚀 ESTEIRA AUDIOVISUAL · CÓDICE CORPORATIVO (EPISÓDIO 06)")
    print(f"📌 Título: {EPISODE_DATA['title']}")
    print(f"📌 Subtítulo: {EPISODE_DATA['subtitle']}")
    print("=======================================================")
    
    await synthesize_all_audios()
    
    act_videos = []
    for act in EPISODE_DATA["acts"]:
        act_vid = render_act(act)
        act_videos.append(act_vid)
        
    master = concatenate_master(act_videos)
    print(f"\n✅ Produção do Episódio 06 concluída com sucesso absoluto!")

if __name__ == "__main__":
    asyncio.run(main())
