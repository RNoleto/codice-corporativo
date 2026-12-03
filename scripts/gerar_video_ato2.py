import os
import subprocess
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import imageio_ffmpeg

BASE_DIR = Path(__file__).resolve().parent.parent
PROD_DIR = BASE_DIR / "producao" / "ato2"
AUDIO_DIR = PROD_DIR / "audio"
IMG_DIR = PROD_DIR / "imagens"
VIDEO_DIR = PROD_DIR / "video"
FINAL_VIDEO = BASE_DIR / "video_ato2_adidas_vs_puma.mp4"

VIDEO_DIR.mkdir(parents=True, exist_ok=True)

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

WIDTH = 1920
HEIGHT = 1080
FPS = 24

# PALETA CROMÁTICA OFICIAL - CÓDICE CORPORATIVO (VERMELHO CARIMBO & ONIX)
COLOR_GOLD = (220, 38, 38)          # #DC2626 - Vermelho Carimbo Confidencial
COLOR_AMBER = (252, 165, 165)        # #FCA5A5 - Escarlate Alerta Suave
COLOR_WHITE = (248, 250, 252)        # #F8FAFC - Branco Platina
COLOR_GRAY = (148, 163, 184)         # #94A3B8 - Cinza Dossiê
COLOR_CARD_BG = (14, 19, 26, 225)   # Glassmorphism Ônix 88%
COLOR_BADGE_BG = (25, 33, 42, 240)  # Fundo da Tag / Badge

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

def fit_to_canvas(img, target_w=WIDTH, target_h=HEIGHT, anchor_y="center", anchor_x="center"):
    orig_w, orig_h = img.size
    ratio = max(target_w / orig_w, target_h / orig_h)
    new_w, new_h = int(orig_w * ratio), int(orig_h * ratio)
    resized = img.resize((new_w, new_h), Image.Resampling.LANCZOS)
    
    # Ancoragem horizontal
    if anchor_x == "left":
        left = 0
    elif anchor_x == "right":
        left = new_w - target_w
    else:
        left = (new_w - target_w) // 2
        
    # Ancoragem vertical inteligente: preserva cabeças e rostos de retratos históricos
    max_top = new_h - target_h
    if anchor_y == "top":
        top = 0
    elif anchor_y == "top_head":
        top = int(max_top * 0.04)
    elif anchor_y == "bottom":
        top = max_top
    else:
        top = max_top // 2
        
    cropped = resized.crop((left, top, left + target_w, top + target_h))
    return cropped

def get_watermark_opacity(t, is_opening=False, show_wm=True):
    """
    Controla a opacidade da marca d'água permanente:
    - Se show_wm=False: opacidade 0.
    - Se is_opening=True (Cena 01): começa 100% visível nos primeiros segundos,
      depois transiciona suavemente para baixa opacidade (~0.28).
    - Se is_opening=False: mantém-se fixa em baixa opacidade (0.28) sem oscilar.
    """
    if not show_wm:
        return 0.0
    if is_opening:
        if t < 0.5:
            return t / 0.5
        elif t < 3.2:
            return 1.0
        elif t < 4.8:
            p = (t - 3.2) / 1.6
            eased = 1.0 - (1.0 - p) ** 2
            return 1.0 - eased * (1.0 - 0.28)
        else:
            return 0.28
    else:
        return 0.28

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
    
    f_tag_badge = get_font(11, bold=True)
    f_tag_year = get_font(12, bold=True)
    f_tag_main = get_font(21, bold=True)
    f_tag_sub = get_font(15, bold=False)
    
    dummy = Image.new("RGBA", (10, 10))
    d_dummy = ImageDraw.Draw(dummy)
    
    bbox_l1 = d_dummy.textbbox((0, 0), line1, font=f_tag_main)
    w_l1 = bbox_l1[2] - bbox_l1[0]
    bbox_l2 = d_dummy.textbbox((0, 0), line2, font=f_tag_sub)
    w_l2 = bbox_l2[2] - bbox_l2[0]
    
    w_badge = 0
    if badge:
        bbox_b = d_dummy.textbbox((0, 0), badge, font=f_tag_badge)
        w_badge = (bbox_b[2] - bbox_b[0]) + 20
        
    w_year = 0
    if year:
        bbox_y = d_dummy.textbbox((0, 0), year, font=f_tag_year)
        w_year = (bbox_y[2] - bbox_y[0]) + 15
        
    w_header = w_badge + w_year + 15
    content_w = max(w_l1, w_l2, w_header)
    box_w = max(content_w + 48, 480)
    box_h = 104 if badge else 76
    
    patch = Image.new("RGBA", (box_w + 10, box_h + 10), (0, 0, 0, 0))
    draw = ImageDraw.Draw(patch)
    
    # Sombra
    draw.rectangle([3, 3, box_w + 3, box_h + 3], fill=(0, 0, 0, 130))
    # Fundo Glassmorphism
    draw.rectangle([0, 0, box_w, box_h], fill=COLOR_CARD_BG, outline=(*COLOR_GOLD, 110), width=1)
    # Faixa vertical dourada (5px)
    draw.rectangle([0, 0, 5, box_h], fill=(*COLOR_GOLD, 255))
    
    cur_y = 14
    if badge:
        b_box_x = 18
        b_box_y = cur_y
        draw.rectangle([b_box_x, b_box_y, b_box_x + w_badge, b_box_y + 20],
                       fill=COLOR_BADGE_BG, outline=(*COLOR_GOLD, 220), width=1)
        draw.text((b_box_x + w_badge // 2, b_box_y + 10), badge, fill=(*COLOR_GOLD, 255), font=f_tag_badge, anchor="mm")
        
        if year:
            draw.text((b_box_x + w_badge + 12, b_box_y + 10), year, fill=(*COLOR_AMBER, 240), font=f_tag_year, anchor="lm")
        cur_y += 30
    else:
        cur_y += 8
        
    draw.text((18, cur_y), line1, fill=(*COLOR_WHITE, 255), font=f_tag_main)
    cur_y += 26
    draw.text((18, cur_y), line2, fill=(*COLOR_GRAY, 255), font=f_tag_sub)
    
    return patch

def create_watermark_patch():
    """Gera o patch da marca d'água permanente / selo editorial (Top-Right) com sombra reforçada para contraste sobre qualquer cena"""
    wm_w = 420
    wm_h = 60
    patch = Image.new("RGBA", (wm_w, wm_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(patch)
    
    f_wm = get_font(18, bold=True)
    f_wm_sub = get_font(12, bold=False)
    
    # Sombra reforçada sem barra sólida de fundo
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1), (1, 1), (2, 2), (-1, -1)]:
        draw.text((wm_w - 45 + dx, 10 + dy), "CÓDICE CORPORATIVO", fill=(0, 0, 0, 240), font=f_wm, anchor="rm")
        draw.text((wm_w - 45 + dx, 31 + dy), "DOSSIÊ DE INVESTIGAÇÃO · EP 01", fill=(0, 0, 0, 220), font=f_wm_sub, anchor="rm")
        
    draw.text((wm_w - 45, 10), "CÓDICE CORPORATIVO", fill=(*COLOR_WHITE, 255), font=f_wm, anchor="rm")
    draw.text((wm_w - 45, 31), "DOSSIÊ DE INVESTIGAÇÃO · EP 01", fill=(*COLOR_GRAY, 240), font=f_wm_sub, anchor="rm")
    
    # Ponto vermelho com sombra
    draw.ellipse([wm_w - 35 + 1, 5 + 1, wm_w - 27 + 1, 13 + 1], fill=(0, 0, 0, 220))
    draw.ellipse([wm_w - 35, 5, wm_w - 27, 13], fill=(*COLOR_GOLD, 255))
    
    return patch

def render_clip(base_img, duration_sec, output_path, hud_data=None,
                zoom_in=True, fade_in=False, fade_out=False,
                is_opening=False, show_wm=True, focus_y="center",
                skip_if_exists=False):
    if skip_if_exists and output_path.exists():
        print(f"✓ Reutilizando clipe já existente: {output_path.name}")
        return
        
    num_frames = int(duration_sec * FPS)
    
    hud_patch = create_hud_card_patch(hud_data) if hud_data else None
    wm_patch = create_watermark_patch()
    
    hud_timing = {"in_start": 0.8, "in_dur": 0.7, "hold_dur": 5.0, "out_dur": 0.7}
    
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
        
        # Ken Burns suave
        if zoom_in:
            scale = 1.0 + 0.05 * progress
        else:
            scale = 1.05 - 0.05 * progress
            
        crop_w = int(WIDTH / scale)
        crop_h = int(HEIGHT / scale)
        crop_x = (WIDTH - crop_w) // 2
        
        # Preservar o enquadramento de cabeça no topo durante o movimento de câmera
        if focus_y == "top":
            crop_y = 0
        elif focus_y == "bottom":
            crop_y = HEIGHT - crop_h
        else:
            crop_y = (HEIGHT - crop_h) // 2
            
        frame = base_rgba.crop((crop_x, crop_y, crop_x + crop_w, crop_y + crop_h))
        frame = frame.resize((WIDTH, HEIGHT), Image.Resampling.BILINEAR)
        
        # Sem barra preta: preenchimento total
        # Watermark dinâmica
        wm_op = get_watermark_opacity(t, is_opening=is_opening, show_wm=show_wm)
        if wm_op > 0:
            paste_animated_patch(frame, wm_patch, WIDTH - 420 - 45, 16, wm_op, offset_x=0, offset_y=0)
            
        # HUD Top-Left animado
        if hud_patch:
            hud_op, hud_ox, _ = compute_motion(t, hud_timing["in_start"], hud_timing["in_dur"],
                                               hud_timing["hold_dur"], hud_timing["out_dur"],
                                               slide_dist=30, direction="x")
            paste_animated_patch(frame, hud_patch, 45, 26, hud_op, offset_x=hud_ox, offset_y=0)
            
        frame_rgb = frame.convert("RGB")
        
        # Stinger: Fade-in do preto
        if fade_in and f < 14:
            alpha = f / 14.0
            frame_rgb = Image.blend(black_frame, frame_rgb, alpha)
            
        # Stinger: Dip to Black
        if fade_out and f >= num_frames - 12:
            alpha = (num_frames - 1 - f) / 12.0
            frame_rgb = Image.blend(black_frame, frame_rgb, alpha)
            
        proc.stdin.write(frame_rgb.tobytes())
        
    proc.stdin.close()
    proc.wait()
    print(f"✓ Renderizado: {output_path.name} ({duration_sec:.1f}s)")

def get_audio_duration(path):
    cmd = [FFMPEG, "-i", str(path)]
    res = subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    for line in res.stderr.splitlines():
        if "Duration:" in line:
            dur_str = line.split("Duration:")[1].split(",")[0].strip()
            h, m, s = dur_str.split(":")
            return float(h)*3600 + float(m)*60 + float(s)
    return 10.0

def main():
    print("=== PRODUZINDO VÍDEO DO ATO 2: A GÊNESE & A AUDÁCIA DE BERLIM ===")
    
    # 1. Carregar imagens do Ato 2
    img_capa = Image.open(IMG_DIR / "capa_ato2.jpg").convert("RGB")
    img_c1 = Image.open(IMG_DIR / "adolf_dassler_lavanderia_1920.jpg").convert("RGB")
    img_c2_a = Image.open(IMG_DIR / "adi_dassler_sucata_militar_1920.jpg").convert("RGB")
    img_c2_b = Image.open(IMG_DIR / "adi_dassler_atleta.jpg").convert("RGB")
    img_c3 = Image.open(IMG_DIR / "rudolf_dassler_jovem.jpg").convert("RGB")
    img_c4 = Image.open(IMG_DIR / "fabrica_dassler_1928.jpg").convert("RGB")
    img_c5 = Image.open(IMG_DIR / "berlim_estadio_olimpico_1936.jpg").convert("RGB")
    img_c6_a = Image.open(IMG_DIR / "jesse_owens_spikes_1936.jpg").convert("RGB")
    img_c6_b = Image.open(IMG_DIR / "jesse_owens_podio_1936.jpg").convert("RGB")
    
    canvas_capa = fit_to_canvas(img_capa)
    canvas_c1 = fit_to_canvas(img_c1)
    canvas_c2_a = fit_to_canvas(img_c2_a)
    canvas_c2_b = fit_to_canvas(img_c2_b, anchor_y="top")
    canvas_c3 = fit_to_canvas(img_c3, anchor_y="top")
    canvas_c4 = fit_to_canvas(img_c4)
    canvas_c5 = fit_to_canvas(img_c5)
    canvas_c6_a = fit_to_canvas(img_c6_a)
    canvas_c6_b = fit_to_canvas(img_c6_b, anchor_y="top_head")
    
    # 2. Durações dos áudios
    durs = {
        "c1": get_audio_duration(AUDIO_DIR / "cena_01_origens_lavanderia.mp3"),
        "c2_a": get_audio_duration(AUDIO_DIR / "cena_02_a_sucata_militar.mp3"),
        "c2_b": get_audio_duration(AUDIO_DIR / "cena_02_b_obsessao_biomecanica.mp3"),
        "c3": get_audio_duration(AUDIO_DIR / "cena_03_rudolf_chegada.mp3"),
        "c4": get_audio_duration(AUDIO_DIR / "cena_04_registro_fabrica_expansao.mp3"),
        "c5": get_audio_duration(AUDIO_DIR / "cena_05_berlim_sombra_politica.mp3"),
        "c6_a": get_audio_duration(AUDIO_DIR / "cena_06_a_jesse_owens_spikes.mp3"),
        "c6_b": get_audio_duration(AUDIO_DIR / "cena_06_b_jesse_owens_podio.mp3"),
    }
    
    # 3. Renderização de cada cena
    # Capa do Ato 2 (Title Card / Poster Oficial 16:9)
    dur_capa = 3.5
    v_capa = VIDEO_DIR / "v_capa_ato2.mp4"
    render_clip(canvas_capa, dur_capa, v_capa, hud_data=None, zoom_in=True, fade_in=True, fade_out=True, is_opening=False, show_wm=False)
    
    # Cena 01: A Lavanderia de Pauline
    hud_01 = {
        "line1": "A LAVANDERIA DE PAULINE DASSLER",
        "line2": "O Berço da Dinastia do Calçado Alemão",
        "badge": "GÊNESE CORPORATIVA",
        "year": "1920 · BAVIERA"
    }
    v_c1 = VIDEO_DIR / "v_cena_01.mp4"
    render_clip(canvas_c1, durs["c1"], v_c1, hud_data=hud_01, zoom_in=True, fade_in=True, fade_out=False, is_opening=True, show_wm=True, skip_if_exists=False)
    
    # Cena 02-A: Sucata Militar
    hud_02_a = {
        "line1": "SUCATA DE GUERRA & INOVAÇÃO",
        "line2": "Pneus de Trincheira e Travas Forjadas à Mão",
        "badge": "ENGENHARIA BIOMECÂNICA",
        "year": "1922 · PROTÓTIPOS"
    }
    v_c2_a = VIDEO_DIR / "v_cena_02_a.mp4"
    render_clip(canvas_c2_a, durs["c2_a"], v_c2_a, hud_data=hud_02_a, zoom_in=True, fade_in=False, fade_out=False, is_opening=False, show_wm=True, skip_if_exists=False)
    
    # Cena 02-B: Adolf Dassler Atleta na Pista (Enquadramento superior para mostrar rosto e postura)
    hud_02_b = {
        "line1": "ADOLF DASSLER NA PISTA",
        "line2": "O Prolongamento Anatômico do Pé do Atleta",
        "badge": "O ARTESÃO OBSESSIVO",
        "year": "ANOS 1920 · HERZOGENAURACH"
    }
    v_c2_b = VIDEO_DIR / "v_cena_02_b.mp4"
    render_clip(canvas_c2_b, durs["c2_b"], v_c2_b, hud_data=hud_02_b, zoom_in=False, fade_in=False, fade_out=False, is_opening=False, show_wm=True, focus_y="top", skip_if_exists=False)
    
    # Cena 03: Rudolf Dassler - O Vendedor Magnético (Enquadramento superior com rosto e olhar completo)
    hud_03 = {
        "line1": "RUDOLF DASSLER · O VENDEDOR",
        "line2": "O Carisma Comercial que Tirou a Fábrica da Lavanderia",
        "badge": "ALIANÇA ESTRATÉGICA",
        "year": "1924 · FORMAÇÃO"
    }
    v_c3 = VIDEO_DIR / "v_cena_03.mp4"
    render_clip(canvas_c3, durs["c3"], v_c3, hud_data=hud_03, zoom_in=True, fade_in=False, fade_out=False, is_opening=False, show_wm=True, focus_y="top", skip_if_exists=False)
    
    # Cena 04: Fábrica Dassler 1928 em Expansão
    hud_04 = {
        "line1": "GEBRÜDER DASSLER SCHUHFABRIK",
        "line2": "A Fábrica dos Irmãos com Equipe de Operários e Chaminés Industriais",
        "badge": "REGISTRO HISTÓRICO",
        "year": "1º DE JULHO DE 1924"
    }
    v_c4 = VIDEO_DIR / "v_cena_04.mp4"
    render_clip(canvas_c4, durs["c4"], v_c4, hud_data=hud_04, zoom_in=False, fade_in=False, fade_out=False, is_opening=False, show_wm=True, skip_if_exists=False)
    
    # Cena 05: Berlim 1936 & A Sombra Política
    hud_05 = {
        "line1": "OLYMPIASTADION BERLIN (1936)",
        "line2": "A Filiação por Oportunismo Comercial e a Máquina de Propaganda",
        "badge": "PROPAGANDA DO REICH",
        "year": "1933 · 1936 · BERLIM"
    }
    v_c5 = VIDEO_DIR / "v_cena_05.mp4"
    render_clip(canvas_c5, durs["c5"], v_c5, hud_data=hud_05, zoom_in=True, fade_in=False, fade_out=False, is_opening=False, show_wm=True, skip_if_exists=False)
    
    # Cena 06-A: As Sapatilhas de Jesse Owens
    hud_06_a = {
        "line1": "AS SAPATILHAS DASSLER DE JESSE OWENS",
        "line2": "Travas de Metal Forjadas à Mão que Entraram para a História",
        "badge": "ACERVO HISTÓRICO REAL",
        "year": "AGOSTO DE 1936 · BERLIM"
    }
    v_c6_a = VIDEO_DIR / "v_cena_06_a.mp4"
    render_clip(canvas_c6_a, durs["c6_a"], v_c6_a, hud_data=hud_06_a, zoom_in=False, fade_in=False, fade_out=False, is_opening=False, show_wm=True, skip_if_exists=False)
    
    # Cena 06-B: Jesse Owens no Pódio Olímpico
    hud_06_b = {
        "line1": "JESSE OWENS · 4 MEDALHAS DE OURO",
        "line2": "O Salto de 10.000 para 200.000 Pares/Ano e a Glória Global dos Dassler",
        "badge": "CONQUISTA HISTÓRICA",
        "year": "BERLIM 1936"
    }
    v_c6_b = VIDEO_DIR / "v_cena_06_b.mp4"
    render_clip(canvas_c6_b, durs["c6_b"], v_c6_b, hud_data=hud_06_b, zoom_in=True, fade_in=False, fade_out=True, is_opening=False, show_wm=True, focus_y="top", skip_if_exists=False)
    
    # 4. Concatenar clipes de vídeo (incluindo a Capa do Ato 2)
    concat_list = VIDEO_DIR / "concat_list.txt"
    clips = [v_capa, v_c1, v_c2_a, v_c2_b, v_c3, v_c4, v_c5, v_c6_a, v_c6_b]
    with open(concat_list, "w") as f:
        for c in clips:
            f.write(f"file '{c.resolve()}'\n")
            
    video_only = VIDEO_DIR / "video_raw_concat.mp4"
    cmd_cat = [
        FFMPEG, "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", str(concat_list),
        "-c", "copy",
        str(video_only)
    ]
    subprocess.run(cmd_cat, check=True)
    print("✓ Trilha de vídeo concatenada.")
    
    # 5. Concatenar áudios de narração com silêncio de 3.5s na Capa
    audio_capa = VIDEO_DIR / "audio_capa_silencio.mp3"
    cmd_silence = [
        FFMPEG, "-y",
        "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
        "-t", str(dur_capa),
        "-c:a", "libmp3lame",
        "-b:a", "48k",
        str(audio_capa)
    ]
    subprocess.run(cmd_silence, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    
    audio_concat_list = VIDEO_DIR / "audio_concat_list.txt"
    audios = [
        audio_capa,
        AUDIO_DIR / "cena_01_origens_lavanderia.mp3",
        AUDIO_DIR / "cena_02_a_sucata_militar.mp3",
        AUDIO_DIR / "cena_02_b_obsessao_biomecanica.mp3",
        AUDIO_DIR / "cena_03_rudolf_chegada.mp3",
        AUDIO_DIR / "cena_04_registro_fabrica_expansao.mp3",
        AUDIO_DIR / "cena_05_berlim_sombra_politica.mp3",
        AUDIO_DIR / "cena_06_a_jesse_owens_spikes.mp3",
        AUDIO_DIR / "cena_06_b_jesse_owens_podio.mp3",
    ]
    with open(audio_concat_list, "w") as f:
        for a in audios:
            f.write(f"file '{a.resolve()}'\n")
            
    voice_full = VIDEO_DIR / "voice_full.mp3"
    cmd_audio_cat = [
        FFMPEG, "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", str(audio_concat_list),
        "-c", "copy",
        str(voice_full)
    ]
    subprocess.run(cmd_audio_cat, check=True)
    print("✓ Narração completa concatenada.")
    
    # 6. Gerar trilha sonora ambiente com sub-bass cinematográfico no título
    total_dur = dur_capa + sum(durs.values())
    ambient_audio = VIDEO_DIR / "ambient_drone.mp3"
    sr = 44100
    t = np.linspace(0, total_dur, int(sr * total_dur), False)
    f1 = 55.0 + 0.3 * np.sin(2 * np.pi * 0.08 * t)
    f2 = 82.4 + 0.2 * np.sin(2 * np.pi * 0.06 * t)
    f3 = 110.0 + 0.4 * np.cos(2 * np.pi * 0.1 * t)
    drone = (0.35 * np.sin(2 * np.pi * f1 * t) + 0.25 * np.sin(2 * np.pi * f2 * t) + 0.18 * np.sin(2 * np.pi * f3 * t))
    drone = drone / np.max(np.abs(drone)) * 0.18
    
    # Sub-bass cinematográfico na entrada da capa (t < dur_capa)
    boom_mask = t < dur_capa
    t_boom = t[boom_mask]
    f_boom = 58.0 * np.exp(-0.35 * t_boom)
    boom_env = np.exp(-0.95 * t_boom)
    drone[boom_mask] += 0.35 * np.sin(2 * np.pi * f_boom * t_boom) * boom_env
    
    fade_len = int(sr * 2.0)
    drone[:fade_len] *= np.linspace(0, 1, fade_len)
    drone[-fade_len:] *= np.linspace(1, 0, fade_len)
    raw_path = VIDEO_DIR / "temp_drone.raw"
    with open(raw_path, "wb") as f:
        f.write((drone * 32767).astype(np.int16).tobytes())
    cmd_drone = [
        FFMPEG, "-y", "-f", "s16le", "-ar", "44100", "-ac", "1",
        "-i", str(raw_path), "-c:a", "libmp3lame", "-b:a", "192k", str(ambient_audio)
    ]
    subprocess.run(cmd_drone, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if raw_path.exists():
        raw_path.unlink()
        
    # 7. Mixagem final e exportação
    cmd_final = [
        FFMPEG, "-y",
        "-i", str(video_only),
        "-i", str(voice_full),
        "-i", str(ambient_audio),
        "-filter_complex", "[1:a]volume=1.0[v1];[2:a]volume=0.22[v2];[v1][v2]amix=inputs=2:duration=first:dropout_transition=2[aout]",
        "-map", "0:v",
        "-map", "[aout]",
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        str(FINAL_VIDEO)
    ]
    print("Exportando vídeo final do Ato 2...")
    subprocess.run(cmd_final, check=True)
    print(f"🎉 VÍDEO DO ATO 2 RENDERIZADO COM SUCESSO EM: {FINAL_VIDEO}")

if __name__ == "__main__":
    main()
