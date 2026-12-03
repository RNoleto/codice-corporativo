"""
Renderizador Audiovisual Vertical 9:16 (1080x1920 · 24fps) · Códice Corporativo
Short Oficial · Episódio 08: A Traição de 1991 (Sony vs. Nintendo · PlayStation)

Arquitetura Segura em 2 Etapas:
1. Renderiza fluxo de vídeo para video_raw_9x16.mp4 a 24fps.
2. Muxa com mixed_short_audio.wav usando -c:v copy -c:a aac -b:a 192k.
"""

import os
import sys
import subprocess
import wave
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
import imageio_ffmpeg

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

BASE_DIR = Path(__file__).resolve().parent.parent.parent
SHORTS_DIR = BASE_DIR / "producao" / "ep08" / "shorts"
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

COLOR_CARMINE = (220, 38, 38)
COLOR_GOLD = (255, 234, 0)
COLOR_AMBER = (252, 165, 165)
COLOR_WHITE = (248, 250, 252)
COLOR_GRAY = (148, 163, 184)
COLOR_DARK_BG = (10, 14, 22, 240)
COLOR_BADGE_BG = (18, 24, 34, 245)
COLOR_PS_BLUE = (0, 55, 145)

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

# Logo oficial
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
    pulse = 0.85 + 0.15 * np.sin(2 * np.pi * 1.1 * t)
    s1 = np.sin(2 * np.pi * 48.00 * t) * 0.45
    s2 = np.sin(2 * np.pi * 72.00 * t) * 0.30 * pulse
    s3 = np.sin(2 * np.pi * 96.00 * t) * 0.15
    s4 = np.sin(2 * np.pi * 144.00 * t) * 0.08 * (0.8 + 0.2 * np.sin(2 * np.pi * 0.2 * t))
    raw = (s1 + s2 + s3 + s4)
    saturated = np.tanh(raw * 1.2) * 0.13
    fi_n = int(1.2 * SR)
    saturated[:fi_n] *= np.linspace(0.0, 1.0, fi_n)
    fo_n = int(2.0 * SR)
    saturated[-fo_n:] *= np.linspace(1.0, 0.0, fo_n)
    return saturated.astype(np.float32)

# ==============================================================================
# ESTRUTURAÇÃO E METADADOS DAS CENAS DO SHORT EP 08
# ==============================================================================

SCENES_DEF = [
    {
        "id": "s1_gancho",
        "audio_file": "s1_gancho.mp3",
        "badge": "A MAIOR BURRICE DA HISTÓRIA",
        "header_tag": "CHICAGO · 2 DE JUNHO DE 1991",
        "hud_desc": "O DUELO ARQUETÍPICO: SONY VS NINTENDO",
        "image_file": BASE_DIR / "producao" / "ep08" / "imagens" / "c1_d.jpg",
        "is_vertical_portrait": False,
        "is_cta": False,
        "subtitles": [
            (0.0, 3.8, [("EM 2 DE JUNHO DE 1991,", COLOR_WHITE)], [("A NINTENDO COMETEU", COLOR_WHITE), (" A MAIOR BURRICE", COLOR_GOLD)]),
            (3.8, 6.2, [("DA HISTÓRIA DOS NEGÓCIOS:", COLOR_WHITE)], [("HUMILHOU A SONY", COLOR_CARMINE)]),
            (6.2, 99.0, [("DIANTE DO MUNDO INTEIRO!", COLOR_WHITE)], [("NA FEIRA CES DE CHICAGO", COLOR_GOLD)])
        ],
        "sfx_events": [(1.2, "sub_boom")]
    },
    {
        "id": "s2_traicao",
        "audio_file": "s2_traicao.mp3",
        "badge": "A TRAIÇÃO DE CHICAGO · 1991",
        "header_tag": "FEIRA CES · CHICAGO 1991",
        "hud_desc": "A QUEBRA DO CONTRATO SECRETO DO CD-ROM",
        "image_file": BASE_DIR / "producao" / "ep08" / "imagens" / "c2_g.jpg",
        "alt_header_tag": "PROTÓTIPO HISTÓRICO · 1991",
        "alt_hud_desc": "NINTENDO PLAYSTATION · O PROTÓTIPO CANCELADO",
        "alt_image_file": BASE_DIR / "producao" / "ep08" / "imagens" / "c1_e.jpg",
        "alt_split_time": 4.8,
        "is_vertical_portrait": False,
        "is_cta": False,
        "subtitles": [
            (0.0, 3.6, [("A SONY TINHA CRIADO", COLOR_WHITE)], [("O LEITOR DE CD DO ", COLOR_WHITE), ("SUPER NINTENDO.", COLOR_GOLD)]),
            (3.6, 6.6, [("MAS NA FEIRA CES DE CHICAGO,", COLOR_WHITE)], [("A NINTENDO SUBIU AO PALCO...", COLOR_WHITE)]),
            (6.6, 99.0, [("E ANUNCIOU UMA ALIANÇA", COLOR_WHITE)], [("COM A RIVAL PHILIPS!", COLOR_CARMINE)])
        ],
        "sfx_events": [(0.2, "paper_slide"), (6.8, "tension_rise")]
    },
    {
        "id": "s3_ordem",
        "audio_file": "s3_ordem.mp3",
        "badge": "A ORDEM DE GUERRA DA SONY",
        "header_tag": "SEDE DA SONY · TÓQUIO 1992",
        "hud_desc": "NORIO OHGA (CEO SONY) & KEN KUTARAGI",
        "image_file": BASE_DIR / "producao" / "ep08" / "acervo_bruto" / "norio_ohga_portrait.jpg",
        "alt_header_tag": "O PAI DO PLAYSTATION · TÓQUIO",
        "alt_hud_desc": "KEN KUTARAGI · O ENGENHEIRO REBELDE",
        "alt_image_file": BASE_DIR / "producao" / "ep08" / "acervo_bruto" / "ken_kutaragi_portrait.jpg",
        "alt_split_time": 4.6,
        "is_vertical_portrait": True,
        "is_cta": False,
        "subtitles": [
            (0.0, 3.4, [("NO CONSELHO DA SONY EM TÓQUIO,", COLOR_WHITE)], [("TODOS QUERIAM RECUAR.", COLOR_WHITE)]),
            (3.4, 6.4, [("MAS O CEO NORIO OHGA", COLOR_WHITE)], [("BATEU NA MESA E DEU A ORDEM:", COLOR_GOLD)]),
            (6.4, 99.0, [("'FAÇA O VIDEOGAME, KUTARAGI.", COLOR_GOLD)], [("DERROTE-OS!'", COLOR_CARMINE)])
        ],
        "sfx_events": [(3.6, "sub_boom_light"), (6.5, "sub_boom")]
    },
    {
        "id": "s4_vinganca",
        "audio_file": "s4_vinganca.mp3",
        "badge": "E3 1995 · O GOLPE DE US$ 299",
        "header_tag": "FEIRA E3 · LOS ANGELES 1995",
        "hud_desc": "STEVE RACE · O DISCURSO MAIS DEVASTADOR DA HISTÓRIA",
        "image_file": BASE_DIR / "producao" / "ep08" / "imagens" / "c4_g.jpg",
        "is_vertical_portrait": False,
        "is_cta": False,
        "subtitles": [
            (0.0, 3.6, [("4 ANOS DEPOIS, NA FEIRA E3,", COLOR_WHITE)], [("A SEGA ANUNCIOU US$ 399.", COLOR_WHITE)]),
            (3.6, 6.4, [("STEVE RACE SUBIU AO PALCO", COLOR_WHITE)], [("E DISSE APENAS UMA PALAVRA:", COLOR_GOLD)]),
            (6.4, 99.0, [("DUZENTOS E NOVENTA E NOVE!", COLOR_GOLD)], [("E DESTRUIU OS RIVAIS!", COLOR_CARMINE)])
        ],
        "sfx_events": [(0.1, "whoosh"), (6.5, "sub_boom")]
    },
    {
        "id": "s5_destruicao",
        "audio_file": "s5_destruicao.mp3",
        "badge": "102 MILHÕES DE CONSOLES",
        "header_tag": "RESULTADO FINAL DA GUERRA DOS 32/64-BITS",
        "hud_desc": "PLAYSTATION: 102 MILHÕES | NINTENDO 64: 32 MILHÕES",
        "image_file": BASE_DIR / "producao" / "ep08" / "imagens" / "c5_d.jpg",
        "alt_header_tag": "O IMPÉRIO BILIONÁRIO DA SONY",
        "alt_hud_desc": "PLAYSTATION 1 · O CONSOLE MAIS VENDIDO DA GERAÇÃO",
        "alt_image_file": BASE_DIR / "producao" / "ep08" / "imagens" / "c5_b.jpg",
        "alt_split_time": 4.5,
        "is_vertical_portrait": False,
        "is_cta": False,
        "subtitles": [
            (0.0, 3.8, [("O PLAYSTATION VENDEU MAIS DE", COLOR_WHITE)], [("100 MILHÕES DE CONSOLES!", COLOR_GOLD)]),
            (3.8, 6.2, [("AO TENTAR SABOTAR A SONY,", COLOR_WHITE)], [("QUIOTO GEROU...", COLOR_WHITE)]),
            (6.2, 99.0, [("SEU MAIOR CARRASCO!", COLOR_CARMINE)], [("A NINTENDO FOI HUMILHADA.", COLOR_GOLD)])
        ],
        "sfx_events": [(0.8, "record_ping"), (6.2, "sub_boom")]
    },
    {
        "id": "s6_cta",
        "audio_file": "s6_cta.mp3",
        "badge": "DOCUMENTÁRIO COMPLETO",
        "header_tag": "CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL",
        "hud_desc": "ASSISTA AO DOSSIÊ COMPLETO (8 MINUTOS)",
        "image_file": BASE_DIR / "thumbnail_ep08_youtube.jpg",
        "is_vertical_portrait": False,
        "is_cta": True,
        "subtitles": [
            (0.0, 3.6, [("A HISTÓRIA COMPLETA DESTA GUERRA", COLOR_WHITE)], [("ESTÁ NO ", COLOR_WHITE), ("DOCUMENTÁRIO ABAIXO.", COLOR_GOLD)]),
            (3.6, 99.0, [("👇 TOQUE NO ", COLOR_WHITE), ("VÍDEO RELACIONADO", COLOR_GOLD)], [("E ", COLOR_WHITE), ("INSCREVA-SE NO CANAL!", COLOR_CARMINE)])
        ],
        "sfx_events": [(3.8, "record_ping")]
    }
]

# ==============================================================================
# PIPELINE DE ÁUDIO
# ==============================================================================

def prepare_mixed_audio():
    print("🎧 [Áudio] Carregando locuções neurais em pt-BR-AntonioNeural (+12%)...")
    scene_durations = []
    voice_arrays = []
    
    for sdata in SCENES_DEF:
        mp3_p = AUDIO_DIR / sdata["audio_file"]
        cmd = [FFMPEG, "-i", str(mp3_p), "-f", "s16le", "-acodec", "pcm_s16le", "-ac", "1", "-ar", str(SR), "-"]
        proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        raw = proc.stdout.read()
        arr = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
        voice_arrays.append(arr)
        dur = len(arr) / SR
        scene_durations.append(dur)
        sdata["duration"] = dur
        print(f"  • {sdata['id']}: {dur:.2f}s ({len(arr)} amostras)")
        
    total_duration = sum(scene_durations)
    total_samples = int(total_duration * SR)
    print(f"⏱️ Duração total da narrativa: {total_duration:.2f}s ({total_samples} amostras)")
    
    voice_track = np.zeros(total_samples, dtype=np.float32)
    cur_idx = 0
    for idx, (sdata, arr) in enumerate(zip(SCENES_DEF, voice_arrays)):
        sdata["start_time"] = cur_idx / SR
        sdata["end_time"] = (cur_idx + len(arr)) / SR
        sdata["start_sample"] = cur_idx
        n_copy = min(len(arr), total_samples - cur_idx)
        voice_track[cur_idx:cur_idx + n_copy] = arr[:n_copy]
        cur_idx += len(arr)
        
    print("🔊 [Áudio] Carregando efeitos sonoros pontuais e calibrando volumes...")
    sfx_sub = load_sfx_pcm(SFX_DIR / "sfx_boom_low_hit_sub.mp3", max_duration=1.4, volume=0.22, fade_out=0.4)
    if sfx_sub is None: sfx_sub = get_procedural_sub_hit() * 0.22
    sfx_sub_light = sfx_sub * 0.75
    sfx_tension = load_sfx_pcm(SFX_DIR / "sfx_heartbeat_muffled_tension.mp3", max_duration=1.3, volume=0.20, fade_out=0.4)
    if sfx_tension is None: sfx_tension = sfx_sub * 0.8
    sfx_paper = load_sfx_pcm(SFX_DIR / "sfx_paper_slide_handle_movement.mp3", max_duration=0.65, volume=0.20, fade_out=0.2)
    if sfx_paper is None: sfx_paper = sfx_sub * 0.5
    sfx_ping = load_sfx_pcm(SFX_DIR / "sfx_ui_alert_button_musical.mp3", max_duration=0.85, volume=0.20, fade_out=0.25)
    if sfx_ping is None: sfx_ping = sfx_sub * 0.5
    sfx_whoosh = load_sfx_pcm(SFX_DIR / "sfx_whoosh_medium_transition.mp3", max_duration=0.45, volume=0.16, fade_out=0.15)
    if sfx_whoosh is None: sfx_whoosh = sfx_sub * 0.4
    
    sfx_map = {
        "sub_boom": sfx_sub,
        "sub_boom_light": sfx_sub_light,
        "tension_rise": sfx_tension,
        "paper_slide": sfx_paper,
        "record_ping": sfx_ping,
        "whoosh": sfx_whoosh
    }
    
    sfx_track = np.zeros(total_samples, dtype=np.float32)
    for sdata in SCENES_DEF:
        base_sample = sdata["start_sample"]
        for rel_t, sfx_key in sdata.get("sfx_events", []):
            s_arr = sfx_map[sfx_key]
            ins_idx = base_sample + int(rel_t * SR)
            if ins_idx < total_samples:
                n_cp = min(len(s_arr), total_samples - ins_idx)
                sfx_track[ins_idx:ins_idx + n_cp] += s_arr[:n_cp]
                
    print("🎵 [Áudio] Sintetizando trilha ambiente de suspense contínua...")
    drone_track = generate_cinematic_tension_bed(total_duration)
    
    final_mix = voice_track * 1.00 + sfx_track + drone_track
    peak_v = np.max(np.abs(final_mix))
    if peak_v > 0.95:
        final_mix = final_mix / peak_v * 0.95
    print(f"📊 [Áudio] Mixagem concluída. Pico máximo: {peak_v:.3f}")
    
    int16_final = (final_mix * 32767).astype(np.int16)
    out_wav = AUDIO_DIR / "mixed_short_audio.wav"
    with wave.open(str(out_wav), "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(int16_final.tobytes())
        
    print(f"✓ Arquivo WAV mestre de áudio salvo: {out_wav.name}")
    return out_wav, total_duration

# ==============================================================================
# ELEMENTOS VISUAIS E COMPOSIÇÃO 9:16 (1080x1920)
# ==============================================================================

def draw_top_watermark(canvas):
    canvas.paste(logo_img, (55, 60), logo_img)
    draw = ImageDraw.Draw(canvas)
    draw.text((130, 72), "CÓDICE CORPORATIVO", fill=COLOR_WHITE, font=font_wm_main)
    draw.text((130, 102), "DOSSIÊ INVESTIGATIVO · EPISÓDIO 08", fill=COLOR_AMBER, font=font_wm_sub)
    draw.line([(55, 136), (WIDTH - 55, 136)], fill=(*COLOR_CARMINE, 130), width=1)

def draw_chapter_badge(canvas, badge_text, anim_y=160):
    draw = ImageDraw.Draw(canvas)
    bbox = draw.textbbox((0, 0), badge_text, font=font_badge)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    pad_x, pad_y = 28, 12
    box_w = tw + pad_x * 2
    box_h = th + pad_y * 2
    box_x = (WIDTH - box_w) // 2
    box_y = int(anim_y)
    draw.rounded_rectangle([box_x + 3, box_y + 3, box_x + box_w + 3, box_y + box_h + 3], radius=8, fill=(0, 0, 0, 190))
    draw.rounded_rectangle([box_x, box_y, box_x + box_w, box_y + box_h], radius=8, fill=COLOR_BADGE_BG, outline=COLOR_CARMINE, width=2)
    draw.text((WIDTH // 2, box_y + box_h // 2), badge_text, fill=COLOR_GOLD, font=font_badge, anchor="mm")

def draw_corner_brackets(draw, x1, y1, x2, y2, arm_len=30, thickness=2, color=COLOR_GOLD):
    draw.line([(x1, y1), (x1 + arm_len, y1)], fill=color, width=thickness)
    draw.line([(x1, y1), (x1, y1 + arm_len)], fill=color, width=thickness)
    draw.line([(x2, y1), (x2 - arm_len, y1)], fill=color, width=thickness)
    draw.line([(x2, y1), (x2 - arm_len, y1 + arm_len)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1 + arm_len, y2)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1, y2 - arm_len)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2 - arm_len, y2)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2, y2 - arm_len)], fill=color, width=thickness)

def compose_hero_card(canvas, img_obj, header_text, hud_text, is_vertical=False, is_cta=False, kb_zoom=1.0):
    card_w = 1010
    card_x = (WIDTH - card_w) // 2
    card_y = 235
    card_h = 1080 if is_vertical else (1040 if is_cta else 920)
    draw = ImageDraw.Draw(canvas)
    
    draw.rounded_rectangle([card_x + 6, card_y + 6, card_x + card_w + 6, card_y + card_h + 6], radius=10, fill=(0, 0, 0, 220))
    draw.rounded_rectangle([card_x, card_y, card_x + card_w, card_y + card_h], radius=10, fill=(12, 16, 24, 255), outline=(*COLOR_CARMINE, 220), width=2)
    
    header_h = 44
    draw.rounded_rectangle([card_x + 2, card_y + 2, card_x + card_w - 2, card_y + header_h], radius=8, fill=(20, 26, 38, 255))
    draw.text((WIDTH // 2, card_y + header_h // 2), header_text, fill=COLOR_AMBER, font=font_card_header, anchor="mm")
    draw.line([(card_x, card_y + header_h), (card_x + card_w, card_y + header_h)], fill=(*COLOR_CARMINE, 160), width=1)
    
    hud_h = 52
    hud_y = card_y + card_h - hud_h
    draw.rounded_rectangle([card_x + 2, hud_y, card_x + card_w - 2, card_y + card_h - 2], radius=8, fill=(16, 22, 32, 255))
    draw.text((WIDTH // 2, hud_y + hud_h // 2), hud_text, fill=COLOR_GOLD, font=font_card_hud, anchor="mm")
    draw.line([(card_x, hud_y), (card_x + card_w, hud_y)], fill=(*COLOR_CARMINE, 160), width=1)
    
    stage_x = card_x + 4
    stage_y = card_y + header_h + 2
    stage_w = card_w - 8
    stage_h = card_h - header_h - hud_h - 4
    
    target_scale = max(stage_w / img_obj.width, stage_h / img_obj.height) * kb_zoom
    new_w = int(img_obj.width * target_scale)
    new_h = int(img_obj.height * target_scale)
    img_resized = img_obj.resize((new_w, new_h), Image.Resampling.BILINEAR)
    
    if is_vertical:
        crop_x = (new_w - stage_w) // 2
        crop_y = int((new_h - stage_h) * 0.15)
        crop_y = max(0, min(crop_y, new_h - stage_h))
    else:
        crop_x = (new_w - stage_w) // 2
        crop_y = (new_h - stage_h) // 2
        
    img_cropped = img_resized.crop((crop_x, crop_y, crop_x + stage_w, crop_y + stage_h))
    canvas.paste(img_cropped, (stage_x, stage_y))
    draw_corner_brackets(draw, stage_x + 12, stage_y + 12, stage_x + stage_w - 12, stage_y + stage_h - 12, arm_len=30, thickness=2, color=COLOR_GOLD)
    return card_y + card_h

def draw_kinetic_subtitles(canvas, subtitle_data, anim_t=0.0):
    if not subtitle_data:
        return
    line1_tokens, line2_tokens = subtitle_data
    draw = ImageDraw.Draw(canvas)
    
    def render_tokens(tokens, base_y):
        if not tokens:
            return
        total_w = 0
        token_widths = []
        for text, _ in tokens:
            bbox = draw.textbbox((0, 0), text, font=font_subtitle)
            w = bbox[2] - bbox[0]
            token_widths.append(w)
            total_w += w
            
        cur_x = (WIDTH - total_w) // 2
        outline_color = (0, 0, 0)
        thickness = 5
        
        for (text, fill_color), w in zip(tokens, token_widths):
            for ox in range(-thickness, thickness + 1):
                for oy in range(-thickness, thickness + 1):
                    if ox * ox + oy * oy <= thickness * thickness:
                        draw.text((cur_x + ox, base_y + oy), text, fill=outline_color, font=font_subtitle)
            draw.text((cur_x + 3, base_y + 4), text, fill=(0, 0, 0, 200), font=font_subtitle)
            draw.text((cur_x, base_y), text, fill=fill_color, font=font_subtitle)
            cur_x += w

    sub_y1 = 1435
    sub_y2 = 1515
    render_tokens(line1_tokens, sub_y1)
    render_tokens(line2_tokens, sub_y2)

def draw_bottom_cta_panel(canvas, is_cta=False, anim_bounce=0):
    draw = ImageDraw.Draw(canvas)
    panel_y = 1640
    panel_h = 220
    
    draw.rounded_rectangle([45, panel_y, WIDTH - 45, panel_y + panel_h], radius=16, fill=(14, 18, 28, 245), outline=COLOR_CARMINE, width=2)
    btn_y = panel_y + 30 + anim_bounce
    btn_h = 75
    btn_w = 900
    btn_x = (WIDTH - btn_w) // 2
    
    draw.rounded_rectangle([btn_x + 4, btn_y + 4, btn_x + btn_w + 4, btn_y + btn_h + 4], radius=12, fill=(0, 0, 0, 200))
    btn_fill = COLOR_CARMINE if is_cta else COLOR_BADGE_BG
    btn_border = COLOR_GOLD if is_cta else COLOR_CARMINE
    draw.rounded_rectangle([btn_x, btn_y, btn_x + btn_w, btn_y + btn_h], radius=12, fill=btn_fill, outline=btn_border, width=2)
    
    cta_title = "ASSISTA AO DOCUMENTÁRIO COMPLETO" if is_cta else "VÍDEO RELACIONADO VINCULADO ABAIXO"
    draw.text((WIDTH // 2, btn_y + btn_h // 2 - 2), f"▶  {cta_title}", fill=COLOR_WHITE, font=font_cta_btn, anchor="mm")
    
    sub_text = "Toque no link oficial do episódio para ver a investigação completa"
    draw.text((WIDTH // 2, panel_y + panel_h - 40), sub_text, fill=COLOR_GRAY, font=font_cta_sub, anchor="mm")

# ==============================================================================
# RENDERIZADOR PRINCIPAL DO SHORT EM 2 ETAPAS
# ==============================================================================

def render_short_video():
    print("=================================================================")
    print("🎬 RENDERIZANDO SHORT VERTICAL 9:16 · EPISÓDIO 08")
    print("📌 Sony vs. Nintendo: A Traição de 1991 (PlayStation)")
    print("=================================================================")
    
    mixed_wav, total_duration = prepare_mixed_audio()
    total_frames = int(total_duration * FPS)
    print(f"🎞️ Total de frames de vídeo a processar: {total_frames} frames a {FPS}fps")
    
    # Pré-carrega imagens
    print("🖼️ Pré-carregando imagens das cenas...")
    loaded_images = {}
    for sdata in SCENES_DEF:
        p = sdata["image_file"]
        if p.exists():
            loaded_images[str(p)] = Image.open(p).convert("RGB")
        else:
            loaded_images[str(p)] = Image.new("RGB", (1920, 1080), (16, 20, 30))
            
        if "alt_image_file" in sdata:
            alt_p = sdata["alt_image_file"]
            if alt_p.exists():
                loaded_images[str(alt_p)] = Image.open(alt_p).convert("RGB")
                
    raw_video_path = SHORTS_DIR / "video_raw_9x16.mp4"
    final_master_path = SHORTS_DIR / "Short_Ep08_Sony_vs_Nintendo_9x16.mp4"
    
    ffmpeg_video_cmd = [
        FFMPEG, "-y",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{WIDTH}x{HEIGHT}", "-r", str(FPS),
        "-i", "-",
        "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p",
        str(raw_video_path)
    ]
    
    print("\n⏳ [Etapa 1/2] Renderizando fluxo de vídeo puro (1080x1920)...")
    v_proc = subprocess.Popen(ffmpeg_video_cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    bytes_per_frame = WIDTH * HEIGHT * 3
    
    # Banner de fundo oficial para estética de estúdio
    bg_banner_path = BASE_DIR / "assets" / "identidade" / "00 - Banner Oficial 2560x1440 - Paleta Vermelho Carimbo.jpg"
    if bg_banner_path.exists():
        bg_banner = Image.open(bg_banner_path).convert("RGB")
        bg_banner = ImageOps.fit(bg_banner, (WIDTH, HEIGHT), method=Image.Resampling.BILINEAR)
        # Desfoca e escurece
        bg_banner = bg_banner.filter(ImageFilter.GaussianBlur(18))
        dark_dim = Image.new("RGBA", (WIDTH, HEIGHT), (6, 10, 16, 190))
        bg_banner_rgba = bg_banner.convert("RGBA")
        bg_banner_rgba.alpha_composite(dark_dim)
        bg_base = bg_banner_rgba.convert("RGB")
    else:
        bg_base = Image.new("RGB", (WIDTH, HEIGHT), (8, 12, 18))
        
    for frame_idx in range(total_frames):
        t = frame_idx / FPS
        
        current_scene = SCENES_DEF[-1]
        for sdata in SCENES_DEF:
            if sdata["start_time"] <= t < sdata["end_time"]:
                current_scene = sdata
                break
                
        rel_t = t - current_scene["start_time"]
        scene_dur = current_scene["duration"]
        progress = rel_t / max(0.001, scene_dur)
        
        # Ken Burns sutil (1.00x a 1.05x)
        kb_zoom = 1.00 + 0.05 * progress
        
        # Determina qual imagem usar na cena (com suporte a corte duplo)
        use_alt = False
        if "alt_split_time" in current_scene and rel_t >= current_scene["alt_split_time"]:
            use_alt = True
            
        if use_alt:
            active_img = loaded_images[str(current_scene["alt_image_file"])]
            active_header = current_scene.get("alt_header_tag", current_scene["header_tag"])
            active_hud = current_scene.get("alt_hud_desc", current_scene["hud_desc"])
        else:
            active_img = loaded_images[str(current_scene["image_file"])]
            active_header = current_scene["header_tag"]
            active_hud = current_scene["hud_desc"]
            
        # Monta o canvas do quadro
        canvas = bg_base.copy()
        
        # 1. Marca d'água oficial no topo
        draw_top_watermark(canvas)
        
        # 2. Badge Capitular
        draw_chapter_badge(canvas, current_scene["badge"], anim_y=160)
        
        # 3. Hero Card
        compose_hero_card(
            canvas,
            active_img,
            active_header,
            active_hud,
            is_vertical=current_scene.get("is_vertical_portrait", False),
            is_cta=current_scene.get("is_cta", False),
            kb_zoom=kb_zoom
        )
        
        # 4. Legendas Cinéticas
        active_sub = None
        for (sub_s, sub_e, l1, l2) in current_scene.get("subtitles", []):
            if sub_s <= rel_t < sub_e:
                active_sub = (l1, l2)
                break
        if active_sub:
            draw_kinetic_subtitles(canvas, active_sub)
            
        # 5. Painel Inferior de CTA com micro-bounce
        anim_bounce = int(3 * np.sin(2 * np.pi * 1.5 * t))
        draw_bottom_cta_panel(canvas, is_cta=current_scene.get("is_cta", False), anim_bounce=anim_bounce)
        
        # Envia quadro para FFmpeg
        v_proc.stdin.write(canvas.tobytes())
        
        if frame_idx % (FPS * 5) == 0:
            pct = int(frame_idx / total_frames * 100)
            print(f"   [Render Vídeo] {pct}% ({t:.1f}s / {total_duration:.1f}s)...", end="\r", flush=True)
            
    v_proc.stdin.close()
    v_proc.wait()
    print(f"\n✓ Vídeo raw renderizado com sucesso: {raw_video_path.name} ({raw_video_path.stat().st_size / (1024*1024):.2f} MB)")
    
    # Etapa 2: Mux de vídeo e áudio sem re-encode
    print("\n⏳ [Etapa 2/2] Muxando vídeo e áudio master com FFmpeg...")
    mux_cmd = [
        FFMPEG, "-y",
        "-i", str(raw_video_path),
        "-i", str(mixed_wav),
        "-c:v", "copy",
        "-c:a", "aac", "-b:a", "192k",
        "-shortest", str(final_master_path)
    ]
    subprocess.run(mux_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    
    # Salva também na raiz para conveniência
    master_root = BASE_DIR / "Short_Ep08_Sony_vs_Nintendo_9x16.mp4"
    if final_master_path.exists():
        import shutil
        shutil.copy2(str(final_master_path), str(master_root))
        
    print("\n=================================================================")
    print("🎉 SHORT VERTICAL 9:16 FINALIZADO COM SUCESSO!")
    print(f"📁 Arquivo Master: {final_master_path.name} ({final_master_path.stat().st_size / (1024*1024):.2f} MB)")
    print(f"📁 Cópia na Raiz: {master_root.name}")
    print("=================================================================")
    return final_master_path

if __name__ == "__main__":
    render_short_video()
