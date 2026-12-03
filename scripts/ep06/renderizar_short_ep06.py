"""
Renderizador Audiovisual Vertical 9:16 (1080x1920 · 24fps) · Códice Corporativo
Short Oficial · Episódio 06: A Espiã que Derrubou a Nvidia (A Queda de Jensen Huang)

Arquitetura Audiovisual de Alta Performance:
1. Resolução Nativa 9:16 (1080x1920) a 24fps.
2. Renderização em 2 Etapas Seguras (Zero perda de áudio):
   - Etapa 1: Renderização de vídeo bruto com FFmpeg stdin.
   - Etapa 2: Muxing estrito com trilha PCM mixada (locução + Epidemic SFX + trilha ambiente).
3. Sound Design Cinematográfico:
   - SFX do Epidemic Sound (Sub-Bass Boom, Heartbeat, Whooshes, Papel, Câmera, Ping de Alerta).
   - Trilha ambiente de suspense multi-harmônica com saturação sutil.
4. Composição Visual de Retenção Extrema:
   - Hero Cards imersivos de alta definição com Face-First framing e Ken Burns suave.
   - Marca d'água oficial com logotipo circular e acento em Verde Nvidia (#76B900).
   - Legendas cinéticas com Impact 52px, contorno 360° e cores temáticas (Nvidia Green, Gold, Carmim, Branco).
   - Card final de CTA de altíssima conversão direcionando para o "Vídeo Relacionado".
"""

import os
import sys
import subprocess
import wave
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance
import imageio_ffmpeg

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

BASE_DIR = Path(__file__).resolve().parent.parent.parent
SHORTS_DIR = BASE_DIR / "producao" / "ep06" / "shorts"
AUDIO_DIR = SHORTS_DIR / "audio"
PREVIEW_DIR = SHORTS_DIR / "preview_frames"
SFX_DIR = BASE_DIR / "assets" / "sfx"

SHORTS_DIR.mkdir(parents=True, exist_ok=True)
AUDIO_DIR.mkdir(parents=True, exist_ok=True)
PREVIEW_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1080
HEIGHT = 1920
FPS = 24
SR = 44100

# Paleta oficial de cores
COLOR_NVIDIA_GREEN = (118, 185, 0)
COLOR_CARMINE = (239, 68, 68)
COLOR_GOLD = (255, 234, 0)
COLOR_AMBER = (252, 165, 165)
COLOR_WHITE = (248, 250, 252)
COLOR_GRAY = (148, 163, 184)
COLOR_DARK_BG = (11, 15, 20, 245)
COLOR_BADGE_BG = (18, 28, 20, 245)

font_sub_path = r"C:\Windows\Fonts\impact.ttf"
font_wm_path = r"C:\Windows\Fonts\segoeuib.ttf"
font_hud_path = r"C:\Windows\Fonts\arialbd.ttf"

font_wm_main = ImageFont.truetype(font_wm_path, 25)
font_wm_sub = ImageFont.truetype(font_wm_path, 15)
font_badge = ImageFont.truetype(font_wm_path, 22)
font_subtitle = ImageFont.truetype(font_sub_path, 52)
font_card_header = ImageFont.truetype(font_wm_path, 18)
font_card_hud = ImageFont.truetype(font_hud_path, 20)
font_cta_btn = ImageFont.truetype(font_wm_path, 25)
font_cta_sub = ImageFont.truetype(font_wm_path, 17)
font_play_badge = ImageFont.truetype(font_wm_path, 22)

# Logo oficial circular
logo_path = BASE_DIR / "assets" / "logo" / "logo_wm_64.png"
if not logo_path.exists():
    logo_path = BASE_DIR / "assets" / "logo" / "logo_oficial.png"
logo_img = Image.open(logo_path).convert("RGBA").resize((60, 60), Image.Resampling.LANCZOS)

# ==============================================================================
# CARREGAMENTO E SÍNTESE DE SOUND DESIGN (SFX & TRILHA)
# ==============================================================================

def load_sfx_pcm(file_path, max_duration=1.5, volume=1.0, fade_out=0.3):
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

def get_procedural_sub_hit():
    dur = 1.3
    t = np.linspace(0, dur, int(dur * SR), endpoint=False)
    f_inst = 78.0 * (28.0 / 78.0) ** (t / dur)
    phase = 2 * np.pi * np.cumsum(f_inst) / SR
    env = np.exp(-3.5 * t)
    return (np.sin(phase) * env * 0.40).astype(np.float32)

def generate_cinematic_tension_bed(duration_sec):
    total_samples = int(duration_sec * SR)
    t = np.linspace(0, duration_sec, total_samples, endpoint=False)
    
    # Harmônicos de tensão de espionagem tecnológica (52Hz + 78Hz + 104Hz + 156Hz)
    pulse = 0.85 + 0.15 * np.sin(2 * np.pi * 1.2 * t)
    s1 = np.sin(2 * np.pi * 52.00 * t) * 0.45
    s2 = np.sin(2 * np.pi * 78.00 * t) * 0.30 * pulse
    s3 = np.sin(2 * np.pi * 104.00 * t) * 0.15
    s4 = np.sin(2 * np.pi * 156.00 * t) * 0.08 * (0.8 + 0.2 * np.sin(2 * np.pi * 0.25 * t))
    
    raw = (s1 + s2 + s3 + s4)
    saturated = np.tanh(raw * 1.2) * 0.13
    
    fi_n = int(1.2 * SR)
    saturated[:fi_n] *= np.linspace(0.0, 1.0, fi_n)
    fo_n = int(2.0 * SR)
    saturated[-fo_n:] *= np.linspace(1.0, 0.0, fo_n)
    
    return saturated.astype(np.float32)

# ==============================================================================
# DEFINIÇÃO DAS CENAS NARRATIVAS DO SHORT
# ==============================================================================

SCENES_DEF = [
    {
        "id": "s1_gancho",
        "audio_file": "s1_gancho.mp3",
        "badge": "O HOMEM DE 3 TRILHÕES",
        "header_tag": "ARQUIVO CONFIDENCIAL · CASO NVIDIA VS PEQUIM",
        "hud_desc": "JENSEN HUANG · VALIA RECORD: US$ 3 TRILHÕES (2024)",
        "image_file": BASE_DIR / "producao" / "ep06" / "imagens" / "c1_a.jpg",
        "alt_header_tag": "NASDAQ: NVDA · VALORIZAÇÃO HISTÓRICA",
        "alt_hud_desc": "A EMPRESA MAIS PODEROSA DO PLANETA NA ERA DA IA",
        "alt_image_file": BASE_DIR / "producao" / "ep06" / "imagens" / "c1_d.jpg",
        "alt_split_time": 4.8,
        "is_vertical_portrait": False,
        "is_cta": False,
        "subtitles": [
            (0.0, 4.5, [("EM 2024, JENSEN HUANG", COLOR_WHITE)], [("ATINGIU O ", COLOR_WHITE), ("TOPO DO MUNDO!", COLOR_NVIDIA_GREEN)]),
            (4.5, 8.2, [("A NVIDIA VALIA ", COLOR_WHITE), ("TRÊS TRILHÕES", COLOR_GOLD)], [("DE DÓLARES EM WALL STREET!", COLOR_WHITE)]),
            (8.2, 99.0, [("E CONTROLA TODOS OS CHIPS", COLOR_WHITE)], [("DE ", COLOR_WHITE), ("IA DO PLANETA!", COLOR_NVIDIA_GREEN)])
        ],
        "sfx_events": [(4.8, "sub_boom")]
    },
    {
        "id": "s2_cingapura",
        "audio_file": "s2_cingapura.mp3",
        "badge": "A CONEXÃO DE CINGAPURA",
        "header_tag": "HUB LOGÍSTICO · CINGAPURA",
        "hud_desc": "TERMINAL DE CARGAS E TRANSIBILIDADE DE SUPERCHIPS",
        "image_file": BASE_DIR / "producao" / "ep06" / "imagens" / "c2_a.jpg",
        "alt_header_tag": "MEGASPEED INTERNATIONAL · ALICE HUANG",
        "alt_hud_desc": "A EXECUTIVA NO CENTRO DA ROTA SECRETA DE CHIPS",
        "alt_image_file": BASE_DIR / "producao" / "ep06" / "imagens" / "c2_c.jpg",
        "alt_split_time": 3.6,
        "is_vertical_portrait": False,
        "is_cta": False,
        "subtitles": [
            (0.0, 3.8, [("MAS NOS BASTIDORES DE CINGAPURA,", COLOR_WHITE)], [("UMA MULHER CHAMADA ", COLOR_WHITE), ("ALICE HUANG...", COLOR_GOLD)]),
            (3.8, 99.0, [("COMPROU BILHÕES EM SUPERCHIPS", COLOR_WHITE)], [("SOB ", COLOR_WHITE), ("SIGILO ABSOLUTO!", COLOR_CARMINE)])
        ],
        "sfx_events": [(3.6, "heartbeat")]
    },
    {
        "id": "s3_armadilha",
        "audio_file": "s3_armadilha.mp3",
        "badge": "A ARMADILHA DE MEL",
        "header_tag": "ENCONTRO SIGILOSO · TAIPEI",
        "hud_desc": "JANTAR RESERVADO DURANTE A FEIRA COMPUTEX",
        "image_file": BASE_DIR / "producao" / "ep06" / "imagens" / "c3_a.jpg",
        "alt_header_tag": "DUELO HISTÓRICO · JENSEN VS ALICE",
        "alt_hud_desc": "O GÊNIO DOS CHIPS VS A OPERADORA DE PEQUIM (MSS)",
        "alt_image_file": BASE_DIR / "producao" / "ep06" / "imagens" / "c3_b.jpg",
        "alt_split_time": 4.0,
        "is_vertical_portrait": False,
        "is_cta": False,
        "subtitles": [
            (0.0, 4.0, [("ELA OPERAVA PARA A", COLOR_WHITE)], [("INTELIGÊNCIA CHINESA...", COLOR_CARMINE)]),
            (4.0, 99.0, [("E TINHA UM CASO SECRETO COM O", COLOR_WHITE)], [("PRÓPRIO ", COLOR_WHITE), ("CHEFE DA NVIDIA!", COLOR_GOLD)])
        ],
        "sfx_events": [(4.0, "sub_boom_light")]
    },
    {
        "id": "s4_cerco",
        "audio_file": "s4_cerco.mp3",
        "badge": "O CERCO DO FBI",
        "header_tag": "CONTRAESPIONAGEM · FBI & DOJ",
        "hud_desc": "FOTOS DE VIGILÂNCIA E RASTREAMENTO DE CHIPS",
        "image_file": BASE_DIR / "producao" / "ep06" / "imagens" / "c4_b.jpg",
        "alt_header_tag": "THE NEW YORK TIMES · INVESTIGAÇÃO ESPECIAL",
        "alt_hud_desc": "A MANCHETE QUE EXPLODIU O ESCÂNDALO GLOBAL",
        "alt_image_file": BASE_DIR / "producao" / "ep06" / "imagens" / "c4_c.jpg",
        "alt_split_time": 3.8,
        "is_vertical_portrait": False,
        "is_cta": False,
        "subtitles": [
            (0.0, 3.8, [("QUANDO O FBI E O NY TIMES", COLOR_WHITE)], [("EXPLODIRAM O ESCÂNDALO,", COLOR_CARMINE)]),
            (3.8, 99.0, [("JENSEN HUANG FOI FORÇADO", COLOR_WHITE)], [("A ", COLOR_WHITE), ("CONFESSAR TUDO!", COLOR_GOLD)])
        ],
        "sfx_events": [(0.8, "camera"), (3.8, "paper_slide")]
    },
    {
        "id": "s5_queda",
        "audio_file": "s5_queda.mp3",
        "badge": "A RENÚNCIA DE 33 ANOS",
        "header_tag": "SANTA CLARA · 15 DE NOVEMBRO DE 2026",
        "hud_desc": "A RENÚNCIA HISTÓRICA DO FUNDADOR DA NVIDIA",
        "image_file": BASE_DIR / "producao" / "ep06" / "imagens" / "c5_a.jpg",
        "alt_header_tag": "NASDAQ: DERRETIMENTO HISTÓRICO",
        "alt_hud_desc": "PERDA DE US$ 200 BILHÕES EM APENAS 24 HORAS",
        "alt_image_file": BASE_DIR / "producao" / "ep06" / "imagens" / "c5_c.jpg",
        "alt_split_time": 4.6,
        "is_vertical_portrait": False,
        "is_cta": False,
        "subtitles": [
            (0.0, 4.5, [("A MAIOR LENDA DA IA CAIU", COLOR_WHITE)], [("APÓS ", COLOR_WHITE), ("33 ANOS NO COMANDO!", COLOR_GOLD)]),
            (4.5, 99.0, [("E A NVIDIA DERRETEU", COLOR_WHITE)], [("US$ 200 BILHÕES ", COLOR_CARMINE), ("EM HORAS!", COLOR_WHITE)])
        ],
        "sfx_events": [(4.6, "sub_boom")]
    },
    {
        "id": "s6_cta",
        "audio_file": "s6_cta.mp3",
        "badge": "DOCUMENTÁRIO COMPLETO",
        "header_tag": "CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL",
        "hud_desc": "ASSISTA AO DOCUMENTÁRIO COMPLETO (8 MINUTOS)",
        "image_file": BASE_DIR / "thumbnail_ep06_youtube.jpg",
        "is_vertical_portrait": False,
        "is_cta": True,
        "subtitles": [
            (0.0, 3.8, [("A HISTÓRIA COMPLETA DESTA ARMAÇÃO", COLOR_WHITE)], [("ESTÁ NO ", COLOR_WHITE), ("DOCUMENTÁRIO ABAIXO.", COLOR_GOLD)]),
            (3.8, 99.0, [("👇 TOQUE NO ", COLOR_WHITE), ("VÍDEO RELACIONADO", COLOR_NVIDIA_GREEN)], [("E ", COLOR_WHITE), ("INSCREVA-SE NO CANAL!", COLOR_CARMINE)])
        ],
        "sfx_events": [(1.0, "record_ping"), (4.0, "record_ping")]
    }
]

# ==============================================================================
# PIPELINE DE ÁUDIO
# ==============================================================================

def prepare_mixed_audio():
    print("🔊 [1/4] Montando trilha de áudio completa com voz, Epidemic SFX e Drone...")
    
    # Pré-carregar biblioteca SFX
    sfx_bank = {
        "sub_boom": load_sfx_pcm(SFX_DIR / "sfx_boom_low_hit_sub.mp3", max_duration=1.4, volume=0.22, fade_out=0.4),
        "sub_boom_light": load_sfx_pcm(SFX_DIR / "sfx_boom_low_hit_sub.mp3", max_duration=1.2, volume=0.18, fade_out=0.3),
        "whoosh": load_sfx_pcm(SFX_DIR / "sfx_whoosh_medium_transition.mp3", max_duration=0.45, volume=0.18, fade_out=0.15),
        "paper_slide": load_sfx_pcm(SFX_DIR / "sfx_paper_slide_handle_movement.mp3", max_duration=0.65, volume=0.22, fade_out=0.20),
        "camera": load_sfx_pcm(SFX_DIR / "sfx_camera_shutter_click.mp3", max_duration=0.50, volume=0.20, fade_out=0.15),
        "record_ping": load_sfx_pcm(SFX_DIR / "sfx_ui_alert_button_musical.mp3", max_duration=0.85, volume=0.22, fade_out=0.20),
        "heartbeat": load_sfx_pcm(SFX_DIR / "sfx_heartbeat_muffled_tension.mp3", max_duration=2.0, volume=0.24, fade_out=0.40),
    }
    for k in ["sub_boom", "sub_boom_light"]:
        if sfx_bank[k] is None:
            sfx_bank[k] = get_procedural_sub_hit() * (0.22 if k == "sub_boom" else 0.18)
            
    # Calcular duração total das cenas
    scene_durations = []
    total_samples = 0
    
    for sc in SCENES_DEF:
        a_path = AUDIO_DIR / sc["audio_file"]
        cmd = [FFMPEG, "-i", str(a_path)]
        res = subprocess.run(cmd, stderr=subprocess.PIPE, text=True)
        dur = 8.0
        for line in res.stderr.splitlines():
            if "Duration:" in line:
                dur_str = line.split("Duration:")[1].split(",")[0].strip()
                h, m, s = dur_str.split(":")
                dur = float(h)*3600 + float(m)*60 + float(s)
                break
        sc["duration"] = dur
        scene_durations.append(dur)
        total_samples += int(dur * SR)
        
    master_voice = np.zeros(total_samples, dtype=np.float32)
    master_sfx = np.zeros(total_samples, dtype=np.float32)
    
    cur_sample = 0
    for sc in SCENES_DEF:
        a_path = AUDIO_DIR / sc["audio_file"]
        cmd = [FFMPEG, "-i", str(a_path), "-f", "s16le", "-acodec", "pcm_s16le", "-ac", "1", "-ar", str(SR), "-"]
        proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        raw_pcm = proc.stdout.read()
        if raw_pcm:
            arr = np.frombuffer(raw_pcm, dtype=np.int16).astype(np.float32) / 32768.0
            dur_samples = int(sc["duration"] * SR)
            n_copy = min(len(arr), dur_samples)
            master_voice[cur_sample:cur_sample+n_copy] = arr[:n_copy]
            
        # Injetar SFX específicos
        for at_sec, sfx_key in sc.get("sfx_events", []):
            sfx_arr = sfx_bank.get(sfx_key)
            if sfx_arr is not None:
                idx = cur_sample + int(at_sec * SR)
                if idx < total_samples:
                    n = min(len(sfx_arr), total_samples - idx)
                    master_sfx[idx:idx+n] += sfx_arr[:n]
                    
        cur_sample += int(sc["duration"] * SR)
        
    total_dur_sec = total_samples / SR
    drone = generate_cinematic_tension_bed(total_dur_sec)
    
    # Mixagem final com locução prioritária (1.0)
    mixed = master_voice + master_sfx + drone
    mixed = np.clip(mixed, -0.98, 0.98)
    mixed_int16 = (mixed * 32767).astype(np.int16)
    
    mixed_wav = SHORTS_DIR / "mixed_short_audio.wav"
    with wave.open(str(mixed_wav), "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(mixed_int16.tobytes())
        
    print(f"✓ Áudio mixado com sucesso ({total_dur_sec:.2f}s) salvo em: {mixed_wav.name}")
    return mixed_wav, total_dur_sec

# ==============================================================================
# MOTOR GRÁFICO 9:16
# ==============================================================================

def create_hero_card(img_path, target_w=1020, target_h=980):
    """Cria o Hero Card central de alta resolução com borda Verde Nvidia e cantoneiras."""
    if not img_path.exists():
        card = Image.new("RGBA", (target_w, target_h), (11, 15, 20, 255))
        return card
        
    raw = Image.open(img_path).convert("RGB")
    raw = ImageOps.exif_transpose(raw)
    
    # Crop central focado preservando aspect ratio do card
    rw, rh = raw.size
    scale = max(target_w / rw, target_h / rh)
    nw, nh = int(rw * scale), int(rh * scale)
    res = raw.resize((nw, nh), Image.Resampling.LANCZOS)
    
    cx = (nw - target_w) // 2
    cy = int(nh * 0.05) if rh > rw else (nh - target_h) // 2
    cropped = res.crop((cx, cy, cx + target_w, cy + target_h))
    
    card = Image.new("RGBA", (target_w, target_h), (0, 0, 0, 0))
    card.paste(cropped, (0, 0))
    
    draw = ImageDraw.Draw(card)
    # Borda sutil Verde Nvidia
    draw.rectangle([0, 0, target_w - 1, target_h - 1], outline=(*COLOR_NVIDIA_GREEN, 220), width=3)
    
    # Cantoneiras táticas douradas
    arm = 45
    col = COLOR_GOLD
    draw.line([(0, 0), (arm, 0)], fill=col, width=4)
    draw.line([(0, 0), (0, arm)], fill=col, width=4)
    draw.line([(target_w - 1, 0), (target_w - 1 - arm, 0)], fill=col, width=4)
    draw.line([(target_w - 1, 0), (target_w - 1, arm)], fill=col, width=4)
    draw.line([(0, target_h - 1), (arm, target_h - 1)], fill=col, width=4)
    draw.line([(0, target_h - 1), (0, target_h - 1 - arm)], fill=col, width=4)
    draw.line([(target_w - 1, target_h - 1), (target_w - 1 - arm, target_h - 1)], fill=col, width=4)
    draw.line([(target_w - 1, target_h - 1), (target_w - 1, target_h - 1 - arm)], fill=col, width=4)
    
    return card

def draw_kinetic_subtitles(draw, lines, y_center):
    """Desenha legendas cinéticas em 2 linhas com contorno 360° ultra-nítido."""
    total_h = len(lines) * 62
    cur_y = y_center - (total_h // 2)
    
    for line in lines:
        dummy = Image.new("RGBA", (10, 10))
        d_dummy = ImageDraw.Draw(dummy)
        full_line_text = "".join(text for text, _ in line)
        bbox = d_dummy.textbbox((0, 0), full_line_text, font=font_subtitle)
        line_w = bbox[2] - bbox[0]
        
        start_x = (WIDTH - line_w) // 2
        cur_x = start_x
        
        for text, col in line:
            w_part = d_dummy.textbbox((0, 0), text, font=font_subtitle)[2]
            # Contorno 360 graus grosso (8px) para legibilidade absoluta
            for ox in range(-7, 8):
                for oy in range(-7, 8):
                    if ox != 0 or oy != 0:
                        draw.text((cur_x + ox, cur_y + oy), text, fill=(0, 0, 0), font=font_subtitle)
            # Texto colorido
            draw.text((cur_x, cur_y), text, fill=col, font=font_subtitle)
            cur_x += w_part
            
        cur_y += 62

# ==============================================================================
# RENDERIZADOR DE QUADROS (FRAME GENERATOR)
# ==============================================================================

def render_short_video_stream(total_dur_sec, raw_video_path):
    print("🎬 [2/4] Renderizando fluxo de vídeo vertical 9:16 (1080x1920 a 24fps)...")
    total_frames = int(total_dur_sec * FPS)
    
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
        str(raw_video_path)
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    # Pré-carregar hero cards em memória
    cards_cache = {}
    for sc in SCENES_DEF:
        cards_cache[sc["id"]] = create_hero_card(sc["image_file"])
        if "alt_image_file" in sc:
            cards_cache[sc["id"] + "_alt"] = create_hero_card(sc["alt_image_file"])
            
    cur_frame = 0
    for sc_idx, sc in enumerate(SCENES_DEF):
        sc_frames = int(sc["duration"] * FPS)
        has_alt = "alt_image_file" in sc
        split_frame = int(sc.get("alt_split_time", 999.0) * FPS) if has_alt else 999999
        
        card_main = cards_cache[sc["id"]]
        card_alt = cards_cache.get(sc["id"] + "_alt") if has_alt else None
        
        # Fundo desfocado dinâmico
        bg_raw = Image.open(sc["image_file"]).convert("RGB")
        bg_raw = ImageOps.exif_transpose(bg_raw)
        scale_bg = max(WIDTH / bg_raw.width, HEIGHT / bg_raw.height)
        nbw, nbh = int(bg_raw.width * scale_bg), int(bg_raw.height * scale_bg)
        bg_base = bg_raw.resize((nbw, nbh), Image.Resampling.LANCZOS)
        bg_base = bg_base.crop(((nbw - WIDTH)//2, (nbh - HEIGHT)//2, (nbw - WIDTH)//2 + WIDTH, (nbh - HEIGHT)//2 + HEIGHT))
        bg_base = bg_base.filter(ImageFilter.GaussianBlur(radius=35))
        bg_base = ImageEnhance.Brightness(bg_base).enhance(0.25)
        
        for f in range(sc_frames):
            t_sec = f / FPS
            is_second_half = (f >= split_frame)
            active_card = card_alt if is_second_half else card_main
            active_header = sc.get("alt_header_tag", sc["header_tag"]) if is_second_half else sc["header_tag"]
            active_hud = sc.get("alt_hud_desc", sc["hud_desc"]) if is_second_half else sc["hud_desc"]
            
            frame = bg_base.copy()
            draw = ImageDraw.Draw(frame)
            
            # 1. Marca d'água Códice Corporativo no Topo (y = 70 a 140)
            frame.paste(logo_img, (60, 70), logo_img)
            draw.text((135, 78), "CÓDICE CORPORATIVO", fill=COLOR_WHITE, font=font_wm_main)
            draw.text((135, 108), "DOSSIÊ DE INVESTIGAÇÃO · EP 06", fill=COLOR_NVIDIA_GREEN, font=font_wm_sub)
            
            # Badge do Ato / Capítulo no canto direito superior
            draw.rounded_rectangle([WIDTH - 420, 75, WIDTH - 60, 130], radius=8, fill=COLOR_BADGE_BG, outline=COLOR_NVIDIA_GREEN, width=2)
            draw.text((WIDTH - 240, 102), sc["badge"], fill=COLOR_NVIDIA_GREEN, font=font_badge, anchor="mm")
            
            # 2. Hero Card Central (y = 230 a 1210) com Ken Burns suave
            kb_scale = 1.0 + 0.03 * (f / sc_frames)
            target_w = 1020
            target_h = 980
            
            if kb_scale > 1.001:
                cur_w = int(target_w * kb_scale)
                cur_h = int(target_h * kb_scale)
                card_scaled = active_card.resize((cur_w, cur_h), Image.Resampling.BILINEAR)
                crop_x = (cur_w - target_w) // 2
                crop_y = (cur_h - target_h) // 2
                card_final = card_scaled.crop((crop_x, crop_y, crop_x + target_w, crop_y + target_h))
            else:
                card_final = active_card
                
            frame.paste(card_final, (30, 230), card_final)
            
            # 3. Telemetria e Lower Third do Card (y = 1225 a 1285)
            draw.text((60, 1230), active_header, fill=COLOR_AMBER, font=font_card_header)
            draw.text((60, 1256), active_hud, fill=COLOR_GOLD, font=font_card_hud)
            
            # 4. Legendas Cinéticas Dinâmicas (y = 1380 a 1580)
            active_lines = None
            for t_start, t_end, line1, line2 in sc["subtitles"]:
                if t_start <= t_sec < t_end:
                    active_lines = [line1, line2]
                    break
            if active_lines:
                draw_kinetic_subtitles(draw, active_lines, y_center=1460)
                
            # 5. Efeito visual para Cena de CTA (s6_cta)
            if sc.get("is_cta"):
                # Botão interativo de clique com animação de pulso
                pulse_y = int(6 * np.sin(2 * np.pi * 2.0 * t_sec))
                btn_y = 1680 + pulse_y
                draw.rounded_rectangle([80, btn_y, WIDTH - 80, btn_y + 90], radius=16, fill=(18, 28, 20, 245), outline=COLOR_NVIDIA_GREEN, width=3)
                draw.text((WIDTH // 2, btn_y + 30), "▶ ASSISTIR INVESTIGAÇÃO COMPLETA", fill=COLOR_GOLD, font=font_cta_btn, anchor="mm")
                draw.text((WIDTH // 2, btn_y + 64), "TOQUE NO VÍDEO RELACIONADO ABAIXO", fill=COLOR_WHITE, font=font_cta_sub, anchor="mm")
                
            proc.stdin.write(frame.tobytes())
            cur_frame += 1
            if cur_frame % 120 == 0:
                print(f"   [Render] {cur_frame}/{total_frames} quadros ({cur_frame/total_frames*100:.1f}%)...")
                
    proc.stdin.close()
    proc.wait()
    print("✓ Fluxo de vídeo 9:16 gerado com sucesso!")

# ==============================================================================
# MUXING E FINALIZAÇÃO DO MASTER
# ==============================================================================

def mux_final_short(raw_video_path, mixed_audio_path):
    print("🔄 [3/4] Muxando vídeo e áudio sem perdas...")
    
    out_master_ep = SHORTS_DIR / "Short_Ep06_A_Espia_Que_Derrubou_a_Nvidia_9x16.mp4"
    out_master_root = BASE_DIR / "Short_Ep06_A_Espia_Que_Derrubou_a_Nvidia_9x16.mp4"
    
    cmd = [
        FFMPEG, "-y",
        "-i", str(raw_video_path),
        "-i", str(mixed_audio_path),
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        str(out_master_ep)
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    import shutil
    shutil.copy2(out_master_ep, out_master_root)
    
    dur = 0
    cmd_info = [FFMPEG, "-i", str(out_master_ep)]
    res = subprocess.run(cmd_info, stderr=subprocess.PIPE, text=True)
    for line in res.stderr.splitlines():
        if "Duration:" in line:
            dur_str = line.split("Duration:")[1].split(",")[0].strip()
            h, m, s = dur_str.split(":")
            dur = float(h)*3600 + float(m)*60 + float(s)
            break
            
    size_mb = out_master_ep.stat().st_size / (1024 * 1024)
    print(f"\n🎉 SHORT MASTER FINALIZADO COM SUCESSO ABSOLUTO!")
    print(f" ▸ Arquivo na Raiz: {out_master_root}")
    print(f" ▸ Arquivo na Produção: {out_master_ep}")
    print(f" ▸ Duração Total: {dur:.2f} segundos ({int(dur)}s)")
    print(f" ▸ Tamanho: {size_mb:.2f} MB")
    print(f" ▸ Resolução: 1080x1920 (Vertical 9:16 - 24fps)")
    
    return out_master_ep

def main():
    print("=======================================================")
    print("🚀 MOTOR DE PRODUÇÃO DE SHORTS · CÓDICE CORPORATIVO")
    print("📌 Episódio 06: A Espiã que Derrubou a Nvidia (9:16)")
    print("=======================================================")
    
    mixed_audio, total_dur = prepare_mixed_audio()
    raw_video = SHORTS_DIR / "video_raw_9x16.mp4"
    render_short_video_stream(total_dur, raw_video)
    final_master = mux_final_short(raw_video, mixed_audio)
    
    print("\n✅ Esteira de renderização do Short finalizada com sucesso!")

if __name__ == "__main__":
    main()
