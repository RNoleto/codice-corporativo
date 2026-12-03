import os
import subprocess
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import imageio_ffmpeg

BASE_DIR = Path(__file__).resolve().parent.parent
PROD_DIR = BASE_DIR / "producao" / "ato1"
AUDIO_DIR = PROD_DIR / "audio"
IMG_DIR = PROD_DIR / "imagens"
VIDEO_DIR = PROD_DIR / "video"
FINAL_VIDEO = BASE_DIR / "video_ato1_adidas_vs_puma.mp4"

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

def fit_to_canvas(img, target_w=WIDTH, target_h=HEIGHT):
    orig_w, orig_h = img.size
    ratio = max(target_w / orig_w, target_h / orig_h)
    new_w, new_h = int(orig_w * ratio), int(orig_h * ratio)
    resized = img.resize((new_w, new_h), Image.Resampling.LANCZOS)
    left = (new_w - target_w) // 2
    top = (new_h - target_h) // 2
    cropped = resized.crop((left, top, left + target_w, top + target_h))
    return cropped

def get_watermark_opacity(t, is_opening=False, show_wm=True):
    """
    Controla a opacidade da marca d'água permanente:
    - Se show_wm=False (ex: Title Card final): opacidade 0.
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

# =============================================================================
# CURVA DE ANIMAÇÃO CINEMATOGRÁFICA (EASE-OUT ENTRADA / EASE-IN SAÍDA)
# =============================================================================
def compute_motion(t, in_start, in_dur, hold_dur, out_dur, slide_dist=30, direction="x"):
    """
    Calcula (opacity, offset_x, offset_y) para entrada e saída suaves no ritmo do vídeo:
    - Antes de in_start: opacidade 0
    - Durante in_dur: surge suavemente deslizando com curva cubic ease-out
    - Durante hold_dur: permanece estático e 100% legível (leitura do espectador)
    - Durante out_dur: desaparece suavemente com fade e slide sutil
    - Após o ciclo: opacidade 0 (deixando o vídeo respirar sem poluição estática)
    """
    t_in_end = in_start + in_dur
    t_hold_end = t_in_end + hold_dur
    t_out_end = t_hold_end + out_dur
    
    if t < in_start:
        ox = -slide_dist if direction == "x" else 0
        oy = slide_dist if direction == "y" else 0
        return 0.0, ox, oy
    elif t < t_in_end:
        p = (t - in_start) / in_dur
        eased = 1.0 - (1.0 - p) ** 3  # Cubic ease-out
        ox = int(-slide_dist * (1.0 - eased)) if direction == "x" else 0
        oy = int(slide_dist * (1.0 - eased)) if direction == "y" else 0
        return eased, ox, oy
    elif t < t_hold_end:
        return 1.0, 0, 0
    elif t < t_out_end:
        p = (t - t_hold_end) / out_dur
        eased = p * p  # Quad ease-in
        ox = int(slide_dist * eased) if direction == "x" else 0
        oy = int(slide_dist * eased) if direction == "y" else 0
        return 1.0 - eased, ox, oy
    else:
        ox = slide_dist if direction == "x" else 0
        oy = slide_dist if direction == "y" else 0
        return 0.0, ox, oy

def paste_animated_patch(canvas_rgba, patch_rgba, x, y, opacity, offset_x=0, offset_y=0):
    """
    Aplica o patch RGBA sobre a tela com opacidade dinâmica e deslocamento de movimento.
    """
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

# =============================================================================
# CONSTRUTORES DE COMPONENTES VISUAIS (PATCHES RGBA)
# =============================================================================
def create_hud_card_patch(hud_data):
    """Gera o patch RGBA autocontido do HUD de geolocalização & época (Top-Left)"""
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
    
    # Criar patch com sombra embutida (3px de margem)
    patch = Image.new("RGBA", (box_w + 10, box_h + 10), (0, 0, 0, 0))
    draw = ImageDraw.Draw(patch)
    
    # Sombra
    draw.rectangle([3, 3, box_w + 3, box_h + 3], fill=(0, 0, 0, 130))
    # Fundo Glassmorphism
    draw.rectangle([0, 0, box_w, box_h], fill=COLOR_CARD_BG, outline=(*COLOR_GOLD, 110), width=1)
    # Faixa vertical dourada (5px)
    draw.rectangle([0, 0, 5, box_h], fill=(*COLOR_GOLD, 255))
    
    # Andar 1: Badge + Ano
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
        
    # Andar 2: Título Principal
    draw.text((18, cur_y), line1, fill=(*COLOR_WHITE, 255), font=f_tag_main)
    cur_y += 26
    # Andar 3: Subtítulo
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
    
    # Sombra reforçada sem barra sólida
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1), (1, 1), (2, 2)]:
        draw.text((wm_w - 45 + dx, 10 + dy), "CÓDICE CORPORATIVO", fill=(0, 0, 0, 210), font=f_wm, anchor="rm")
        draw.text((wm_w - 45 + dx, 31 + dy), "DOSSIÊ DE INVESTIGAÇÃO · EP 01", fill=(0, 0, 0, 190), font=f_wm_sub, anchor="rm")
        
    draw.text((wm_w - 45, 10), "CÓDICE CORPORATIVO", fill=(*COLOR_WHITE, 255), font=f_wm, anchor="rm")
    draw.text((wm_w - 45, 31), "DOSSIÊ DE INVESTIGAÇÃO · EP 01", fill=(*COLOR_GRAY, 240), font=f_wm_sub, anchor="rm")
    
    # Ponto vermelho
    draw.ellipse([wm_w - 35 + 1, 5 + 1, wm_w - 27 + 1, 13 + 1], fill=(0, 0, 0, 200))
    draw.ellipse([wm_w - 35, 5, wm_w - 27, 13], fill=(*COLOR_GOLD, 255))
    
    return patch

def create_cta_patch():
    """Gera o patch do Call to Action Tático (Acesso ao Arquivo / Inscreva-se)"""
    card_w = 560
    card_h = 86
    patch = Image.new("RGBA", (card_w + 10, card_h + 10), (0, 0, 0, 0))
    draw = ImageDraw.Draw(patch)
    
    f_tag = get_font(10, bold=True)
    f_main = get_font(15, bold=True)
    f_sub = get_font(12, bold=False)
    f_btn = get_font(12, bold=True)
    
    # Sombra
    draw.rectangle([3, 3, card_w + 3, card_h + 3], fill=(0, 0, 0, 140))
    # Fundo Glassmorphism
    draw.rectangle([0, 0, card_w, card_h], fill=COLOR_CARD_BG, outline=(*COLOR_GOLD, 120), width=1)
    # Faixa lateral Vermelha
    draw.rectangle([0, 0, 5, card_h], fill=(*COLOR_GOLD, 255))
    
    # Tag CANAL OFICIAL
    b_w = 110
    draw.rectangle([18, 12, 18 + b_w, 30], fill=COLOR_BADGE_BG, outline=(*COLOR_GOLD, 180), width=1)
    draw.text((18 + b_w // 2, 21), "CANAL OFICIAL", fill=(*COLOR_AMBER, 255), font=f_tag, anchor="mm")
    
    draw.ellipse([18 + b_w + 10, 17, 18 + b_w + 18, 25], fill=(*COLOR_GOLD, 255))
    draw.text((18 + b_w + 24, 21), "DESCLASSIFIQUE NOVOS DOSSIÊS", fill=(*COLOR_GRAY, 220), font=f_tag, anchor="lm")
    
    # Textos
    draw.text((18, 42), "INSCREVA-SE NO CÓDICE CORPORATIVO", fill=(*COLOR_WHITE, 255), font=f_main)
    draw.text((18, 63), "Ative o sino para acompanhar novos impérios e quedas", fill=(*COLOR_GRAY, 230), font=f_sub)
    
    # Botão de Ação
    btn_w = 125
    btn_h = 32
    btn_x = card_w - btn_w - 18
    btn_y = (card_h - btn_h) // 2
    draw.rectangle([btn_x, btn_y, btn_x + btn_w, btn_y + btn_h], fill=(160, 25, 25, 240), outline=(*COLOR_GOLD, 255), width=1)
    draw.text((btn_x + btn_w // 2, btn_y + btn_h // 2), "INSCREVER-SE", fill=(*COLOR_WHITE, 255), font=f_btn, anchor="mm")
    
    return patch

def create_lower_third_patch(name, dates, role, width=520, height=115):
    """Gera o patch de Lower Third biográfico oficial (LT-01)"""
    patch = Image.new("RGBA", (width + 10, height + 10), (0, 0, 0, 0))
    draw = ImageDraw.Draw(patch)
    
    f_name = get_font(26, bold=True)
    f_desc = get_font(16, bold=False)
    f_brand = get_font(17, bold=True)
    
    # Sombra
    draw.rectangle([3, 3, width + 3, height + 3], fill=(0, 0, 0, 140))
    # Fundo Glassmorphism
    draw.rectangle([0, 0, width, height], fill=COLOR_CARD_BG, outline=COLOR_GOLD, width=1)
    # Faixa lateral Ouro
    draw.rectangle([0, 0, 5, height], fill=COLOR_GOLD)
    
    draw.text((22, 16), name, fill=COLOR_WHITE, font=f_name)
    draw.text((22, 52), dates, fill=COLOR_GRAY, font=f_desc)
    draw.text((22, 80), role, fill=COLOR_AMBER, font=f_brand)
    
    return patch

def create_banner_patch(text, width=400, height=44):
    """Gera o patch da faixa central superior de conflito"""
    patch = Image.new("RGBA", (width + 10, height + 10), (0, 0, 0, 0))
    draw = ImageDraw.Draw(patch)
    f_center = get_font(16, bold=True)
    
    draw.rectangle([3, 3, width + 3, height + 3], fill=(0, 0, 0, 140))
    draw.rectangle([0, 0, width, height], fill=(12, 16, 22), outline=COLOR_GOLD, width=1)
    draw.text((width // 2, height // 2), text, fill=COLOR_WHITE, font=f_center, anchor="mm")
    return patch

def create_split_screen_base(img_left_path, img_right_path):
    """Cria a base do split screen (fotos dos irmãos e linha divisória) sem os cards estáticos"""
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (8, 10, 12))
    half_w = WIDTH // 2 - 3
    
    # Adolf Dassler (Esquerda)
    im_l = Image.open(img_left_path).convert("RGB")
    ratio_l = max(half_w / im_l.width, HEIGHT / im_l.height)
    nl_w, nl_h = int(im_l.width * ratio_l), int(im_l.height * ratio_l)
    im_l_res = im_l.resize((nl_w, nl_h), Image.Resampling.LANCZOS)
    cl_x = (nl_w - half_w) // 2
    cl_y = (nl_h - HEIGHT) // 2
    im_l_crop = im_l_res.crop((cl_x, cl_y, cl_x + half_w, cl_y + HEIGHT))
    enhancer_l = ImageEnhance.Color(im_l_crop)
    im_l_crop = enhancer_l.enhance(0.85)
    canvas.paste(im_l_crop, (0, 0))
    
    # Rudolf Dassler (Direita)
    im_r = Image.open(img_right_path).convert("RGB")
    ratio_r = max(half_w / im_r.width, HEIGHT / im_r.height)
    nr_w, nr_h = int(im_r.width * ratio_r), int(im_r.height * ratio_r)
    im_r_res = im_r.resize((nr_w, nr_h), Image.Resampling.LANCZOS)
    cr_x = (nr_w - half_w) // 2
    cr_y = (nr_h - HEIGHT) // 2
    im_r_crop = im_r_res.crop((cr_x, cr_y, cr_x + half_w, cl_y + HEIGHT))
    canvas.paste(im_r_crop, (WIDTH // 2 + 3, 0))
    
    draw = ImageDraw.Draw(canvas)
    # Linha divisória central dourada (4px)
    draw.rectangle([WIDTH // 2 - 2, 0, WIDTH // 2 + 2, HEIGHT], fill=COLOR_GOLD)
    
    return canvas

def create_brands_graphic():
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (10, 12, 15))
    draw = ImageDraw.Draw(canvas)
    
    draw.line([WIDTH // 2, 90, WIDTH // 2, HEIGHT - 110], fill=COLOR_GOLD, width=2)
    
    f_h1 = get_font(34, bold=True)
    f_h2 = get_font(18, bold=False)
    draw.text((WIDTH // 2, 50), "A GÊNESE DE DOIS IMPÉRIOS GLOBAIS", fill=COLOR_WHITE, font=f_h1, anchor="mm")
    
    f_brand_big = get_font(48, bold=True)
    f_data = get_font(21, bold=True)
    
    # Adidas
    draw.rectangle([140, 140, WIDTH // 2 - 80, HEIGHT - 150], fill=(16, 20, 26), outline=(60, 80, 100), width=1)
    draw.rectangle([140, 140, 146, HEIGHT - 150], fill=COLOR_GOLD)
    draw.text((WIDTH // 4 + 30, 205), "ADIDAS", fill=COLOR_WHITE, font=f_brand_big, anchor="mm")
    draw.text((WIDTH // 4 + 30, 260), "Fundada por Adolf Dassler em 1949", fill=COLOR_GRAY, font=f_h2, anchor="mm")
    
    draw.line([200, 310, WIDTH // 2 - 140, 310], fill=(60, 80, 100), width=1)
    draw.text((180, 360), "• Sede: Herzogenaurach (Margem Sul)", fill=(215, 220, 225), font=f_data)
    draw.text((180, 420), "• Símbolo: Três Listras (Compradas da Karhu)", fill=(215, 220, 225), font=f_data)
    draw.text((180, 480), "• Faturamento Atual: ~€ 21,4 Bilhões/ano", fill=COLOR_GOLD, font=f_data)
    draw.text((180, 540), "• Valor de Mercado: ~€ 42 Bilhões", fill=COLOR_GOLD, font=f_data)
    draw.text((180, 610), "Posição: 2ª Maior Força Esportiva do Mundo", fill=(100, 180, 255), font=f_data)
    
    # Puma
    draw.rectangle([WIDTH // 2 + 80, 140, WIDTH - 140, HEIGHT - 150], fill=(22, 18, 16), outline=(100, 80, 60), width=1)
    draw.rectangle([WIDTH // 2 + 80, 140, WIDTH // 2 + 86, HEIGHT - 150], fill=COLOR_AMBER)
    draw.text((3 * WIDTH // 4 - 30, 205), "PUMA", fill=COLOR_WHITE, font=f_brand_big, anchor="mm")
    draw.text((3 * WIDTH // 4 - 30, 260), "Fundada por Rudolf Dassler em 1948 (ex-RUDA)", fill=COLOR_GRAY, font=f_h2, anchor="mm")
    
    draw.line([WIDTH // 2 + 140, 310, WIDTH - 200, 310], fill=(100, 80, 60), width=1)
    draw.text((WIDTH // 2 + 120, 360), "• Sede: Herzogenaurach (Margem Norte)", fill=(220, 215, 210), font=f_data)
    draw.text((WIDTH // 2 + 120, 420), "• Símbolo: O Felino Saltador (Formstrip)", fill=(220, 215, 210), font=f_data)
    draw.text((WIDTH // 2 + 120, 480), "• Faturamento Atual: ~€ 8,6 Bilhões/ano", fill=COLOR_AMBER, font=f_data)
    draw.text((WIDTH // 2 + 120, 540), "• Valor de Mercado: ~€ 6,5 Bilhões", fill=COLOR_AMBER, font=f_data)
    draw.text((WIDTH // 2 + 120, 610), "Posição: Ícone Global em Futebol & Cultura Pop", fill=(255, 160, 80), font=f_data)
    
    f_foot = get_font(19, bold=True)
    draw.rectangle([WIDTH // 2 - 380, HEIGHT - 110, WIDTH // 2 + 380, HEIGHT - 65], fill=(12, 16, 22), outline=COLOR_GOLD, width=1)
    draw.text((WIDTH // 2, HEIGHT - 87), "O ÓDIO FRATERNAL MAIS LUCRATIVO DA HISTÓRIA MODERNA", fill=COLOR_WHITE, font=f_foot, anchor="mm")
    
    return canvas

def create_title_card():
    dossie_path = IMG_DIR / "cena_05_b_composta.jpg"
    if dossie_path.exists():
        img = Image.open(dossie_path).convert("RGB")
        return fit_to_canvas(img)
        
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (6, 8, 10))
    draw = ImageDraw.Draw(canvas)
    
    font_eyebrow = get_font(22, bold=True)
    font_title = get_font(70, bold=True)
    font_sub = get_font(28, bold=False)
    font_tag = get_font(18, bold=True)
    
    draw.text((WIDTH // 2, HEIGHT // 2 - 145), "SISTEMA EDITORIAL APRESENTA", fill=COLOR_GRAY, font=font_eyebrow, anchor="mm")
    draw.line([WIDTH // 2 - 380, HEIGHT // 2 - 95, WIDTH // 2 + 380, HEIGHT // 2 - 95], fill=COLOR_GOLD, width=2)
    draw.text((WIDTH // 2, HEIGHT // 2 - 25), "CÓDICE CORPORATIVO", fill=COLOR_WHITE, font=font_title, anchor="mm")
    draw.line([WIDTH // 2 - 380, HEIGHT // 2 + 45, WIDTH // 2 + 380, HEIGHT // 2 + 45], fill=COLOR_GOLD, width=2)
    draw.text((WIDTH // 2, HEIGHT // 2 + 95), "EPISÓDIO 01 · A GUERRA DE ADIDAS E PUMA", fill=COLOR_AMBER, font=font_sub, anchor="mm")
    draw.text((WIDTH // 2, HEIGHT // 2 + 150), "A ANATOMIA DO PODER, DA GANÂNCIA E DOS NEGÓCIOS", fill=(160, 170, 165), font=font_tag, anchor="mm")
    
    return canvas

# =============================================================================
# RENDERIZADOR PRINCIPAL DE CLIPES COM MOTION GRAPHICS DINÂMICOS
# =============================================================================
def render_clip(base_img, duration_sec, output_path, hud_data=None, show_cta=False,
                split_mode=False, zoom_in=True, fade_in=False, fade_out=False,
                is_opening=False, show_wm=True, skip_if_exists=False):
    if skip_if_exists and output_path.exists() and output_path.stat().st_size > 0:
        print(f"⏩ Pulando (já existe): {output_path.name}")
        return
        
    num_frames = int(duration_sec * FPS)
    
    # 1. Preparar patches pré-renderizados
    hud_patch = create_hud_card_patch(hud_data) if hud_data else None
    wm_patch = create_watermark_patch()
    cta_patch = create_cta_patch() if show_cta else None
    
    # Patches exclusivos para o split-screen de Adolf e Rudolf
    lt_adolf_patch = None
    lt_rudolf_patch = None
    banner_patch = None
    if split_mode:
        lt_adolf_patch = create_lower_third_patch("ADOLF (ADI) DASSLER", "O Artesão Silencioso · (1900–1978)", "ENGENHEIRO TÉCNICO · FUNDOU A ADIDAS")
        lt_rudolf_patch = create_lower_third_patch("RUDOLF (RUDI) DASSLER", "O Vendedor Carismático · (1898–1974)", "DIRETOR COMERCIAL · FUNDOU A PUMA")
        banner_patch = create_banner_patch("IRMÃOS DASSLER · CISÃO DE 1948")
    
    # 2. Configurações de tempo de animação (ritmo de leitura e saída suave)
    # HUD Top-Left: surge em 0.8s, permanece ~5.0s, desaparece suavemente
    hud_timing = {"in_start": 0.8, "in_dur": 0.7, "hold_dur": 5.0, "out_dur": 0.7}
    
    # CTA Tático: surge em 2.0s, permanece ~4.8s, desaparece suavemente
    cta_timing = {"in_start": 2.0, "in_dur": 0.8, "hold_dur": 4.8, "out_dur": 0.8}
    
    # Split Lower Thirds: surgem em 0.8s, permanecem ~6.0s, desaparecem em 8.4s
    split_timing = {"in_start": 0.8, "in_dur": 0.8, "hold_dur": 6.0, "out_dur": 0.8}
    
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
        
        # Ken Burns contínuo lento
        if zoom_in:
            scale = 1.0 + 0.05 * progress
        else:
            scale = 1.05 - 0.05 * progress
            
        crop_w = int(WIDTH / scale)
        crop_h = int(HEIGHT / scale)
        crop_x = (WIDTH - crop_w) // 2
        crop_y = (HEIGHT - crop_h) // 2
        
        frame = base_rgba.crop((crop_x, crop_y, crop_x + crop_w, crop_y + crop_h))
        frame = frame.resize((WIDTH, HEIGHT), Image.Resampling.BILINEAR)
        
        # Sem barras pretas artificiais: a imagem preenche a tela inteira com clareza cinemática
        
        # A) Watermark com opacidade dinâmica (visível na abertura, fixa sutil no restante sem barra preta)
        wm_op = get_watermark_opacity(t, is_opening=is_opening, show_wm=show_wm)
        if wm_op > 0:
            paste_animated_patch(frame, wm_patch, WIDTH - 420 - 45, 16, wm_op, offset_x=0, offset_y=0)
        
        # B) HUD Top-Left (surge suavemente, entrega a informação e desaparece)
        if hud_patch:
            hud_op, hud_ox, _ = compute_motion(t, hud_timing["in_start"], hud_timing["in_dur"],
                                               hud_timing["hold_dur"], hud_timing["out_dur"],
                                               slide_dist=30, direction="x")
            paste_animated_patch(frame, hud_patch, 45, 26, hud_op, offset_x=hud_ox, offset_y=0)
            
        # C) Lower Thirds do Split Screen (surgem deslizando de baixo e desaparecem)
        if split_mode:
            sp_op, _, sp_oy = compute_motion(t, split_timing["in_start"], split_timing["in_dur"],
                                             split_timing["hold_dur"], split_timing["out_dur"],
                                             slide_dist=30, direction="y")
            # Adolf (Esquerda)
            paste_animated_patch(frame, lt_adolf_patch, 55, HEIGHT - 215, sp_op, offset_x=0, offset_y=sp_oy)
            # Rudolf (Direita)
            paste_animated_patch(frame, lt_rudolf_patch, WIDTH // 2 + 45, HEIGHT - 215, sp_op, offset_x=0, offset_y=sp_oy)
            # Faixa Central
            banner_op, _, _ = compute_motion(t, split_timing["in_start"] + 0.2, 0.6, split_timing["hold_dur"] - 0.2, 0.7)
            paste_animated_patch(frame, banner_patch, WIDTH // 2 - 200, 26, banner_op, offset_x=0, offset_y=0)
            
        # D) CTA Tático (surge no momento ideal e desaparece antes da troca de cena)
        if cta_patch:
            cta_op, _, cta_oy = compute_motion(t, cta_timing["in_start"], cta_timing["in_dur"],
                                               cta_timing["hold_dur"], cta_timing["out_dur"],
                                               slide_dist=25, direction="y")
            paste_animated_patch(frame, cta_patch, WIDTH - 560 - 45, HEIGHT - 86 - 38, cta_op, offset_x=0, offset_y=cta_oy)
            
        frame_rgb = frame.convert("RGB")
        
        # Stinger: Fade-in do preto na abertura
        if fade_in and f < 14:
            alpha = f / 14.0
            frame_rgb = Image.blend(black_frame, frame_rgb, alpha)
            
        # Stinger: Dip to Black no encerramento de cena
        if fade_out and f >= num_frames - 12:
            alpha = (num_frames - 1 - f) / 12.0
            frame_rgb = Image.blend(black_frame, frame_rgb, alpha)
            
        proc.stdin.write(frame_rgb.tobytes())
        
    proc.stdin.close()
    proc.wait()
    print(f"✓ Renderizado com movimento: {output_path.name} ({duration_sec:.1f}s)")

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
    print("=== REPRODUZINDO VÍDEO DO ATO 1 COM MOTION GRAPHICS ANIMADOS (SURGEM E DESAPARECEM) ===")
    
    # 1. Carregar imagens com a substituição e referências corrigidas
    img_hook = Image.open(IMG_DIR / "cena_01_hook.jpg").convert("RGB")
    # herzogenaurach_aurach_real.jpg = Foto real do Centro Histórico medieval (ruas e casario)
    img_historico = Image.open(IMG_DIR / "herzogenaurach_aurach_real.jpg").convert("RGB")
    # herzogenaurach_cidade_real.jpg = Foto real de alta resolução do Rio Aurach (divisão territorial)
    img_rio = Image.open(IMG_DIR / "herzogenaurach_cidade_real.jpg").convert("RGB")
    img_fabrica = Image.open(IMG_DIR / "fabrica_dassler_real.jpg").convert("RGB")
    img_cemiterio = Image.open(IMG_DIR / "cena_04_cemiterio.jpg").convert("RGB")
    img_confronto = Image.open(IMG_DIR / "cena_05_confronto_imperios.jpg").convert("RGB")
    
    canvas_hook = fit_to_canvas(img_hook)
    canvas_historico = fit_to_canvas(img_historico)
    canvas_rio = fit_to_canvas(img_rio)
    canvas_fabrica = fit_to_canvas(img_fabrica)
    canvas_cemiterio = fit_to_canvas(img_cemiterio)
    canvas_confronto = fit_to_canvas(img_confronto)
    canvas_split_base = create_split_screen_base(IMG_DIR / "adolf_dassler_real.jpg", IMG_DIR / "rudolf_dassler_real.jpg")
    canvas_brands = create_brands_graphic()
    canvas_title = create_title_card()
    
    # 2. Durações dos áudios
    durs = {
        1: get_audio_duration(AUDIO_DIR / "cena_01_hook.mp3"),
        2: get_audio_duration(AUDIO_DIR / "cena_02_cidade_dividida.mp3"),
        3: get_audio_duration(AUDIO_DIR / "cena_03_irmaos_fabrica.mp3"),
        4: get_audio_duration(AUDIO_DIR / "cena_04_tumulos_cemiterio.mp3"),
        5: get_audio_duration(AUDIO_DIR / "cena_05_imperios_codice.mp3"),
    }
    
    # 3. Renderização com Motion Graphics Dinâmicos (Entrada e Saída Suaves)
    # Cena 1: Hook (Sapatos nas pedras) - HUD surge, entrega info e dissolve. Watermark abre em destaque e fixa sutil
    hud_01 = {
        "line1": "HERZOGENAURACH · BAVIERA",
        "line2": "A Cidade dos Pescoços Dobrados",
        "badge": "ANOMALIA SOCIAL",
        "year": "1920 · ALEMANHA"
    }
    v_c1 = VIDEO_DIR / "v_cena_01.mp4"
    render_clip(canvas_hook, durs[1], v_c1, hud_data=hud_01, zoom_in=True, fade_in=True, fade_out=False, is_opening=True, show_wm=True, skip_if_exists=True)
    
    # Cena 2-A: Centro Histórico Medieval (Segregação comercial e familiar)
    dur2_a = durs[2] * 0.50
    dur2_b = durs[2] - dur2_a
    hud_02_a = {
        "line1": "HERZOGENAURACH · CENTRO HISTÓRICO",
        "line2": "A Segregação nas Ruas e no Comércio Local",
        "badge": "CIDADE SEGREGADA",
        "year": "1924 · ALEMANHA"
    }
    v_c2_a = VIDEO_DIR / "v_cena_02_a.mp4"
    render_clip(canvas_historico, dur2_a, v_c2_a, hud_data=hud_02_a, zoom_in=True, fade_in=False, fade_out=False, is_opening=False, show_wm=True, skip_if_exists=True)

    # Cena 2-B: Rio Aurach (Divisão territorial e fronteira natural)
    hud_02_b = {
        "line1": "RIO AURACH · DIVISÃO TERRITORIAL",
        "line2": "A Fronteira Natural entre Margem Norte (Puma) e Sul (Adidas)",
        "badge": "FRONTEIRA NATURAL",
        "year": "1948 · BAVIERA"
    }
    v_c2_b = VIDEO_DIR / "v_cena_02_b.mp4"
    render_clip(canvas_rio, dur2_b, v_c2_b, hud_data=hud_02_b, zoom_in=True, fade_in=False, fade_out=False, is_opening=False, show_wm=True, skip_if_exists=True)
                
    # Cena 3: Parte A (Fábrica original de 1924)
    dur3_a = durs[3] * 0.45
    dur3_b = durs[3] - dur3_a
    hud_03_a = {
        "line1": "GEBRÜDER DASSLER SCHUHFABRIK",
        "line2": "Oficina de Calçados na Lavanderia Materna",
        "badge": "INÍCIO DA DINASTIA",
        "year": "1924 · HINDENBURGSTRASSE"
    }
    v_c3_a = VIDEO_DIR / "v_cena_03_a.mp4"
    render_clip(canvas_fabrica, dur3_a, v_c3_a, hud_data=hud_03_a, zoom_in=True, fade_in=False, fade_out=False, is_opening=False, show_wm=True, skip_if_exists=True)
                
    # Cena 3: Parte B (Split-Screen Irmãos Dassler com Lower Thirds que sobem e depois recolhem)
    v_c3_b = VIDEO_DIR / "v_cena_03_b.mp4"
    render_clip(canvas_split_base, dur3_b, v_c3_b, hud_data=None, split_mode=True, zoom_in=False, fade_in=False, fade_out=True, is_opening=False, show_wm=True, skip_if_exists=True)
                
    # Cena 4: Cemitério Municipal
    hud_04 = {
        "line1": "CEMITÉRIO MUNICIPAL DE HERZOGENAURACH",
        "line2": "Túmulos de Adolf e Rudolf nos Extremos Mais Opostos",
        "badge": "RANCOR PERPÉTUO",
        "year": "1974 / 1978"
    }
    v_c4 = VIDEO_DIR / "v_cena_04.mp4"
    render_clip(canvas_cemiterio, durs[4], v_c4, hud_data=hud_04, zoom_in=True, fade_in=True, fade_out=False, is_opening=False, show_wm=True, skip_if_exists=True)
                
    # Cena 5: Parte A (Artwork de Duelo dos Impérios Adidas vs. Puma + HUD Oficial + CTA Tático Animado)
    dur5_a = durs[5] * 0.65
    dur5_b = durs[5] - dur5_a
    hud_05 = {
        "line1": "A GÊNESE DE DOIS IMPÉRIOS GLOBAIS",
        "line2": "Adidas vs. Puma · A Anatomia do Ódio Mais Lucrativo da História",
        "badge": "DUELO DE MARCAS",
        "year": "1948 · 1949"
    }
    v_c5_a = VIDEO_DIR / "v_cena_05_a.mp4"
    render_clip(canvas_confronto, dur5_a, v_c5_a, hud_data=hud_05, show_cta=True, zoom_in=True, fade_in=False, fade_out=True, is_opening=False, show_wm=True, skip_if_exists=True)
                
    # Cena 5: Parte B (Capa do Dossiê Investigativo com Carimbo Oficial e Mesa de Pistas)
    v_c5_b = VIDEO_DIR / "v_cena_05_b.mp4"
    render_clip(canvas_title, dur5_b, v_c5_b, hud_data=None, show_cta=False, zoom_in=True, fade_in=True, fade_out=True, is_opening=False, show_wm=False, skip_if_exists=False)
                
    # 4. Concatenar clipes de vídeo
    concat_list = VIDEO_DIR / "concat_list.txt"
    clips = [v_c1, v_c2_a, v_c2_b, v_c3_a, v_c3_b, v_c4, v_c5_a, v_c5_b]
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
    
    # 5. Concatenar áudios de narração
    audio_concat_list = VIDEO_DIR / "audio_concat_list.txt"
    audios = [
        AUDIO_DIR / "cena_01_hook.mp3",
        AUDIO_DIR / "cena_02_cidade_dividida.mp3",
        AUDIO_DIR / "cena_03_irmaos_fabrica.mp3",
        AUDIO_DIR / "cena_04_tumulos_cemiterio.mp3",
        AUDIO_DIR / "cena_05_imperios_codice.mp3",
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
    
    # 6. Gerar trilha sonora ambiente de suspense
    total_dur = sum(durs.values())
    ambient_audio = VIDEO_DIR / "ambient_drone.mp3"
    sr = 44100
    t = np.linspace(0, total_dur, int(sr * total_dur), False)
    f1 = 55.0 + 0.3 * np.sin(2 * np.pi * 0.08 * t)
    f2 = 82.4 + 0.2 * np.sin(2 * np.pi * 0.06 * t)
    f3 = 110.0 + 0.4 * np.cos(2 * np.pi * 0.1 * t)
    drone = (0.35 * np.sin(2 * np.pi * f1 * t) + 0.25 * np.sin(2 * np.pi * f2 * t) + 0.18 * np.sin(2 * np.pi * f3 * t))
    drone = drone / np.max(np.abs(drone)) * 0.18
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
    print("Exportando vídeo final com animações suaves de entrada e saída...")
    subprocess.run(cmd_final, check=True)
    print(f"🎉 VÍDEO DO ATO 1 RE-RENDERIZADO COM SUCESSO EM: {FINAL_VIDEO}")

if __name__ == "__main__":
    main()
