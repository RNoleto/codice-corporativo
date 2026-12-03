"""
Compositor Avançado de Acervo Dinâmico & Capas Capitulares Oficiais · Episódio 04
Netflix vs. Blockbuster: A Soberba de US$ 50 Milhões que Destruiu um Império · Códice Corporativo

Gera 32 imagens 100% EXCLUSIVAS (Zero repetições em todos os cortes):
1. Documentary Ambient Canvas (Face-First Framing) para todos os retratos e fotografias de época.
2. Split-Screen oficial 50%/50% com linha divisória carmim/ouro e identificação de ambos os líderes.
3. Pôsteres Oficiais de filmes e séries com HUDs de referência cinematográfica (The Last Blockbuster e Blockbuster Netflix).
4. Infográficos táticos dedicados para a multa de US$ 800M, a interface do Watch Instantly e a falência do Chapter 11.
5. As 5 Capas Capitulares Oficiais com cantoneiras táticas douradas e carmim.
6. Capa de Conclusão / CTA Oficial com o selo do Códice Corporativo.
"""

import os
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep04"
ACERVO_DIR = EP_DIR / "acervo_bruto"
IMG_DIR = EP_DIR / "imagens"
CAPAS_DIR = EP_DIR / "capas"
ASSETS_CAPAS = BASE_DIR / "assets" / "capas" / "ep04"

IMG_DIR.mkdir(parents=True, exist_ok=True)
CAPAS_DIR.mkdir(parents=True, exist_ok=True)
ASSETS_CAPAS.mkdir(parents=True, exist_ok=True)

WIDTH = 1920
HEIGHT = 1080

COLOR_CARMINE = (220, 38, 38)     # #DC2626 Vermelho Carimbo
COLOR_AMBER = (252, 165, 165)     # #FCA5A5 Alerta Suave
COLOR_GOLD = (212, 175, 55)       # #D4AF37 Dourado Metálico
COLOR_YELLOW = (255, 234, 0)      # #FFEA00 Amarelo Hi-Vis
COLOR_WHITE = (248, 250, 252)     # #F8FAFC Branco Platina
COLOR_GRAY = (148, 163, 184)      # #94A3B8 Cinza Dossiê
COLOR_DARK = (10, 14, 22)
COLOR_BLOCKBUSTER_BLUE = (0, 28, 110)
COLOR_BLOCKBUSTER_YELLOW = (254, 209, 0)

def get_font(size, bold=False, serif=False):
    if serif:
        font_paths = [
            r"C:\Windows\Fonts\georgiab.ttf" if bold else r"C:\Windows\Fonts\georgia.ttf",
            r"C:\Windows\Fonts\timesbd.ttf" if bold else r"C:\Windows\Fonts\times.ttf",
        ]
    else:
        font_paths = [
            r"C:\Windows\Fonts\impact.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
            r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
            r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
        ]
    for p in font_paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()

def draw_corner_brackets(draw, x1, y1, x2, y2, arm_len=40, thickness=2, color=COLOR_GOLD):
    draw.line([(x1, y1), (x1 + arm_len, y1)], fill=color, width=thickness)
    draw.line([(x1, y1), (x1, y1 + arm_len)], fill=color, width=thickness)
    draw.line([(x2, y1), (x2 - arm_len, y1)], fill=color, width=thickness)
    draw.line([(x2, y1), (x2, y1 + arm_len)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1 + arm_len, y2)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1, y2 - arm_len)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2 - arm_len, y2)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2, y2 - arm_len)], fill=color, width=thickness)

def fit_to_canvas(im, target_w, target_h, top_anchor=False):
    ratio_w = target_w / im.width
    ratio_h = target_h / im.height
    scale = max(ratio_w, ratio_h)
    new_w = int(im.width * scale)
    new_h = int(im.height * scale)
    resized = im.resize((new_w, new_h), Image.Resampling.LANCZOS)
    left = (new_w - target_w) // 2
    top = 0 if top_anchor else (new_h - target_h) // 2
    return resized.crop((left, top, left + target_w, top + target_h))

def add_tactical_hud(canvas, title, subtitle=None, tag="DOSSIÊ INVESTIGATIVO"):
    draw = ImageDraw.Draw(canvas)
    draw_corner_brackets(draw, 25, 25, WIDTH - 25, HEIGHT - 25, arm_len=45, thickness=2, color=COLOR_GOLD)
    
    hud_h = 95
    hud_y = HEIGHT - hud_h - 20
    hud_w = WIDTH - 160
    hud_x = 80
    
    overlay = Image.new("RGBA", (hud_w, hud_h), (8, 12, 18, 245))
    canvas.paste(overlay, (hud_x, hud_y), overlay)
    
    draw.rectangle([hud_x, hud_y, hud_x + hud_w, hud_y + hud_h], outline=COLOR_CARMINE, width=2)
    draw.line([(hud_x, hud_y), (hud_x + hud_w, hud_y)], fill=COLOR_GOLD, width=3)
    
    f_tag = get_font(16, bold=True)
    tag_w = int(f_tag.getlength(tag)) + 24
    draw.rounded_rectangle([hud_x + 20, hud_y + 16, hud_x + 20 + tag_w, hud_y + 48], radius=4, fill=COLOR_CARMINE, outline=COLOR_WHITE, width=1)
    draw.text((hud_x + 20 + tag_w // 2, hud_y + 32), tag, fill=COLOR_WHITE, font=f_tag, anchor="mm")
    
    f_title = get_font(26, bold=True)
    draw.text((hud_x + 20 + tag_w + 18, hud_y + 32), title, fill=COLOR_WHITE, font=f_title, anchor="lm")
    
    if subtitle:
        f_sub = get_font(19, bold=False)
        draw.text((hud_x + 24, hud_y + 72), subtitle, fill=COLOR_GRAY, font=f_sub, anchor="lm")
        
    return canvas

def frame_person_portrait(img_path, title, subtitle=None, tag="PERSONAGEM INVESTIGADA", position="center"):
    im = Image.open(img_path).convert("RGB")
    bg = fit_to_canvas(im, WIDTH, HEIGHT)
    bg_blur = bg.filter(ImageFilter.GaussianBlur(32))
    bg_dark = ImageEnhance.Brightness(bg_blur).enhance(0.28)
    
    fg_h = 920
    fg_w = int(im.width * (fg_h / im.height))
    if fg_w > 900:
        fg_w = 900
        fg_h = int(im.height * (fg_w / im.width))
    fg = im.resize((fg_w, fg_h), Image.Resampling.LANCZOS)
    
    canvas = bg_dark.copy()
    if position == "center":
        fg_x = (WIDTH - fg_w) // 2
    elif position == "left":
        fg_x = 120
    else:
        fg_x = WIDTH - fg_w - 120
    fg_y = (HEIGHT - fg_h) // 2 - 25
    
    shadow = Image.new("RGBA", (fg_w + 50, fg_h + 50), (0, 0, 0, 220))
    shadow_blur = shadow.filter(ImageFilter.GaussianBlur(18))
    canvas.paste(shadow_blur, (fg_x - 25, fg_y - 25), shadow_blur)
    canvas.paste(fg, (fg_x, fg_y))
    
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([fg_x, fg_y, fg_x + fg_w, fg_y + fg_h], outline=COLOR_GOLD, width=2)
    draw_corner_brackets(draw, fg_x - 10, fg_y - 10, fg_x + fg_w + 10, fg_y + fg_h + 10, arm_len=30, thickness=2, color=COLOR_CARMINE)
    
    return add_tactical_hud(canvas, title, subtitle, tag)

def make_split_screen(img_a_path, img_b_path, name_a, role_a, name_b, role_b, title="CONFRONTO DIRETO"):
    im_a = Image.open(img_a_path).convert("RGB")
    im_b = Image.open(img_b_path).convert("RGB")
    
    half_w = WIDTH // 2
    fit_a = fit_to_canvas(im_a, half_w, HEIGHT, top_anchor=True)
    fit_b = fit_to_canvas(im_b, half_w, HEIGHT, top_anchor=True)
    
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (7, 9, 14))
    canvas.paste(fit_a, (0, 0))
    canvas.paste(fit_b, (half_w, 0))
    
    draw = ImageDraw.Draw(canvas)
    for offset in range(-8, 9):
        draw.line([(half_w + offset, 0), (half_w + offset, HEIGHT)], fill=COLOR_CARMINE, width=1)
    draw.line([(half_w, 0), (half_w, HEIGHT)], fill=COLOR_WHITE, width=3)
    
    h_pill = 80
    overlay_a = Image.new("RGBA", (half_w - 40, h_pill), (10, 14, 22, 235))
    canvas.paste(overlay_a, (20, HEIGHT - h_pill - 20), overlay_a)
    draw.rectangle([20, HEIGHT - h_pill - 20, half_w - 20, HEIGHT - 20], outline=COLOR_CARMINE, width=2)
    f_name = get_font(28, bold=True)
    f_role = get_font(18, bold=False)
    draw.text((40, HEIGHT - h_pill - 2), name_a, fill=COLOR_WHITE, font=f_name, anchor="lm")
    draw.text((40, HEIGHT - 35), role_a, fill=COLOR_AMBER, font=f_role, anchor="lm")
    
    overlay_b = Image.new("RGBA", (half_w - 40, h_pill), (10, 14, 22, 235))
    canvas.paste(overlay_b, (half_w + 20, HEIGHT - h_pill - 20), overlay_b)
    draw.rectangle([half_w + 20, HEIGHT - h_pill - 20, WIDTH - 20, HEIGHT - 20], outline=COLOR_GOLD, width=2)
    draw.text((half_w + 40, HEIGHT - h_pill - 2), name_b, fill=COLOR_WHITE, font=f_name, anchor="lm")
    draw.text((half_w + 40, HEIGHT - 35), role_b, fill=COLOR_GOLD, font=f_role, anchor="lm")
    
    f_top = get_font(22, bold=True)
    draw.rounded_rectangle([half_w - 180, 30, half_w + 180, 75], radius=6, fill=(10, 14, 22, 240), outline=COLOR_WHITE, width=2)
    draw.text((half_w, 52), title, fill=COLOR_WHITE, font=f_top, anchor="mm")
    
    draw_corner_brackets(draw, 15, 15, WIDTH - 15, HEIGHT - 15, arm_len=50, thickness=3, color=COLOR_GOLD)
    return canvas

def frame_movie_poster(poster_path, title, subtitle, tag, media_type="SÉRIE ORIGINAL"):
    im = Image.open(poster_path).convert("RGB")
    bg = fit_to_canvas(im, WIDTH, HEIGHT)
    bg_blur = bg.filter(ImageFilter.GaussianBlur(35))
    bg_dark = ImageEnhance.Brightness(bg_blur).enhance(0.25)
    
    target_h = 920
    target_w = int(im.width * (target_h / im.height))
    poster_crisp = im.resize((target_w, target_h), Image.Resampling.LANCZOS)
    
    px = (WIDTH - target_w) // 2
    py = (HEIGHT - target_h) // 2 - 25
    
    shadow = Image.new("RGBA", (target_w + 60, target_h + 60), (0, 0, 0, 230))
    shadow_blur = shadow.filter(ImageFilter.GaussianBlur(20))
    
    canvas = bg_dark.copy()
    canvas.paste(shadow_blur, (px - 30, py - 30), shadow_blur)
    canvas.paste(poster_crisp, (px, py))
    
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([px, py, px + target_w, py + target_h], outline=COLOR_GOLD, width=3)
    draw_corner_brackets(draw, px - 12, py - 12, px + target_w + 12, py + target_h + 12, arm_len=35, thickness=2, color=COLOR_CARMINE)
    
    f_badge = get_font(19, bold=True)
    badge_w = int(f_badge.getlength(media_type)) + 40
    badge_x1 = px + (target_w - badge_w) // 2
    draw.rounded_rectangle([badge_x1, py - 46, badge_x1 + badge_w, py - 10], radius=5, fill=(14, 20, 32, 245), outline=COLOR_CARMINE, width=2)
    draw.text((badge_x1 + badge_w // 2, py - 28), media_type, fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    return add_tactical_hud(canvas, title, subtitle, tag)

def make_scenic_cut(img_path, title, subtitle=None, tag="ARQUIVO HISTÓRICO"):
    im = Image.open(img_path).convert("RGB")
    fit = fit_to_canvas(im, WIDTH, HEIGHT)
    enh_c = ImageEnhance.Contrast(fit).enhance(1.15)
    canvas = enh_c.copy()
    return add_tactical_hud(canvas, title, subtitle, tag)

def make_chapter_cover(bg_img_path, act_num, act_title, act_sub, period, out_path):
    im = Image.open(bg_img_path).convert("RGB")
    fit = fit_to_canvas(im, WIDTH, HEIGHT)
    blur = fit.filter(ImageFilter.GaussianBlur(18))
    dark = ImageEnhance.Brightness(blur).enhance(0.32)
    
    canvas = dark.copy()
    draw = ImageDraw.Draw(canvas)
    
    draw.rectangle([0, 0, WIDTH - 1, HEIGHT - 1], outline=COLOR_CARMINE, width=6)
    draw_corner_brackets(draw, 20, 20, WIDTH - 20, HEIGHT - 20, arm_len=100, thickness=6, color=COLOR_GOLD)
    
    cx = WIDTH // 2
    f_head = get_font(28, bold=True)
    draw.text((cx, 110), "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA · CÓDICE CORPORATIVO", fill=COLOR_GOLD, font=f_head, anchor="mm")
    
    f_badge = get_font(30, bold=True)
    draw.rounded_rectangle([cx - 260, 340, cx + 260, 405], radius=8, fill=(18, 24, 36, 240), outline=COLOR_GOLD, width=2)
    draw.text((cx, 372), f"ATO {act_num} · TRANSIÇÃO CAPITULAR", fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    f_title = get_font(60, bold=True, serif=True)
    draw.text((cx, 490), act_title, fill=COLOR_WHITE, font=f_title, anchor="mm")
    
    f_sub = get_font(30, bold=False)
    draw.text((cx, 575), act_sub, fill=COLOR_GRAY, font=f_sub, anchor="mm")
    
    f_time = get_font(26, bold=True)
    draw.rounded_rectangle([cx - 160, 650, cx + 160, 700], radius=6, fill=(220, 38, 38, 220), outline=COLOR_WHITE, width=2)
    draw.text((cx, 675), period, fill=COLOR_WHITE, font=f_time, anchor="mm")
    
    canvas.save(out_path, "JPEG", quality=95)
    canvas.save(ASSETS_CAPAS / Path(out_path).name, "JPEG", quality=95)

# ==============================================================================
# INFOGRÁFICOS E COMPOSIÇÕES TEMÁTICAS DEDICADAS (ZERO REPETIÇÃO)
# ==============================================================================

def render_c2_f_no_late_fees():
    """c2_f: O Fim das Multas por Atraso - Anúncio e Filosofia da Netflix."""
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (12, 16, 24))
    draw = ImageDraw.Draw(canvas)
    
    # Grid de fundo sutil
    for x in range(100, WIDTH - 100, 100):
        draw.line([(x, 80), (x, HEIGHT - 120)], fill=(20, 26, 38), width=1)
        
    cx = WIDTH // 2
    # Faixa superior de contraste
    draw.rounded_rectangle([150, 120, WIDTH - 150, 400], radius=12, fill=(180, 24, 24), outline=COLOR_WHITE, width=3)
    f_huge = get_font(72, bold=True)
    draw.text((cx, 220), "NO LATE FEES. EVER.", fill=COLOR_WHITE, font=f_huge, anchor="mm")
    f_sub_h = get_font(28, bold=True)
    draw.text((cx, 320), "A PROMESSA RADICAL QUE CONQUISTOU A AMÉRICA", fill=COLOR_YELLOW, font=f_sub_h, anchor="mm")
    
    # Caixa comparativa inferior: Modelo Netflix vs Modelo Blockbuster
    w_box = 750
    h_box = 360
    # Lado A: Blockbuster
    bx_a = 150
    by = 440
    draw.rounded_rectangle([bx_a, by, bx_a + w_box, by + h_box], radius=8, fill=(16, 22, 34), outline=COLOR_CARMINE, width=2)
    draw.text((bx_a + 30, by + 40), "MODELO BLOCKBUSTER (PUNITIVO):", fill=COLOR_CARMINE, font=get_font(24, bold=True))
    draw.text((bx_a + 30, by + 100), "• Aluguel por fita: US$ 3,99", fill=COLOR_GRAY, font=get_font(22, bold=False))
    draw.text((bx_a + 30, by + 150), "• Prazo de devolução: 48 horas obrigatórias", fill=COLOR_GRAY, font=get_font(22, bold=False))
    draw.text((bx_a + 30, by + 200), "• Multa diária por atraso: US$ 1,00/dia", fill=COLOR_YELLOW, font=get_font(22, bold=True))
    draw.text((bx_a + 30, by + 250), "• Sentimento do cliente: Culpa, humilhação e ódio", fill=COLOR_AMBER, font=get_font(22, bold=False))
    draw.text((bx_a + 30, by + 300), "• Faturamento em multas: US$ 800M/ano (16%)", fill=COLOR_CARMINE, font=get_font(22, bold=True))
    
    # Lado B: Netflix
    bx_b = WIDTH - 150 - w_box
    draw.rounded_rectangle([bx_b, by, bx_b + w_box, by + h_box], radius=8, fill=(16, 22, 34), outline=COLOR_GOLD, width=2)
    draw.text((bx_b + 30, by + 40), "MODELO NETFLIX (LIBERDADE TOTAL):", fill=COLOR_GOLD, font=get_font(24, bold=True))
    draw.text((bx_b + 30, by + 100), "• Assinatura mensal fixa: US$ 19,99/mês", fill=COLOR_WHITE, font=get_font(22, bold=False))
    draw.text((bx_b + 30, by + 150), "• Fita/DVD fica com o cliente o tempo que quiser", fill=COLOR_WHITE, font=get_font(22, bold=False))
    draw.text((bx_b + 30, by + 200), "• MULTA POR ATRASO: ZERO (INEXISTENTE)", fill=COLOR_YELLOW, font=get_font(22, bold=True))
    draw.text((bx_b + 30, by + 250), "• Devolução pelo correio com envelope pré-pago", fill=COLOR_WHITE, font=get_font(22, bold=False))
    draw.text((bx_b + 30, by + 300), "• Sentimento do cliente: Amor de marca e lealdade", fill=COLOR_GOLD, font=get_font(22, bold=True))
    
    out = add_tactical_hud(canvas, "A REVOLUÇÃO DO 'SEM MULTAS'", "A Netflix transforma a culpa em conveniência e destrói o modelo punitivo", "DISRUPÇÃO DO VAREJO")
    out.save(IMG_DIR / "c2_f.jpg", "JPEG", quality=95)

def render_c2_g_late_fees_chart():
    """c2_g: Gráfico dos US$ 800 Milhões em multas anuais da Blockbuster."""
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (8, 12, 18))
    draw = ImageDraw.Draw(canvas)
    
    # Grade contábil
    for x in range(120, WIDTH - 120, 140):
        draw.line([(x, 100), (x, HEIGHT - 130)], fill=(20, 28, 40), width=1)
    for y in range(120, HEIGHT - 130, 80):
        draw.line([(120, y), (WIDTH - 120, y)], fill=(20, 28, 40), width=1)
        
    f_h = get_font(28, bold=True)
    draw.text((140, 120), "RELATÓRIO FINANCEIRO · BLOCKBUSTER ENTERTAINMENT CORP.", fill=COLOR_GOLD, font=f_h)
    draw.line([(140, 160), (WIDTH - 140, 160)], fill=COLOR_CARMINE, width=2)
    
    # Destaque do número
    f_big = get_font(90, bold=True)
    draw.text((140, 220), "US$ 800.000.000", fill=COLOR_YELLOW, font=f_big)
    f_sub = get_font(32, bold=True)
    draw.text((145, 330), "RECEITA ANUAL EXCLUSIVA DE MULTAS POR ATRASO ('EXTENDED VIEWING FEES')", fill=COLOR_WHITE, font=f_sub)
    
    # Barra de proporção (16% da receita bruta)
    draw.text((145, 410), "PROPORÇÃO NA RECEITA BRUTA CONSOLIDADA:", fill=COLOR_GRAY, font=get_font(22, bold=True))
    bar_w = WIDTH - 320
    draw.rounded_rectangle([145, 450, 145 + bar_w, 510], radius=8, fill=(30, 40, 55))
    late_w = int(bar_w * 0.16)
    draw.rounded_rectangle([145, 450, 145 + late_w, 510], radius=8, fill=COLOR_CARMINE)
    draw.text((145 + late_w // 2, 480), "16% MULTAS", fill=COLOR_WHITE, font=get_font(20, bold=True), anchor="mm")
    draw.text((145 + late_w + 30, 480), "84% ALUGUÉIS, VENDAS DE FITAS E PIPOCA", fill=COLOR_WHITE, font=get_font(20, bold=False), anchor="lm")
    
    # Painel de análise da armadilha
    draw.rounded_rectangle([145, 560, WIDTH - 145, 760], radius=10, fill=(24, 12, 16), outline=COLOR_CARMINE, width=2)
    draw.text((180, 590), "A ARMADILHA DA MONETIZAÇÃO DO RESSENTIMENTO:", fill=COLOR_CARMINE, font=get_font(24, bold=True))
    insights = [
        "• A Blockbuster dependia desse lucro para cobrir o custo de locação de suas 9.000 lojas físicas.",
        "• Abolir a multa significava abrir mão imediatamente de quase US$ 800 milhões de lucro puro.",
        "• Não abolir a multa empurrava dezenas de milhares de clientes insatisfeitos para a Netflix todos os dias.",
        "• Um modelo de negócios estruturado sobre punir o cliente estava condenado à extinção."
    ]
    yi = 640
    for ins in insights:
        draw.text((180, yi), ins, fill=COLOR_WHITE, font=get_font(20, bold=False))
        yi += 32
        
    out = add_tactical_hud(canvas, "A ENGRENAGEM DOS US$ 800 MILHÕES", "A dependência suicida de taxas de atraso que impediu a Blockbuster de inovar", "AUDITORIA DE RECEITA")
    out.save(IMG_DIR / "c2_g.jpg", "JPEG", quality=95)

def render_c4_a_watch_instantly():
    """c4_a: O Botão 'Watch Instantly' (2007) - O Nascimento do Streaming."""
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (14, 18, 28))
    draw = ImageDraw.Draw(canvas)
    
    # Interface estilizada de PC desktop de 2007 da Netflix
    cx = WIDTH // 2
    cy = (HEIGHT - 120) // 2
    
    # Janela de Navegador Web retrô
    win_w, win_h = 1300, 720
    wx0, wy0 = cx - win_w // 2, cy - win_h // 2
    wx1, wy1 = wx0 + win_w, wy0 + win_h
    
    draw.rounded_rectangle([wx0, wy0, wx1, wy1], radius=10, fill=(240, 240, 245), outline=(100, 110, 130), width=3)
    # Barra de título do browser
    draw.rounded_rectangle([wx0, wy0, wx1, wy0 + 45], radius=10, fill=(200, 205, 215))
    draw.line([(wx0, wy0 + 45), (wx1, wy0 + 45)], fill=(150, 160, 175), width=2)
    draw.ellipse([wx0 + 20, wy0 + 16, wx0 + 32, wy0 + 28], fill=(220, 50, 50))
    draw.ellipse([wx0 + 40, wy0 + 16, wx0 + 52, wy0 + 28], fill=(220, 180, 50))
    draw.ellipse([wx0 + 60, wy0 + 16, wx0 + 72, wy0 + 28], fill=(50, 180, 50))
    draw.text((wx0 + 100, wy0 + 22), "Netflix.com - Unlimited Movie Streaming (2007)", fill=(50, 60, 75), font=get_font(18, bold=True), anchor="lm")
    
    # Conteúdo interno da Netflix (Vermelho escuro e preto)
    draw.rectangle([wx0 + 10, wy0 + 50, wx1 - 10, wy1 - 10], fill=(18, 20, 26))
    
    # Logo NETFLIX clássico
    draw.text((wx0 + 50, wy0 + 80), "NETFLIX", fill=(229, 9, 20), font=get_font(42, bold=True))
    draw.text((wx0 + 240, wy0 + 95), "WATCH INSTANTLY · BETA LAUNCH 2007", fill=COLOR_WHITE, font=get_font(20, bold=True))
    
    # O Botão Gigante "WATCH NOW"
    btn_w, btn_h = 560, 100
    bx0, by0 = cx - btn_w // 2, wy0 + 190
    bx1, by1 = bx0 + btn_w, by0 + btn_h
    draw.rounded_rectangle([bx0, by0, bx1, by1], radius=12, fill=(229, 9, 20), outline=COLOR_WHITE, width=3)
    # Símbolo Play
    draw.polygon([(bx0 + 50, by0 + 30), (bx0 + 50, by0 + 70), (bx0 + 90, by0 + 50)], fill=COLOR_WHITE)
    draw.text((bx0 + 120, by0 + 50), "PLAY / WATCH NOW", fill=COLOR_WHITE, font=get_font(34, bold=True), anchor="lm")
    
    # Chamada revolucionária
    draw.text((cx, wy0 + 340), "Assista filmes diretamente no seu computador sem esperar pelo correio.", fill=COLOR_WHITE, font=get_font(26, bold=True), anchor="mm")
    draw.text((cx, wy0 + 380), "Sem discos físicos. Sem devoluções. Sem deslocamento até uma loja.", fill=COLOR_GRAY, font=get_font(22, bold=False), anchor="mm")
    
    # Caixa de estatísticas do salto digital
    draw.rounded_rectangle([wx0 + 50, wy0 + 440, wx1 - 50, wy1 - 30], radius=8, fill=(10, 12, 16), outline=COLOR_CARMINE, width=1)
    stats = [
        ("Velocidade Média de Internet:", "Apenas 1.5 Mbps (Bandwidth inicial)"),
        ("Catálogo Inicial de Streaming:", "1.000 títulos incluídos gratuitamente"),
        ("Reação da Blockbuster:", "\"Ninguém quer assistir filmes em tela de computador\""),
        ("Resultado:", "O início do fim definitivo das 9.000 locadoras físicas")
    ]
    ys = wy0 + 470
    for k, v in stats:
        draw.text((wx0 + 80, ys), k, fill=COLOR_GRAY, font=get_font(20, bold=False))
        c = COLOR_YELLOW if "Ninguém quer" in v else (COLOR_CARMINE if "O início" in v else COLOR_WHITE)
        draw.text((wx0 + 420, ys), v, fill=c, font=get_font(20, bold=True))
        ys += 34
        
    out = add_tactical_hud(canvas, "O BOTÃO 'WATCH INSTANTLY' (2007)", "O lançamento do streaming digital que aposentou as fitas e DVDs para sempre", "A VIRADA DIGITAL")
    out.save(IMG_DIR / "c4_a.jpg", "JPEG", quality=95)

def render_c4_d_bankruptcy_filing():
    """c4_d: A Petição Oficial de Falência (Chapter 11) protocolada em Nova York."""
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (12, 14, 20))
    draw = ImageDraw.Draw(canvas)
    
    # Documento Judicial Central em Papel Dossiê Envelhecido
    cx = WIDTH // 2
    cy = (HEIGHT - 110) // 2
    doc_w, doc_h = 1100, 750
    dx0, dy0 = cx - doc_w // 2, cy - doc_h // 2
    dx1, dy1 = dx0 + doc_w, dy0 + doc_h
    
    # Sombra do documento
    shadow = Image.new("RGBA", (doc_w + 40, doc_h + 40), (0, 0, 0, 230))
    canvas.paste(shadow, (dx0 - 20, dy0 - 15), shadow)
    
    # Folha do tribunal
    draw.rectangle([dx0, dy0, dx1, dy1], fill=(245, 243, 238), outline=(80, 85, 95), width=2)
    
    # Cabeçalho da Corte Federal
    draw.text((cx, dy0 + 50), "UNITED STATES BANKRUPTCY COURT", fill=(20, 25, 35), font=get_font(26, bold=True, serif=True), anchor="mm")
    draw.text((cx, dy0 + 85), "SOUTHERN DISTRICT OF NEW YORK", fill=(60, 65, 75), font=get_font(20, bold=True, serif=True), anchor="mm")
    draw.line([(dx0 + 80, dy0 + 110), (dx1 - 80, dy0 + 110)], fill=(30, 35, 45), width=2)
    
    # Metadados do Caso
    draw.text((dx0 + 80, dy0 + 140), "In re:", fill=(40, 45, 55), font=get_font(20, bold=False, serif=True))
    draw.text((dx0 + 80, dy0 + 175), "BLOCKBUSTER INC., et al.,", fill=(10, 15, 25), font=get_font(30, bold=True, serif=True))
    draw.text((dx0 + 80, dy0 + 215), "Debtors.  ·  Case No. 10-14997 (BRL)", fill=(60, 65, 75), font=get_font(20, bold=True, serif=True))
    
    draw.line([(dx0 + 80, dy0 + 245), (dx1 - 80, dy0 + 245)], fill=(120, 125, 135), width=1)
    
    # Título da Petição
    draw.text((cx, dy0 + 285), "VOLUNTARY PETITION FOR RELIEF UNDER CHAPTER 11", fill=(180, 20, 20), font=get_font(24, bold=True, serif=True), anchor="mm")
    draw.text((cx, dy0 + 315), "OF TITLE 11 OF THE UNITED STATES CODE", fill=(40, 45, 55), font=get_font(18, bold=True, serif=True), anchor="mm")
    
    # Dados da Hemorragia Financeira
    dados_falencia = [
        ("Data do Protocolo:", "23 de setembro de 2010 (Exatos 10 anos após rir da Netflix)"),
        ("Passivo Total Declarado:", "US$ 1.460.000.000 (US$ 1,46 Bilhão de Dívidas)"),
        ("Ativos Restantes:", "US$ 1.020.000.000 (Principalmente estoque obsoleto de fitas)"),
        ("Número de Credores:", "Mais de 10.000 fornecedores, estúdios e locadores"),
        ("Destino Final:", "Venda em leilão judicial para a Dish Network por meros US$ 320M")
    ]
    yf = dy0 + 365
    for k, v in dados_falencia:
        draw.text((dx0 + 80, yf), k, fill=(50, 55, 65), font=get_font(19, bold=True, serif=True))
        c = (180, 25, 25) if "10 anos" in v or "1,46 Bilhão" in v else (20, 25, 35)
        draw.text((dx0 + 360, yf), v, fill=c, font=get_font(19, bold=False, serif=True))
        yf += 42
        
    # Carimbo "FILED / BANKRUPT" em Vermelho Sangue
    stamp_w, stamp_h = 380, 110
    sx0, sy0 = dx1 - stamp_w - 60, dy1 - stamp_h - 50
    draw.rectangle([sx0, sy0, sx0 + stamp_w, sy0 + stamp_h], outline=(200, 30, 30), width=4)
    draw.text((sx0 + stamp_w // 2, sy0 + 35), "CHAPTER 11 FILED", fill=(200, 30, 30), font=get_font(32, bold=True), anchor="mm")
    draw.text((sx0 + stamp_w // 2, sy0 + 75), "U.S. BANKRUPTCY COURT · NY", fill=(200, 30, 30), font=get_font(18, bold=True), anchor="mm")

    out = add_tactical_hud(canvas, "A PETIÇÃO OFICIAL DO CHAPTER 11", "23 de setembro de 2010: a gigante de Dallas sucumbe com US$ 1,46 bilhão em dívidas", "FALÊNCIA JUDICIAL")
    out.save(IMG_DIR / "c4_d.jpg", "JPEG", quality=95)

def make_cta_conclusion(out_path):
    im = Image.open(ACERVO_DIR / "last_blockbuster_bend.jpg").convert("RGB")
    fit = fit_to_canvas(im, WIDTH, HEIGHT)
    blur = fit.filter(ImageFilter.GaussianBlur(16))
    dark = ImageEnhance.Brightness(blur).enhance(0.28)
    
    canvas = dark.copy()
    draw = ImageDraw.Draw(canvas)
    
    draw.rectangle([0, 0, WIDTH - 1, HEIGHT - 1], outline=COLOR_GOLD, width=6)
    draw_corner_brackets(draw, 20, 20, WIDTH - 20, HEIGHT - 20, arm_len=120, thickness=6, color=COLOR_CARMINE)
    
    cx = WIDTH // 2
    f_head = get_font(30, bold=True)
    draw.text((cx, 130), "CÓDICE CORPORATIVO · DOSSIÊ 04 CONCLUÍDO", fill=COLOR_GOLD, font=f_head, anchor="mm")
    
    f_title = get_font(64, bold=True, serif=True)
    draw.text((cx, 380), "A SOBERBA FINANCIA SUA DERROTA", fill=COLOR_WHITE, font=f_title, anchor="mm")
    
    f_sub = get_font(32, bold=False)
    draw.text((cx, 470), "O modelo que vive de punir o cliente é destruído por quem decide servi-lo.", fill=COLOR_GRAY, font=f_sub, anchor="mm")
    
    f_box = get_font(30, bold=True)
    draw.rounded_rectangle([cx - 320, 580, cx + 320, 660], radius=10, fill=(220, 38, 38, 230), outline=COLOR_WHITE, width=2)
    draw.text((cx, 620), "INSCREVA-SE NO CÓDICE CORPORATIVO", fill=COLOR_WHITE, font=f_box, anchor="mm")
    
    canvas.save(out_path, "JPEG", quality=95)

# ==============================================================================
# EXECUÇÃO PRINCIPAL: MAPEAMENTO DE 32 ATIVOS 100% EXCLUSIVOS
# ==============================================================================

def main():
    print("🎬 Compondo acervo 100% EXCLUSIVO do Episódio 04 (Netflix vs. Blockbuster)...")
    A = ACERVO_DIR
    
    # ─── ATO 1 · O GANCHO FATAL & A SALA DE DALLAS ───
    # c1_a: Skyline e arranha-céus de Dallas (Renaissance Tower)
    make_scenic_cut(A / "dallas_skyline.jpg", "A SEDE DO IMPÉRIO EM DALLAS", "O arranha-céu Renaissance Tower onde ficava o QG da Blockbuster no 27º andar", "LOCAL DO ENCONTRO").save(IMG_DIR / "c1_a.jpg")
    # c1_b: Retrato histórico de Marc Randolph
    frame_person_portrait(A / "marc_randolph.jpg", "MARC RANDOLPH & REED HASTINGS", "Fundadores da Netflix chegando em Dallas após a bolha pontocom de 2000", "OS DESAFIANTES").save(IMG_DIR / "c1_b.jpg")
    # c1_c: Retrato de John Antioco
    frame_person_portrait(A / "john_antioco.jpg", "JOHN ANTIOCO · CEO BLOCKBUSTER", "Comandante de um colosso de US$ 6 bilhões de receita e 65 milhões de clientes", "O GIGANTE").save(IMG_DIR / "c1_c.jpg")
    # c1_d: Split-screen de Hastings vs Antioco
    make_split_screen(A / "reed_hastings.jpg", A / "john_antioco.jpg", "REED HASTINGS", "A Proposta de Venda por US$ 50M", "JOHN ANTIOCO", "A Gargalhada do Monopólio", "A REUNIÃO DE DALLAS (2000)").save(IMG_DIR / "c1_d.jpg")
    # c1_e: Megastore exterior com letreiro clássico (Valparaiso)
    make_scenic_cut(A / "blockbuster_store_valparaiso.jpg", "O MONOPÓLIO DAS 9.000 LOJAS", "Uma nova megastore Blockbuster aberta a cada 17 horas no planeta", "EXPANSÃO GLOBAL").save(IMG_DIR / "c1_e.jpg")
    # c1_f: O envelope postal clássico real com disco de DVD
    make_scenic_cut(A / "netflix_dvd_envelope_real.jpg", "O ENVELOPE VERMELHO DE PAPEL", "O modelo de aluguel por correio que sangrava US$ 57 milhões ao ano", "A APOSTA INICIAL").save(IMG_DIR / "c1_f.jpg")
    
    # ─── ATO 2 · O IMPÉRIO DA MULTA & O ENVELOPE VERMELHO ───
    # c2_a: Wayne Huizenga
    frame_person_portrait(A / "wayne_huizenga.jpg", "H. WAYNE HUIZENGA", "O pioneiro da coleta de lixo que transformou a Blockbuster em máquina de monopólio", "O CONSTRUTOR").save(IMG_DIR / "c2_a.jpg")
    # c2_b: Corredor interno autêntico com prateleiras cheias de fitas VHS
    make_scenic_cut(A / "blockbuster_store_interior_aisles.jpg", "O DOMÍNIO DAS MEGASTORES", "Mais de 20.000 locadoras de bairro destruídas pela cadeia de Dallas", "MÁQUINA INDUSTRIAL").save(IMG_DIR / "c2_b.jpg")
    # c2_c: A fita VHS autêntica com etiqueta "Be Kind Rewind"
    make_scenic_cut(A / "blockbuster_vhs_tape_real.jpg", "A FITA 'APOLLO 13' & OS US$ 40 DE MULTA", "A humilhação do atraso de 6 semanas que acendeu a ideia revolucionária", "O TRAUMA FUNDADOR").save(IMG_DIR / "c2_c.jpg")
    # c2_d: Reed Hastings jovem em 2010
    frame_person_portrait(A / "reed_hastings_2010.jpg", "REED HASTINGS · MATEMÁTICO & ENGENHEIRO", "A inspiração no modelo de academia: mensalidade fixa sem multas ou punições", "O INSURGENTE").save(IMG_DIR / "c2_d.jpg")
    # c2_e: Disco ótico de DVD em alta resolução
    make_scenic_cut(A / "dvd_disc_bottom.jpg", "A LOGÍSTICA DO DISCO ÓTICO", "O DVD era leve o suficiente para viajar em envelopes sem quebrar pelo correio", "ARQUITETURA DO PRODUTO").save(IMG_DIR / "c2_e.jpg")
    # c2_f: Infográfico dedicado: "No Late Fees. Ever."
    render_c2_f_no_late_fees()
    # c2_g: Infográfico contábil dedicado dos US$ 800M em multas anuais
    render_c2_g_late_fees_chart()
    
    # ─── ATO 3 · A BATALHA DO 'TOTAL ACCESS' & CARL ICAHN ───
    # c3_a: Fachada moderna da loja em Minneapolis (Total Access)
    make_scenic_cut(A / "blockbuster_store_minneapolis.jpg", "O CONTRA-ATAQUE: TOTAL ACCESS", "Antioco une o digital às 9.000 lojas físicas e vira o jogo contra a Netflix", "A ARMA HÍBRIDA").save(IMG_DIR / "c3_a.jpg")
    # c3_b: Fachada vintage da loja
    make_scenic_cut(A / "blockbuster_store_vintage.jpg", "A TROCA IMEDIATA NO BALCÃO", "Assine pela internet e troque na loja: 2 milhões de novos clientes em meses", "O CERCO DA NETFLIX").save(IMG_DIR / "c3_b.jpg")
    # c3_c: Reed Hastings sob pressão
    frame_person_portrait(A / "reed_hastings.jpg", "O MOMENTO MAIS ASSUSTADOR", "Hastings admite: 'A Blockbuster quase quebrou a Netflix em 2006'", "PÂNICO EM LOS GATOS").save(IMG_DIR / "c3_c.jpg")
    # c3_d: Carl Icahn nos anos 80/90 como invasor de Wall Street
    frame_person_portrait(A / "carl_icahn_wall_street.jpg", "CARL ICAHN · O TUBARÃO DE WALL STREET", "O investidor ativista que comprou ações e exigiu cortes imediatos no digital", "A INTERVENÇÃO").save(IMG_DIR / "c3_d.jpg")
    # c3_e: Split-screen Antioco vs Icahn
    make_split_screen(A / "john_antioco.jpg", A / "carl_icahn.jpg", "JOHN ANTIOCO", "Aboliu Multas e Investiu no Digital", "CARL ICAHN", "Exigiu Lucro Imediato no Balcão", "O CONFRONTO NO CONSELHO (2007)").save(IMG_DIR / "c3_e.jpg")
    # c3_f: Jim Keyes
    frame_person_portrait(A / "jim_keyes.jpg", "JIM KEYES · EX-CEO DO 7-ELEVEN", "Substituto de Antioco que cancelou o Total Access para focar em pipoca e doces", "A VISÃO ANACRÔNICA").save(IMG_DIR / "c3_f.jpg")
    # c3_g: Loja da Blockbuster em 2009 (Addison, Illinois)
    make_scenic_cut(A / "blockbuster_store_2009.jpg", "O SUICÍDIO ESTRATÉGICO", "A volta das cobranças no online e o abandono da guerra contra a Netflix", "O RESPIRO DE HASTINGS").save(IMG_DIR / "c3_g.jpg")
    
    # ─── ATO 4 · O PONTO DE NÃO-RETORNO: O STREAMING & A FALÊNCIA ───
    # c4_a: Infográfico da interface do botão "Watch Instantly" em 2007
    render_c4_a_watch_instantly()
    # c4_b: Envelopes da Netflix empilhados em centros de distribuição
    make_scenic_cut(A / "netflix_envelope.jpg", "A ÂNCORA DOS ALUGUÉIS COMERCIAIS", "Centenas de milhões de dólares mensais mantendo 9.000 imóveis e funcionários", "O PESO DA ESTRUTURA").save(IMG_DIR / "c4_b.jpg")
    # c4_c: Fechamento de loja em Miami Beach
    make_scenic_cut(A / "blockbuster_closing_miami.jpg", "A CRISE DE 2008 & O CRÉDITO FECHADO", "Bancos cortam linhas e a dívida da Blockbuster ultrapassa US$ 1 bilhão", "HEMORRAGIA FINANCEIRA").save(IMG_DIR / "c4_c.jpg")
    # c4_d: Petição judicial de falência (Chapter 11) protocolada em Nova York
    render_c4_d_bankruptcy_filing()
    # c4_e: Loja fechando com faixas gigantes de liquidação judicial (Ypsilanti)
    make_scenic_cut(A / "blockbuster_store_closing_liquidation.jpg", "LIQUIDAÇÃO TOTAL DE 9.000 LOJAS", "Letreiros arrancados e fitas leiloadas por centavos em todo o mundo", "O FIM DE UMA ERA").save(IMG_DIR / "c4_e.jpg")
    
    # ─── ATO 5 · A ÚLTIMA LOJA DA TERRA & O CASO NAS TELAS ───
    # c5_a: A última loja de Bend, Oregon (exterior icônico)
    make_scenic_cut(A / "last_blockbuster_bend.jpg", "A ÚLTIMA BLOCKBUSTER DA TERRA", "A loja sobrevivente de Bend, Oregon: relíquia viva da era analógica", "O SANTUÁRIO").save(IMG_DIR / "c5_a.jpg")
    # c5_b: Interior autêntico da loja de Bend com clientes e prateleiras
    make_scenic_cut(A / "last_blockbuster_bend_interior.jpg", "SANDI HARDING & A RESISTÊNCIA", "Turistas do mundo todo em peregrinação pelo carpete azul e caixas de DVD", "NOSTALGIA GLOBAL").save(IMG_DIR / "c5_b.jpg")
    # c5_c: O cartão de membro oficial da Blockbuster
    make_scenic_cut(A / "blockbuster_membership_card.jpg", "O CARTÃO AZUL E AMARELO", "O símbolo da infância dos anos 90 preservado como peça de museu", "ARQUIVO HISTÓRICO").save(IMG_DIR / "c5_c.jpg")
    # c5_d: Pôster oficial do documentário The Last Blockbuster (2020)
    frame_movie_poster(A / "poster_the_last_blockbuster.jpg", "DOCUMENTÁRIO: THE LAST BLOCKBUSTER (2020)", "Direção: Taylor Morden · Depoimentos de Kevin Smith e a saga da loja de Bend", "REFERÊNCIA CINEMATOGRÁFICA", "DOCUMENTÁRIO OFICIAL").save(IMG_DIR / "c5_d.jpg")
    # c5_e: Pôster oficial da série da Netflix Blockbuster (2022)
    frame_movie_poster(A / "poster_blockbuster_netflix.jpg", "SÉRIE ORIGINAL NETFLIX: BLOCKBUSTER (2022)", "A ironia da história: a Netflix transformando a carcaça da rival em comédia", "REFERÊNCIA AUDIOVISUAL", "SÉRIE ORIGINAL NETFLIX").save(IMG_DIR / "c5_e.jpg")
    # c5_f: A fita magnética desfiada simbolizando o fim da mídia física
    make_scenic_cut(A / "vhs_tape.jpg", "A FITA MAGNÉTICA EM RUÍNAS", "A destruição inevitável de quem insiste em cobrar pedágio pelo passado", "A LIÇÃO MORAL").save(IMG_DIR / "c5_f.jpg")
    # c5_g: Conclusão CTA oficial
    make_cta_conclusion(IMG_DIR / "c5_g.jpg")
    
    # ─── CAPAS CAPITULARES OFICIAIS (ATOS 1 A 5) ───
    make_chapter_cover(A / "dallas_skyline.jpg", 1, "O Gancho Fatal & A Sala de Dallas", "A PROPOSTA DE US$ 50 MILHÕES E O RISO DA SOBERBA", "ANO: 2000", CAPAS_DIR / "capa_ato1.jpg")
    make_chapter_cover(A / "blockbuster_vhs_tape_real.jpg", 2, "O Império da Multa & O Envelope Vermelho", "OS US$ 800 MILHÕES DE TAXAS E O NASCIMENTO DA NETFLIX", "PERÍODO: 1985 — 2002", CAPAS_DIR / "capa_ato2.jpg")
    make_chapter_cover(A / "blockbuster_store_interior_aisles.jpg", 3, "A Batalha do Total Access & Carl Icahn", "A VIRADA QUE QUASE QUEBROU A NETFLIX E O TIRO NO PÉ", "PERÍODO: 2004 — 2007", CAPAS_DIR / "capa_ato3.jpg")
    make_chapter_cover(A / "blockbuster_store_closing_liquidation.jpg", 4, "O Ponto de Não-Retorno & A Falência", "O BOTÃO DE STREAMING E O COLAPSO DE 1 BILHÃO", "PERÍODO: 2007 — 2010", CAPAS_DIR / "capa_ato4.jpg")
    make_chapter_cover(A / "last_blockbuster_bend.jpg", 5, "A Última Loja da Terra & O Caso nas Telas", "A SOBREVIVENTE DE BEND E AS OBRAS AUDIOVISUAIS", "PERÍODO: 2010 — PRESENTE", CAPAS_DIR / "capa_ato5.jpg")
    
    print("✅ Todas as 32 cenas EXCLUSIVAS e as 5 capas oficiais foram compostas com sucesso!")

if __name__ == "__main__":
    main()
