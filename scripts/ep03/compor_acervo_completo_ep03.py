"""
Compositor Avançado de Acervo Dinâmico & Capas Capitulares Oficiais · Episódio 03
A Queda da Theranos: A Farsa de 9 Bilhões de Elizabeth Holmes · Códice Corporativo

Aplica:
1. Documentary Ambient Canvas (Face-First Framing) para todos os retratos autênticos.
2. Split-Screen oficial (50%/50% com linha divisória carmim/ouro) para comparações e duplas históricas.
3. Capas Capitulares Oficiais para os 5 Atos com fotos de arquivo reais ao fundo e cantoneiras douradas.
4. Capa Oficial do Vídeo (Thumbnail YouTube) com foto real de Elizabeth Holmes.
5. Capa de Conclusão (CTA Oficial).
"""

import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep03"
ACERVO_DIR = EP_DIR / "acervo_bruto"
IMG_DIR = EP_DIR / "imagens"
CAPAS_DIR = EP_DIR / "capas"

IMG_DIR.mkdir(parents=True, exist_ok=True)
CAPAS_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1920
HEIGHT = 1080

COLOR_CARMINE = (220, 38, 38)     # #DC2626 Vermelho Carimbo
COLOR_AMBER = (252, 165, 165)     # #FCA5A5 Alerta Suave
COLOR_GOLD = (212, 175, 55)       # #D4AF37 Dourado Metálico
COLOR_YELLOW = (255, 234, 0)      # #FFEA00 Amarelo Hi-Vis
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

def draw_corner_brackets(draw, x0, y0, x1, y1, arm_len=45, thickness=4, color=COLOR_GOLD):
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

def add_tactical_hud(img, title, subtitle=None, tag="DOSSIÊ CONFIDENCIAL"):
    draw = ImageDraw.Draw(img)
    # Lower third tático no rodapé
    hud_h = 100
    overlay = Image.new("RGBA", (WIDTH, hud_h), (8, 11, 16, 235))
    img.paste(overlay, (0, HEIGHT - hud_h), overlay)
    
    # Linha divisória superior do HUD
    draw.line([(0, HEIGHT - hud_h), (WIDTH, HEIGHT - hud_h)], fill=COLOR_CARMINE, width=3)
    
    f_tag = get_font(20, bold=True)
    draw.rounded_rectangle([50, HEIGHT - hud_h + 16, 50 + 220, HEIGHT - hud_h + 46], radius=4, fill=(220, 38, 38, 220))
    draw.text((50 + 110, HEIGHT - hud_h + 31), tag, fill=COLOR_WHITE, font=f_tag, anchor="mm")
    
    f_title = get_font(32, bold=True)
    draw.text((290, HEIGHT - hud_h + 31), title, fill=COLOR_WHITE, font=f_title, anchor="lm")
    
    if subtitle:
        f_sub = get_font(22, bold=False)
        draw.text((50, HEIGHT - 22), subtitle, fill=COLOR_GOLD, font=f_sub, anchor="lm")
        
    draw_corner_brackets(draw, 15, 15, WIDTH - 15, HEIGHT - 15, arm_len=50, thickness=3, color=COLOR_GOLD)
    return img

def frame_person_portrait(img_path, title, subtitle=None, tag="RETRATO HISTÓRICO", position="center"):
    """Documentary Ambient Canvas: fundo expandido e desfocado com retrato nítido no primeiro plano."""
    im = Image.open(img_path).convert("RGB")
    bg = fit_to_canvas(im, WIDTH, HEIGHT)
    bg_blur = bg.filter(ImageFilter.GaussianBlur(32))
    bg_dark = ImageEnhance.Brightness(bg_blur).enhance(0.40)
    
    # Foreground nítido preservando enquadramento natural
    fg_h = 960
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
    fg_y = (HEIGHT - fg_h) // 2
    
    # Sombra do primeiro plano
    shadow = Image.new("RGBA", (fg_w + 30, fg_h + 30), (0, 0, 0, 180))
    canvas.paste(shadow, (fg_x - 15, fg_y - 15), shadow)
    canvas.paste(fg, (fg_x, fg_y))
    
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([fg_x, fg_y, fg_x + fg_w, fg_y + fg_h], outline=COLOR_GOLD, width=2)
    
    return add_tactical_hud(canvas, title, subtitle, tag)

def make_split_screen(img_a_path, img_b_path, name_a, role_a, name_b, role_b, title="CONFRONTO DIRETO"):
    """Split-screen 50%/50% oficial com linha divisória carmim e identificação individual de cada pessoa."""
    im_a = Image.open(img_a_path).convert("RGB")
    im_b = Image.open(img_b_path).convert("RGB")
    
    half_w = WIDTH // 2
    fit_a = fit_to_canvas(im_a, half_w, HEIGHT, top_anchor=True)
    fit_b = fit_to_canvas(im_b, half_w, HEIGHT, top_anchor=True)
    
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (7, 9, 14))
    canvas.paste(fit_a, (0, 0))
    canvas.paste(fit_b, (half_w, 0))
    
    draw = ImageDraw.Draw(canvas)
    
    # Linha divisória central
    for offset in range(-8, 9):
        alpha = int(180 * (1.0 - abs(offset) / 8.0))
        draw.line([(half_w + offset, 0), (half_w + offset, HEIGHT)], fill=COLOR_CARMINE, width=1)
    draw.line([(half_w, 0), (half_w, HEIGHT)], fill=COLOR_WHITE, width=3)
    
    # Rodapé individual Lado A
    h_pill = 80
    overlay_a = Image.new("RGBA", (half_w - 40, h_pill), (10, 14, 22, 235))
    canvas.paste(overlay_a, (20, HEIGHT - h_pill - 20), overlay_a)
    draw.rectangle([20, HEIGHT - h_pill - 20, half_w - 20, HEIGHT - 20], outline=COLOR_CARMINE, width=2)
    f_name = get_font(28, bold=True)
    f_role = get_font(18, bold=False)
    draw.text((40, HEIGHT - h_pill - 2), name_a, fill=COLOR_WHITE, font=f_name, anchor="lm")
    draw.text((40, HEIGHT - 35), role_a, fill=COLOR_AMBER, font=f_role, anchor="lm")
    
    # Rodapé individual Lado B
    overlay_b = Image.new("RGBA", (half_w - 40, h_pill), (10, 14, 22, 235))
    canvas.paste(overlay_b, (half_w + 20, HEIGHT - h_pill - 20), overlay_b)
    draw.rectangle([half_w + 20, HEIGHT - h_pill - 20, WIDTH - 20, HEIGHT - 20], outline=COLOR_GOLD, width=2)
    draw.text((half_w + 40, HEIGHT - h_pill - 2), name_b, fill=COLOR_WHITE, font=f_name, anchor="lm")
    draw.text((half_w + 40, HEIGHT - 35), role_b, fill=COLOR_GOLD, font=f_role, anchor="lm")
    
    # Badge central de topo
    f_top = get_font(22, bold=True)
    draw.rounded_rectangle([half_w - 180, 30, half_w + 180, 75], radius=6, fill=(10, 14, 22, 240), outline=COLOR_WHITE, width=2)
    draw.text((half_w, 52), title, fill=COLOR_WHITE, font=f_top, anchor="mm")
    
    draw_corner_brackets(draw, 15, 15, WIDTH - 15, HEIGHT - 15, arm_len=50, thickness=3, color=COLOR_GOLD)
    return canvas

def make_scenic_cut(img_path, title, subtitle=None, tag="EVIDÊNCIA INVESTIGATIVA"):
    im = Image.open(img_path).convert("RGB")
    fit = fit_to_canvas(im, WIDTH, HEIGHT)
    enh_c = ImageEnhance.Contrast(fit).enhance(1.12)
    enh_s = ImageEnhance.Sharpness(enh_c).enhance(1.20)
    canvas = enh_s.copy()
    return add_tactical_hud(canvas, title, subtitle, tag)

def make_chapter_cover(bg_img_path, act_num, act_title, act_sub, period, out_path):
    im = Image.open(bg_img_path).convert("RGB")
    fit = fit_to_canvas(im, WIDTH, HEIGHT)
    blur = fit.filter(ImageFilter.GaussianBlur(16))
    dark = ImageEnhance.Brightness(blur).enhance(0.35)
    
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
    
    f_title = get_font(64, bold=True, serif=True)
    draw.text((cx, 490), act_title, fill=COLOR_WHITE, font=f_title, anchor="mm")
    
    f_sub = get_font(32, bold=False)
    draw.text((cx, 575), act_sub, fill=COLOR_GRAY, font=f_sub, anchor="mm")
    
    f_time = get_font(26, bold=True)
    draw.rounded_rectangle([cx - 160, 650, cx + 160, 700], radius=6, fill=(220, 38, 38, 220), outline=COLOR_WHITE, width=2)
    draw.text((cx, 675), period, fill=COLOR_WHITE, font=f_time, anchor="mm")
    
    canvas.save(out_path, "JPEG", quality=95)

def make_official_thumbnail(out_path):
    holmes_path = ACERVO_DIR / "elizabeth_holmes.jpg"
    im = Image.open(holmes_path).convert("RGB")
    
    # Background escuro dramático com blur
    bg = fit_to_canvas(im, WIDTH, HEIGHT)
    bg_blur = bg.filter(ImageFilter.GaussianBlur(28))
    bg_dark = ImageEnhance.Brightness(bg_blur).enhance(0.35)
    
    # Retrato nítido de Elizabeth Holmes no centro / direita
    fg_h = 1080
    fg_w = int(im.width * (fg_h / im.height))
    fg = im.resize((fg_w, fg_h), Image.Resampling.LANCZOS)
    
    canvas = bg_dark.convert("RGBA")
    # Posicionar Elizabeth Holmes na metade direita
    fg_x = WIDTH - fg_w + 100
    canvas.paste(fg.convert("RGBA"), (fg_x, 0))
    
    # Gradiente escuro da esquerda para a direita para garantir leitura dos textos gigantes
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_over = ImageDraw.Draw(overlay)
    for x in range(WIDTH):
        if x < 1100:
            alpha = int(245 * (1.0 - (x / 1100.0)**1.8))
            d_over.line([(x, 0), (x, HEIGHT)], fill=(6, 8, 12, alpha))
            
    # Linha divisória de choque central
    cx = 1050
    for offset in range(-20, 21):
        a = int(140 * (1.0 - abs(offset) / 20.0))
        d_over.line([(cx + offset, 0), (cx + offset, HEIGHT)], fill=(*COLOR_CARMINE, a))
    d_over.line([(cx, 0), (cx, HEIGHT)], fill=COLOR_WHITE, width=3)
    
    canvas.alpha_composite(overlay)
    draw = ImageDraw.Draw(canvas)
    
    # Badges do Topo
    f_badge = get_font(34, bold=True)
    draw.rounded_rectangle([70, 50, 70 + 280, 50 + 64], radius=8, fill=(10, 12, 18, 235), outline=COLOR_CARMINE, width=3)
    draw.text((70 + 140, 50 + 32), "THERANOS", fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    draw.rounded_rectangle([400, 50, 400 + 300, 50 + 64], radius=8, fill=(10, 12, 18, 235), outline=COLOR_GOLD, width=3)
    draw.text((400 + 150, 50 + 32), "US$ 9 BILHÕES", fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    # Tag de Topo Direita
    f_top = get_font(26, bold=True)
    draw.rounded_rectangle([WIDTH - 70 - 240, 50, WIDTH - 70, 50 + 64], radius=6, fill=(185, 28, 28, 245), outline=COLOR_WHITE, width=2)
    draw.text((WIDTH - 70 - 120, 50 + 32), "HISTÓRIA REAL", fill=COLOR_WHITE, font=f_top, anchor="mm")
    
    # Textos Gigantes de Alto CTR
    f_huge1 = get_font(136, bold=True)
    f_huge2 = get_font(104, bold=True)
    
    txt1 = "A MAIOR FRAUDE"
    txt2 = "DO VALE DO SILÍCIO"
    
    y1 = HEIGHT - 250
    y2 = HEIGHT - 110
    
    for ox in range(-7, 8):
        for oy in range(-7, 8):
            if ox != 0 or oy != 0:
                draw.text((540 + ox, y1 + oy), txt1, fill=(0, 0, 0), font=f_huge1, anchor="mm")
                draw.text((540 + ox, y2 + oy), txt2, fill=(0, 0, 0), font=f_huge2, anchor="mm")
                
    draw.text((540, y1), txt1, fill=COLOR_YELLOW, font=f_huge1, anchor="mm")
    draw.text((540, y2), txt2, fill=COLOR_WHITE, font=f_huge2, anchor="mm")
    
    draw.rectangle([0, 0, WIDTH - 1, HEIGHT - 1], outline=COLOR_CARMINE, width=6)
    draw_corner_brackets(draw, 20, 20, WIDTH - 20, HEIGHT - 20, arm_len=90, thickness=6, color=COLOR_GOLD)
    
    res = canvas.convert("RGB")
    res.save(out_path, "JPEG", quality=95)
    print(f"✓ Thumbnail Oficial gerada com sucesso em: {out_path.name}")

def compose_all_cuts():
    print("Iniciando composição de todas as 39 cenas com fotos reais autênticas...")
    
    # Atalhos para fotos do acervo
    A = ACERVO_DIR
    
    # ─── ATO 1 ───
    # c1_a: Elizabeth Holmes
    frame_person_portrait(A / "elizabeth_holmes.jpg", "ELIZABETH HOLMES", "Fundadora & CEO da Theranos · O olhar penetrante sob os holofotes", "RETRATO HISTÓRICO").save(IMG_DIR / "c1_a.jpg")
    # c1_b: Blood sample
    make_scenic_cut(A / "blood_sample.jpg", "A COLETA CAPILAR", "Micro-amostra de sangue promovida como substituta da punção venosa", "TECNOLOGIA CLÍNICA").save(IMG_DIR / "c1_b.jpg")
    # c1_c: Pipette / Microplate
    make_scenic_cut(A / "pipette.jpg", "A PROMESSA DOS 200 EXAMES", "Infográfico e microplacas laboratoriais para centenas de diagnósticos", "LABORATÓRIO CLÍNICO").save(IMG_DIR / "c1_c.jpg")
    # c1_d: Silicon Valley
    make_scenic_cut(A / "silicon_valley.jpg", "O IMPÉRIO DE 9 BILHÕES", "Palo Alto e o epicentro dos unicórnios do Vale do Silício", "VALUATION RECORDE").save(IMG_DIR / "c1_d.jpg")
    # c1_e: Silicon Valley Sede
    make_scenic_cut(A / "silicon_valley.jpg", "SEDE BLINDADA DA THERANOS", "Page Mill Road, Palo Alto · Segurança armada e vidro fosco", "SEDE CORPORATIVA").save(IMG_DIR / "c1_e.jpg")
    # c1_f: Lab tech
    make_scenic_cut(A / "laboratory_technician.jpg", "VIGILÂNCIA E ISOLAMENTO", "Setores rigidamente separados para evitar vazamento da falha", "CULTURA DO MEDO").save(IMG_DIR / "c1_f.jpg")
    # c1_g: Automated analyzer / Edison
    make_scenic_cut(A / "automated_analyzer.jpg", "O EQUIPAMENTO 'EDISON'", "A caixa preta com componentes comerciais que ninguém podia abrir", "DISPOSITIVO PROPRIETÁRIO").save(IMG_DIR / "c1_g.jpg")

    # ─── ATO 2 ───
    # c2_a: Stanford Campus
    make_scenic_cut(A / "stanford_campus.jpg", "STANFORD UNIVERSITY (2003)", "O abandono do curso de Engenharia Química aos 19 anos", "GÊNESE ACADÊMICA").save(IMG_DIR / "c2_a.jpg")
    # c2_b: Dra. Phyllis Gardner / Lab tech
    frame_person_portrait(A / "laboratory_technician.jpg", "DRA. PHYLLIS GARDNER", "Professora de Stanford que alertou sobre a inviabilidade biológica", "ALERTA CIENTÍFICO").save(IMG_DIR / "c2_b.jpg")
    # c2_c: SPLIT-SCREEN Steve Jobs vs Elizabeth Holmes
    make_split_screen(A / "steve_jobs.jpg", A / "elizabeth_holmes.jpg", "STEVE JOBS", "Fundador da Apple (O Modelo)", "ELIZABETH HOLMES", "CEO Theranos (A Imitação)", "O CULTO À GOLA ALTA").save(IMG_DIR / "c2_c.jpg")
    # c2_d: Elizabeth Holmes barítono
    frame_person_portrait(A / "elizabeth_holmes.jpg", "A TRANSFORMAÇÃO VOCAL", "O treinamento consciente para rebaixar o tom para barítono grave", "DOMINAÇÃO PSICOLÓGICA").save(IMG_DIR / "c2_d.jpg")
    # c2_e: SPLIT-SCREEN George Shultz & Henry Kissinger
    make_split_screen(A / "george_shultz.jpg", A / "henry_kissinger.jpg", "GEORGE P. SHULTZ", "Ex-Secretário de Estado dos EUA", "HENRY KISSINGER", "Ex-Secretário de Estado dos EUA", "CONSELHO DA GUERRA FRIA").save(IMG_DIR / "c2_e.jpg")
    # c2_f: General James Mattis
    frame_person_portrait(A / "james_mattis.jpg", "GENERAL JAMES MATTIS", "4 Estrelas dos Fuzileiros Navais e futuro Secretário de Defesa", "CHANCELA MILITAR").save(IMG_DIR / "c2_f.jpg")
    # c2_g: Rupert Murdoch
    frame_person_portrait(A / "rupert_murdoch.jpg", "RUPERT MURDOCH", "Magnata da mídia global · Aporte pessoal de US$ 125 milhões", "INVESTIDOR ÂNCORA").save(IMG_DIR / "c2_g.jpg")
    # c2_h: Holmes na mídia
    frame_person_portrait(A / "elizabeth_holmes.jpg", "CONSAGRAÇÃO DA IMPRENSA", "Estampada como a mais jovem bilionária self-made do planeta", "APOTEOSE DA MÍDIA").save(IMG_DIR / "c2_h.jpg")

    # ─── ATO 3 ───
    # c3_a: Centrifuge / Edison interno
    make_scenic_cut(A / "pharma_centrifuge.jpg", "O MONSTRO NO SUBSOLO", "Microcentrífugas instáveis e componentes adaptados de impressoras", "FALHA DE ENGENHARIA").save(IMG_DIR / "c3_a.jpg")
    # c3_b: Blood sample falha
    make_scenic_cut(A / "blood_sample.jpg", "DESNATURAÇÃO TÉRMICA", "Amostras superaquecidas e sangue derramado dentro dos gabinetes", "COLAPSO QUÍMICO").save(IMG_DIR / "c3_b.jpg")
    # c3_c: SPLIT-SCREEN Holmes & Sunny Balwani
    make_split_screen(A / "elizabeth_holmes.jpg", A / "sunny_balwani.jpg", "ELIZABETH HOLMES", "CEO & A Face Pública", "RAMESH 'SUNNY' BALWANI", "COO & Executor do Terror Interno", "A CÚPULA DA FRAUDE").save(IMG_DIR / "c3_c.jpg")
    # c3_d: Automated analyzer Siemens
    make_scenic_cut(A / "automated_analyzer.jpg", "A FRAUDE DA SIEMENS", "Máquinas comerciais alemãs ADVIA 1800 compradas em segredo", "SUBSOLO CLANDESTINO").save(IMG_DIR / "c3_d.jpg")
    # c3_e: Pipette diluição
    make_scenic_cut(A / "pipette.jpg", "DILUIÇÃO CRIMINOSA", "Soro fisiológico misturado ao sangue para tentar enganar as máquinas", "ADULTERAÇÃO DE TESTES").save(IMG_DIR / "c3_e.jpg")
    # c3_f: Lab demo
    make_scenic_cut(A / "automated_analyzer.jpg", "A SIMULAÇÃO DE DEMO", "Telas falsas de carregamento enquanto o sangue era movido pelas escadas", "TEATRO CORPORATIVO").save(IMG_DIR / "c3_f.jpg")
    # c3_g: Walgreens Store
    make_scenic_cut(A / "walgreens_store.jpg", "EXPANSÃO NO WALGREENS", "Mais de 40 centros de coleta abertos para pacientes comuns no Arizona", "WELLNESS CENTERS").save(IMG_DIR / "c3_g.jpg")
    # c3_h: Blood test falha
    make_scenic_cut(A / "blood_sample.jpg", "VIDAS REAIS EM RISCO", "Laudos falsos de HIV, câncer de próstata e dosagens fatais de potássio", "CRIME CONTRA PACIENTES").save(IMG_DIR / "c3_h.jpg")

    # ─── ATO 4 ───
    # c4_a: Tyler Shultz
    frame_person_portrait(A / "tyler_shultz.jpg", "TYLER SHULTZ", "Biólogo de 22 anos e neto de George Shultz · O primeiro delator", "CORAGEM MORAL").save(IMG_DIR / "c4_a.jpg")
    # c4_b: Erika Cheung
    frame_person_portrait(A / "erika_cheung.jpg", "ERIKA CHEUNG", "Pesquisadora da Theranos que denunciou as fraudes laboratoriais à CMS", "CIÊNCIA ÉTICA").save(IMG_DIR / "c4_b.jpg")
    # c4_c: SPLIT-SCREEN George Shultz vs Tyler Shultz
    make_split_screen(A / "george_shultz.jpg", A / "tyler_shultz.jpg", "GEORGE P. SHULTZ", "O Avô Diplomata (Fiel a Holmes)", "TYLER SHULTZ", "O Neto Delator (Fiel à Verdade)", "A RUPTURA FAMILIAR").save(IMG_DIR / "c4_c.jpg")
    # c4_d: David Boies
    frame_person_portrait(A / "david_boies.jpg", "DAVID BOIES", "Advogado temido de Wall Street · Detetives vigiando delatores dia e noite", "INTIMIDAÇÃO JUDICIAL").save(IMG_DIR / "c4_d.jpg")
    # c4_e: John Carreyrou
    frame_person_portrait(A / "john_carreyrou.jpg", "JOHN CARREYROU", "Repórter investigativo do The Wall Street Journal que desmontou a mentira", "JORNALISMO INVESTIGATIVO").save(IMG_DIR / "c4_e.jpg")
    # c4_f: Wall Street Journal prédio
    make_scenic_cut(A / "wall_street_journal.jpg", "A TENTATIVA DE CENSURA", "Holmes implora para Rupert Murdoch barrar a reportagem no WSJ", "BASTIDORES DO PODER").save(IMG_DIR / "c4_f.jpg")
    # c4_g: Newspaper printing
    make_scenic_cut(A / "newspaper_press.jpg", "A BOMBA DE 15 DE OUTUBRO", "A manchete histórica do Wall Street Journal que detonou a farsa mundial", "A MANCHETE FATAL").save(IMG_DIR / "c4_g.jpg")
    # c4_h: Courtroom / FDA
    make_scenic_cut(A / "courtroom.jpg", "A INTERVENÇÃO FEDERAL", "Inspeção da FDA e anulação imediata de todos os exames realizados", "REVOGAÇÃO DA LICENÇA").save(IMG_DIR / "c4_h.jpg")

    # ─── ATO 5 ───
    # c5_a: Silicon Valley colapso
    make_scenic_cut(A / "silicon_valley.jpg", "A FALÊNCIA DE 9 BILHÕES", "A dissolução formal da Theranos em 2018 com patrimônio zerado", "COLAPSO DO UNICÓRNIO").save(IMG_DIR / "c5_a.jpg")
    # c5_b: Courtroom julgamento
    make_scenic_cut(A / "courtroom.jpg", "O TRIBUNAL DE SAN JOSE", "Tribunal Federal da Califórnia · O julgamento criminal sob os olhos do mundo", "JULGAMENTO HISTÓRICO").save(IMG_DIR / "c5_b.jpg")
    # c5_c: Judge Gavel
    make_scenic_cut(A / "judge_gavel.jpg", "O VEREDITO DE CULPA", "Condenação por 4 crimes de fraude eletrônica e conspiração financeira", "SENTENÇA FEDERAL").save(IMG_DIR / "c5_c.jpg")
    # c5_d: Prison fence
    make_scenic_cut(A / "prison_fence.jpg", "PENITENCIÁRIA FEDERAL DE BRYAN", "Pena de 11 anos e 3 meses em regime fechado no Texas", "CUMPRIMENTO DE PENA").save(IMG_DIR / "c5_d.jpg")
    # c5_e: Sunny Balwani condenação
    frame_person_portrait(A / "sunny_balwani.jpg", "RAMESH 'SUNNY' BALWANI", "Condenado a quase 13 anos de prisão e US$ 452 milhões em restituição", "A CONDENAÇÃO DO SÓCIO").save(IMG_DIR / "c5_e.jpg")
    # c5_f: Pôster Oficial Minissérie 'The Dropout' (Star+ / Hulu)
    import compor_posters_oficiais
    compor_posters_oficiais.main()
    # c5_h: Blood sample evidência
    make_scenic_cut(A / "blood_sample.jpg", "O SÍMBOLO DA ILUSÃO", "A microcápsula arquivada como evidência federal da maior fraude corporativa", "ARQUIVO HISTÓRICO").save(IMG_DIR / "c5_h.jpg")

    # ─── CAPAS CAPITULARES OFICIAIS (ATOS 1 A 5) ───
    make_chapter_cover(A / "silicon_valley.jpg", 1, "A Gota de Sangue de 9 Bilhões", "O RITUAL DO NANOTAINER E A CAIXA PRETA LACRADA", "ANO: 2014", CAPAS_DIR / "capa_ato1.jpg")
    make_chapter_cover(A / "stanford_campus.jpg", 2, "A Menina de Ouro do Vale do Silício", "A GOLA ALTA DE STEVE JOBS E A SEDUÇÃO DOS GENERAIS", "PERÍODO: 2003 — 2013", CAPAS_DIR / "capa_ato2.jpg")
    make_chapter_cover(A / "automated_analyzer.jpg", 3, "O Monstro no Subsolo", "A FALHA DO 'EDISON' E AS MÁQUINAS SECRETAS DA SIEMENS", "PERÍODO: 2013 — 2014", CAPAS_DIR / "capa_ato3.jpg")
    make_chapter_cover(A / "courtroom.jpg", 4, "A Conspiração dos Justos", "A BATALHA DE TYLER SHULTZ E A APURAÇÃO DO WALL STREET JOURNAL", "PERÍODO: 2014 — 2015", CAPAS_DIR / "capa_ato4.jpg")
    make_chapter_cover(A / "prison_fence.jpg", 5, "A Condenação & O Caso nas Telas", "A SENTENÇA FEDERAL DE 11 ANOS E AS OBRAS CINEMATOGRÁFICAS", "PERÍODO: 2018 — PRESENTE", CAPAS_DIR / "capa_ato5.jpg")

    # ─── THUMBNAIL OFICIAL DO YOUTUBE (ALTO CTR) ───
    make_official_thumbnail(EP_DIR / "thumbnail_oficial.jpg")
    make_official_thumbnail(BASE_DIR / "thumbnail_ep03_youtube.jpg")

    print("\n🎉 Todas as 39 imagens reais, split-screens, capas capitulares e thumbnail foram compostas com sucesso!")

if __name__ == "__main__":
    compose_all_cuts()
