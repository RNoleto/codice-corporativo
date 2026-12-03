"""
Renderizador Audiovisual Vertical 9:16 (1080x1920 · 24fps) · Códice Corporativo
Short Oficial · Episódio 10: A Dinastia Gucci (Luxo, Paranoia e Sangue)

Arquitetura Segura em 2 Etapas:
1. Renderiza fluxo de vídeo para video_raw_9x16.mp4 a 24fps.
2. Muxa com mixed_short_audio.wav usando -c:v copy -c:a aac -b:a 192k.
"""

import shutil
import subprocess
import wave
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
import imageio_ffmpeg

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP10_DIR = BASE_DIR / "episodios" / "ep10_a_dinastia_gucci"
IMGS_DIR = EP10_DIR / "imagens"
THUMBS_DIR = EP10_DIR / "thumbnails"
VIDEO_DIR = EP10_DIR / "video"
SHORTS_DIR = BASE_DIR / "producao" / "ep10" / "shorts"
AUDIO_DIR = SHORTS_DIR / "audio"
PREVIEW_DIR = SHORTS_DIR / "preview_frames"
SFX_DIR = BASE_DIR / "assets" / "sfx"

for d in (SHORTS_DIR, AUDIO_DIR, PREVIEW_DIR, VIDEO_DIR):
    d.mkdir(parents=True, exist_ok=True)

WIDTH = 1080
HEIGHT = 1920
FPS = 24
SR = 44100

COLOR_CARMINE = (220, 38, 38)
COLOR_GOLD = (255, 234, 0)
COLOR_AMBER = (252, 165, 165)
COLOR_WHITE = (248, 250, 252)
COLOR_GRAY = (148, 163, 184)
COLOR_BADGE_BG = (18, 24, 34, 245)

font_sub_path = r"C:\Windows\Fonts\impact.ttf"
font_wm_path = r"C:\Windows\Fonts\segoeuib.ttf"
font_hud_path = r"C:\Windows\Fonts\arialbd.ttf"

font_wm_main = ImageFont.truetype(font_wm_path, 25)
font_wm_sub = ImageFont.truetype(font_wm_path, 15)
font_badge = ImageFont.truetype(font_wm_path, 22)
font_card_header = ImageFont.truetype(font_wm_path, 18)
font_card_hud = ImageFont.truetype(font_hud_path, 20)
font_cta_btn = ImageFont.truetype(font_wm_path, 25)
font_cta_sub = ImageFont.truetype(font_wm_path, 17)

# Logo oficial circular
logo_path = BASE_DIR / "assets" / "logo" / "logo_wm_64.png"
if not logo_path.exists():
    logo_path = BASE_DIR / "assets" / "logo" / "logo_oficial.png"
logo_img = Image.open(logo_path).convert("RGBA").resize((60, 60), Image.Resampling.LANCZOS)


def load_sfx_pcm(file_path: Path, max_duration=1.5, volume=1.0, fade_out=0.3):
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
    raw = s1 + s2 + s3 + s4
    saturated = np.tanh(raw * 1.2) * 0.13
    fi_n = min(int(1.2 * SR), total_samples // 4)
    fo_n = min(int(2.0 * SR), total_samples // 4)
    saturated[:fi_n] *= np.linspace(0.0, 1.0, fi_n)
    saturated[-fo_n:] *= np.linspace(1.0, 0.0, fo_n)
    return saturated.astype(np.float32)


SCENES_DEF = [
    {
        "id": "s1_gancho",
        "audio_file": "s1_gancho.mp3",
        "badge": "CRIME EM MILÃO · 1995",
        "header_tag": "MILÃO · VIA PALESTRO, 20 · 27/03/1995",
        "hud_desc": "4 DISPAROS DE PISTOLA .32 · EXECUÇÃO DO HERDEIRO",
        "image_file": IMGS_DIR / "c5_b.jpg",
        "alt_header_tag": "SEDE CORPORATIVA · MILÃO",
        "alt_hud_desc": "O MANDATO DO CRIME VEIO DE DENTRO DE CASA",
        "alt_image_file": IMGS_DIR / "c5_a.jpg",
        "alt_split_time": 4.6,
        "is_vertical_portrait": False,
        "is_cta": False,
        "subtitles": [
            (0.0, 4.1, [("EM 1995, O ÚLTIMO HERDEIRO DA GUCCI", COLOR_WHITE)], [("FOI EXECUTADO COM ", COLOR_WHITE), ("4 TIROS EM MILÃO.", COLOR_CARMINE)]),
            (4.1, 99.0, [("MAS QUEM ORDENOU O CRIME...", COLOR_WHITE)], [("DORMIA DENTRO DA ", COLOR_WHITE), ("PRÓPRIA CASA!", COLOR_GOLD)]),
        ],
        "sfx_events": [(0.08, "camera_click"), (4.1, "sub_boom")],
    },
    {
        "id": "s2_ascensao",
        "audio_file": "s2_ascensao.mp3",
        "badge": "O IMPÉRIO DE US$ 10 BI",
        "header_tag": "LONDRES · THE SAVOY HOTEL (1897)",
        "hud_desc": "GUCCIO GUCCI OBSERVA A ARISTOCRACIA BRITÂNICA",
        "image_file": IMGS_DIR / "c1_a.jpg",
        "alt_header_tag": "FLORENÇA · O PATRIARCA FUNDADOR",
        "alt_hud_desc": "GUCCIO GUCCI INCITOU A GUERRA ENTRE OS FILHOS",
        "alt_image_file": IMGS_DIR / "c1_e.jpg",
        "alt_split_time": 4.1,
        "is_vertical_portrait": True,
        "is_cta": False,
        "subtitles": [
            (0.0, 4.1, [("GUCCIO GUCCI FUNDOU O IMPÉRIO", COLOR_WHITE)], [("APÓS LAVAR PRATOS ", COLOR_WHITE), ("EM LONDRES.", COLOR_GOLD)]),
            (4.1, 99.0, [("MAS ENSINOU OS PRÓPRIOS FILHOS", COLOR_WHITE)], [("A GUERREAREM ", COLOR_WHITE), ("PELO PODER!", COLOR_CARMINE)]),
        ],
        "sfx_events": [(0.15, "paper_slide"), (4.2, "sub_boom_light")],
    },
    {
        "id": "s3_traicao_irs",
        "audio_file": "s3_traicao_irs.mp3",
        "badge": "O FILHO CONTRA O PAI · 1986",
        "header_tag": "FLORENÇA · SALA DO CONSELHO (1982)",
        "hud_desc": "AGRESSÃO FÍSICA E SANGUE ENTRE PAOLO E ALDO GUCCI",
        "image_file": IMGS_DIR / "c3_b.jpg",
        "alt_header_tag": "MANHATTAN · RECEITA FEDERAL (IRS)",
        "alt_hud_desc": "PAOLO ENTREGA FITAS E PRENDE O PAI DE 81 ANOS",
        "alt_image_file": IMGS_DIR / "c3_c.jpg",
        "alt_split_time": 4.2,
        "is_vertical_portrait": False,
        "is_cta": False,
        "subtitles": [
            (0.0, 4.2, [("A BRIGA VIROU SANGUE NA DIRETORIA.", COLOR_WHITE)], [("PAOLO ENTREGOU FITAS ", COLOR_WHITE), ("AO FISCO DOS EUA.", COLOR_GOLD)]),
            (4.2, 99.0, [("E MANDOU O PRÓPRIO PAI, ", COLOR_WHITE), ("DE 81 ANOS,", COLOR_GOLD)], [("DIRETAMENTE ", COLOR_WHITE), ("PARA A PRISÃO!", COLOR_CARMINE)]),
        ],
        "sfx_events": [(0.15, "paper_slide"), (4.3, "tension_rise")],
    },
    {
        "id": "s4_expulsao",
        "audio_file": "s4_expulsao.mp3",
        "badge": "O ÚLTIMO HERDEIRO · 1993",
        "header_tag": "MEDITERRÂNEO · MEGA-IATE CRÉOLE",
        "hud_desc": "MAURIZIO GUCCI TORRA FORTUNAS ENQUANTO O CAIXA AFUNDA",
        "image_file": IMGS_DIR / "c4_c.jpg",
        "alt_header_tag": "MILÃO · VENDA COMPULSÓRIA (1993)",
        "alt_hud_desc": "US$ 120 MI: PELA 1ª VEZ NENHUM GUCCI RESTA NA MARCA",
        "alt_image_file": IMGS_DIR / "c4_e.jpg",
        "alt_split_time": 4.4,
        "is_vertical_portrait": False,
        "is_cta": False,
        "subtitles": [
            (0.0, 4.4, [("MAURIZIO TORROU FORTUNAS", COLOR_WHITE)], [("COM ", COLOR_WHITE), ("US$ 40 MILHÕES EM DÍVIDAS.", COLOR_GOLD)]),
            (4.4, 99.0, [("EM 1993, FOI FORÇADO A VENDER TUDO:", COLOR_WHITE)], [("NENHUM GUCCI ", COLOR_WHITE), ("RESTOU NA GUCCI!", COLOR_CARMINE)]),
        ],
        "sfx_events": [(0.10, "whoosh"), (4.5, "sub_boom")],
    },
    {
        "id": "s5_viuva_negra",
        "audio_file": "s5_viuva_negra.mp3",
        "badge": "PARADEISOS · A VIÚVA NEGRA",
        "header_tag": "EVIDÊNCIA FORENSE · DIÁRIO CARTIER",
        "hud_desc": "NO DIA DO CRIME, ELA ESCREVEU: \"PARADEISOS\" (PARAÍSO)",
        "image_file": IMGS_DIR / "c5_c.jpg",
        "alt_header_tag": "TRIBUNAL DE MILÃO · JULGAMENTO",
        "alt_hud_desc": "PATRIZIA REGGIANI CONDENADA A 29 ANOS DE PRISÃO",
        "alt_image_file": IMGS_DIR / "c5_d.jpg",
        "alt_split_time": 4.2,
        "is_vertical_portrait": True,
        "is_cta": False,
        "subtitles": [
            (0.0, 4.2, [("PATRIZIA CONTRATOU UM PISTOLEIRO", COLOR_WHITE)], [("E ESCREVEU NO DIÁRIO: ", COLOR_WHITE), ("\"PARADEISOS\".", COLOR_CARMINE)]),
            (4.2, 99.0, [("ACABOU DESMASCARADA PELA POLÍCIA", COLOR_WHITE)], [("E CONDENADA A ", COLOR_WHITE), ("29 ANOS DE PRISÃO!", COLOR_GOLD)]),
        ],
        "sfx_events": [(0.20, "camera_click"), (4.3, "sub_boom")],
    },
    {
        "id": "s6_cta",
        "audio_file": "s6_cta.mp3",
        "badge": "DOCUMENTÁRIO COMPLETO",
        "header_tag": "CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL",
        "hud_desc": "ASSISTA AO DOSSIÊ COMPLETO (15 MINUTOS)",
        "image_file": THUMBS_DIR / "thumbnail_ep10_youtube.jpg",
        "is_vertical_portrait": False,
        "is_cta": True,
        "subtitles": [
            (0.0, 4.1, [("A FAMÍLIA SE DESTRUIU,", COLOR_WHITE)], [("MAS O IMPÉRIO ", COLOR_WHITE), ("RENASCEU BILIONÁRIO.", COLOR_GOLD)]),
            (4.1, 99.0, [("TOQUE NO ", COLOR_WHITE), ("VÍDEO RELACIONADO", COLOR_GOLD)], [("E ", COLOR_WHITE), ("INSCREVA-SE NO CANAL!", COLOR_CARMINE)]),
        ],
        "sfx_events": [(4.1, "record_ping")],
    },
]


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
    for sdata, arr in zip(SCENES_DEF, voice_arrays):
        sdata["start_time"] = cur_idx / SR
        sdata["end_time"] = (cur_idx + len(arr)) / SR
        sdata["start_sample"] = cur_idx
        n_copy = min(len(arr), total_samples - cur_idx)
        voice_track[cur_idx : cur_idx + n_copy] = arr[:n_copy]
        cur_idx += len(arr)

    print("🔊 [Áudio] Carregando efeitos sonoros pontuais e calibrando volumes...")
    sfx_sub = load_sfx_pcm(SFX_DIR / "sfx_boom_low_hit_sub.mp3", max_duration=1.4, volume=0.22, fade_out=0.4)
    if sfx_sub is None:
        sfx_sub = get_procedural_sub_hit() * 0.22
    sfx_sub_light = sfx_sub * 0.75
    sfx_tension = load_sfx_pcm(SFX_DIR / "sfx_heartbeat_muffled_tension.mp3", max_duration=1.3, volume=0.20, fade_out=0.4)
    if sfx_tension is None:
        sfx_tension = sfx_sub * 0.8
    sfx_paper = load_sfx_pcm(SFX_DIR / "sfx_paper_slide_handle_movement.mp3", max_duration=0.35, volume=0.22, fade_out=0.1)
    if sfx_paper is None:
        sfx_paper = sfx_sub * 0.5
    sfx_camera = load_sfx_pcm(SFX_DIR / "sfx_camera_shutter_click.mp3", max_duration=0.35, volume=0.25, fade_out=0.1)
    if sfx_camera is None:
        sfx_camera = sfx_sub * 0.6
    sfx_ping = load_sfx_pcm(SFX_DIR / "sfx_ui_alert_button_musical.mp3", max_duration=0.85, volume=0.20, fade_out=0.25)
    if sfx_ping is None:
        sfx_ping = sfx_sub * 0.5
    sfx_whoosh = load_sfx_pcm(SFX_DIR / "sfx_whoosh_medium_transition.mp3", max_duration=0.45, volume=0.16, fade_out=0.15)
    if sfx_whoosh is None:
        sfx_whoosh = sfx_sub * 0.4

    sfx_map = {
        "sub_boom": sfx_sub,
        "sub_boom_light": sfx_sub_light,
        "tension_rise": sfx_tension,
        "paper_slide": sfx_paper,
        "camera_click": sfx_camera,
        "record_ping": sfx_ping,
        "whoosh": sfx_whoosh,
    }

    sfx_track = np.zeros(total_samples, dtype=np.float32)
    for sdata in SCENES_DEF:
        base_sample = sdata["start_sample"]
        for rel_t, sfx_key in sdata.get("sfx_events", []):
            s_arr = sfx_map[sfx_key]
            ins_idx = base_sample + int(rel_t * SR)
            if ins_idx < total_samples:
                n_cp = min(len(s_arr), total_samples - ins_idx)
                sfx_track[ins_idx : ins_idx + n_cp] += s_arr[:n_cp]

    print("🎵 [Áudio] Sintetizando trilha ambiente de suspense contínua...")
    drone_track = generate_cinematic_tension_bed(total_duration)

    final_mix = voice_track * 1.00 + sfx_track + drone_track
    peak_v = float(np.max(np.abs(final_mix)))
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


def draw_top_watermark(canvas):
    canvas.paste(logo_img, (55, 60), logo_img)
    draw = ImageDraw.Draw(canvas)
    draw.text((130, 72), "CÓDICE CORPORATIVO", fill=COLOR_WHITE, font=font_wm_main)
    draw.text((130, 102), "DOSSIÊ INVESTIGATIVO · EPISÓDIO 10", fill=COLOR_AMBER, font=font_wm_sub)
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
    draw.line([(x2, y1), (x2, y1 + arm_len)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1 + arm_len, y2)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1, y2 - arm_len)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2 - arm_len, y2)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2, y2 - arm_len)], fill=color, width=thickness)


def compose_hero_card(canvas, img_obj, header_text, hud_text, is_vertical=False, is_cta=False, kb_zoom=1.0):
    card_w = 1010
    card_x = (WIDTH - card_w) // 2
    card_y = 235
    card_h = 1080 if is_vertical else (980 if is_cta else 920)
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

    if is_cta:
        # Ambient Canvas no CTA para exibir a thumbnail 16:9 completa sem cortar texto lateral
        amb = ImageOps.fit(img_obj, (stage_w, stage_h), method=Image.Resampling.BILINEAR).filter(ImageFilter.GaussianBlur(16))
        amb_rgba = amb.convert("RGBA")
        amb_rgba.alpha_composite(Image.new("RGBA", (stage_w, stage_h), (8, 12, 18, 155)))
        canvas.paste(amb_rgba.convert("RGB"), (stage_x, stage_y))

        fit_scale = min((stage_w - 24) / img_obj.width, (stage_h - 24) / img_obj.height) * (1.0 + 0.03 * (kb_zoom - 1.0) / 0.05)
        fw, fh = int(img_obj.width * fit_scale), int(img_obj.height * fit_scale)
        fg = img_obj.resize((fw, fh), Image.Resampling.BILINEAR)
        fx = stage_x + (stage_w - fw) // 2
        fy = stage_y + (stage_h - fh) // 2
        canvas.paste(fg, (fx, fy))
        draw.rectangle([fx - 1, fy - 1, fx + fw, fy + fh], outline=(255, 234, 0, 210), width=2)
    else:
        target_scale = max(stage_w / img_obj.width, stage_h / img_obj.height) * kb_zoom
        new_w = int(img_obj.width * target_scale)
        new_h = int(img_obj.height * target_scale)
        img_resized = img_obj.resize((new_w, new_h), Image.Resampling.BILINEAR)

        if is_vertical:
            crop_x = (new_w - stage_w) // 2
            crop_y = int((new_h - stage_h) * 0.12)
            crop_y = max(0, min(crop_y, new_h - stage_h))
        else:
            crop_x = (new_w - stage_w) // 2
            crop_y = (new_h - stage_h) // 2

        img_cropped = img_resized.crop((crop_x, crop_y, crop_x + stage_w, crop_y + stage_h))
        canvas.paste(img_cropped, (stage_x, stage_y))

    draw_corner_brackets(draw, stage_x + 12, stage_y + 12, stage_x + stage_w - 12, stage_y + stage_h - 12, arm_len=30, thickness=2, color=COLOR_GOLD)
    return card_y + card_h


def draw_kinetic_subtitles(canvas, subtitle_data):
    if not subtitle_data:
        return
    line1_tokens, line2_tokens = subtitle_data
    draw = ImageDraw.Draw(canvas)

    def render_tokens(tokens, base_y):
        if not tokens:
            return
        font_sz = 52
        font = ImageFont.truetype(font_sub_path, font_sz)
        while True:
            token_widths = [draw.textbbox((0, 0), t, font=font)[2] - draw.textbbox((0, 0), t, font=font)[0] for t, _ in tokens]
            total_w = sum(token_widths)
            if total_w <= WIDTH - 70 or font_sz <= 36:
                break
            font_sz -= 2
            font = ImageFont.truetype(font_sub_path, font_sz)

        cur_x = (WIDTH - total_w) // 2
        outline_color = (0, 0, 0)
        thickness = 5

        for (text, fill_color), w in zip(tokens, token_widths):
            for ox in range(-thickness, thickness + 1):
                for oy in range(-thickness, thickness + 1):
                    if ox * ox + oy * oy <= thickness * thickness:
                        draw.text((cur_x + ox, base_y + oy), text, fill=outline_color, font=font)
            draw.text((cur_x + 3, base_y + 4), text, fill=(0, 0, 0, 200), font=font)
            draw.text((cur_x, base_y), text, fill=fill_color, font=font)
            cur_x += w

    render_tokens(line1_tokens, 1435)
    render_tokens(line2_tokens, 1515)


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
    tw = draw.textbbox((0, 0), cta_title, font=font_cta_btn)[2]
    tri_x = (WIDTH - tw) // 2 - 22
    tri_cy = btn_y + btn_h // 2 - 1
    draw.polygon([(tri_x, tri_cy - 9), (tri_x, tri_cy + 9), (tri_x + 15, tri_cy)], fill=COLOR_GOLD)
    draw.text((WIDTH // 2 + 12, btn_y + btn_h // 2 - 2), cta_title, fill=COLOR_WHITE, font=font_cta_btn, anchor="mm")

    sub_text = "Toque no link oficial do episódio para ver a investigação completa"
    draw.text((WIDTH // 2, panel_y + panel_h - 40), sub_text, fill=COLOR_GRAY, font=font_cta_sub, anchor="mm")


def render_short_video():
    print("=================================================================")
    print("🎬 RENDERIZANDO SHORT VERTICAL 9:16 · EPISÓDIO 10")
    print("📌 A Dinastia Gucci: Luxo, Paranoia e Sangue")
    print("=================================================================")

    mixed_wav, total_duration = prepare_mixed_audio()
    total_frames = int(total_duration * FPS)
    print(f"🎞️ Total de frames de vídeo a processar: {total_frames} frames a {FPS}fps")

    print("🖼️ Pré-carregando imagens das cenas...")
    loaded_images = {}
    for sdata in SCENES_DEF:
        p = sdata["image_file"]
        loaded_images[str(p)] = Image.open(p).convert("RGB") if p.exists() else Image.new("RGB", (1920, 1080), (16, 20, 30))
        if "alt_image_file" in sdata:
            alt_p = sdata["alt_image_file"]
            loaded_images[str(alt_p)] = Image.open(alt_p).convert("RGB") if alt_p.exists() else Image.new("RGB", (1920, 1080), (16, 20, 30))

    raw_video_path = SHORTS_DIR / "video_raw_9x16.mp4"
    final_master_path = SHORTS_DIR / "Short_Ep10_A_Dinastia_Gucci_9x16.mp4"

    ffmpeg_video_cmd = [
        FFMPEG, "-y",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{WIDTH}x{HEIGHT}", "-r", str(FPS),
        "-i", "-",
        "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p",
        str(raw_video_path),
    ]

    print("\n⏳ [Etapa 1/2] Renderizando fluxo de vídeo puro (1080x1920)...")
    v_proc = subprocess.Popen(ffmpeg_video_cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)

    bg_banner_path = BASE_DIR / "assets" / "identidade" / "00 - Banner Oficial 2560x1440 - Paleta Vermelho Carimbo.jpg"
    if bg_banner_path.exists():
        bg_banner = Image.open(bg_banner_path).convert("RGB")
        bg_banner = ImageOps.fit(bg_banner, (WIDTH, HEIGHT), method=Image.Resampling.BILINEAR)
        bg_banner = bg_banner.filter(ImageFilter.GaussianBlur(18))
        dark_dim = Image.new("RGBA", (WIDTH, HEIGHT), (6, 10, 16, 190))
        bg_banner_rgba = bg_banner.convert("RGBA")
        bg_banner_rgba.alpha_composite(dark_dim)
        bg_base = bg_banner_rgba.convert("RGB")
    else:
        bg_base = Image.new("RGB", (WIDTH, HEIGHT), (8, 12, 18))

    preview_targets = {int(total_frames * r): f"pv_{i}.jpg" for i, r in enumerate([0.05, 0.25, 0.55, 0.88])}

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
        kb_zoom = 1.00 + 0.05 * progress

        use_alt = "alt_split_time" in current_scene and rel_t >= current_scene["alt_split_time"]
        if use_alt:
            active_img = loaded_images[str(current_scene["alt_image_file"])]
            active_header = current_scene.get("alt_header_tag", current_scene["header_tag"])
            active_hud = current_scene.get("alt_hud_desc", current_scene["hud_desc"])
        else:
            active_img = loaded_images[str(current_scene["image_file"])]
            active_header = current_scene["header_tag"]
            active_hud = current_scene["hud_desc"]

        canvas = bg_base.copy()
        draw_top_watermark(canvas)
        draw_chapter_badge(canvas, current_scene["badge"], anim_y=160)
        compose_hero_card(
            canvas,
            active_img,
            active_header,
            active_hud,
            is_vertical=current_scene.get("is_vertical_portrait", False),
            is_cta=current_scene.get("is_cta", False),
            kb_zoom=kb_zoom,
        )

        active_sub = None
        for sub_s, sub_e, l1, l2 in current_scene.get("subtitles", []):
            if sub_s <= rel_t < sub_e:
                active_sub = (l1, l2)
                break
        if active_sub:
            draw_kinetic_subtitles(canvas, active_sub)

        anim_bounce = int(3 * np.sin(2 * np.pi * 1.5 * t))
        draw_bottom_cta_panel(canvas, is_cta=current_scene.get("is_cta", False), anim_bounce=anim_bounce)

        if frame_idx in preview_targets:
            canvas.save(PREVIEW_DIR / preview_targets[frame_idx], "JPEG", quality=90)

        v_proc.stdin.write(canvas.tobytes())

        if frame_idx % (FPS * 5) == 0:
            pct = int(frame_idx / total_frames * 100)
            print(f"   [Render Vídeo] {pct}% ({t:.1f}s / {total_duration:.1f}s)...", end="\r", flush=True)

    v_proc.stdin.close()
    v_proc.wait()
    print(f"\n✓ Vídeo raw renderizado com sucesso: {raw_video_path.name} ({raw_video_path.stat().st_size / (1024*1024):.2f} MB)")

    print("\n⏳ [Etapa 2/2] Muxando vídeo e áudio master com FFmpeg...")
    mux_cmd = [
        FFMPEG, "-y",
        "-i", str(raw_video_path),
        "-i", str(mixed_wav),
        "-c:v", "copy",
        "-c:a", "aac", "-b:a", "192k",
        "-shortest", str(final_master_path),
    ]
    subprocess.run(mux_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)

    master_video = VIDEO_DIR / "Short_Ep10_A_Dinastia_Gucci_9x16.mp4"
    master_root = BASE_DIR / "Short_Ep10_A_Dinastia_Gucci_9x16.mp4"
    if final_master_path.exists():
        shutil.copy2(str(final_master_path), str(master_video))
        shutil.copy2(str(final_master_path), str(master_root))

    print("\n=================================================================")
    print("🎉 SHORT VERTICAL 9:16 EP10 FINALIZADO COM SUCESSO!")
    print(f"📁 Arquivo Master: {final_master_path.name} ({final_master_path.stat().st_size / (1024*1024):.2f} MB)")
    print(f"📁 Cópia Episódio: {master_video}")
    print(f"📁 Cópia Raiz:     {master_root}")
    print("=================================================================")
    return final_master_path


if __name__ == "__main__":
    render_short_video()
