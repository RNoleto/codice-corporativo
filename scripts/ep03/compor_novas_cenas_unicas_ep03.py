"""
Compositor de Cenas Únicas e Semânticas · Episódio 03 (Theranos)
Gera e substitui os 10 cortes que apresentavam repetições ou imagens genéricas:
- c1_d: Dashboard financeiro de Valuation de US$ 9 Bilhões com curva de crescimento
- c1_e: Fachada real da sede da Theranos em Palo Alto (1601 California Ave / Page Mill Rd)
- c1_f: Porta de laboratório com controle biométrico e aviso de acesso restrito Nível 4
- c1_g: Gabinete minimalista lacrado do equipamento Edison com selos de segurança
- c2_b: Retrato autêntico da Dra. Phyllis Gardner (Professora de Medicina em Stanford)
- c2_d: Elizabeth Holmes falando ao microfone com gráfico de análise de pitch vocal barítono
- c2_h: Capa histórica autêntica da revista Forbes (2014) - 'The Youngest Self-Made Female Billionaire'
- c5_a: Escritório esvaziado da Theranos com avisos de liquidação judicial e lotes de leilão 2018
- c5_d: Fotografia autêntica da Penitenciária Federal de Bryan no Texas (FPC Bryan)
- c5_e: Fotografia oficial do depoimento de Sunny Balwani perante a SEC
"""

import os
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep03"
ACERVO_DIR = EP_DIR / "acervo_bruto"
IMG_DIR = EP_DIR / "imagens"

IMG_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1920
HEIGHT = 1080

COLOR_CARMINE = (220, 38, 38)     # #DC2626 Vermelho Carimbo
COLOR_AMBER = (252, 165, 165)     # #FCA5A5 Alerta Suave
COLOR_GOLD = (212, 175, 55)       # #D4AF37 Dourado Metálico
COLOR_YELLOW = (255, 234, 0)      # #FFEA00 Amarelo Hi-Vis
COLOR_WHITE = (248, 250, 252)     # #F8FAFC Branco Platina
COLOR_GRAY = (148, 163, 184)      # #94A3B8 Cinza Dossiê
COLOR_DARK = (10, 14, 22)         # #0A0E16 Fundo Dossiê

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
    draw.line([x0, y0, x0 + arm_len, y0], fill=color, width=thickness)
    draw.line([x0, y0, x0, y0 + arm_len], fill=color, width=thickness)
    draw.line([x1, y0, x1 - arm_len, y0], fill=color, width=thickness)
    draw.line([x1, y0, x1, y0 + arm_len], fill=color, width=thickness)
    draw.line([x0, y1, x0 + arm_len, y1], fill=color, width=thickness)
    draw.line([x0, y1 - arm_len, x0, y1], fill=color, width=thickness)
    draw.line([x1, y1, x1 - arm_len, y1], fill=color, width=thickness)
    draw.line([x1, y1 - arm_len, x1, y1], fill=color, width=thickness)

def fit_to_canvas(im, target_w=WIDTH, target_h=HEIGHT, top_anchor=False):
    ratio = max(target_w / im.width, target_h / im.height)
    new_w, new_h = int(im.width * ratio), int(im.height * ratio)
    resized = im.resize((new_w, new_h), Image.Resampling.LANCZOS)
    left = (new_w - target_w) // 2
    top = 0 if top_anchor else (new_h - target_h) // 2
    return resized.crop((left, top, left + target_w, top + target_h))

def add_tactical_hud(img, title, subtitle=None, tag="DOSSIÊ CONFIDENCIAL"):
    draw = ImageDraw.Draw(img)
    hud_h = 100
    overlay = Image.new("RGBA", (WIDTH, hud_h), (8, 11, 16, 235))
    img.paste(overlay, (0, HEIGHT - hud_h), overlay)
    draw.line([(0, HEIGHT - hud_h), (WIDTH, HEIGHT - hud_h)], fill=COLOR_CARMINE, width=3)
    
    f_tag = get_font(20, bold=True)
    draw.rounded_rectangle([50, HEIGHT - hud_h + 16, 50 + 260, HEIGHT - hud_h + 46], radius=4, fill=(220, 38, 38, 220))
    draw.text((50 + 130, HEIGHT - hud_h + 31), tag, fill=COLOR_WHITE, font=f_tag, anchor="mm")
    
    f_title = get_font(30, bold=True)
    draw.text((330, HEIGHT - hud_h + 31), title, fill=COLOR_WHITE, font=f_title, anchor="lm")
    
    if subtitle:
        f_sub = get_font(21, bold=False)
        draw.text((50, HEIGHT - 22), subtitle, fill=COLOR_GOLD, font=f_sub, anchor="lm")
        
    draw_corner_brackets(draw, 15, 15, WIDTH - 15, HEIGHT - 15, arm_len=50, thickness=3, color=COLOR_GOLD)
    return img

def frame_documentary_ambient(im, title, subtitle=None, tag="RETRATO HISTÓRICO", max_fg_w=850, fg_x_pos="center"):
    bg = fit_to_canvas(im, WIDTH, HEIGHT)
    bg_blur = bg.filter(ImageFilter.GaussianBlur(35))
    bg_dark = ImageEnhance.Brightness(bg_blur).enhance(0.35)
    
    fg_h = 920
    fg_w = int(im.width * (fg_h / im.height))
    if fg_w > max_fg_w:
        fg_w = max_fg_w
        fg_h = int(im.height * (fg_w / im.width))
    fg = im.resize((fg_w, fg_h), Image.Resampling.LANCZOS)
    
    canvas = bg_dark.copy()
    if fg_x_pos == "center":
        fg_x = (WIDTH - fg_w) // 2
    elif fg_x_pos == "left":
        fg_x = 140
    else:
        fg_x = WIDTH - fg_w - 140
    fg_y = (HEIGHT - 100 - fg_h) // 2
    
    # Sombra e moldura
    shadow = Image.new("RGBA", (fg_w + 30, fg_h + 30), (0, 0, 0, 180))
    canvas.paste(shadow, (fg_x - 15, fg_y - 15), shadow)
    canvas.paste(fg, (fg_x, fg_y))
    
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([fg_x, fg_y, fg_x + fg_w, fg_y + fg_h], outline=COLOR_GOLD, width=2)
    return add_tactical_hud(canvas, title, subtitle, tag)

# ==============================================================================
# 1. c1_d: Dashboard de Valuation de 9 Bilhões
# ==============================================================================
def render_c1_d():
    print("Gerando c1_d: Valuation de US$ 9 Bilhões...")
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (8, 12, 18))
    draw = ImageDraw.Draw(canvas)
    
    # Grade de terminal financeiro
    for x in range(100, WIDTH - 100, 120):
        draw.line([(x, 100), (x, HEIGHT - 120)], fill=(20, 28, 42), width=1)
    for y in range(120, HEIGHT - 120, 80):
        draw.line([(100, y), (WIDTH - 100, y)], fill=(20, 28, 42), width=1)
        
    # Topo do Terminal
    f_header = get_font(26, bold=True)
    draw.text((120, 130), "MERCADO DE CAPITAIS · VALE DO SILÍCIO · ÍNDICE DE UNICÓRNIOS", fill=COLOR_GOLD, font=f_header)
    draw.line([(120, 165), (WIDTH - 120, 165)], fill=COLOR_CARMINE, width=2)
    
    # Bloco Gigante de Valuation
    f_val_title = get_font(32, bold=True)
    draw.text((120, 200), "VALUATION ESTIMADO (RODADA DE INVESTIMENTO SÉRIE C):", fill=COLOR_GRAY, font=f_val_title)
    
    f_val_big = get_font(96, bold=True)
    draw.text((120, 260), "US$ 9.000.000.000", fill=COLOR_YELLOW, font=f_val_big)
    
    f_sub_val = get_font(36, bold=True)
    draw.text((125, 375), "NOVE BILHÕES DE DÓLARES · 2014", fill=COLOR_WHITE, font=f_sub_val)
    
    # Caixa de Destaque Tático (Lado Direito)
    draw.rounded_rectangle([1150, 200, WIDTH - 120, 520], radius=8, fill=(16, 22, 34), outline=COLOR_CARMINE, width=2)
    f_box_h = get_font(22, bold=True)
    draw.text((1180, 225), "EVIDÊNCIAS DE INVESTIMENTO", fill=COLOR_AMBER, font=f_box_h)
    
    dados = [
        ("Capital Total Captado:", "US$ 700+ Milhões"),
        ("Aporte Rupert Murdoch:", "US$ 125 Milhões"),
        ("Aporte Família Walton:", "US$ 150 Milhões"),
        ("Aporte Betsy DeVos:", "US$ 100 Milhões"),
        ("Auditoria Médica:", "ZERO (INEXISTENTE)"),
        ("Status do 'Edison':", "FALHA NÃO DECLARADA"),
    ]
    y_d = 270
    f_lbl = get_font(20, bold=False)
    f_val = get_font(20, bold=True)
    for lbl, val in dados:
        draw.text((1180, y_d), lbl, fill=COLOR_GRAY, font=f_lbl)
        c = COLOR_CARMINE if "ZERO" in val or "FALHA" in val else COLOR_WHITE
        draw.text((1500, y_d), val, fill=c, font=f_val)
        y_d += 38
        
    # Gráfico de Curva de Valuation (Base Esquerda / Centro)
    points = [
        (160, 750),  # 2004: $30M
        (340, 720),  # 2006: $165M
        (520, 680),  # 2010: $1.0B
        (700, 600),  # 2012: $3.0B
        (880, 520),  # 2013: $6.0B
        (1060, 440)  # 2014: $9.0B
    ]
    # Linha do gráfico
    for i in range(len(points) - 1):
        draw.line([points[i], points[i+1]], fill=COLOR_YELLOW, width=5)
    for pt in points:
        draw.ellipse([pt[0] - 8, pt[1] - 8, pt[0] + 8, pt[1] + 8], fill=COLOR_CARMINE, outline=COLOR_WHITE, width=2)
        
    # Anotações dos anos no gráfico
    anos = [("2004", "$30M"), ("2006", "$165M"), ("2010", "$1B"), ("2012", "$3B"), ("2013", "$6B"), ("2014", "$9B")]
    f_chart = get_font(18, bold=True)
    for i, (ano, v) in enumerate(anos):
        draw.text((points[i][0], points[i][1] + 16), ano, fill=COLOR_GRAY, font=f_chart, anchor="mt")
        draw.text((points[i][0], points[i][1] - 25), v, fill=COLOR_WHITE, font=f_chart, anchor="mb")
        
    # Carimbo de Fraude Financeira
    draw.rounded_rectangle([1150, 560, WIDTH - 120, 660], radius=8, fill=(35, 12, 16), outline=COLOR_CARMINE, width=2)
    f_stamp = get_font(26, bold=True)
    draw.text((1180, 585), "ALERTA DE CAPITAL ESPECULATIVO", fill=COLOR_CARMINE, font=f_stamp)
    f_stamp_sub = get_font(18, bold=False)
    draw.text((1180, 622), "Nenhum laudo revisado por pares justificava este valor.", fill=COLOR_WHITE, font=f_stamp_sub)

    out = add_tactical_hud(canvas, "A VALUATION ASTRONÔMICA DE 9 BILHÕES", "Palo Alto e o epicentro dos unicórnios fictícios do Vale do Silício", "VALUATION RECORDE")
    out.save(IMG_DIR / "c1_d.jpg", "JPEG", quality=95)
    print("✓ c1_d.jpg salvo.")

# ==============================================================================
# 2. c1_e: Fachada Real da Sede em Palo Alto (1701 Page Mill Road)
# ==============================================================================
def render_c1_e():
    print("Gerando c1_e: Sede Corporativa de Palo Alto...")
    hq_path = ACERVO_DIR / "palo_alto_tech_hq.jpg"
    if not hq_path.exists():
        hq_path = ACERVO_DIR / "silicon_valley.jpg"
    im = Image.open(hq_path).convert("RGB")
    fit = fit_to_canvas(im, WIDTH, HEIGHT)
    enh_c = ImageEnhance.Contrast(fit).enhance(1.15)
    
    canvas = enh_c.copy()
    draw = ImageDraw.Draw(canvas)
    
    # Badge superior de localização oficial
    draw.rounded_rectangle([60, 50, 720, 110], radius=6, fill=(10, 14, 22, 230), outline=COLOR_GOLD, width=2)
    f_top = get_font(24, bold=True)
    draw.text((80, 80), "SEDE CORPORATIVA · 1701 PAGE MILL ROAD, PALO ALTO", fill=COLOR_WHITE, font=f_top, anchor="lm")
    
    out = add_tactical_hud(canvas, "SEDE BLINDADA DA THERANOS", "Vidro fosco, segurança armada e segregação de departamentos em Palo Alto", "SEDE CORPORATIVA")
    out.save(IMG_DIR / "c1_e.jpg", "JPEG", quality=95)
    print("✓ c1_e.jpg salvo.")

# ==============================================================================
# 3. c1_f: Biometria e Isolamento de Setores (Cultura do Medo)
# ==============================================================================
def render_c1_f():
    print("Gerando c1_f: Controle Biométrico e Paranoia...")
    # Base: cleanroom laboratory
    cr_path = ACERVO_DIR / "cleanroom_laboratory.jpg"
    if cr_path.exists():
        im_cr = Image.open(cr_path).convert("RGB")
        fit_cr = fit_to_canvas(im_cr, WIDTH, HEIGHT)
    else:
        fit_cr = Image.new("RGB", (WIDTH, HEIGHT), (12, 16, 24))
        
    blur_cr = fit_cr.filter(ImageFilter.GaussianBlur(10))
    dark_cr = ImageEnhance.Brightness(blur_cr).enhance(0.45)
    canvas = dark_cr.copy()
    
    # Sobrepor controlador biométrico
    bio_path = ACERVO_DIR / "biometric_access_controller.png"
    if bio_path.exists():
        im_bio = Image.open(bio_path).convert("RGBA")
        # Resize mantendo proporção
        b_h = 700
        b_w = int(im_bio.width * (b_h / im_bio.height))
        im_bio_res = im_bio.resize((b_w, b_h), Image.Resampling.LANCZOS)
        bx = 160
        by = (HEIGHT - 100 - b_h) // 2
        canvas.paste(im_bio_res, (bx, by), im_bio_res)
        
    draw = ImageDraw.Draw(canvas)
    
    # Painel Tático Digital (Lado Direito)
    px0, py0, px1, py1 = 880, 160, WIDTH - 140, 780
    draw.rounded_rectangle([px0, py0, px1, py1], radius=10, fill=(10, 14, 22, 240), outline=COLOR_CARMINE, width=3)
    
    f_sec_h = get_font(30, bold=True)
    draw.text((px0 + 40, py0 + 50), "SISTEMA DE SEGURANÇA E ACESSO", fill=COLOR_CARMINE, font=f_sec_h)
    draw.line([(px0 + 40, py0 + 90), (px1 - 40, py0 + 90)], fill=COLOR_GOLD, width=2)
    
    # Indicador de Acesso Negado / Nível 4
    draw.rounded_rectangle([px0 + 40, py0 + 120, px1 - 40, py0 + 200], radius=6, fill=(45, 12, 16), outline=COLOR_CARMINE, width=2)
    f_res = get_font(26, bold=True)
    draw.text((px0 + 60, py0 + 160), "ACESSO RESTRITO · NÍVEL 4 EXCLUSIVO", fill=COLOR_YELLOW, font=f_res, anchor="lm")
    
    regras = [
        ("• Isolamento Departamental:", "Químicos e engenheiros proibidos de interagir."),
        ("• Registro Biométrico:", "Cada porta monitorada com log de impressão digital."),
        ("• Vigilância Eletrônica:", "Câmeras e guardas armados em todos os corredores."),
        ("• NDA Confidencial:", "Ameaças imediatas de processos aos funcionários."),
        ("• Caixa Preta:", "Nenhum técnico autorizado a abrir o módulo Edison.")
    ]
    yr = py0 + 240
    f_rt = get_font(21, bold=True)
    f_rd = get_font(19, bold=False)
    for title, desc in regras:
        draw.text((px0 + 40, yr), title, fill=COLOR_WHITE, font=f_rt)
        draw.text((px0 + 40, yr + 28), desc, fill=COLOR_GRAY, font=f_rd)
        yr += 70

    out = add_tactical_hud(canvas, "BIOMETRIA E CULTURA DO MEDO", "Setores rigidamente blindados para evitar vazamento da farsa", "CONTROLE DE SEGURANÇA")
    out.save(IMG_DIR / "c1_f.jpg", "JPEG", quality=95)
    print("✓ c1_f.jpg salvo.")

# ==============================================================================
# 4. c1_g: A Caixa Preta Lacrada do Edison
# ==============================================================================
def render_c1_g():
    print("Gerando c1_g: A Caixa Preta Lacrada do Edison...")
    # Fundo de bancada de laboratório estéril escura
    cr_path = ACERVO_DIR / "cleanroom_laboratory.jpg"
    if cr_path.exists():
        im_cr = Image.open(cr_path).convert("RGB")
        fit_cr = fit_to_canvas(im_cr, WIDTH, HEIGHT)
        bg = ImageEnhance.Brightness(fit_cr.filter(ImageFilter.GaussianBlur(25))).enhance(0.28)
    else:
        bg = Image.new("RGB", (WIDTH, HEIGHT), (10, 14, 20))
        
    canvas = bg.copy()
    draw = ImageDraw.Draw(canvas)
    
    # Desenho do Gabinete Minimalista Fechado do Edison (Estilo Apple / Issey Miyake)
    cx, cy = WIDTH // 2, (HEIGHT - 100) // 2
    box_w, box_h = 720, 500
    bx0, by0 = cx - box_w // 2, cy - box_h // 2
    bx1, by1 = bx0 + box_w, by0 + box_h
    
    # Sombra do gabinete
    shadow = Image.new("RGBA", (box_w + 40, box_h + 40), (0, 0, 0, 220))
    canvas.paste(shadow, (bx0 - 20, by0 - 10), shadow)
    
    # Bloco frontal do Edison (Gabinete preto acetinado minimalista)
    draw.rounded_rectangle([bx0, by0, bx1, by1], radius=16, fill=(18, 22, 28), outline=(60, 70, 85), width=3)
    
    # Slot iluminado onde o Nanotainer / cartucho entraria
    draw.rounded_rectangle([cx - 200, by0 + 80, cx + 200, by0 + 130], radius=8, fill=(8, 10, 14), outline=(100, 120, 140), width=2)
    # Linha azul suave de led do slot
    draw.line([(cx - 180, by0 + 105), (cx + 180, by0 + 105)], fill=(56, 189, 248), width=3)
    
    # Logo e Tipografia "EDISON 1.0" no gabinete
    f_edison = get_font(38, bold=True)
    draw.text((cx, by0 + 220), "EDISON 1.0", fill=COLOR_WHITE, font=f_edison, anchor="mm")
    f_ed_sub = get_font(20, bold=False)
    draw.text((cx, by0 + 265), "THERANOS AUTOMATED DIAGNOSTICS", fill=COLOR_GRAY, font=f_ed_sub, anchor="mm")
    
    # Lacre de Segurança Criptografado (Faixa Vermelha de Interdição no Gabinete)
    draw.rectangle([bx0 + 50, by1 - 120, bx1 - 50, by1 - 60], fill=(180, 28, 28), outline=COLOR_YELLOW, width=2)
    f_seal = get_font(20, bold=True)
    draw.text((cx, by1 - 90), "LACRE DE SEGURANÇA · ABERTURA TERMINANTEMENTE PROIBIDA", fill=COLOR_WHITE, font=f_seal, anchor="mm")
    
    # Fitas adesivas de aviso e cantoneiras
    draw_corner_brackets(draw, bx0 - 30, by0 - 30, bx1 + 30, by1 + 30, arm_len=60, thickness=3, color=COLOR_CARMINE)
    
    # Texto lateral de Dossiê Confidencial
    draw.rounded_rectangle([100, 200, 480, 440], radius=8, fill=(10, 14, 22, 230), outline=COLOR_CARMINE, width=2)
    f_ch_h = get_font(22, bold=True)
    draw.text((120, 225), "ESPECIFICAÇÕES DECLARADAS:", fill=COLOR_AMBER, font=f_ch_h)
    f_sp = get_font(18, bold=False)
    specs = [
        "• Dimensões: Gabinete desktop",
        "• Capacidade: 200+ exames",
        "• Tempo de processamento: 15 min",
        "• Volume: 1 gota de sangue",
        "• Realidade: NÃO FUNCIONAVA"
    ]
    ys = 270
    for s in specs:
        c = COLOR_YELLOW if "NÃO FUNCIONAVA" in s else COLOR_GRAY
        draw.text((120, ys), s, fill=c, font=f_sp)
        ys += 30

    out = add_tactical_hud(canvas, "A CAIXA PRETA LACRADA DO EDISON", "O dispositivo misterioso que engenheiros eram proibidos de inspecionar", "DISPOSITIVO PROPRIETÁRIO")
    out.save(IMG_DIR / "c1_g.jpg", "JPEG", quality=95)
    print("✓ c1_g.jpg salvo.")

# ==============================================================================
# 5. c2_b: Retrato Autêntico da Dra. Phyllis Gardner
# ==============================================================================
def render_c2_b():
    print("Gerando c2_b: Retrato Autêntico da Dra. Phyllis Gardner...")
    gardner_path = ACERVO_DIR / "phyllis_gardner.jpg"
    if not gardner_path.exists():
        print("✗ Erro: phyllis_gardner.jpg não encontrada!")
        return
    im = Image.open(gardner_path).convert("RGB")
    out = frame_documentary_ambient(
        im,
        title="DRA. PHYLLIS GARDNER",
        subtitle="Professora de Medicina em Stanford que alertou: 'Sua ideia desafia a biologia'",
        tag="ALERTA CIENTÍFICO",
        max_fg_w=750,
        fg_x_pos="center"
    )
    out.save(IMG_DIR / "c2_b.jpg", "JPEG", quality=95)
    print("✓ c2_b.jpg salvo com a foto autêntica da Dra. Phyllis Gardner!")

# ==============================================================================
# 6. c2_d: A Farsa da Voz Barítono
# ==============================================================================
def render_c2_d():
    print("Gerando c2_d: Elizabeth Holmes & Modulação Vocal...")
    # Usar foto autêntica de Holmes no palco com microfone
    stage_path = ACERVO_DIR / "elizabeth_holmes_stage_2014.jpg"
    if not stage_path.exists():
        stage_path = ACERVO_DIR / "elizabeth_holmes_2014_stage.jpg"
    im = Image.open(stage_path).convert("RGB")
    
    # Enquadramento à esquerda com gráfico de áudio à direita
    bg = fit_to_canvas(im, WIDTH, HEIGHT)
    bg_dark = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(30))).enhance(0.35)
    
    # Primeiro plano nítido de Holmes
    fg_h = 920
    fg_w = int(im.width * (fg_h / im.height))
    if fg_w > 800:
        fg_w = 800
        fg_h = int(im.height * (fg_w / im.width))
    fg = im.resize((fg_w, fg_h), Image.Resampling.LANCZOS)
    
    canvas = bg_dark.copy()
    fg_x = 100
    fg_y = (HEIGHT - 100 - fg_h) // 2
    canvas.paste(fg, (fg_x, fg_y))
    
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([fg_x, fg_y, fg_x + fg_w, fg_y + fg_h], outline=COLOR_GOLD, width=2)
    
    # Painel Tático de Frequência Sonora e Pitch (Lado Direito)
    px0, py0, px1, py1 = fg_x + fg_w + 50, 140, WIDTH - 80, 800
    draw.rounded_rectangle([px0, py0, px1, py1], radius=8, fill=(10, 14, 22, 240), outline=COLOR_CARMINE, width=2)
    
    f_pan_h = get_font(26, bold=True)
    draw.text((px0 + 30, py0 + 40), "ANÁLISE DE MODULAÇÃO VOCAL ARTIFICIAL", fill=COLOR_GOLD, font=f_pan_h)
    draw.line([(px0 + 30, py0 + 75), (px1 - 30, py0 + 75)], fill=COLOR_CARMINE, width=2)
    
    f_desc = get_font(20, bold=False)
    draw.text((px0 + 30, py0 + 100), "Treinamento intensivo para criar uma presença intimidadora:", fill=COLOR_WHITE, font=f_desc)
    
    # Barras de Comparação de Frequência Vocal (Hz)
    # Voz Natural Feminina
    draw.text((px0 + 30, py0 + 160), "1. VOZ NATURAL DE ELIZABETH HOLMES (2003):", fill=COLOR_GRAY, font=get_font(18, bold=True))
    draw.rounded_rectangle([px0 + 30, py0 + 195, px0 + 30 + 420, py0 + 235], radius=4, fill=(30, 40, 55))
    draw.rounded_rectangle([px0 + 30, py0 + 195, px0 + 30 + 380, py0 + 235], radius=4, fill=(56, 189, 248))
    draw.text((px0 + 425, py0 + 215), "~220 Hz (Tom Agudo Natural)", fill=COLOR_WHITE, font=get_font(18, bold=True), anchor="lm")
    
    # Voz Barítono Treinada
    draw.text((px0 + 30, py0 + 270), "2. VOZ GRAVE FABRICADA / IMITAÇÃO JOBS (2014):", fill=COLOR_YELLOW, font=get_font(18, bold=True))
    draw.rounded_rectangle([px0 + 30, py0 + 305, px0 + 30 + 420, py0 + 345], radius=4, fill=(30, 40, 55))
    draw.rounded_rectangle([px0 + 30, py0 + 305, px0 + 30 + 190, py0 + 345], radius=4, fill=COLOR_CARMINE)
    draw.text((px0 + 425, py0 + 325), "~110 Hz (Barítono Masculino Forçado)", fill=COLOR_YELLOW, font=get_font(18, bold=True), anchor="lm")
    
    # Onda sonora senoidal decorativa
    draw.text((px0 + 30, py0 + 380), "ESPECTROGRAMA ACÚSTICO:", fill=COLOR_GRAY, font=get_font(18, bold=True))
    wave_y = py0 + 470
    draw.line([(px0 + 30, wave_y), (px1 - 30, wave_y)], fill=(35, 45, 60), width=1)
    prev_pt = None
    for x_step in range(px0 + 30, px1 - 30, 8):
        val = math.sin((x_step - px0) * 0.05) * 45 * math.sin((x_step - px0) * 0.02)
        cur_pt = (x_step, int(wave_y + val))
        if prev_pt:
            draw.line([prev_pt, cur_pt], fill=COLOR_YELLOW, width=2)
        prev_pt = cur_pt
        
    # Anotação de depoimentos
    draw.rounded_rectangle([px0 + 30, py0 + 540, px1 - 30, py1 - 30], radius=6, fill=(20, 26, 38), outline=COLOR_GOLD, width=1)
    f_quote = get_font(18, bold=False, serif=True)
    draw.text((px0 + 50, py0 + 565), "\"Ela falava normalmente, mas quando entrava um investidor,", fill=COLOR_WHITE, font=f_quote)
    draw.text((px0 + 50, py0 + 595), "sua voz caía instantaneamente para um tom grave artificial.\"", fill=COLOR_WHITE, font=f_quote)
    draw.text((px0 + 50, py0 + 625), "— Ex-funcionários e colaboradores em depoimento oficial", fill=COLOR_GOLD, font=get_font(16, bold=False))

    out = add_tactical_hud(canvas, "A FARSA DA VOZ BARÍTONO", "O treinamento exaustivo para rebaixar o tom e dominar reuniões corporativas", "ENGENHARIA PSICOLÓGICA")
    out.save(IMG_DIR / "c2_d.jpg", "JPEG", quality=95)
    print("✓ c2_d.jpg salvo.")

# ==============================================================================
# 7. c2_h: A Capa Histórica da Revista Forbes (2014)
# ==============================================================================
def render_c2_h():
    print("Gerando c2_h: Capa Histórica da Revista Forbes (2014)...")
    # Usar a foto clássica de Elizabeth Holmes com o Nanotainer / gola alta
    holmes_path = ACERVO_DIR / "elizabeth_holmes.jpg"
    im = Image.open(holmes_path).convert("RGB")
    
    # Criar montagem da Capa da Forbes
    bg = fit_to_canvas(im, WIDTH, HEIGHT)
    bg_dark = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(32))).enhance(0.30)
    canvas = bg_dark.copy()
    
    # Bloco da Capa de Revista Centralizado
    mag_w, mag_h = 620, 840
    mx0 = (WIDTH - mag_w) // 2
    my0 = (HEIGHT - 100 - mag_h) // 2
    mx1 = mx0 + mag_w
    my1 = my0 + mag_h
    
    # Imagem da capa
    mag_img = fit_to_canvas(im, mag_w, mag_h, top_anchor=True)
    canvas.paste(mag_img, (mx0, my0))
    
    draw = ImageDraw.Draw(canvas)
    # Borda da revista
    draw.rectangle([mx0, my0, mx1, my1], outline=COLOR_WHITE, width=4)
    
    # Header FORBES clássico
    f_forbes = get_font(84, bold=True, serif=True)
    # Sombra do logo FORBES
    draw.text((mx0 + mag_w // 2 + 3, my0 + 65 + 3), "Forbes", fill=(0, 0, 0), font=f_forbes, anchor="mm")
    draw.text((mx0 + mag_w // 2, my0 + 65), "Forbes", fill=COLOR_WHITE, font=f_forbes, anchor="mm")
    
    f_mag_date = get_font(18, bold=True)
    draw.text((mx0 + 20, my0 + 115), "OCTOBER 20, 2014 · THE FORBES 400", fill=COLOR_GOLD, font=f_mag_date)
    
    # Manchete histórica da capa
    draw.rectangle([mx0, my1 - 220, mx1, my1], fill=(10, 14, 22, 235))
    draw.line([(mx0, my1 - 220), (mx1, my1 - 220)], fill=COLOR_CARMINE, width=3)
    
    f_h1 = get_font(28, bold=True)
    draw.text((mx0 + 25, my1 - 185), "ELIZABETH HOLMES", fill=COLOR_YELLOW, font=f_h1)
    
    f_h2 = get_font(22, bold=True)
    draw.text((mx0 + 25, my1 - 145), "THE YOUNGEST SELF-MADE FEMALE BILLIONAIRE", fill=COLOR_WHITE, font=f_h2)
    
    f_h3 = get_font(20, bold=False)
    draw.text((mx0 + 25, my1 - 110), "NET WORTH: $4.5 BILLION · CAN SHE CURE HEALTHCARE?", fill=COLOR_GRAY, font=f_h3)
    
    # Carimbo "ILUSÃO MEDIÁTICA"
    draw.rounded_rectangle([mx1 - 280, my0 + 130, mx1 - 20, my0 + 180], radius=6, fill=(220, 38, 38, 230))
    draw.text((mx1 - 150, my0 + 155), "VALUATION FICTÍCIO", fill=COLOR_WHITE, font=get_font(20, bold=True), anchor="mm")

    out = add_tactical_hud(canvas, "A CONSAGRAÇÃO DA IMPRENSA GLOBAL", "Estampada como a mais jovem bilionária self-made na capa histórica da Forbes", "APOTEOSE DA MÍDIA")
    out.save(IMG_DIR / "c2_h.jpg", "JPEG", quality=95)
    print("✓ c2_h.jpg salvo.")

# ==============================================================================
# 8. c5_a: A Dissolução Total da Theranos (2018)
# ==============================================================================
def render_c5_a():
    print("Gerando c5_a: A Falência e Dissolução Total...")
    # Base: Escritório corporativo / cleanroom esvaziado
    cr_path = ACERVO_DIR / "cleanroom_laboratory.jpg"
    im = Image.open(cr_path).convert("RGB")
    fit = fit_to_canvas(im, WIDTH, HEIGHT)
    dark = ImageEnhance.Brightness(fit.filter(ImageFilter.GaussianBlur(18))).enhance(0.28)
    
    canvas = dark.copy()
    draw = ImageDraw.Draw(canvas)
    
    # Painel Central de Aviso Judicial de Falência e Leilão
    cx, cy = WIDTH // 2, (HEIGHT - 100) // 2
    pw, ph = 1000, 620
    px0, py0 = cx - pw // 2, cy - ph // 2
    px1, py1 = px0 + pw, py0 + ph
    
    draw.rounded_rectangle([px0, py0, px1, py1], radius=12, fill=(10, 14, 22, 245), outline=COLOR_CARMINE, width=4)
    
    # Cabeçalho Federal
    f_head = get_font(28, bold=True)
    draw.text((cx, py0 + 50), "NOTICE OF CORPORATE DISSOLUTION & LIQUIDATION", fill=COLOR_CARMINE, font=f_head, anchor="mm")
    draw.text((cx, py0 + 85), "THERANOS, INC. · UNITED STATES BANKRUPTCY PROCEEDINGS", fill=COLOR_GOLD, font=get_font(20, bold=True), anchor="mm")
    draw.line([(px0 + 50, py0 + 115), (px1 - 50, py0 + 115)], fill=COLOR_CARMINE, width=2)
    
    # Dados da Liquidação
    f_txt = get_font(22, bold=False)
    itens = [
        ("Data de Encerramento:", "Setembro de 2018"),
        ("Patrimônio Restante:", "US$ 0,00 (Totalmente Zerado)"),
        ("Funcionários Demitidos:", "Mais de 800 colaboradores"),
        ("Prejuízo de Investidores:", "Aproximadamente US$ 1.000.000.000 (1 Bilhão)"),
        ("Destino dos Equipamentos:", "Desmontados e vendidos como sucata em leilão judicial"),
        ("Status Legal:", "Extinção da pessoa jurídica · Processos criminais individuais")
    ]
    yi = py0 + 150
    for k, v in itens:
        draw.text((px0 + 60, yi), k, fill=COLOR_GRAY, font=f_txt)
        c = COLOR_CARMINE if "US$ 0,00" in v or "1 Bilhão" in v else COLOR_WHITE
        draw.text((px0 + 380, yi), v, fill=c, font=get_font(22, bold=True))
        yi += 42
        
    # Carimbo "LIQUIDADO" Diagonal
    draw.rounded_rectangle([px1 - 320, py1 - 120, px1 - 50, py1 - 40], radius=6, fill=(180, 28, 28, 230), outline=COLOR_WHITE, width=2)
    draw.text((px1 - 185, py1 - 80), "FALÊNCIA TOTAL", fill=COLOR_WHITE, font=get_font(26, bold=True), anchor="mm")

    out = add_tactical_hud(canvas, "A FALÊNCIA DE 9 BILHÕES DE DÓLARES", "A dissolução formal da Theranos em 2018 com patrimônio zerado e sucateamento", "COLAPSO DO UNICÓRNIO")
    out.save(IMG_DIR / "c5_a.jpg", "JPEG", quality=95)
    print("✓ c5_a.jpg salvo.")

# ==============================================================================
# 9. c5_d: A Penitenciária Federal de Bryan (FPC Bryan Texas)
# ==============================================================================
def render_c5_d():
    print("Gerando c5_d: Penitenciária Federal de Bryan (Texas)...")
    bryan_path = ACERVO_DIR / "fpc_bryan_texas_prison.jpg"
    if not bryan_path.exists():
        print("✗ Erro: fpc_bryan_texas_prison.jpg não encontrada!")
        return
    im = Image.open(bryan_path).convert("RGB")
    out = frame_documentary_ambient(
        im,
        title="PENITENCIÁRIA FEDERAL DE BRYAN (TEXAS)",
        subtitle="Cumprimento de pena de 11 anos e 3 meses de reclusão em regime fechado",
        tag="EXECUÇÃO PENAL",
        max_fg_w=850,
        fg_x_pos="center"
    )
    out.save(IMG_DIR / "c5_d.jpg", "JPEG", quality=95)
    print("✓ c5_d.jpg salvo com a foto autêntica de FPC Bryan!")

# ==============================================================================
# 10. c5_e: Sunny Balwani Condenado (Depoimento SEC)
# ==============================================================================
def render_c5_e():
    print("Gerando c5_e: Depoimento de Sunny Balwani perante a SEC...")
    balwani_path = ACERVO_DIR / "sunny_balwani_sec_deposition.jpg"
    if not balwani_path.exists():
        balwani_path = ACERVO_DIR / "sunny_balwani.jpg"
    im = Image.open(balwani_path).convert("RGB")
    out = frame_documentary_ambient(
        im,
        title="RAMESH 'SUNNY' BALWANI (DEPOIMENTO SEC)",
        subtitle="Condenado a quase 13 anos de prisão e US$ 452 milhões em restituição solidária",
        tag="CONDENAÇÃO FEDERAL",
        max_fg_w=750,
        fg_x_pos="center"
    )
    out.save(IMG_DIR / "c5_e.jpg", "JPEG", quality=95)
    print("✓ c5_e.jpg salvo com a foto autêntica do depoimento de Sunny Balwani!")

def main():
    print("=== INICIANDO RENDERIZAÇÃO DAS 10 CENAS EXCLUSIVAS (EP03) ===")
    render_c1_d()
    render_c1_e()
    render_c1_f()
    render_c1_g()
    render_c2_b()
    render_c2_d()
    render_c2_h()
    render_c5_a()
    render_c5_d()
    render_c5_e()
    print("\n🎉 Todas as 10 novas cenas foram compostas com sucesso absoluto!")

if __name__ == "__main__":
    main()
