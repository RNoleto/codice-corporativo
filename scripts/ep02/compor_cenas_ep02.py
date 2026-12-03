"""
Compositor e Formatador de Cenas Visuais e Capas dos Atos (1080p) · Episódio 02
Ferrari vs. Lamborghini: A Vingança dos Tratores · Códice Corporativo
(Versão Atualizada com Padrão de Qualidade Rigoroso: Sem Barras Artificiais,
Enquadramento Focado no Rosto das Pessoas e Capas de Atos Cinematográficas)
"""

import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep02"
ACERVO_DIR = EP_DIR / "acervo_bruto"

WIDTH = 1920
HEIGHT = 1080

# Cores Oficiais Códice Corporativo
COLOR_CARMINE = (220, 38, 38)     # #DC2626 Vermelho Carimbo
COLOR_AMBER = (252, 165, 165)     # #FCA5A5 Alerta Suave
COLOR_GOLD = (212, 175, 55)       # #D4AF37 Dourado Metálico
COLOR_WHITE = (248, 250, 252)     # #F8FAFC Branco Platina
COLOR_GRAY = (148, 163, 184)      # #94A3B8 Cinza Dossiê
COLOR_DARK_BG = (10, 14, 20)      # Ônix Profundo

def get_font(size, bold=False, serif=False):
    if serif:
        font_paths = [
            r"C:\Windows\Fonts\georgiab.ttf" if bold else r"C:\Windows\Fonts\georgia.ttf",
            r"C:\Windows\Fonts\timesbd.ttf" if bold else r"C:\Windows\Fonts\times.ttf",
        ]
    else:
        font_paths = [
            r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
            r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
        ]
    for p in font_paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except:
                pass
    return ImageFont.load_default()

def draw_corner_brackets(draw, x0, y0, x1, y1, arm_len=36, thickness=3, color=COLOR_CARMINE):
    # Top-Left
    draw.line([x0, y0, x0 + arm_len, y0], fill=color, width=thickness)
    draw.line([x0, y0, x0, y0 + arm_len], fill=color, width=thickness)
    # Top-Right
    draw.line([x1, y0, x1 - arm_len, y0], fill=color, width=thickness)
    draw.line([x1, y0, x1, y0 + arm_len], fill=color, width=thickness)
    # Bottom-Left
    draw.line([x0, y1, x0 + arm_len, y1], fill=color, width=thickness)
    draw.line([x0, y1, x0, y1 - arm_len], fill=color, width=thickness)
    # Bottom-Right
    draw.line([x1, y1, x1 - arm_len, y1], fill=color, width=thickness)
    draw.line([x1, y1, x1, y1 - arm_len], fill=color, width=thickness)

def fit_to_canvas(img, target_w=WIDTH, target_h=HEIGHT, top_anchor=False):
    """Redimensiona e recorta mantendo o preenchimento total do canvas."""
    orig_w, orig_h = img.size
    ratio = max(target_w / orig_w, target_h / orig_h)
    new_w, new_h = int(orig_w * ratio), int(orig_h * ratio)
    resized = img.resize((new_w, new_h), Image.Resampling.LANCZOS)
    left = (new_w - target_w) // 2
    top = 0 if top_anchor else (new_h - target_h) // 2
    return resized.crop((left, top, left + target_w, top + target_h))

def apply_cinematic_grade(img):
    """
    Aplica contraste cinematográfico sutil.
    REGRA CRÍTICA: Sem nenhuma barra escura ou gradiente pesado artificial no topo ou na base!
    A imagem preenche a tela inteira com clareza.
    """
    enhancer_con = ImageEnhance.Contrast(img)
    img_graded = enhancer_con.enhance(1.05)
    return img_graded

def frame_person_portrait(img_path, position="right"):
    """
    Padrão Oficial de Enquadramento de Pessoas (Documentary Ambient Canvas).
    Garante que 100% da cabeça, olhos e rosto da pessoa fiquem perfeitamente visíveis,
    com a proporção natural preservada e fundo cinematográfico atmosférico.
    """
    im = Image.open(img_path).convert("RGB")
    
    # 1. Background atmosférico 1920x1080 com leve desfoque e escurecimento
    bg_ratio = max(WIDTH / im.width, HEIGHT / im.height)
    bg_w, bg_h = int(im.width * bg_ratio), int(im.height * bg_ratio)
    bg = im.resize((bg_w, bg_h), Image.Resampling.LANCZOS)
    bg_crop = bg.crop(((bg_w - WIDTH) // 2, 0, (bg_w - WIDTH) // 2 + WIDTH, HEIGHT))
    bg_blur = bg_crop.filter(ImageFilter.GaussianBlur(32))
    enhancer = ImageEnhance.Brightness(bg_blur)
    bg_dark = enhancer.enhance(0.42)
    
    # 2. Retrato nítido em primeiro plano com headroom adequado
    fg_h = 980
    fg_w = int(im.width * (fg_h / im.height))
    # Limita a largura máxima do portrait a 850px para não dominar a tela toda
    if fg_w > 850:
        fg_w = 850
        fg_h = int(im.height * (fg_w / im.width))
        
    fg = im.resize((fg_w, fg_h), Image.Resampling.LANCZOS)
    
    canvas = bg_dark.copy()
    draw = ImageDraw.Draw(canvas)
    
    if position == "right":
        fg_x = WIDTH - fg_w - 90
        fg_y = (HEIGHT - fg_h) // 2
    elif position == "center":
        fg_x = (WIDTH - fg_w) // 2
        fg_y = (HEIGHT - fg_h) // 2
    else: # left
        fg_x = 90
        fg_y = (HEIGHT - fg_h) // 2
        
    # Sombra projetada para profundidade visual
    draw.rectangle([fg_x - 12, fg_y - 12, fg_x + fg_w + 12, fg_y + fg_h + 12], fill=(0, 0, 0))
    canvas.paste(fg, (fg_x, fg_y))
    # Borda sutil de recorte profissional
    draw.rectangle([fg_x, fg_y, fg_x + fg_w, fg_y + fg_h], outline=COLOR_CARMINE, width=2)
    
    return canvas

def create_act_cover(act_roman, act_title, act_sub, period, bg_image_path):
    """
    Gera o Card Cinematográfico Oficial de Transição Capitular do Ato.
    Segue rigorosamente o modelo do primeiro episódio com cantoneiras douradas,
    badge capitular centralizado e tipografia serifada de alto contraste.
    """
    if bg_image_path and Path(bg_image_path).exists():
        raw_bg = Image.open(bg_image_path).convert("RGB")
        canvas = fit_to_canvas(raw_bg)
        # Escurecimento suave homogêneo (apenas para legibilidade dos textos centrais, sem barras sólidas)
        enhancer = ImageEnhance.Brightness(canvas)
        canvas = enhancer.enhance(0.55)
    else:
        canvas = Image.new("RGB", (WIDTH, HEIGHT), (10, 13, 18))
        
    draw = ImageDraw.Draw(canvas)
    margin = 45
    
    # Moldura tática e cantoneiras douradas/carmim
    draw.rectangle([margin, margin, WIDTH - margin, HEIGHT - margin], outline=(*COLOR_GOLD, 90), width=1)
    draw_corner_brackets(draw, margin, margin, WIDTH - margin, HEIGHT - margin, arm_len=40, thickness=3, color=COLOR_GOLD)
    
    f_meta = get_font(13, bold=True)
    f_brand = get_font(16, bold=True)
    f_badge = get_font(15, bold=True)
    f_title = get_font(52, bold=True, serif=True)
    f_sub = get_font(23, bold=True)
    f_period = get_font(17, bold=False)
    
    # 1. Header Superior
    # Esquerda: Dossiê
    draw.text((margin + 25 + 2, margin + 22 + 2), "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA", fill=(0, 0, 0), font=f_meta)
    draw.text((margin + 25, margin + 22), "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA", fill=COLOR_GRAY, font=f_meta)
    
    # Direita: Códice Corporativo
    wm_x = WIDTH - margin - 25
    draw.text((wm_x + 2, margin + 18 + 2), "CÓDICE CORPORATIVO", fill=(0, 0, 0), font=f_brand, anchor="ra")
    draw.text((wm_x + 2, margin + 38 + 2), "EPISÓDIO 02 · FERRARI VS. LAMBORGHINI", fill=(0, 0, 0), font=f_meta, anchor="ra")
    draw.text((wm_x, margin + 18), "CÓDICE CORPORATIVO", fill=COLOR_WHITE, font=f_brand, anchor="ra")
    draw.text((wm_x, margin + 38), "EPISÓDIO 02 · FERRARI VS. LAMBORGHINI", fill=COLOR_AMBER, font=f_meta, anchor="ra")
    draw.ellipse([wm_x + 10, margin + 22, wm_x + 18, margin + 30], fill=COLOR_CARMINE)
    
    # 2. Bloco Central de Tipografia do Ato
    badge_w = 340
    badge_h = 40
    badge_x = (WIDTH - badge_w) // 2
    badge_y = HEIGHT - 350
    
    draw.rectangle([badge_x, badge_y, badge_x + badge_w, badge_y + badge_h], fill=(12, 16, 24, 240), outline=COLOR_CARMINE, width=1)
    draw.rectangle([badge_x, badge_y, badge_x + 5, badge_y + badge_h], fill=COLOR_CARMINE)
    draw.rectangle([badge_x + badge_w - 5, badge_y, badge_x + badge_w, badge_y + badge_h], fill=COLOR_CARMINE)
    draw.text((WIDTH // 2, badge_y + badge_h // 2), f"ATO {act_roman} · TRANSIÇÃO CAPITULAR", fill=COLOR_GOLD, font=f_badge, anchor="mm")
    
    # Textos com Sombra Reforçada para legibilidade absoluta
    def draw_shadowed(text, y, font, color, radius=3):
        for dx in range(-radius, radius + 1):
            for dy in range(-radius, radius + 1):
                if abs(dx) + abs(dy) <= radius:
                    draw.text((WIDTH // 2 + dx, y + dy), text, fill=(0, 0, 0), font=font, anchor="mm")
        draw.text((WIDTH // 2, y), text, fill=color, font=font, anchor="mm")
        
    draw_shadowed(act_title.upper(), HEIGHT - 250, f_title, COLOR_WHITE, radius=4)
    draw_shadowed(act_sub, HEIGHT - 180, f_sub, COLOR_AMBER, radius=3)
    draw_shadowed(f"PERÍODO HISTÓRICO: {period}", HEIGHT - 130, f_period, COLOR_GRAY, radius=2)
    
    return canvas

def create_editorial_card(title, subtitle, tag, year):
    canvas = Image.new("RGB", (WIDTH, HEIGHT), COLOR_DARK_BG)
    draw = ImageDraw.Draw(canvas)
    
    for x in range(0, WIDTH, 120):
        draw.line([x, 0, x, HEIGHT], fill=(20, 26, 36), width=1)
    for y in range(0, HEIGHT, 120):
        draw.line([0, y, WIDTH, y], fill=(20, 26, 36), width=1)
        
    f_stamp = get_font(14, bold=True)
    f_title = get_font(50, bold=True)
    f_sub = get_font(23, bold=False)
    
    card_w, card_h = 1420, 520
    cx = (WIDTH - card_w) // 2
    cy = (HEIGHT - card_h) // 2
    
    draw.rectangle([cx + 6, cy + 6, cx + card_w + 6, cy + card_h + 6], fill=(0, 0, 0))
    draw.rectangle([cx, cy, cx + card_w, cy + card_h], fill=(14, 19, 28), outline=COLOR_CARMINE, width=2)
    draw.rectangle([cx, cy, cx + 8, cy + card_h], fill=COLOR_CARMINE)
    
    draw.rectangle([cx + 50, cy + 50, cx + 50 + 260, cy + 85], fill=(26, 34, 46), outline=COLOR_CARMINE, width=1)
    draw.text((cx + 180, cy + 67), tag, fill=COLOR_AMBER, font=f_stamp, anchor="mm")
    draw.text((cx + 340, cy + 67), year, fill=COLOR_GRAY, font=f_stamp, anchor="lm")
    
    draw.line([cx + 50, cy + 115, cx + card_w - 50, cy + 115], fill=(40, 50, 68), width=1)
    draw.text((cx + 50, cy + 160), title, fill=COLOR_WHITE, font=f_title)
    draw.text((cx + 50, cy + 245), subtitle, fill=COLOR_GRAY, font=f_sub)
    
    draw.line([cx + 50, cy + card_h - 90, cx + card_w - 50, cy + card_h - 90], fill=(40, 50, 68), width=1)
    draw.text((cx + 50, cy + card_h - 55), "CÓDICE CORPORATIVO · REGISTRO HISTÓRICO CONFIDENCIAL", fill=COLOR_GOLD, font=f_stamp)
    draw.text((cx + card_w - 50, cy + card_h - 55), "ARQUIVO Nº 02 · CLASSIFICAÇÃO A", fill=COLOR_GRAY, font=f_stamp, anchor="rm")
    return canvas

def create_clutch_comparison():
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (10, 13, 18))
    draw = ImageDraw.Draw(canvas)
    
    clutch_file = ACERVO_DIR / "clutch_friction_plate.jpg"
    engine_file = ACERVO_DIR / "ferrari_250gt_engine.jpg"
    
    img_l = Image.open(engine_file).convert("RGB") if engine_file.exists() else Image.new("RGB", (WIDTH // 2, HEIGHT), (20, 25, 35))
    img_r = Image.open(clutch_file).convert("RGB") if clutch_file.exists() else Image.new("RGB", (WIDTH // 2, HEIGHT), (25, 20, 20))
    
    half_w = (WIDTH - 40) // 2
    fit_l = fit_to_canvas(img_l, half_w, HEIGHT - 100)
    fit_r = fit_to_canvas(img_r, half_w, HEIGHT - 100)
    
    canvas.paste(fit_l, (15, 50))
    canvas.paste(fit_r, (WIDTH // 2 + 5, 50))
    
    draw.rectangle([WIDTH // 2 - 3, 50, WIDTH // 2 + 3, HEIGHT - 50], fill=COLOR_CARMINE)
    
    f_card_title = get_font(26, bold=True)
    f_card_sub = get_font(17, bold=False)
    f_price = get_font(36, bold=True)
    
    card_l_y = HEIGHT - 230
    draw.rectangle([35, card_l_y, 35 + 540, card_l_y + 130], fill=(12, 16, 22, 235), outline=(60, 75, 95), width=1)
    draw.rectangle([35, card_l_y, 41, card_l_y + 130], fill=(200, 30, 30))
    draw.text((60, card_l_y + 20), "TRANSMISSÃO FERRARI 250 GT", fill=COLOR_WHITE, font=f_card_title)
    draw.text((60, card_l_y + 55), "Custo cobrado na oficina de Maranello:", fill=COLOR_GRAY, font=f_card_sub)
    draw.text((60, card_l_y + 85), "1.000 LIRAS POR TROCA", fill=(255, 90, 90), font=f_price)
    
    draw.rectangle([WIDTH // 2 + 25, card_l_y, WIDTH // 2 + 25 + 540, card_l_y + 130], fill=(12, 16, 22, 235), outline=(60, 75, 95), width=1)
    draw.rectangle([WIDTH // 2 + 25, card_l_y, WIDTH // 2 + 31, card_l_y + 130], fill=COLOR_GOLD)
    draw.text((WIDTH // 2 + 50, card_l_y + 20), "PEÇA COMERCIAL BORG & BECK", fill=COLOR_WHITE, font=f_card_title)
    draw.text((WIDTH // 2 + 50, card_l_y + 55), "Custo idêntico no estoque de tratores:", fill=COLOR_GRAY, font=f_card_sub)
    draw.text((WIDTH // 2 + 50, card_l_y + 85), "10 LIRAS (A MESMA PEÇA)", fill=COLOR_GOLD, font=f_price)
    
    return canvas

def main():
    print("=================================================================")
    print("🎨 RECOMPONDO CENAS E CAPAS COM PADRÃO DE QUALIDADE REFINADO")
    print("=================================================================\n")
    
    # ---------------- ATO 1 ----------------
    ato1_dir = EP_DIR / "ato1" / "imagens"
    ato1_dir.mkdir(parents=True, exist_ok=True)
    
    # Cena 1: Ferrari 250 GT (Full bleed 1080p, sem barras pretas)
    f250 = ACERVO_DIR / "ferrari_250gt_scene.jpg"
    img_c1 = fit_to_canvas(Image.open(f250).convert("RGB"))
    apply_cinematic_grade(img_c1).save(ato1_dir / "cena_01_gancho_fatal.jpg", quality=95)
    
    # Cena 2: Embreagem 10 Liras (Split técnico)
    c2_img = create_clutch_comparison()
    apply_cinematic_grade(c2_img).save(ato1_dir / "cena_02_embreagem_10_liras.jpg", quality=95)
    
    # Cena 3: Enzo Ferrari (Enquadramento Perfeito com Rosto 100% Visível)
    enzo_f = ACERVO_DIR / "enzo_ferrari_portrait.jpg"
    img_c3 = frame_person_portrait(enzo_f, position="right")
    apply_cinematic_grade(img_c3).save(ato1_dir / "cena_03_insulto_maranello.jpg", quality=95)
    
    # Capa Oficial do Ato 1 com foto de fundo e cantoneiras
    create_act_cover("I", "O Gancho Fatal & O Insulto de Maranello",
                     "A Embreagem de 10 Liras e a Soberba de Enzo Ferrari",
                     "1962 · EMILIA-ROMAGNA", f250).save(ato1_dir / "capa_ato1.jpg", quality=95)
    print("✓ Ato 1 recomposto (Cena 3 com rosto de Enzo 100% visível + Capa Capitular)")

    # ---------------- ATO 2 ----------------
    ato2_dir = EP_DIR / "ato2" / "imagens"
    ato2_dir.mkdir(parents=True, exist_ok=True)
    
    # Cena 1: Ferruccio Lamborghini (Enquadramento de Rosto Perfeito)
    ferr_p = ACERVO_DIR / "ferruccio_portrait.jpg"
    img_a2_c1 = frame_person_portrait(ferr_p, position="right")
    apply_cinematic_grade(img_a2_c1).save(ato2_dir / "cena_01_infancia_guerra.jpg", quality=95)
    
    # Cena 2: Trator Carioca 1948
    tc_f = ACERVO_DIR / "trator_carioca_1948.jpg"
    img_a2_c2 = Image.open(tc_f).convert("RGB") if tc_f.exists() else create_editorial_card(
        "O TRATOR CARIOCA", "A sucata militar transformada no motor agrícola da Itália", "SUCESSO INDUSTRIAL", "1948 · CENTO")
    apply_cinematic_grade(fit_to_canvas(img_a2_c2)).save(ato2_dir / "cena_02_trator_carioca.jpg", quality=95)
    
    # Cena 3: Império Bruciatori & Quatro Ferraris
    img_a2_c3 = create_editorial_card(
        "O IMPÉRIO DAS CHAMAS: LAMBORGHINI BRUCIATORI",
        "O multimilionário que comprou quatro Ferraris e exigiu perfeição mecânica",
        "PODER & CAPITAL", "1955–1961"
    )
    apply_cinematic_grade(img_a2_c3).save(ato2_dir / "cena_03_imperio_bruciatori.jpg", quality=95)
    
    # Capa Oficial do Ato 2
    create_act_cover("II", "A Gênese do Mago dos Tratores",
                     "Da Lama de Renazzo à Fortuna da Lamborghini Trattori",
                     "1916 — 1962 · ITÁLIA", ferr_p).save(ato2_dir / "capa_ato2.jpg", quality=95)
    print("✓ Ato 2 recomposto (Cena 1 com rosto de Ferruccio 100% visível + Capa Capitular)")

    # ---------------- ATO 3 ----------------
    ato3_dir = EP_DIR / "ato3" / "imagens"
    ato3_dir.mkdir(parents=True, exist_ok=True)
    
    # Cena 1: Fábrica Sant'Agata
    fab_f = ACERVO_DIR / "fabrica_sant_agata_1963.jpg"
    img_a3_c1 = Image.open(fab_f).convert("RGB") if fab_f.exists() else create_editorial_card(
        "SANT'AGATA BOLOGNESE", "A fábrica ultramoderna erguida a 30 km de Maranello", "AFRONTA GEOGRÁFICA", "MAIO · 1963")
    apply_cinematic_grade(fit_to_canvas(img_a3_c1)).save(ato3_dir / "cena_01_fabrica_sant_agata.jpg", quality=95)
    
    # Cena 2: Giotto Bizzarrini (Enquadramento de Rosto Perfeito)
    biz_f = ACERVO_DIR / "giotto_bizzarrini.jpg"
    img_a3_c2 = frame_person_portrait(biz_f, position="right")
    apply_cinematic_grade(img_a3_c2).save(ato3_dir / "cena_02_fuga_cerebros_bizzarrini.jpg", quality=95)
    
    # Cena 3: Touro 350 GTV
    gtv_f = ACERVO_DIR / "lamborghini_350gtv.jpg"
    img_a3_c3 = fit_to_canvas(Image.open(gtv_f).convert("RGB"), top_anchor=True)
    apply_cinematic_grade(img_a3_c3).save(ato3_dir / "cena_03_o_touro_350gtv.jpg", quality=95)
    
    # Capa Oficial do Ato 3
    create_act_cover("III", "A Vingança de Sant'Agata",
                     "A Fábrica no Quintal de Enzo e o Nascimento do Touro Furioso",
                     "1963 — 1964 · BOLONHA", gtv_f).save(ato3_dir / "capa_ato3.jpg", quality=95)
    print("✓ Ato 3 recomposto (Cena 2 com rosto de Bizzarrini 100% visível + Capa Capitular)")

    # ---------------- ATO 4 ----------------
    ato4_dir = EP_DIR / "ato4" / "imagens"
    ato4_dir.mkdir(parents=True, exist_ok=True)
    
    # Cena 1: Marcello Gandini (Enquadramento de Rosto Perfeito)
    gan_f = ACERVO_DIR / "marcello_gandini.jpg"
    img_a4_c1 = frame_person_portrait(gan_f, position="right")
    apply_cinematic_grade(img_a4_c1).save(ato4_dir / "cena_01_conspiracao_miura.jpg", quality=95)
    
    # Cena 2: Salão de Genebra 1966: Lamborghini Miura
    miu_f = ACERVO_DIR / "lamborghini_miura.jpg"
    img_a4_c2 = fit_to_canvas(Image.open(miu_f).convert("RGB"))
    apply_cinematic_grade(img_a4_c2).save(ato4_dir / "cena_02_salao_genebra_1966.jpg", quality=95)
    
    # Cena 3: Frank Sinatra (Enquadramento de Rosto Perfeito)
    sin_f = ACERVO_DIR / "frank_sinatra.jpg"
    img_a4_c3 = frame_person_portrait(sin_f, position="right")
    apply_cinematic_grade(img_a4_c3).save(ato4_dir / "cena_03_sinatra_panico_ferrari.jpg", quality=95)
    
    # Capa Oficial do Ato 4
    create_act_cover("IV", "O Milagre do Miura & O Terror de Enzo",
                     "O Primeiro Supercarro do Mundo Humilha as Ferraris",
                     "1966 — 1971 · GENEBRA", miu_f).save(ato4_dir / "capa_ato4.jpg", quality=95)
    print("✓ Ato 4 recomposto (Cenas 1 e 3 com rostos de Gandini e Sinatra 100% visíveis + Capa Capitular)")

    # ---------------- ATO 5 ----------------
    ato5_dir = EP_DIR / "ato5" / "imagens"
    ato5_dir.mkdir(parents=True, exist_ok=True)
    
    # Cena 1: Crise de 1973 & Countach
    cou_f = ACERVO_DIR / "lamborghini_countach_lp400.jpg"
    img_a5_c1 = Image.open(cou_f).convert("RGB") if cou_f.exists() else create_editorial_card(
        "A TEMPESTADE DE 1973 & O COUNTACH", "A crise do petróleo e a despedida sem dívidas de Ferruccio", "REVIRAVOLTA", "1973–1974")
    apply_cinematic_grade(fit_to_canvas(img_a5_c1)).save(ato5_dir / "cena_01_crise_petroleo_1973.jpg", quality=95)
    
    # Cena 2: Vinhas de La Fiorita (Full bleed 1080p sem barras)
    vin_f = ACERVO_DIR / "umbria_vineyard.jpg"
    img_a5_c2 = fit_to_canvas(Image.open(vin_f).convert("RGB"))
    apply_cinematic_grade(img_a5_c2).save(ato5_dir / "cena_02_vinhas_la_fiorita.jpg", quality=95)
    
    # Cena 3: O Caso nas Telas
    img_a5_c3 = create_editorial_card(
        "LAMBORGHINI: O HOMEM POR TRÁS DA LENDA",
        "O duelo imortalizado no cinema em 2022 e a ironia das corporações globais",
        "CINEMA & LEGADO", "2022 · HOJE"
    )
    apply_cinematic_grade(img_a5_c3).save(ato5_dir / "cena_03_caso_nas_telas_filme.jpg", quality=95)
    
    # Cena 4: A Lição Moral
    due_f = ACERVO_DIR / "duelo_ferrari_vs_lamborghini.jpg"
    img_a5_c4 = Image.open(due_f).convert("RGB") if due_f.exists() else create_editorial_card(
        "A LIÇÃO DA SOBERBA CORPORATIVA",
        "Quando você desdenha de quem tem talento e determinação, financia a sua própria derrota.",
        "VEREDITO EDITORIAL", "CÓDICE CORPORATIVO"
    )
    apply_cinematic_grade(fit_to_canvas(img_a5_c4)).save(ato5_dir / "cena_04_licao_moral_encerramento.jpg", quality=95)
    
    # Capa Oficial do Ato 5
    create_act_cover("V", "O Retiro do Patriarca & A Lição Moral",
                     "O Adeus Sem Dívidas, as Vinhas de La Fiorita e a Soberba",
                     "1973 — PRESENTE · ÚMBRIA", vin_f).save(ato5_dir / "capa_ato5.jpg", quality=95)
    print("✓ Ato 5 recomposto (Vinhas e Lição Moral limpas + Capa Capitular)")

    print("\n🎉 Todas as cenas e capas foram recompostas seguindo o padrão de qualidade!")

if __name__ == "__main__":
    main()
