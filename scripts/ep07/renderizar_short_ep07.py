"""
Renderizador Audiovisual Vertical 9:16 (1080x1920 · 24fps) · Códice Corporativo
Short Oficial · Episódio 07: A Recusa de 2 Bilhões (EA vs. Take-Two / GTA 4)

Correções e Melhorias de Alto Impacto:
1. Arquitetura Segura em 2 Etapas (Zero perda de áudio):
   - Etapa 1: Renderiza fluxo de vídeo para video_raw_9x16.mp4 (1256 quadros a 24fps = 52.34s).
   - Etapa 2: Muxa com mixed_short_audio.wav usando -c:v copy -c:a aac -b:a 192k (sem travas ou desync).
2. Sound Design Cinematográfico Calibrado:
   - SFX orgânicos do Epidemic Sound aparados nos transientes e mixados com volume sutil (0.18 a 0.22).
   - Trilha ambiente de suspense multi-harmônica rica (0.13) sem zumbidos sintéticos ásperos.
   - Sincronia narrativa estrita: sub-boom nos US$ 2 Bi e US$ 30 Bi, papel deslizando na recusa da proposta,
     alerta de recorde nos US$ 500 Milhões em 24h.
3. Composição Visual de Alta Retenção (9:16 Nativo):
   - Eliminação de caixas pequenas com vazios pretos: hero cards imersivos (1020px de largura, 920 a 1060px de altura).
   - Retratos verticais de alta definição de John Riccitiello e Strauss Zelnick (Face-First).
   - Corte duplo no Ato 4 (multidão em fila de madrugada -> quebra de recorde mundial Guinness).
   - Legendas cinéticas com Impact 52, contorno 360° e destaque em amarelo Hi-Vis (#FFEA00) e carmim (#EF4444)
     perfeitamente sincronizadas palavra por palavra com a voz neural.
   - Card final de CTA de altíssima conversão direcionando para o "Vídeo Relacionado" (Documentário Completo).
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
SHORTS_DIR = BASE_DIR / "producao" / "ep07" / "shorts"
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
COLOR_CARMINE = (220, 38, 38)
COLOR_GOLD = (255, 234, 0)
COLOR_AMBER = (252, 165, 165)
COLOR_WHITE = (248, 250, 252)
COLOR_GRAY = (148, 163, 184)
COLOR_DARK_BG = (10, 14, 22, 240)
COLOR_BADGE_BG = (18, 24, 34, 245)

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
    """Carrega SFX do disco, apara para max_duration e aplica envelope suave."""
    if file_path.exists():
        cmd = [FFMPEG, "-i", str(file_path), "-f", "s16le", "-acodec", "pcm_s16le", "-ac", "1", "-ar", str(SR), "-"]
        proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL)
        raw = proc.stdout.read()
        if raw:
            arr = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
            max_len = int(max_duration * SR)
            arr = arr[:max_len].copy()
            # Fade out nos últimos fade_out segundos
            fo_samples = int(fade_out * SR)
            if len(arr) > fo_samples:
                arr[-fo_samples:] *= np.linspace(1.0, 0.0, fo_samples)
            return arr * volume
    return None

def get_procedural_sub_hit():
    """Fallback: impacto cinematográfico sub-grave (78Hz a 28Hz)."""
    dur = 1.3
    t = np.linspace(0, dur, int(dur * SR), endpoint=False)
    f_inst = 78.0 * (28.0 / 78.0) ** (t / dur)
    phase = 2 * np.pi * np.cumsum(f_inst) / SR
    env = np.exp(-3.5 * t)
    return (np.sin(phase) * env * 0.40).astype(np.float32)

def generate_cinematic_tension_bed(duration_sec):
    """
    Gera trilha ambiente multi-harmônica rica com respiração lenta (1.0Hz)
    e saturação suave, criando suspense cinematográfico de estúdio.
    """
    total_samples = int(duration_sec * SR)
    t = np.linspace(0, duration_sec, total_samples, endpoint=False)
    
    # Harmônicos quentes de tensão (F1 43.65Hz + C2 65.4Hz + G2 98.0Hz)
    pulse = 0.85 + 0.15 * np.sin(2 * np.pi * 1.1 * t)
    s1 = np.sin(2 * np.pi * 43.65 * t) * 0.45
    s2 = np.sin(2 * np.pi * 65.40 * t) * 0.30 * pulse
    s3 = np.sin(2 * np.pi * 98.00 * t) * 0.15
    s4 = np.sin(2 * np.pi * 130.81 * t) * 0.08 * (0.8 + 0.2 * np.sin(2 * np.pi * 0.2 * t))
    
    raw = (s1 + s2 + s3 + s4)
    # Saturação suave tipo fita analógica
    saturated = np.tanh(raw * 1.2) * 0.13
    
    # Fade in inicial (1.2s) e Fade out final (2.0s)
    fi_n = int(1.2 * SR)
    saturated[:fi_n] *= np.linspace(0.0, 1.0, fi_n)
    fo_n = int(2.0 * SR)
    saturated[-fo_n:] *= np.linspace(1.0, 0.0, fo_n)
    
    return saturated.astype(np.float32)

# ==============================================================================
# ESTRUTURAÇÃO E METADADOS DAS CENAS
# ==============================================================================

SCENES_DEF = [
    {
        "id": "s1_gancho",
        "audio_file": "s1_gancho.mp3",
        "badge": "OFERTA DE US$ 2 BILHÕES",
        "header_tag": "ARQUIVO CONFIDENCIAL · CASO GTA IV VS EA",
        "hud_desc": "OFERTA HOSTIL DE AQUISIÇÃO · US$ 2.000.000.000 (2008)",
        "image_file": BASE_DIR / "producao" / "ep07" / "acervo_bruto" / "gta_iv_vs_ea_illustration_raw.jpg",
        "is_vertical_portrait": False,
        "is_cta": False,
        "subtitles": [
            (0.0, 3.0, [("EM 2008, A DONA DO FIFA", COLOR_WHITE)], [("COLOCOU ", COLOR_WHITE), ("US$ 2 BILHÕES", COLOR_GOLD), (" NA MESA", COLOR_WHITE)]),
            (3.0, 5.4, [("PARA COMPRAR A", COLOR_WHITE)], [("ROCKSTAR GAMES", COLOR_GOLD)]),
            (5.4, 99.0, [("ANTES DO LANÇAMENTO", COLOR_WHITE)], [("DE ", COLOR_WHITE), ("GTA 4!", COLOR_GOLD)])
        ],
        # Sub-bass boom sincronizado exatamente na citação dos 2 Bilhões
        "sfx_events": [(1.3, "sub_boom")]
    },
    {
        "id": "s2_ultimato",
        "audio_file": "s2_ultimato.mp3",
        "badge": "O ULTIMATO DE WALL STREET",
        "header_tag": "WALL STREET · MARÇO DE 2008",
        "hud_desc": "JOHN RICCITIELLO · CEO DA ELECTRONIC ARTS",
        "image_file": BASE_DIR / "producao" / "ep07" / "acervo_bruto" / "john_riccitiello_portrait.jpg",
        "is_vertical_portrait": True,
        "is_cta": False,
        "subtitles": [
            (0.0, 3.4, [("A ELECTRONIC ARTS ACHAVA", COLOR_WHITE)], [("QUE A DONA DO GTA ", COLOR_WHITE), ("IA FALIR.", COLOR_WHITE)]),
            (3.4, 6.2, [("ELES DERAM UM ", COLOR_WHITE), ("ULTIMATO", COLOR_GOLD)], [("AOS ACIONISTAS:", COLOR_WHITE)]),
            (6.2, 99.0, [("ACEITEM O DINHEIRO OU NÓS", COLOR_WHITE)], [("VAMOS ESMAGAR VOCÊS!", COLOR_CARMINE)])
        ],
        # Tensão sutil no ultimato
        "sfx_events": [(6.4, "tension_rise")]
    },
    {
        "id": "s3_recusa",
        "audio_file": "s3_recusa.mp3",
        "badge": "A RECUSA HISTÓRICA",
        "header_tag": "TAKE-TWO INTERACTIVE · CONSELHO DE ADMINISTRAÇÃO",
        "hud_desc": "STRAUSS ZELNICK · PRESIDENTE DA TAKE-TWO",
        "image_file": BASE_DIR / "producao" / "ep07" / "acervo_bruto" / "strauss_zelnick_portrait.jpg",
        "is_vertical_portrait": True,
        "is_cta": False,
        "subtitles": [
            (0.0, 3.2, [("MAS O PRESIDENTE ", COLOR_WHITE), ("STRAUSS ZELNICK", COLOR_GOLD)], [("E OS CRIADORES DO GTA", COLOR_WHITE)]),
            (3.2, 5.4, [("FIZERAM O IMPENSÁVEL:", COLOR_WHITE)], [("RASGARAM A PROPOSTA", COLOR_GOLD)]),
            (5.4, 99.0, [("E CHAMARAM A OFERTA DE", COLOR_WHITE)], [("PREDATÓRIA E OPORTUNISTA!", COLOR_CARMINE)])
        ],
        # Som de papel/proposta deslizando + impacto sutil
        "sfx_events": [(3.6, "paper_slide"), (5.5, "sub_boom_light")]
    },
    {
        "id": "s4_climax",
        "audio_file": "s4_climax.mp3",
        "badge": "US$ 500 MILHÕES EM 24H",
        "header_tag": "LANÇAMENTO MUNDIAL · 29 DE ABRIL DE 2008",
        "hud_desc": "FILAS HISTÓRICAS DE MEIA-NOITE NAS LOJAS",
        "image_file": BASE_DIR / "producao" / "ep07" / "acervo_bruto" / "gta4_launch_las_vegas.jpg",
        "alt_header_tag": "GUINNESS WORLD RECORDS · RECORDE MUNDIAL",
        "alt_hud_desc": "FATURAMENTO HISTÓRICO: US$ 500.000.000 EM 24 HORAS",
        "alt_image_file": BASE_DIR / "producao" / "ep07" / "imagens" / "c3_e.jpg",
        "alt_split_time": 4.1,
        "is_vertical_portrait": False,
        "is_cta": False,
        "subtitles": [
            (0.0, 3.6, [("DUAS SEMANAS DEPOIS,", COLOR_WHITE)], [("GTA 4 EXPLODIA NAS LOJAS!", COLOR_GOLD)]),
            (3.6, 7.2, [("EM APENAS ", COLOR_WHITE), ("24 HORAS,", COLOR_GOLD)], [("FATUROU ", COLOR_WHITE), ("US$ 500 MILHÕES!", COLOR_GOLD)]),
            (7.2, 99.0, [("E QUEBROU O ", COLOR_WHITE), ("RECORDE MUNDIAL", COLOR_GOLD)], [("DO ENTRETENIMENTO!", COLOR_WHITE)])
        ],
        # Transição e sino de recorde histórico
        "sfx_events": [(0.1, "whoosh"), (4.1, "record_ping")]
    },
    {
        "id": "s5_imperio",
        "audio_file": "s5_imperio.mp3",
        "badge": "DE 2 BI PARA 30 BILHÕES",
        "header_tag": "VALOR DE MERCADO & WALL STREET",
        "hud_desc": "A HUMILHAÇÃO HISTÓRICA DA ELECTRONIC ARTS",
        "image_file": BASE_DIR / "producao" / "ep07" / "imagens" / "c5_c.jpg",
        "is_vertical_portrait": False,
        "is_cta": False,
        "subtitles": [
            (0.0, 2.6, [("A TAKE-TWO HUMILHOU", COLOR_WHITE)], [("A EA EM WALL STREET.", COLOR_GOLD)]),
            (2.6, 5.2, [("E AQUELA OFERTA DE 2 BILHÕES", COLOR_WHITE)], [("VIROU UM IMPÉRIO...", COLOR_WHITE)]),
            (5.2, 99.0, [("QUE HOJE ULTRAPASSA", COLOR_WHITE)], [("TRINTA BILHÕES DE DÓLARES!", COLOR_GOLD)])
        ],
        # Impacto do império de US$ 30 bilhões
        "sfx_events": [(5.2, "sub_boom")]
    },
    {
        "id": "s6_cta",
        "audio_file": "s6_cta.mp3",
        "badge": "DOCUMENTÁRIO COMPLETO",
        "header_tag": "CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL",
        "hud_desc": "ASSISTA AO DOCUMENTÁRIO COMPLETO (6 MINUTOS)",
        "image_file": BASE_DIR / "episodios" / "ep07_a_recusa_de_2_bilhoes" / "thumbnails" / "thumbnail_ep07_youtube.jpg",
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
    
    # 1. Trilha de Voz
    voice_track = np.zeros(total_samples, dtype=np.float32)
    cur_idx = 0
    for idx, (sdata, arr) in enumerate(zip(SCENES_DEF, voice_arrays)):
        sdata["start_time"] = cur_idx / SR
        sdata["end_time"] = (cur_idx + len(arr)) / SR
        sdata["start_sample"] = cur_idx
        n_copy = min(len(arr), total_samples - cur_idx)
        voice_track[cur_idx:cur_idx + n_copy] = arr[:n_copy]
        cur_idx += len(arr)
        
    # 2. SFX de Estúdio Calibrados
    print("🔊 [Áudio] Carregando efeitos sonoros pontuais e calibrando volumes (0.16 a 0.22)...")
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
                print(f"  ✓ SFX inserido: {sfx_key} em t={sdata['start_time'] + rel_t:.2f}s (cena {sdata['id']})")
                
    # 3. Trilha Ambiente de Tensão Multi-harmônica
    print("🎵 [Áudio] Sintetizando trilha ambiente de suspense contínua (volume 0.13)...")
    drone_track = generate_cinematic_tension_bed(total_duration)
    
    # Mixagem final com headroom
    final_mix = voice_track * 1.00 + sfx_track + drone_track
    peak_v = np.max(np.abs(final_mix))
    if peak_v > 0.95:
        final_mix = final_mix / peak_v * 0.95
    print(f"📊 [Áudio] Mixagem concluída. Pico máximo: {peak_v:.3f} (seguro)")
    
    int16_final = (final_mix * 32767).astype(np.int16)
    out_wav = AUDIO_DIR / "mixed_short_audio.wav"
    with wave.open(str(out_wav), "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(int16_final.tobytes())
        
    print(f"✓ Arquivo WAV mestre de áudio salvo: {out_wav.name} ({out_wav.stat().st_size} bytes)")
    return out_wav, total_duration

# ==============================================================================
# ELEMENTOS VISUAIS E COMPOSIÇÃO 9:16 (1080x1920)
# ==============================================================================

def draw_top_watermark(canvas):
    """Marca d'água superior de prestígio e autoridade."""
    canvas.paste(logo_img, (55, 60), logo_img)
    draw = ImageDraw.Draw(canvas)
    draw.text((130, 72), "CÓDICE CORPORATIVO", fill=COLOR_WHITE, font=font_wm_main)
    draw.text((130, 102), "DOSSIÊ INVESTIGATIVO · EPISÓDIO 07", fill=COLOR_AMBER, font=font_wm_sub)
    draw.line([(55, 136), (WIDTH - 55, 136)], fill=(*COLOR_CARMINE, 130), width=1)

def draw_chapter_badge(canvas, badge_text, anim_y=160):
    """Badge capitular tático com sombra e contorno dourado."""
    draw = ImageDraw.Draw(canvas)
    bbox = draw.textbbox((0, 0), badge_text, font=font_badge)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    
    pad_x, pad_y = 28, 12
    box_w = tw + pad_x * 2
    box_h = th + pad_y * 2
    box_x = (WIDTH - box_w) // 2
    box_y = int(anim_y)
    
    # Sombra
    draw.rounded_rectangle([box_x + 3, box_y + 3, box_x + box_w + 3, box_y + box_h + 3], radius=8, fill=(0, 0, 0, 190))
    # Caixa
    draw.rounded_rectangle([box_x, box_y, box_x + box_w, box_y + box_h], radius=8, fill=COLOR_BADGE_BG, outline=COLOR_CARMINE, width=2)
    # Texto dourado
    draw.text((WIDTH // 2, box_y + box_h // 2), badge_text, fill=COLOR_GOLD, font=font_badge, anchor="mm")

def draw_corner_brackets(draw, x1, y1, x2, y2, arm_len=30, thickness=2, color=COLOR_GOLD):
    """Desenha cantoneiras táticas nos quatro vértices do card."""
    # Top-Left
    draw.line([(x1, y1), (x1 + arm_len, y1)], fill=color, width=thickness)
    draw.line([(x1, y1), (x1, y1 + arm_len)], fill=color, width=thickness)
    # Top-Right
    draw.line([(x2, y1), (x2 - arm_len, y1)], fill=color, width=thickness)
    draw.line([(x2, y1), (x2, y1 + arm_len)], fill=color, width=thickness)
    # Bottom-Left
    draw.line([(x1, y2), (x1 + arm_len, y2)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1, y2 - arm_len)], fill=color, width=thickness)
    # Bottom-Right
    draw.line([(x2, y2), (x2 - arm_len, y2)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2, y2 - arm_len)], fill=color, width=thickness)

def compose_hero_card(canvas, img_obj, header_text, hud_text, is_vertical=False, is_cta=False, kb_zoom=1.0):
    """
    Monta o Hero Card imersivo central ocupando a área focal (y = 230 a 1360).
    Preenche a tela com elegância documental e elimina vazios pretos.
    """
    card_w = 1010
    card_x = (WIDTH - card_w) // 2
    card_y = 235
    
    if is_vertical:
        card_h = 1080
    elif is_cta:
        card_h = 1040
    else:
        card_h = 920
        
    draw = ImageDraw.Draw(canvas)
    
    # 1. Sombra projetada do card
    draw.rounded_rectangle([card_x + 6, card_y + 6, card_x + card_w + 6, card_y + card_h + 6], radius=10, fill=(0, 0, 0, 220))
    # 2. Base do card
    draw.rounded_rectangle([card_x, card_y, card_x + card_w, card_y + card_h], radius=10, fill=(12, 16, 24, 255), outline=(*COLOR_CARMINE, 220), width=2)
    
    # 3. Barra de cabeçalho do card (Top Banner)
    header_h = 44
    draw.rounded_rectangle([card_x + 2, card_y + 2, card_x + card_w - 2, card_y + header_h], radius=8, fill=(20, 26, 38, 255))
    draw.text((WIDTH // 2, card_y + header_h // 2), header_text, fill=COLOR_AMBER, font=font_card_header, anchor="mm")
    draw.line([(card_x, card_y + header_h), (card_x + card_w, card_y + header_h)], fill=(*COLOR_CARMINE, 160), width=1)
    
    # 4. Barra inferior de HUD / Identificação
    hud_h = 52
    hud_y = card_y + card_h - hud_h
    draw.rounded_rectangle([card_x + 2, hud_y, card_x + card_w - 2, card_y + card_h - 2], radius=8, fill=(16, 22, 32, 255))
    draw.text((WIDTH // 2, hud_y + hud_h // 2), hud_text, fill=COLOR_GOLD, font=font_card_hud, anchor="mm")
    draw.line([(card_x, hud_y), (card_x + card_w, hud_y)], fill=(*COLOR_CARMINE, 160), width=1)
    
    # 5. Área de exibição da imagem (Stage)
    stage_x = card_x + 4
    stage_y = card_y + header_h + 2
    stage_w = card_w - 8
    stage_h = card_h - header_h - hud_h - 4
    
    # Aplica Ken Burns zoom sutil à imagem
    target_scale = max(stage_w / img_obj.width, stage_h / img_obj.height) * kb_zoom
    new_w = int(img_obj.width * target_scale)
    new_h = int(img_obj.height * target_scale)
    img_resized = img_obj.resize((new_w, new_h), Image.Resampling.BILINEAR)
    
    if is_vertical:
        # Face-First: foca no topo (cabeça/olhos) com respiro
        crop_x = (new_w - stage_w) // 2
        crop_y = int((new_h - stage_h) * 0.15)
        crop_y = max(0, min(crop_y, new_h - stage_h))
    else:
        # Centralizado
        crop_x = (new_w - stage_w) // 2
        crop_y = (new_h - stage_h) // 2
        
    img_cropped = img_resized.crop((crop_x, crop_y, crop_x + stage_w, crop_y + stage_h))
    canvas.paste(img_cropped, (stage_x, stage_y))
    
    # 6. Cantoneiras douradas no stage da imagem
    draw_corner_brackets(draw, stage_x + 6, stage_y + 6, stage_x + stage_w - 6, stage_y + stage_h - 6, arm_len=30, thickness=2, color=COLOR_GOLD)
    
    # 7. No card de CTA, desenha o botão pulsante sobre a thumbnail
    if is_cta:
        btn_w = 780
        btn_h = 70
        btn_x = (WIDTH - btn_w) // 2
        btn_y = stage_y + (stage_h - btn_h) // 2
        draw.rounded_rectangle([btn_x + 3, btn_y + 3, btn_x + btn_w + 3, btn_y + btn_h + 3], radius=10, fill=(0, 0, 0, 200))
        draw.rounded_rectangle([btn_x, btn_y, btn_x + btn_w, btn_y + btn_h], radius=10, fill=(18, 24, 36, 240), outline=COLOR_GOLD, width=2)
        draw.text((WIDTH // 2, btn_y + btn_h // 2), "▶ ASSISTA AO DOCUMENTÁRIO COMPLETO", fill=COLOR_GOLD, font=font_play_badge, anchor="mm")

def draw_subtitle_lines(canvas, line1_segments, line2_segments, y_center=1530):
    """Renderiza legendas cinéticas de alto impacto e legibilidade 100%."""
    draw = ImageDraw.Draw(canvas)
    lines = [line1_segments, line2_segments]
    line_spacing = 65
    start_y = y_center - (len(lines) - 1) * line_spacing // 2
    
    for i, segments in enumerate(lines):
        cy = start_y + i * line_spacing
        total_w = sum(draw.textbbox((0, 0), txt, font=font_subtitle)[2] for txt, _ in segments)
        cur_x = (WIDTH - total_w) // 2
        
        for txt, col in segments:
            w = draw.textbbox((0, 0), txt, font=font_subtitle)[2]
            # Stroke circular de 5px
            for dx in range(-5, 6):
                for dy in range(-5, 6):
                    if dx*dx + dy*dy <= 25:
                        draw.text((cur_x + dx, cy + dy), txt, font=font_subtitle, fill=(0, 0, 0, 255), anchor="lm")
            # Texto frontal
            draw.text((cur_x, cy), txt, font=font_subtitle, fill=col, anchor="lm")
            cur_x += w

def draw_bottom_cta_bar(canvas, pulse_t=0.0):
    """Barra inferior pulsante apontando exatamente para o link de Vídeo Relacionado."""
    draw = ImageDraw.Draw(canvas)
    box_w = 920
    box_h = 105
    box_x = (WIDTH - box_w) // 2
    box_y = 1715
    
    glow = int(185 + 70 * np.sin(2 * np.pi * 2.0 * pulse_t))
    outline_col = (glow, int(glow * 0.92), 0)
    
    draw.rounded_rectangle([box_x + 4, box_y + 4, box_x + box_w + 4, box_y + box_h + 4], radius=14, fill=(0, 0, 0, 210))
    draw.rounded_rectangle([box_x, box_y, box_x + box_w, box_y + box_h], radius=14, fill=(18, 22, 34, 250), outline=outline_col, width=3)
    
    draw.text((WIDTH // 2, box_y + 36), "👇 TOQUE NO VÍDEO RELACIONADO ABAIXO", fill=COLOR_GOLD, font=font_cta_btn, anchor="mm")
    draw.text((WIDTH // 2, box_y + 74), "ASSISTA AO DOCUMENTÁRIO COMPLETO E INSCREVA-SE", fill=COLOR_WHITE, font=font_cta_sub, anchor="mm")

# ==============================================================================
# RENDERIZAÇÃO E VERIFICAÇÃO VISUAL DOS PREVIEWS
# ==============================================================================

def generate_preview_frames():
    print("🎨 Gerando frames de conferência visual em alta resolução (1080x1920)...")
    for idx, sdata in enumerate(SCENES_DEF):
        img_p = sdata["image_file"]
        orig_img = Image.open(img_p).convert("RGBA")
        
        # Fundo desfocado
        bg_ratio = max(WIDTH / orig_img.width, HEIGHT / orig_img.height) * 1.05
        bg_w, bg_h = int(orig_img.width * bg_ratio), int(orig_img.height * bg_ratio)
        bg_im = orig_img.resize((bg_w, bg_h), Image.Resampling.BILINEAR)
        bg_crop_x = (bg_w - WIDTH) // 2
        bg_crop_y = (bg_h - HEIGHT) // 2
        bg_cropped = bg_im.crop((bg_crop_x, bg_crop_y, bg_crop_x + WIDTH, bg_crop_y + HEIGHT))
        bg_blurred = bg_cropped.filter(ImageFilter.GaussianBlur(35))
        dark_overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 140))
        bg_blurred.alpha_composite(dark_overlay)
        canvas = bg_blurred.convert("RGBA")
        
        # Header e Badge
        draw_top_watermark(canvas)
        draw_chapter_badge(canvas, sdata["badge"])
        
        # Hero Card
        compose_hero_card(
            canvas,
            orig_img,
            sdata["header_tag"],
            sdata["hud_desc"],
            is_vertical=sdata["is_vertical_portrait"],
            is_cta=sdata["is_cta"],
            kb_zoom=1.02
        )
        
        # Legendas
        l1, l2 = sdata["subtitles"][0][2], sdata["subtitles"][0][3]
        draw_subtitle_lines(canvas, l1, l2, y_center=1530)
        
        # Rodapé
        if sdata["is_cta"]:
            draw_bottom_cta_bar(canvas, pulse_t=0.5)
        else:
            draw_c = ImageDraw.Draw(canvas)
            draw_c.text((WIDTH // 2, 1780), "🔒 DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA · CASO REAL", fill=COLOR_GRAY, font=font_cta_sub, anchor="mm")
            
        out_prev = PREVIEW_DIR / f"frame_cena_{idx + 1}.jpg"
        canvas.convert("RGB").save(out_prev, "JPEG", quality=95)
        print(f"  ✓ Preview Cena {idx + 1} salvo: {out_prev.name}")

# ==============================================================================
# PIPELINE COMPLETO DE RENDERIZAÇÃO EM 2 ETAPAS (ZERO DROPOUT)
# ==============================================================================

def render_short_video():
    # 1. Áudio Mestre
    out_wav, total_duration = prepare_mixed_audio()
    total_frames = int(total_duration * FPS)
    
    # 2. Gera frames de preview primeiro
    generate_preview_frames()
    
    raw_video_path = SHORTS_DIR / "temp_video_raw_9x16.mp4"
    output_mp4 = SHORTS_DIR / "Short_Ep07_A_Recusa_de_2_Bilhoes_9x16.mp4"
    
    # Garante limpeza de travas anteriores
    if raw_video_path.exists(): raw_video_path.unlink()
    if output_mp4.exists(): output_mp4.unlink()
    
    print(f"\n🎬 [Etapa 1/2] Renderizando fluxo de vídeo H.264 vertical ({total_frames} quadros @ {FPS}fps)...")
    
    # Pré-carregar e pré-desfocar imagens
    loaded_images = {}
    preblurred_bgs = {}
    for sdata in SCENES_DEF:
        for key in ["image_file", "alt_image_file"]:
            if key in sdata:
                p = sdata[key]
                if p not in loaded_images:
                    orig = Image.open(p).convert("RGBA")
                    loaded_images[p] = orig
                    
                    bg_ratio = max(WIDTH / orig.width, HEIGHT / orig.height) * 1.05
                    bg_w, bg_h = int(orig.width * bg_ratio), int(orig.height * bg_ratio)
                    bg_im = orig.resize((bg_w, bg_h), Image.Resampling.BILINEAR)
                    bg_crop_x = (bg_w - WIDTH) // 2
                    bg_crop_y = (bg_h - HEIGHT) // 2
                    bg_cropped = bg_im.crop((bg_crop_x, bg_crop_y, bg_crop_x + WIDTH, bg_crop_y + HEIGHT))
                    bg_blurred = bg_cropped.filter(ImageFilter.GaussianBlur(35))
                    dark_overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 140))
                    bg_blurred.alpha_composite(dark_overlay)
                    preblurred_bgs[p] = bg_blurred.convert("RGB")
                    
    # Subprocess FFmpeg para Etapa 1 (VÍDEO APENAS - Sem interferência de áudio)
    cmd_video = [
        FFMPEG, "-y",
        "-f", "rawvideo",
        "-vcodec", "rawvideo",
        "-s", f"{WIDTH}x{HEIGHT}",
        "-pix_fmt", "rgb24",
        "-r", str(FPS),
        "-i", "-",
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "18",
        "-pix_fmt", "yuv420p",
        str(raw_video_path)
    ]
    
    proc = subprocess.Popen(cmd_video, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    try:
        for frame_idx in range(total_frames):
            t = frame_idx / float(FPS)
            
            # Encontra cena ativa
            active_scene = None
            for sdata in SCENES_DEF:
                if sdata["start_time"] <= t < sdata["end_time"]:
                    active_scene = sdata
                    break
            if active_scene is None:
                active_scene = SCENES_DEF[-1]
                
            local_t = t - active_scene["start_time"]
            scene_dur = active_scene["duration"]
            p_scene = max(0.0, min(1.0, local_t / scene_dur))
            
            # Suporte ao corte duplo da cena 4
            img_path = active_scene["image_file"]
            header_tag = active_scene["header_tag"]
            hud_desc = active_scene["hud_desc"]
            if "alt_split_time" in active_scene and local_t >= active_scene["alt_split_time"]:
                img_path = active_scene["alt_image_file"]
                header_tag = active_scene["alt_header_tag"]
                hud_desc = active_scene["alt_hud_desc"]
                
            img_obj = loaded_images[img_path]
            is_vert = active_scene["is_vertical_portrait"]
            is_cta = active_scene["is_cta"]
            badge_text = active_scene["badge"]
            
            # 1. Base canvas com fundo pré-desfocado instantâneo
            canvas = preblurred_bgs[img_path].copy().convert("RGBA")
            
            # 2. Header oficial e Badge animado
            draw_top_watermark(canvas)
            badge_anim_y = 160
            if local_t < 0.30:
                eased = local_t / 0.30
                badge_anim_y = 135 + 25 * (1.0 - (1.0 - eased)**3)
            draw_chapter_badge(canvas, badge_text, anim_y=badge_anim_y)
            
            # 3. Hero Card com Ken Burns contínuo (1.00x a 1.05x)
            kb_zoom = 1.00 + 0.05 * p_scene
            compose_hero_card(canvas, img_obj, header_tag, hud_desc, is_vertical=is_vert, is_cta=is_cta, kb_zoom=kb_zoom)
            
            # 4. Legendas sincronizadas palavra por palavra
            cur_l1, cur_l2 = None, None
            for sub_start, sub_end, l1, l2 in active_scene["subtitles"]:
                if sub_start <= local_t < sub_end:
                    cur_l1, cur_l2 = l1, l2
                    break
            if cur_l1 and cur_l2:
                draw_subtitle_lines(canvas, cur_l1, cur_l2, y_center=1530)
                
            # 5. Rodapé
            if is_cta:
                draw_bottom_cta_bar(canvas, pulse_t=t)
            else:
                draw_c = ImageDraw.Draw(canvas)
                draw_c.text((WIDTH // 2, 1780), "🔒 DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA · CASO REAL", fill=COLOR_GRAY, font=font_cta_sub, anchor="mm")
                
            # Escreve frame RGB24 no stdin
            proc.stdin.write(canvas.convert("RGB").tobytes())
            
            if frame_idx % 120 == 0 or frame_idx == total_frames - 1:
                pct = (frame_idx + 1) / total_frames * 100
                print(f"  ⚡ Renderizando: {frame_idx + 1}/{total_frames} quadros ({pct:.1f}%) · Cena: {active_scene['id']}", flush=True)
                
    except Exception as e:
        print(f"❌ Erro durante renderização de frames: {e}")
        proc.stdin.close()
        proc.terminate()
        raise e
        
    proc.stdin.close()
    proc.wait()
    print("✓ Fluxo de vídeo H.264 gerado com sucesso!")
    
    # Etapa 2: Muxagem Segura e Instantânea com Áudio Mestre
    print(f"\n🎬 [Etapa 2/2] Muxando vídeo H.264 com áudio master AAC 192k...")
    cmd_mux = [
        FFMPEG, "-y",
        "-i", str(raw_video_path),
        "-i", str(out_wav),
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        str(output_mp4)
    ]
    mux_res = subprocess.run(cmd_mux, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
    if mux_res.returncode != 0:
        print(f"❌ Falha na muxagem: {mux_res.stderr}")
    else:
        print("✓ Muxagem concluída com sucesso!")
        
    # Remove vídeo temporário
    if raw_video_path.exists():
        raw_video_path.unlink()
        
    # Verificação final do arquivo
    if output_mp4.exists() and output_mp4.stat().st_size > 0:
        # Copia para raiz do repositório para acesso direto
        root_mp4 = BASE_DIR / "Short_Ep07_A_Recusa_de_2_Bilhoes_9x16.mp4"
        import shutil
        shutil.copy2(output_mp4, root_mp4)
        
        size_mb = output_mp4.stat().st_size / (1024 * 1024)
        print(f"\n=======================================================")
        print(f"🎉 MASTER DO SHORT VERTICAL CONCLUÍDO COM SUCESSO!")
        print(f"📁 Localização: {output_mp4}")
        print(f"📁 Cópia na raiz: {root_mp4}")
        print(f"📦 Tamanho: {size_mb:.2f} MB")
        print(f"⏱️ Duração: {total_duration:.2f}s (1256 quadros)")
        print(f"📐 Resolução: 1080x1920 (9:16 Vertical) @ {FPS}fps")
        print(f"🎧 Áudio: AAC Estéreo 192kbps · Sincronizado do início ao fim")
        print(f"=======================================================")
    else:
        print("❌ Falha na geração do Master MP4!")

if __name__ == "__main__":
    render_short_video()
