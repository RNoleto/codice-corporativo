"""
Compositor Avançado de Acervo Dinâmico & Capas Capitulares · Episódio 02
Ferrari vs. Lamborghini: A Vingança dos Tratores · Códice Corporativo

Implementa:
1. Capas Capitulares Oficiais salvas em assets/capas/ep02/ e producao/ep02/atoX/imagens/
2. Split-screens obrigatórios para confrontos e duplas históricas (Enzo vs Ferruccio, Bizzarrini & Dallara, Sinatra vs Enzo)
3. Enquadramento de rostos (Documentary Ambient Canvas) com visibilidade total
4. Eliminação total de barras pretas/transparentes
"""

import os
import shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep02"
ACERVO_DIR = EP_DIR / "acervo_bruto"
CAPAS_DIR = BASE_DIR / "assets" / "capas" / "ep02"
CAPAS_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1920
HEIGHT = 1080

COLOR_CARMINE = (220, 38, 38)     # #DC2626 Vermelho Carimbo
COLOR_AMBER = (252, 165, 165)     # #FCA5A5 Alerta Suave
COLOR_GOLD = (212, 175, 55)       # #D4AF37 Dourado Metálico
COLOR_WHITE = (248, 250, 252)     # #F8FAFC Branco Platina
COLOR_GRAY = (148, 163, 184)      # #94A3B8 Cinza Dossiê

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

def draw_corner_brackets(draw, x0, y0, x1, y1, arm_len=40, thickness=3, color=COLOR_GOLD):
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
    orig_w, orig_h = img.size
    ratio = max(target_w / orig_w, target_h / orig_h)
    new_w, new_h = int(orig_w * ratio), int(orig_h * ratio)
    resized = img.resize((new_w, new_h), Image.Resampling.LANCZOS)
    left = (new_w - target_w) // 2
    top = 0 if top_anchor else (new_h - target_h) // 2
    return resized.crop((left, top, left + target_w, top + target_h))

def apply_cinematic_grade(img):
    """Contraste suave sem nenhuma barra preta no topo ou base."""
    enhancer_con = ImageEnhance.Contrast(img)
    return enhancer_con.enhance(1.05)

def frame_person_portrait(img_path, position="right"):
    """Documentary Ambient Canvas para retratos de uma pessoa."""
    im = Image.open(img_path).convert("RGB")
    bg_ratio = max(WIDTH / im.width, HEIGHT / im.height)
    bg_w, bg_h = int(im.width * bg_ratio), int(im.height * bg_ratio)
    bg = im.resize((bg_w, bg_h), Image.Resampling.LANCZOS)
    bg_crop = bg.crop(((bg_w - WIDTH) // 2, 0, (bg_w - WIDTH) // 2 + WIDTH, HEIGHT))
    bg_blur = bg_crop.filter(ImageFilter.GaussianBlur(32))
    bg_dark = ImageEnhance.Brightness(bg_blur).enhance(0.42)
    
    fg_h = 980
    fg_w = int(im.width * (fg_h / im.height))
    if fg_w > 850:
        fg_w = 850
        fg_h = int(im.height * (fg_w / im.width))
    fg = im.resize((fg_w, fg_h), Image.Resampling.LANCZOS)
    
    canvas = bg_dark.copy()
    draw = ImageDraw.Draw(canvas)
    
    fg_x = WIDTH - fg_w - 90 if position == "right" else (90 if position == "left" else (WIDTH - fg_w) // 2)
    fg_y = (HEIGHT - fg_h) // 2
    
    draw.rectangle([fg_x - 10, fg_y - 10, fg_x + fg_w + 10, fg_y + fg_h + 10], fill=(0, 0, 0))
    canvas.paste(fg, (fg_x, fg_y))
    draw.rectangle([fg_x, fg_y, fg_x + fg_w, fg_y + fg_h], outline=COLOR_CARMINE, width=2)
    return canvas

def create_duo_split_screen(img_l_path, name_l, role_l, img_r_path, name_r, role_r, center_badge="VS"):
    """
    Split screen de confronto com os dois personagens lado a lado.
    Rostos 100% visíveis, sem cortes, com identificação clara de cada um.
    """
    half_w = (WIDTH - 4) // 2
    
    def make_panel(p_path, name, role):
        im = Image.open(p_path).convert("RGB")
        bg_ratio = max(half_w / im.width, HEIGHT / im.height)
        bg_w, bg_h = int(im.width * bg_ratio), int(im.height * bg_ratio)
        bg = im.resize((bg_w, bg_h), Image.Resampling.LANCZOS)
        bg_crop = bg.crop(((bg_w - half_w) // 2, 0, (bg_w - half_w) // 2 + half_w, HEIGHT))
        bg_blur = bg_crop.filter(ImageFilter.GaussianBlur(30))
        bg_dark = ImageEnhance.Brightness(bg_blur).enhance(0.38)
        
        fg_h = int(HEIGHT * 0.90)
        fg_w = int(im.width * (fg_h / im.height))
        if fg_w > half_w - 40:
            fg_w = half_w - 40
            fg_h = int(im.height * (fg_w / im.width))
        fg = im.resize((fg_w, fg_h), Image.Resampling.LANCZOS)
        
        panel = bg_dark.copy()
        draw = ImageDraw.Draw(panel)
        fg_x = (half_w - fg_w) // 2
        fg_y = (HEIGHT - fg_h) // 2
        
        draw.rectangle([fg_x - 6, fg_y - 6, fg_x + fg_w + 6, fg_y + fg_h + 6], fill=(0, 0, 0))
        panel.paste(fg, (fg_x, fg_y))
        draw.rectangle([fg_x, fg_y, fg_x + fg_w, fg_y + fg_h], outline=COLOR_CARMINE, width=1)
        
        # Lower third do personagem
        lt_h = 100
        draw.rectangle([25, HEIGHT - lt_h - 25, half_w - 25, HEIGHT - 25], fill=(12, 16, 24, 235), outline=COLOR_CARMINE, width=1)
        draw.rectangle([25, HEIGHT - lt_h - 25, 30, HEIGHT - 25], fill=COLOR_CARMINE)
        f_n = get_font(23, bold=True)
        f_r = get_font(15, bold=False)
        draw.text((45, HEIGHT - lt_h - 10), name, fill=COLOR_WHITE, font=f_n)
        draw.text((45, HEIGHT - lt_h + 24), role, fill=COLOR_AMBER, font=f_r)
        return panel
        
    left_panel = make_panel(img_l_path, name_l, role_l)
    right_panel = make_panel(img_r_path, name_r, role_r)
    
    full = Image.new("RGB", (WIDTH, HEIGHT))
    full.paste(left_panel, (0, 0))
    full.paste(right_panel, (half_w + 4, 0))
    draw = ImageDraw.Draw(full)
    draw.rectangle([half_w, 0, half_w + 4, HEIGHT], fill=COLOR_CARMINE)
    
    # Central badge
    b_w, b_h = 76, 76
    bx = (WIDTH - b_w) // 2
    by = (HEIGHT - b_h) // 2
    draw.ellipse([bx - 4, by - 4, bx + b_w + 4, by + b_h + 4], fill=(0, 0, 0))
    draw.ellipse([bx, by, bx + b_w, by + b_h], fill=(16, 20, 28), outline=COLOR_GOLD, width=2)
    f_badge = get_font(24, bold=True)
    draw.text((WIDTH // 2, HEIGHT // 2), center_badge, fill=COLOR_GOLD, font=f_badge, anchor="mm")
    
    return full

def create_act_cover(act_roman, act_title, act_sub, period, bg_image_path):
    """
    Gera o Card Cinematográfico Oficial de Transição Capitular do Ato.
    """
    if bg_image_path and Path(bg_image_path).exists():
        raw_bg = Image.open(bg_image_path).convert("RGB")
        canvas = fit_to_canvas(raw_bg)
        enhancer = ImageEnhance.Brightness(canvas)
        canvas = enhancer.enhance(0.55)
    else:
        canvas = Image.new("RGB", (WIDTH, HEIGHT), (10, 13, 18))
        
    draw = ImageDraw.Draw(canvas)
    margin = 45
    
    draw.rectangle([margin, margin, WIDTH - margin, HEIGHT - margin], outline=(*COLOR_GOLD, 90), width=1)
    draw_corner_brackets(draw, margin, margin, WIDTH - margin, HEIGHT - margin, arm_len=40, thickness=3, color=COLOR_GOLD)
    
    f_meta = get_font(13, bold=True)
    f_brand = get_font(16, bold=True)
    f_badge = get_font(15, bold=True)
    f_title = get_font(52, bold=True, serif=True)
    f_sub = get_font(23, bold=True)
    f_period = get_font(17, bold=False)
    
    # Header
    draw.text((margin + 25 + 2, margin + 22 + 2), "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA", fill=(0, 0, 0), font=f_meta)
    draw.text((margin + 25, margin + 22), "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA", fill=COLOR_GRAY, font=f_meta)
    
    wm_x = WIDTH - margin - 25
    draw.text((wm_x + 2, margin + 18 + 2), "CÓDICE CORPORATIVO", fill=(0, 0, 0), font=f_brand, anchor="ra")
    draw.text((wm_x + 2, margin + 38 + 2), "EPISÓDIO 02 · FERRARI VS. LAMBORGHINI", fill=(0, 0, 0), font=f_meta, anchor="ra")
    draw.text((wm_x, margin + 18), "CÓDICE CORPORATIVO", fill=COLOR_WHITE, font=f_brand, anchor="ra")
    draw.text((wm_x, margin + 38), "EPISÓDIO 02 · FERRARI VS. LAMBORGHINI", fill=COLOR_AMBER, font=f_meta, anchor="ra")
    draw.ellipse([wm_x + 10, margin + 22, wm_x + 18, margin + 30], fill=COLOR_CARMINE)
    
    # Badge
    badge_w = 340
    badge_h = 40
    badge_x = (WIDTH - badge_w) // 2
    badge_y = HEIGHT - 350
    
    draw.rectangle([badge_x, badge_y, badge_x + badge_w, badge_y + badge_h], fill=(12, 16, 24, 240), outline=COLOR_CARMINE, width=1)
    draw.rectangle([badge_x, badge_y, badge_x + 5, badge_y + badge_h], fill=COLOR_CARMINE)
    draw.rectangle([badge_x + badge_w - 5, badge_y, badge_x + badge_w, badge_y + badge_h], fill=COLOR_CARMINE)
    draw.text((WIDTH // 2, badge_y + badge_h // 2), f"ATO {act_roman} · TRANSIÇÃO CAPITULAR", fill=COLOR_GOLD, font=f_badge, anchor="mm")
    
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

def create_clutch_comparison():
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (10, 13, 18))
    draw = ImageDraw.Draw(canvas)
    clutch_file = ACERVO_DIR / "clutch_friction_plate.jpg"
    engine_file = ACERVO_DIR / "ferrari_250gt_engine.jpg"
    
    img_l = Image.open(engine_file).convert("RGB")
    img_r = Image.open(clutch_file).convert("RGB")
    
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
    draw.rectangle([35, card_l_y, 35 + 540, card_l_y + 130], fill=(12, 16, 24, 235), outline=(60, 75, 95), width=1)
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
    print("🎨 COMPONDO ACERVO COMPLETO DE CORTES DINÂMICOS & CAPAS CAPITULARES")
    print("=================================================================\n")
    
    # 1. Gerar Split-Screens de Confronto
    split_duelo = create_duo_split_screen(
        ACERVO_DIR / "enzo_ferrari_portrait.jpg", "ENZO FERRARI", "Il Commendatore · Fundador da Scuderia Ferrari",
        ACERVO_DIR / "ferruccio_portrait.jpg", "FERRUCCIO LAMBORGHINI", "O Industrial de Tratores de Cento",
        center_badge="VS"
    )
    split_duelo.save(ACERVO_DIR / "split_duelo_enzo_ferruccio.jpg", quality=95)
    print("✓ Split Screen: Enzo vs Ferruccio gerado!")
    
    split_engenharia = create_duo_split_screen(
        ACERVO_DIR / "giotto_bizzarrini.jpg", "GIOTTO BIZZARRINI", "Engenheiro Chefe (ex-Ferrari 250 GTO)",
        ACERVO_DIR / "gian_paolo_dallara.jpg", "GIAN PAOLO DALLARA", "Prodígio dos Chassis aos 26 Anos",
        center_badge="V12"
    )
    split_engenharia.save(ACERVO_DIR / "split_bizzarrini_dallara.jpg", quality=95)
    print("✓ Split Screen: Bizzarrini & Dallara gerado!")
    
    split_sinatra_enzo = create_duo_split_screen(
        ACERVO_DIR / "frank_sinatra.jpg", "FRANK SINATRA", "Comprador do Miura · 'Quando já é alguém'",
        ACERVO_DIR / "enzo_ferrari_portrait.jpg", "ENZO FERRARI", "O Terror dos Boxes em Maranello",
        center_badge="VS"
    )
    split_sinatra_enzo.save(ACERVO_DIR / "split_sinatra_enzo.jpg", quality=95)
    print("✓ Split Screen: Frank Sinatra vs Enzo Ferrari gerado!")
    
    # 2. Gerar e salvar todas as 5 Capas Capitulares Oficiais em assets/capas/ep02/
    capas_data = {
        1: ("I", "O Gancho Fatal & O Insulto de Maranello", "A Embreagem de 10 Liras e a Soberba de Enzo Ferrari", "1962 · EMILIA-ROMAGNA", ACERVO_DIR / "ferrari_250gt_scene.jpg"),
        2: ("II", "A Gênese do Mago dos Tratores", "Da Lama de Renazzo à Fortuna da Lamborghini Trattori", "1916 — 1962 · CENTO", ACERVO_DIR / "trator_carioca_1948.jpg"),
        3: ("III", "A Vingança de Sant'Agata", "A Fábrica no Quintal de Enzo e o Nascimento do Touro Furioso", "1963 — 1964 · BOLONHA", ACERVO_DIR / "fabrica_sant_agata_1963.jpg"),
        4: ("IV", "O Milagre do Miura & O Terror de Enzo", "O Primeiro Supercarro do Mundo Humilha as Ferraris", "1966 — 1971 · GENEBRA", ACERVO_DIR / "lamborghini_miura.jpg"),
        5: ("V", "O Retiro do Patriarca & A Lição Moral", "O Adeus Sem Dívidas, as Vinhas de La Fiorita e a Soberba", "1973 — PRESENTE · ÚMBRIA", ACERVO_DIR / "umbria_vineyard.jpg"),
    }
    
    for a_num, (roman, title, sub, per, bg) in capas_data.items():
        cover_img = create_act_cover(roman, title, sub, per, bg)
        # Salva em assets/capas/ep02/
        p_asset = CAPAS_DIR / f"capa_ato{a_num}_oficial.jpg"
        cover_img.save(p_asset, quality=95)
        # Salva em producao/ep02/atoX/imagens/
        p_prod = EP_DIR / f"ato{a_num}" / "imagens" / f"capa_ato{a_num}.jpg"
        p_prod.parent.mkdir(parents=True, exist_ok=True)
        cover_img.save(p_prod, quality=95)
        print(f"✓ Capa Oficial do Ato {a_num} salva em {p_asset.name} e {p_prod.name}")

    # 3. Compor imagens de cada ato com múltiplos cortes dinâmicos por cena
    # ---------------- ATO 1 ----------------
    d1 = EP_DIR / "ato1" / "imagens"
    fit_to_canvas(Image.open(ACERVO_DIR / "ferrari_250gt_scene.jpg").convert("RGB")).save(d1 / "c1_a_ferrari_estrada.jpg", quality=95)
    fit_to_canvas(Image.open(ACERVO_DIR / "ferrari_250gt_engine.jpg").convert("RGB")).save(d1 / "c1_b_motor_v12.jpg", quality=95)
    frame_person_portrait(ACERVO_DIR / "ferruccio_portrait.jpg", position="right").save(d1 / "c1_c_ferruccio_furioso.jpg", quality=95)
    
    fit_to_canvas(Image.open(ACERVO_DIR / "trator_carioca_1948.jpg").convert("RGB")).save(d1 / "c2_a_oficina_tratores.jpg", quality=95)
    create_clutch_comparison().save(d1 / "c2_b_split_embreagem.jpg", quality=95)
    fit_to_canvas(Image.open(ACERVO_DIR / "clutch_friction_plate.jpg").convert("RGB")).save(d1 / "c2_c_disco_borg_beck.jpg", quality=95)
    
    split_duelo.save(d1 / "c3_a_split_confronto_maranello.jpg", quality=95)
    frame_person_portrait(ACERVO_DIR / "enzo_ferrari_portrait.jpg", position="right").save(d1 / "c3_b_enzo_desdem.jpg", quality=95)
    frame_person_portrait(ACERVO_DIR / "ferruccio_portrait.jpg", position="right").save(d1 / "c3_c_ferruccio_resposta.jpg", quality=95)
    print("✓ Imagens dos cortes do Ato 1 geradas com sucesso!")

    # ---------------- ATO 2 ----------------
    d2 = EP_DIR / "ato2" / "imagens"
    frame_person_portrait(ACERVO_DIR / "ferruccio_portrait.jpg", position="right").save(d2 / "c1_a_ferruccio_renazzo.jpg", quality=95)
    fit_to_canvas(Image.open(ACERVO_DIR / "trator_carioca_1948.jpg").convert("RGB")).save(d2 / "c1_b_oficina_guerra.jpg", quality=95)
    frame_person_portrait(ACERVO_DIR / "ferruccio_portrait.jpg", position="center").save(d2 / "c1_c_mestria_sucata.jpg", quality=95)
    
    fit_to_canvas(Image.open(ACERVO_DIR / "trator_carioca_1948.jpg").convert("RGB")).save(d2 / "c2_a_trator_carioca_patio.jpg", quality=95)
    fit_to_canvas(Image.open(ACERVO_DIR / "trator_carioca_1948.jpg").convert("RGB"), top_anchor=True).save(d2 / "c2_b_vaporizador_patente.jpg", quality=95)
    
    frame_person_portrait(ACERVO_DIR / "ferruccio_portrait.jpg", position="left").save(d2 / "c3_a_imperio_bruciatori.jpg", quality=95)
    fit_to_canvas(Image.open(ACERVO_DIR / "ferrari_250_gto.jpg").convert("RGB")).save(d2 / "c3_b_garagem_quatro_ferraris.jpg", quality=95)
    print("✓ Imagens dos cortes do Ato 2 geradas com sucesso!")

    # ---------------- ATO 3 ----------------
    d3 = EP_DIR / "ato3" / "imagens"
    fit_to_canvas(Image.open(ACERVO_DIR / "fabrica_sant_agata_1963.jpg").convert("RGB")).save(d3 / "c1_a_fabrica_sant_agata.jpg", quality=95)
    fit_to_canvas(Image.open(ACERVO_DIR / "fabrica_sant_agata_1963.jpg").convert("RGB"), top_anchor=True).save(d3 / "c1_b_complexo_industrial.jpg", quality=95)
    
    frame_person_portrait(ACERVO_DIR / "giotto_bizzarrini.jpg", position="left").save(d3 / "c2_a_giotto_bizzarrini.jpg", quality=95)
    frame_person_portrait(ACERVO_DIR / "gian_paolo_dallara.jpg", position="right").save(d3 / "c2_b_gian_paolo_dallara.jpg", quality=95)
    split_engenharia.save(d3 / "c2_c_split_fuga_cerebros.jpg", quality=95)
    
    fit_to_canvas(Image.open(ACERVO_DIR / "duelo_ferrari_vs_lamborghini.jpg").convert("RGB")).save(d3 / "c3_a_simbolo_touro_miura.jpg", quality=95)
    fit_to_canvas(Image.open(ACERVO_DIR / "lamborghini_350gtv.jpg").convert("RGB"), top_anchor=True).save(d3 / "c3_b_lamborghini_350gtv_turim.jpg", quality=95)
    print("✓ Imagens dos cortes do Ato 3 geradas com sucesso!")

    # ---------------- ATO 4 ----------------
    d4 = EP_DIR / "ato4" / "imagens"
    frame_person_portrait(ACERVO_DIR / "gian_paolo_dallara.jpg", position="left").save(d4 / "c1_a_conspiracao_chassi.jpg", quality=95)
    frame_person_portrait(ACERVO_DIR / "marcello_gandini.jpg", position="right").save(d4 / "c1_b_marcello_gandini.jpg", quality=95)
    fit_to_canvas(Image.open(ACERVO_DIR / "miura_nuccio_bertone.jpg").convert("RGB"), top_anchor=True).save(d4 / "c1_c_nuccio_bertone_miura.jpg", quality=95)
    
    fit_to_canvas(Image.open(ACERVO_DIR / "lamborghini_miura.jpg").convert("RGB")).save(d4 / "c2_a_salao_genebra_miura.jpg", quality=95)
    fit_to_canvas(Image.open(ACERVO_DIR / "lamborghini_miura.jpg").convert("RGB"), top_anchor=True).save(d4 / "c2_b_supercarro_detalhes.jpg", quality=95)
    
    frame_person_portrait(ACERVO_DIR / "frank_sinatra.jpg", position="left").save(d4 / "c3_a_frank_sinatra_miura.jpg", quality=95)
    split_sinatra_enzo.save(d4 / "c3_b_split_sinatra_enzo.jpg", quality=95)
    fit_to_canvas(Image.open(ACERVO_DIR / "ferrari_250_gto.jpg").convert("RGB")).save(d4 / "c3_c_panico_maranello_dino.jpg", quality=95)
    print("✓ Imagens dos cortes do Ato 4 geradas com sucesso!")

    # ---------------- ATO 5 ----------------
    d5 = EP_DIR / "ato5" / "imagens"
    fit_to_canvas(Image.open(ACERVO_DIR / "lamborghini_countach_lp400.jpg").convert("RGB"), top_anchor=True).save(d5 / "c1_a_crise_petroleo_1973.jpg", quality=95)
    fit_to_canvas(Image.open(ACERVO_DIR / "lamborghini_countach_lp400.jpg").convert("RGB")).save(d5 / "c1_b_lamborghini_countach.jpg", quality=95)
    
    fit_to_canvas(Image.open(ACERVO_DIR / "umbria_vineyard.jpg").convert("RGB")).save(d5 / "c2_a_tenuta_la_fiorita.jpg", quality=95)
    frame_person_portrait(ACERVO_DIR / "ferruccio_portrait.jpg", position="right").save(d5 / "c2_b_sangue_di_miura_retiro.jpg", quality=95)
    
    fit_to_canvas(Image.open(ACERVO_DIR / "duelo_ferrari_vs_lamborghini.jpg").convert("RGB")).save(d5 / "c3_a_filme_2022_cinema.jpg", quality=95)
    fit_to_canvas(Image.open(ACERVO_DIR / "fabrica_sant_agata_1963.jpg").convert("RGB")).save(d5 / "c3_b_audi_vw_imperios.jpg", quality=95)
    
    split_duelo.save(d5 / "c4_a_licao_soberba_derrota.jpg", quality=95)
    fit_to_canvas(Image.open(ACERVO_DIR / "thumbnail_oficial.jpg").convert("RGB")).save(d5 / "c4_b_codice_corporativo_cta.jpg", quality=95)
    print("✓ Imagens dos cortes do Ato 5 geradas com sucesso!")

    print("\n🎉 Todas as Capas e 38 cortes visuais foram gerados com sucesso!")

if __name__ == "__main__":
    main()
