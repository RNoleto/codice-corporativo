"""
Geração de Documentos Forenses, Recortes Confidenciais e Gráficos de Mercado · Episódio 09
A Morte da Kodak: A Audácia do Medo · Códice Corporativo
"""

import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep09"
BRUTO_DIR = EP_DIR / "acervo_bruto"
BRUTO_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1920
HEIGHT = 1080

COLOR_KODAK_YELLOW = (255, 199, 44)   # #FFC72C
COLOR_KODAK_RED = (227, 24, 55)       # #E31837
COLOR_GOLD = (255, 234, 0)
COLOR_CARMINE = (220, 38, 38)
COLOR_AMBER = (252, 165, 165)
COLOR_WHITE = (255, 255, 255)
COLOR_GRAY = (148, 163, 184)
COLOR_DARK_BG = (10, 14, 20)

def get_font(size, bold=True, serif=False):
    if serif:
        font_paths = [r"C:\Windows\Fonts\georgiab.ttf" if bold else r"C:\Windows\Fonts\georgia.ttf",
                      r"C:\Windows\Fonts\timesbd.ttf" if bold else r"C:\Windows\Fonts\times.ttf"]
    else:
        font_paths = [
            r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
            r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
        ]
    for p in font_paths:
        if Path(p).exists():
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()

def draw_corner_brackets(draw, x1, y1, x2, y2, arm_len=45, thickness=3, color=COLOR_KODAK_YELLOW, inner_color=COLOR_CARMINE, double=True):
    """
    Desenha cantoneiras táticas 100% simétricas em ângulo reto (90 graus) nos 4 cantos.
    Corrige qualquer distorção diagonal no lado direito e suporta cantoneira dupla (amarelo externo e carmim interno).
    """
    # Cantoneira Externa (Amarelo Kodak / Ouro)
    # Top-Left
    draw.line([(x1, y1), (x1 + arm_len, y1)], fill=color, width=thickness)
    draw.line([(x1, y1), (x1, y1 + arm_len)], fill=color, width=thickness)
    # Top-Right (CORRIGIDO: Linha vertical 100% reta, simétrica ao lado esquerdo)
    draw.line([(x2, y1), (x2 - arm_len, y1)], fill=color, width=thickness)
    draw.line([(x2, y1), (x2, y1 + arm_len)], fill=color, width=thickness)
    # Bottom-Left
    draw.line([(x1, y2), (x1 + arm_len, y2)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1, y2 - arm_len)], fill=color, width=thickness)
    # Bottom-Right (CORRIGIDO: Linha vertical 100% reta, simétrica ao lado esquerdo)
    draw.line([(x2, y2), (x2 - arm_len, y2)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2, y2 - arm_len)], fill=color, width=thickness)
    
    if double:
        # Cantoneira Interna com offset de 6px (Vermelho Carmim / Sangue)
        off = 6
        i_arm = max(15, arm_len - 12)
        i_thick = max(1, thickness - 1)
        # Top-Left Interno
        draw.line([(x1 + off, y1 + off), (x1 + off + i_arm, y1 + off)], fill=inner_color, width=i_thick)
        draw.line([(x1 + off, y1 + off), (x1 + off, y1 + off + i_arm)], fill=inner_color, width=i_thick)
        # Top-Right Interno
        draw.line([(x2 - off, y1 + off), (x2 - off - i_arm, y1 + off)], fill=inner_color, width=i_thick)
        draw.line([(x2 - off, y1 + off), (x2 - off, y1 + off + i_arm)], fill=inner_color, width=i_thick)
        # Bottom-Left Interno
        draw.line([(x1 + off, y2 - off), (x1 + off + i_arm, y2 - off)], fill=inner_color, width=i_thick)
        draw.line([(x1 + off, y2 - off), (x1 + off, y2 - off - i_arm)], fill=inner_color, width=i_thick)
        # Bottom-Right Interno
        draw.line([(x2 - off, y2 - off), (x2 - off - i_arm, y2 - off)], fill=inner_color, width=i_thick)
        draw.line([(x2 - off, y2 - off), (x2 - off, y2 - off - i_arm)], fill=inner_color, width=i_thick)

def gerar_patente_us_4131919():
    """Gera o documento forense oficial da Patente US 4.131.919 com marcador amarelo animado."""
    img = Image.new("RGB", (WIDTH, HEIGHT), (12, 16, 24))
    draw = ImageDraw.Draw(img)
    
    doc_w = 1100
    doc_h = 920
    doc_x = (WIDTH - doc_w) // 2
    doc_y = (HEIGHT - doc_h) // 2
    
    # Sombra suave do documento
    shadow = Image.new("RGBA", (doc_w + 40, doc_h + 40), (0, 0, 0, 0))
    s_draw = ImageDraw.Draw(shadow)
    s_draw.rectangle([20, 20, doc_w + 20, doc_h + 20], fill=(0, 0, 0, 180))
    shadow = shadow.filter(ImageFilter.GaussianBlur(15))
    img.paste(shadow, (doc_x - 20, doc_y - 20), shadow)
    
    # Folha de patente técnica
    draw.rectangle([doc_x, doc_y, doc_x + doc_w, doc_y + doc_h], fill=(245, 243, 237), outline=(80, 70, 60), width=3)
    
    font_mono = get_font(18, bold=False, serif=True)
    font_mono_b = get_font(22, bold=True, serif=True)
    font_head = get_font(28, bold=True, serif=True)
    font_title = get_font(34, bold=True, serif=True)
    
    # Cabeçalho oficial USPTO
    draw.text((doc_x + 60, doc_y + 40), "United States Patent  [19]", fill=(40, 30, 20), font=font_head)
    draw.text((doc_x + doc_w - 380, doc_y + 40), "[11]  Patent Number:  4,131,919", fill=(180, 20, 20), font=font_mono_b)
    draw.text((doc_x + 60, doc_y + 75), "Sasson et al.", fill=(60, 50, 40), font=font_head)
    draw.text((doc_x + doc_w - 380, doc_y + 75), "[45]  Date of Patent:   Dec. 26, 1978", fill=(50, 40, 30), font=font_mono_b)
    draw.line([(doc_x + 60, doc_y + 115), (doc_x + doc_w - 60, doc_y + 115)], fill=(100, 90, 80), width=3)
    
    # [54] Título da Patente (Limpo para Marca-Texto Animado em Vídeo)
    draw.text((doc_x + 60, doc_y + 140), "[54] ELECTRONIC STILL CAMERA", fill=(10, 10, 10), font=font_title)
    
    draw.text((doc_x + 60, doc_y + 200), "[75] Inventors:  Steven J. Sasson, Gareth A. Lloyd, both of Rochester, N.Y.", fill=(40, 35, 30), font=font_mono_b)
    draw.text((doc_x + 60, doc_y + 230), "[73] Assignee:   Eastman Kodak Company, Rochester, N.Y.", fill=(40, 35, 30), font=font_mono_b)
    draw.text((doc_x + 60, doc_y + 260), "[21] Appl. No.:  798,995      [22] Filed: May 20, 1977", fill=(60, 50, 40), font=font_mono)
    draw.line([(doc_x + 60, doc_y + 300), (doc_x + doc_w - 60, doc_y + 300)], fill=(120, 110, 100), width=1)
    
    # Resumo técnico (Abstract)
    abstract_lines = [
        "[57] ABSTRACT",
        "An electronic imaging apparatus for capturing scene light without photographic film.",
        "A solid-state charge-coupled device (CCD) array receives an optical image and develops",
        "analog electrical signals corresponding to the light distribution of the scene.",
        "An analog-to-digital converter converts said electrical signals into digital words,",
        "which are temporarily buffered in a high-speed semiconductor digital memory.",
        "The buffered digital words are recorded onto a removable magnetic cassette tape",
        "at audio frequencies for subsequent playback and display upon a standard television monitor."
    ]
    for i, line in enumerate(abstract_lines):
        bold = True if i == 0 else False
        color = (20, 20, 20) if i == 0 else (50, 45, 40)
        draw.text((doc_x + 60, doc_y + 325 + i * 28), line, fill=color, font=get_font(18, bold=bold, serif=True))
        
    # Esquema técnico ilustrativo embutido no documento
    diag_y = doc_y + 580
    draw.rectangle([doc_x + 60, diag_y, doc_x + doc_w - 60, diag_y + 280], fill=(255, 255, 255), outline=(100, 90, 80), width=2)
    draw.text((doc_x + 80, diag_y + 15), "FIG. 1 · SYSTEM BLOCK DIAGRAM (US PATENT 4,131,919)", fill=(70, 60, 50), font=font_mono_b)
    
    # Blocos do diagrama
    blocks = [
        (doc_x + 90, diag_y + 60, 160, 80, "OPTICAL LENS\n(SUPER 8)"),
        (doc_x + 280, diag_y + 60, 160, 80, "CCD ARRAY\n(CHARGE SENSOR)"),
        (doc_x + 470, diag_y + 60, 160, 80, "A/D CONVERTER\n(DIGITIZER)"),
        (doc_x + 660, diag_y + 60, 160, 80, "STATIC RAM\n(BUFFER 100x100)"),
        (doc_x + 850, diag_y + 60, 160, 80, "MAGNETIC TAPE\n(CASSETTE 23s)")
    ]
    for bx, by, bw, bh, btext in blocks:
        draw.rectangle([bx, by, bx + bw, by + bh], fill=(240, 245, 250), outline=(30, 60, 100), width=2)
        lines = btext.split("\n")
        draw.text((bx + bw // 2, by + 22), lines[0], fill=(20, 30, 50), font=get_font(13, bold=True), anchor="mm")
        draw.text((bx + bw // 2, by + 48), lines[1], fill=(180, 20, 20), font=get_font(12, bold=True), anchor="mm")
        
    # Setas de fluxo
    for i in range(len(blocks) - 1):
        x1 = blocks[i][0] + blocks[i][2]
        x2 = blocks[i+1][0]
        cy = diag_y + 100
        draw.line([(x1, cy), (x2, cy)], fill=(30, 60, 100), width=3)
        draw.polygon([(x2, cy), (x2 - 10, cy - 6), (x2 - 10, cy + 6)], fill=(30, 60, 100))
        
    draw.text((doc_x + doc_w // 2, diag_y + 180), "EVIDENCE ARTIFACT · FILED UNDER CLASSIFICATION 358/209", fill=(120, 110, 100), font=get_font(14, bold=True), anchor="mm")
    
    # Carimbo oficial vermelho USPTO
    stamp = Image.new("RGBA", (340, 110), (0, 0, 0, 0))
    st_draw = ImageDraw.Draw(stamp)
    st_draw.rectangle([5, 5, 335, 105], outline=(200, 20, 20, 220), width=4)
    st_draw.text((170, 35), "USPTO CERTIFIED", fill=(200, 20, 20, 230), font=get_font(24, bold=True), anchor="mm")
    st_draw.text((170, 75), "RECORDED DEC 26, 1978", fill=(200, 20, 20, 230), font=get_font(16, bold=True), anchor="mm")
    stamp = stamp.rotate(-8, expand=True)
    img.paste(stamp, (doc_x + doc_w - 380, doc_y + 200), stamp)
    
    draw_corner_brackets(draw, 35, 35, WIDTH - 35, HEIGHT - 35, arm_len=50, color=COLOR_KODAK_YELLOW)
    out_path = BRUTO_DIR / "patente_us_4131919.jpg"
    img.save(out_path, quality=95)
    print(f"✓ Patente US 4.131.919 gerada: {out_path.name}")

def gerar_relatorio_larry_matteson_1981():
    """Gera o memorando confidencial de 1981 com a previsão exata de que a fotografia digital engoliria o filme."""
    img = Image.new("RGB", (WIDTH, HEIGHT), (16, 12, 10))
    draw = ImageDraw.Draw(img)
    
    doc_w = 1120
    doc_h = 920
    doc_x = (WIDTH - doc_w) // 2
    doc_y = (HEIGHT - doc_h) // 2
    
    # Sombra do relatório
    shadow = Image.new("RGBA", (doc_w + 40, doc_h + 40), (0, 0, 0, 0))
    s_draw = ImageDraw.Draw(shadow)
    s_draw.rectangle([20, 20, doc_w + 20, doc_h + 20], fill=(0, 0, 0, 200))
    shadow = shadow.filter(ImageFilter.GaussianBlur(16))
    img.paste(shadow, (doc_x - 20, doc_y - 20), shadow)
    
    # Papel datilografado clássico
    draw.rectangle([doc_x, doc_y, doc_x + doc_w, doc_y + doc_h], fill=(242, 236, 222), outline=(100, 85, 70), width=3)
    
    font_mono = get_font(18, bold=False, serif=True)
    font_mono_b = get_font(21, bold=True, serif=True)
    font_head = get_font(25, bold=True, serif=True)
    
    # Cabeçalho corporativo Kodak
    draw.text((doc_x + 60, doc_y + 40), "EASTMAN KODAK COMPANY · ROCHESTER, NY", fill=(180, 20, 20), font=font_head)
    draw.text((doc_x + 60, doc_y + 75), "CORPORATE PLANNING & MARKET RESEARCH DIVISION", fill=(60, 50, 40), font=font_mono_b)
    draw.text((doc_x + doc_w - 360, doc_y + 45), "RESTRICTED DOCUMENT", fill=(180, 20, 20), font=font_mono_b)
    draw.text((doc_x + doc_w - 360, doc_y + 75), "DATE: OCTOBER 14, 1981", fill=(60, 50, 40), font=font_mono)
    draw.line([(doc_x + 60, doc_y + 110), (doc_x + doc_w - 60, doc_y + 110)], fill=(120, 105, 90), width=2)
    
    # Metadados do memorando
    draw.text((doc_x + 60, doc_y + 130), "TO:      MEMBERS OF THE MANAGEMENT COMMITTEE & BOARD OF DIRECTORS", fill=(40, 30, 20), font=font_mono_b)
    draw.text((doc_x + 60, doc_y + 160), "FROM:    LARRY MATTESON, STRATEGIC MARKET INTELLIGENCE", fill=(40, 30, 20), font=font_mono_b)
    draw.text((doc_x + 60, doc_y + 190), "SUBJECT: STRATEGIC FORECAST: ELECTRONIC PHOTOGRAPHY & SONY MAVICA IMPACT", fill=(160, 20, 20), font=font_mono_b)
    draw.line([(doc_x + 60, doc_y + 225), (doc_x + doc_w - 60, doc_y + 225)], fill=(120, 105, 90), width=1)
    
    # Parágrafos e conclusões forenses
    content = [
        "1. EXECUTIVE SUMMARY & THREAT ANALYSIS",
        "Following Sony's demonstration of the prototype 'Mavica' electronic magnetic video camera,",
        "our division has completed a rigorous 20-year technological and economic diffusion model.",
        "",
        "2. CORE FORECAST: MASS ADOPTION HORIZON",
        "Digital and electronic imaging will NOT immediately threaten chemical film in the 1980s.",
        "However, driven by exponential semiconductor cost-reduction curves (Moore's Law):",
        "-> Digital sensors will reach consumer price parity and photographic quality by the year 2000.",
        "-> Consumer film volume will experience catastrophic, irreversible displacement between 2000 and 2010.",
        "",
        "3. THE CANNIBALIZATION DILEMMA (PROFIT MARGIN CRISIS)",
        "Eastman Kodak currently enjoys ~70% to 80% gross operating margins on conventional film and paper.",
        "Electronic hardware produces margins below 25%, with zero recurring chemical revenue.",
        "Developing consumer digital cameras will cannibalize our primary profit engine.",
        "",
        "4. CONCLUSION & STRATEGIC RECOMMENDATION",
        "Eastman Kodak possesses a 10 to 15-year window of unassailable technical leadership.",
        "We must aggressively pivot capital into semiconductor fabrication, or face liquidation."
    ]
    
    qy = doc_y + 245
    for line in content:
        if line.startswith("-> Digital"):
            # Linha destacada com marca-texto amarelo neon
            hl = Image.new("RGBA", (1000, 34), (255, 235, 59, 130))
            img.paste(hl, (doc_x + 55, qy - 4), hl)
            draw.text((doc_x + 60, qy), line, fill=(10, 10, 10), font=get_font(18, bold=True, serif=True))
        elif line.startswith("-> Consumer film volume"):
            hl = Image.new("RGBA", (1000, 34), (255, 235, 59, 130))
            img.paste(hl, (doc_x + 55, qy - 4), hl)
            draw.text((doc_x + 60, qy), line, fill=(180, 10, 10), font=get_font(18, bold=True, serif=True))
        elif line.startswith("1.") or line.startswith("2.") or line.startswith("3.") or line.startswith("4."):
            draw.text((doc_x + 60, qy), line, fill=(20, 20, 20), font=get_font(18, bold=True, serif=True))
        else:
            draw.text((doc_x + 60, qy), line, fill=(50, 45, 40), font=get_font(16, bold=False, serif=True))
        qy += 29
        
    # Carimbo TOP SECRET / CONFIDENTIAL
    stamp = Image.new("RGBA", (440, 120), (0, 0, 0, 0))
    st_draw = ImageDraw.Draw(stamp)
    st_draw.rectangle([5, 5, 435, 115], outline=(200, 20, 20, 230), width=5)
    st_draw.text((220, 40), "CLASSIFIED CONFIDENTIAL", fill=(200, 20, 20, 240), font=get_font(24, bold=True), anchor="mm")
    st_draw.text((220, 80), "EXECUTIVE COMMITTEE ONLY · 1981", fill=(200, 20, 20, 240), font=get_font(15, bold=True), anchor="mm")
    stamp = stamp.rotate(6, expand=True)
    img.paste(stamp, (doc_x + doc_w - 480, doc_y + 140), stamp)
    
    draw_corner_brackets(draw, 35, 35, WIDTH - 35, HEIGHT - 35, arm_len=50, color=COLOR_KODAK_YELLOW)
    out_path = BRUTO_DIR / "relatorio_larry_matteson_1981.jpg"
    img.save(out_path, quality=95)
    print(f"✓ Relatório Larry Matteson 1981 gerado: {out_path.name}")

def gerar_peticao_falencia_chapter11_2012():
    """Gera o documento de petição de falência judicial da Eastman Kodak (Capítulo 11 em NY, 2012)."""
    img = Image.new("RGB", (WIDTH, HEIGHT), (12, 14, 20))
    draw = ImageDraw.Draw(img)
    
    doc_w = 1100
    doc_h = 920
    doc_x = (WIDTH - doc_w) // 2
    doc_y = (HEIGHT - doc_h) // 2
    
    # Sombra
    shadow = Image.new("RGBA", (doc_w + 40, doc_h + 40), (0, 0, 0, 0))
    s_draw = ImageDraw.Draw(shadow)
    s_draw.rectangle([20, 20, doc_w + 20, doc_h + 20], fill=(0, 0, 0, 210))
    shadow = shadow.filter(ImageFilter.GaussianBlur(16))
    img.paste(shadow, (doc_x - 20, doc_y - 20), shadow)
    
    # Papel judicial branco/cinza
    draw.rectangle([doc_x, doc_y, doc_x + doc_w, doc_y + doc_h], fill=(248, 248, 250), outline=(80, 80, 90), width=3)
    
    font_court = get_font(24, bold=True, serif=True)
    font_bold = get_font(20, bold=True, serif=True)
    font_norm = get_font(17, bold=False, serif=True)
    
    # Cabeçalho da Corte Federal
    draw.text((doc_x + doc_w // 2, doc_y + 50), "UNITED STATES BANKRUPTCY COURT", fill=(20, 20, 30), font=font_court, anchor="mm")
    draw.text((doc_x + doc_w // 2, doc_y + 85), "SOUTHERN DISTRICT OF NEW YORK", fill=(20, 20, 30), font=font_court, anchor="mm")
    draw.line([(doc_x + 80, doc_y + 115), (doc_x + doc_w - 80, doc_y + 115)], fill=(120, 120, 130), width=2)
    
    # Caixas da petição judicial
    draw.rectangle([doc_x + 80, doc_y + 140, doc_x + 600, doc_y + 260], fill=(255, 255, 255), outline=(100, 100, 110), width=2)
    draw.text((doc_x + 95, doc_y + 155), "In re:", fill=(20, 20, 20), font=font_norm)
    draw.text((doc_x + 95, doc_y + 185), "EASTMAN KODAK COMPANY, et al.,", fill=(180, 20, 20), font=font_bold)
    draw.text((doc_x + 95, doc_y + 225), "Debtors. Tax ID No. 16-0417150", fill=(50, 50, 50), font=font_norm)
    
    draw.rectangle([doc_x + 620, doc_y + 140, doc_x + doc_w - 80, doc_y + 260], fill=(255, 255, 255), outline=(100, 100, 110), width=2)
    draw.text((doc_x + 635, doc_y + 160), "Chapter 11", fill=(20, 20, 20), font=font_bold)
    draw.text((doc_x + 635, doc_y + 195), "Case No. 12-10202 (ALG)", fill=(180, 20, 20), font=font_bold)
    draw.text((doc_x + 635, doc_y + 225), "(Jointly Administered)", fill=(60, 60, 60), font=font_norm)
    
    # Título oficial da petição
    draw.text((doc_x + doc_w // 2, doc_y + 300), "VOLUNTARY PETITION FOR RELIEF UNDER CHAPTER 11", fill=(10, 10, 10), font=get_font(26, bold=True, serif=True), anchor="mm")
    draw.line([(doc_x + 80, doc_y + 325), (doc_x + doc_w - 80, doc_y + 325)], fill=(120, 120, 130), width=1)
    
    petition_text = [
        "1. Debtor Eastman Kodak Company hereby files this voluntary petition under Chapter 11",
        "   of title 11 of the United States Code in the United States Bankruptcy Court for the Southern District of New York.",
        "",
        "2. ESTIMATED FINANCIAL LIABILITIES & ASSETS (SCHEDULE A/B):",
        "   -> Estimated Total Assets: $5.1 Billion (primarily obsolete patents & closed manufacturing plants)",
        "   -> Estimated Total Liabilities: $6.75 Billion (pension shortfall, secured credit debt, note obligations)",
        "   -> Funds will be available for distribution to unsecured creditors: NO.",
        "",
        "3. OPERATIONAL DOWNTURN STATEMENT:",
        "   The Debtors' core photographic film and chemical revenue has suffered catastrophic decline",
        "   exceeding 90% over the trailing decade, rendering manufacturing overhead and legacy pension obligations",
        "   unsustainable under existing liquidity reserves."
    ]
    
    qy = doc_y + 355
    for line in petition_text:
        if "Liabilities: $6.75 Billion" in line:
            hl = Image.new("RGBA", (950, 32), (255, 100, 100, 110))
            img.paste(hl, (doc_x + 75, qy - 4), hl)
            draw.text((doc_x + 80, qy), line, fill=(160, 10, 10), font=font_bold)
        elif line.startswith("1.") or line.startswith("2.") or line.startswith("3."):
            draw.text((doc_x + 80, qy), line, fill=(20, 20, 20), font=font_bold)
        else:
            draw.text((doc_x + 80, qy), line, fill=(50, 50, 50), font=font_norm)
        qy += 30
        
    # Carimbo judicial da Corte Federal de Nova York
    stamp = Image.new("RGBA", (380, 130), (0, 0, 0, 0))
    st_draw = ImageDraw.Draw(stamp)
    st_draw.rectangle([5, 5, 375, 125], outline=(180, 20, 20, 230), width=4)
    st_draw.text((190, 35), "FILED", fill=(180, 20, 20, 240), font=get_font(28, bold=True), anchor="mm")
    st_draw.text((190, 70), "U.S. BANKRUPTCY COURT S.D.N.Y.", fill=(180, 20, 20, 230), font=get_font(15, bold=True), anchor="mm")
    st_draw.text((190, 100), "JANUARY 19, 2012 · 08:32 AM", fill=(180, 20, 20, 230), font=get_font(15, bold=True), anchor="mm")
    stamp = stamp.rotate(-5, expand=True)
    img.paste(stamp, (doc_x + doc_w - 420, doc_y + 680), stamp)
    
    draw_corner_brackets(draw, 35, 35, WIDTH - 35, HEIGHT - 35, arm_len=50, color=COLOR_KODAK_RED)
    out_path = BRUTO_DIR / "peticao_falencia_chapter11_2012.jpg"
    img.save(out_path, quality=95)
    print(f"✓ Petição de Falência 2012 gerada: {out_path.name}")

def gerar_grafico_acoes_kodak_1997_2012():
    """Gera o gráfico analítico de valor de mercado da Kodak: de US$ 90 em 1997 para centavos em 2012."""
    img = Image.new("RGB", (WIDTH, HEIGHT), (8, 12, 18))
    draw = ImageDraw.Draw(img)
    
    # Grade de fundo de telemetria
    for gx in range(120, WIDTH - 120, 80):
        draw.line([(gx, 140), (gx, HEIGHT - 140)], fill=(20, 30, 45), width=1)
    for gy in range(140, HEIGHT - 140, 60):
        draw.line([(120, gy), (WIDTH - 120, gy)], fill=(20, 30, 45), width=1)
        
    draw_corner_brackets(draw, 50, 50, WIDTH - 50, HEIGHT - 50, arm_len=45, color=COLOR_KODAK_YELLOW)
    
    # Cabeçalho do gráfico
    draw.text((120, 80), "MERCADO DE CAPITAIS · BOLSA DE NOVA YORK (NYSE: EK)", fill=COLOR_KODAK_YELLOW, font=get_font(18, bold=True))
    draw.text((120, 110), "HISTÓRICO DA COTAÇÃO DE MERCADO (1995 — 2012)", fill=COLOR_WHITE, font=get_font(32, bold=True, serif=True))
    
    # Eixos do gráfico
    origin_x = 200
    origin_y = HEIGHT - 200
    end_x = WIDTH - 200
    top_y = 220
    
    draw.line([(origin_x, origin_y), (end_x, origin_y)], fill=COLOR_WHITE, width=3)
    draw.line([(origin_x, origin_y), (origin_x, top_y)], fill=COLOR_WHITE, width=3)
    
    # Rótulos do Eixo Y (Preço da ação)
    prices = [("$0", origin_y), ("$25", origin_y - 140), ("$50", origin_y - 280), ("$75", origin_y - 420), ("$100", origin_y - 560)]
    for plabel, py in prices:
        draw.text((origin_x - 30, py), plabel, fill=COLOR_GRAY, font=get_font(16, bold=True), anchor="rm")
        draw.line([(origin_x - 10, py), (origin_x, py)], fill=COLOR_GRAY, width=2)
        
    # Pontos da curva histórica da Kodak
    # (Ano, Preço)
    points_data = [
        (1995, 58),
        (1996, 75),
        (1997, 92),  # Pico histórico de US$ 90+
        (1998, 82),
        (1999, 78),
        (2000, 65),
        (2002, 35),
        (2004, 28),
        (2006, 22),
        (2007, 25),  # Lançamento iPhone
        (2008, 12),
        (2010, 4),
        (2011, 1.10),
        (2012, 0.36)  # Falência
    ]
    
    chart_pts = []
    for yr, val in points_data:
        px = origin_x + int((yr - 1995) / (2012 - 1995) * (end_x - origin_x))
        py = origin_y - int((val / 100) * 560)
        chart_pts.append((px, py, yr, val))
        
    # Desenha a linha da curva (Amarelo no topo, ficando vermelho no colapso)
    for i in range(len(chart_pts) - 1):
        x1, y1, yr1, _ = chart_pts[i]
        x2, y2, yr2, _ = chart_pts[i+1]
        line_color = COLOR_KODAK_YELLOW if yr1 < 2004 else (COLOR_AMBER if yr1 < 2008 else COLOR_CARMINE)
        draw.line([(x1, y1), (x2, y2)], fill=line_color, width=5)
        
    # Destaque nos pontos principais
    for px, py, yr, val in chart_pts:
        draw.ellipse([px - 6, py - 6, px + 6, py + 6], fill=COLOR_WHITE, outline=COLOR_DARK_BG, width=2)
        if yr in [1995, 1997, 2000, 2007, 2012]:
            draw.text((px, origin_y + 25), str(yr), fill=COLOR_WHITE, font=get_font(16, bold=True), anchor="mm")
            
    # Tag de Pico Histórico (1997)
    peak_x, peak_y, _, _ = chart_pts[2]
    draw.rectangle([peak_x - 140, peak_y - 75, peak_x + 140, peak_y - 15], fill=(20, 25, 35, 230), outline=COLOR_KODAK_YELLOW, width=2)
    draw.text((peak_x, peak_y - 55), "PICO HISTÓRICO: US$ 92,00", fill=COLOR_KODAK_YELLOW, font=get_font(16, bold=True), anchor="mm")
    draw.text((peak_x, peak_y - 32), "RECEITA RECORDE: US$ 16 BILHÕES", fill=COLOR_WHITE, font=get_font(13, bold=False), anchor="mm")
    draw.line([(peak_x, peak_y - 15), (peak_x, peak_y)], fill=COLOR_KODAK_YELLOW, width=2)
    
    # Tag de Lançamento iPhone (2007)
    iph_x, iph_y, _, _ = chart_pts[9]
    draw.rectangle([iph_x - 120, iph_y - 70, iph_x + 120, iph_y - 15], fill=(20, 25, 35, 230), outline=COLOR_AMBER, width=2)
    draw.text((iph_x, iph_y - 52), "LANÇAMENTO DO IPHONE (2007)", fill=COLOR_AMBER, font=get_font(14, bold=True), anchor="mm")
    draw.text((iph_x, iph_y - 32), "O FIM DAS CÂMERAS DIGITAIS", fill=COLOR_WHITE, font=get_font(12, bold=False), anchor="mm")
    draw.line([(iph_x, iph_y - 15), (iph_x, iph_y)], fill=COLOR_AMBER, width=2)
    
    # Tag de Falência (2012)
    crash_x, crash_y, _, _ = chart_pts[-1]
    draw.rectangle([crash_x - 220, crash_y - 80, crash_x + 40, crash_y - 20], fill=(45, 10, 15, 240), outline=COLOR_CARMINE, width=2)
    draw.text((crash_x - 90, crash_y - 60), "19/01/2012: FALÊNCIA (CAP. 11)", fill=COLOR_WHITE, font=get_font(16, bold=True), anchor="mm")
    draw.text((crash_x - 90, crash_y - 38), "AÇÕES A US$ 0,36 (-99.6%)", fill=COLOR_GOLD, font=get_font(14, bold=True), anchor="mm")
    draw.line([(crash_x - 90, crash_y - 20), (crash_x, crash_y)], fill=COLOR_CARMINE, width=2)
    
    out_path = BRUTO_DIR / "grafico_acoes_kodak_1997_2012.jpg"
    img.save(out_path, quality=95)
    print(f"✓ Gráfico Ações Kodak 1997-2012 gerado: {out_path.name}")

def gerar_grafico_colapso_filme():
    """Gera o infográfico do colapso de 90% das vendas de filmes químicos no mundo."""
    img = Image.new("RGB", (WIDTH, HEIGHT), (12, 10, 14))
    draw = ImageDraw.Draw(img)
    
    draw_corner_brackets(draw, 50, 50, WIDTH - 50, HEIGHT - 50, arm_len=45, color=COLOR_KODAK_RED)
    
    # Cabeçalho
    draw.text((120, 80), "EVAPORAÇÃO DE MERCADO · INDÚSTRIA FOTOGRÁFICA MUNDIAL", fill=COLOR_AMBER, font=get_font(18, bold=True))
    draw.text((120, 110), "VOLUME GLOBAL DE ROLOS DE FILME VENDIDOS (1999 — 2010)", fill=COLOR_WHITE, font=get_font(32, bold=True, serif=True))
    
    # Barras comparativas 1999 vs 2010
    # 1999: 800 Milhões de rolos (Barra Amarela Kodak imponente)
    # 2010: 80 Milhões de rolos (Barra Vermelha minúscula)
    
    bx1 = 380
    by1_base = HEIGHT - 220
    bw = 360
    bh1 = 540
    
    # Barra 1999
    draw.rectangle([bx1, by1_base - bh1, bx1 + bw, by1_base], fill=COLOR_KODAK_YELLOW, outline=(255, 255, 255), width=3)
    draw.text((bx1 + bw // 2, by1_base - bh1 - 50), "ANO 1999 (APOGEU)", fill=COLOR_WHITE, font=get_font(24, bold=True), anchor="mm")
    draw.text((bx1 + bw // 2, by1_base - bh1 - 20), "800 MILHÕES DE ROLOS", fill=COLOR_GOLD, font=get_font(28, bold=True), anchor="mm")
    draw.text((bx1 + bw // 2, by1_base - bh1 // 2), "MONOPÓLIO QUÍMICO\nMARGENS DE 80%", fill=(20, 20, 20), font=get_font(22, bold=True), anchor="mm")
    
    # Barra 2010
    bx2 = 1180
    bh2 = 54  # 10% da altura da barra 1
    draw.rectangle([bx2, by1_base - bh2, bx2 + bw, by1_base], fill=COLOR_CARMINE, outline=(255, 255, 255), width=3)
    draw.text((bx2 + bw // 2, by1_base - bh2 - 80), "ANO 2010 (O COLAPSO)", fill=COLOR_WHITE, font=get_font(24, bold=True), anchor="mm")
    draw.text((bx2 + bw // 2, by1_base - bh2 - 45), "80 MILHÕES DE ROLOS", fill=COLOR_CARMINE, font=get_font(28, bold=True), anchor="mm")
    draw.text((bx2 + bw // 2, by1_base - bh2 - 15), "QUEDA VERTICAL DE -90%", fill=COLOR_GOLD, font=get_font(20, bold=True), anchor="mm")
    
    # Seta de colapso entre as duas barras
    draw.line([(bx1 + bw + 40, by1_base - 300), (bx2 - 40, by1_base - 100)], fill=COLOR_CARMINE, width=6)
    draw.polygon([(bx2 - 30, by1_base - 90), (bx2 - 60, by1_base - 120), (bx2 - 40, by1_base - 70)], fill=COLOR_CARMINE)
    
    draw.text((WIDTH // 2, by1_base - 250), "O ABISMO DIGITAL", fill=COLOR_CARMINE, font=get_font(26, bold=True), anchor="mm")
    draw.text((WIDTH // 2, by1_base - 215), "O mercado evaporou em 10 anos", fill=COLOR_WHITE, font=get_font(18, bold=False), anchor="mm")
    
    out_path = BRUTO_DIR / "grafico_colapso_filme.jpg"
    img.save(out_path, quality=95)
    print(f"✓ Gráfico Colapso do Filme gerado: {out_path.name}")

def gerar_joy_marshall_primeira_foto_1975():
    """Gera a recriação fiel da primeira foto digital de 1975 na tela da TV (Joy Marshall, 0.01 MP)."""
    img = Image.new("RGB", (WIDTH, HEIGHT), (5, 8, 12))
    draw = ImageDraw.Draw(img)
    
    # Moldura de TV CRT retrô com cantos arredondados
    tv_w = 1200
    tv_h = 820
    tv_x = (WIDTH - tv_w) // 2
    tv_y = (HEIGHT - tv_h) // 2 - 20
    
    draw.rectangle([tv_x - 30, tv_y - 30, tv_x + tv_w + 30, tv_y + tv_h + 30], fill=(25, 25, 30), outline=(70, 70, 80), width=4)
    draw.rectangle([tv_x, tv_y, tv_x + tv_w, tv_y + tv_h], fill=(15, 20, 25), outline=(100, 120, 140), width=3)
    
    # Criar silhueta de retrato granulado 100x100 em tons de cinza
    matrix_size = 100
    portrait_matrix = Image.new("L", (matrix_size, matrix_size), 30)
    p_draw = ImageDraw.Draw(portrait_matrix)
    # Cabeça e cabelo
    p_draw.ellipse([25, 15, 75, 70], fill=160)
    p_draw.ellipse([30, 20, 70, 65], fill=210)
    # Cabelo escuro anos 70
    p_draw.arc([22, 10, 78, 60], 170, 10, fill=40, width=12)
    # Olhos e boca
    p_draw.rectangle([38, 38, 44, 42], fill=30)
    p_draw.rectangle([56, 38, 62, 42], fill=30)
    p_draw.line([(45, 54), (55, 54)], fill=40, width=2)
    # Ombros
    p_draw.polygon([(10, 100), (30, 70), (70, 70), (90, 100)], fill=120)
    
    # Ruído de fita analógica e ampliação pixelada
    portrait_matrix = portrait_matrix.filter(ImageFilter.GaussianBlur(1))
    portrait_scaled = portrait_matrix.resize((tv_h - 120, tv_h - 120), Image.Resampling.NEAREST)
    
    # Scanlines de TV
    sl_overlay = Image.new("RGBA", portrait_scaled.size, (0, 0, 0, 0))
    sl_draw = ImageDraw.Draw(sl_overlay)
    for y in range(0, portrait_scaled.height, 4):
        sl_draw.line([(0, y), (portrait_scaled.width, y)], fill=(0, 0, 0, 90), width=1)
    portrait_scaled = portrait_scaled.convert("RGBA")
    portrait_scaled.paste(sl_overlay, (0, 0), sl_overlay)
    
    px_pos = (WIDTH - portrait_scaled.width) // 2
    img.paste(portrait_scaled.convert("RGB"), (px_pos, tv_y + 40))
    
    # Rótulos da tela CRT
    draw.text((WIDTH // 2, tv_y + tv_h - 45), "DEZEMBRO DE 1975 · PRIMEIRA IMAGEM DIGITAL CAPTURADA (JOY MARSHALL · 0.01 MEGAPIXEL)", fill=COLOR_GOLD, font=get_font(18, bold=True), anchor="mm")
    draw.text((tv_x + 50, tv_y + 45), "KODAK LABS · CCD PROTOTYPE DISPLAY", fill=COLOR_AMBER, font=get_font(16, bold=True))
    draw.text((tv_x + tv_w - 50, tv_y + 45), "PLAYBACK: 23 SECONDS", fill=COLOR_WHITE, font=get_font(16, bold=True), anchor="rt")
    
    draw_corner_brackets(draw, 35, 35, WIDTH - 35, HEIGHT - 35, arm_len=50, color=COLOR_KODAK_YELLOW)
    out_path = BRUTO_DIR / "joy_marshall_primeira_foto_1975.jpg"
    img.save(out_path, quality=95)
    print(f"✓ Foto histórica Joy Marshall 1975 gerada: {out_path.name}")

def gerar_dossie_encerrado_kodak():
    """Gera a pasta forense lacrada com o selo do Códice Corporativo e carimbo confidencial."""
    img = Image.new("RGB", (WIDTH, HEIGHT), (14, 10, 8))
    draw = ImageDraw.Draw(img)
    
    # Pasta de couro/cartão pardo no centro
    fold_w = 1200
    fold_h = 840
    fx = (WIDTH - fold_w) // 2
    fy = (HEIGHT - fold_h) // 2
    
    draw.rectangle([fx, fy, fx + fold_w, fy + fold_h], fill=(42, 28, 20), outline=(100, 70, 45), width=4)
    
    # Textura e vincos da pasta
    draw.line([(fx + 80, fy), (fx + 80, fy + fold_h)], fill=(25, 18, 12), width=3)
    draw.line([(fx + fold_w - 80, fy), (fx + fold_w - 80, fy + fold_h)], fill=(25, 18, 12), width=3)
    
    # Logo oficial no topo (Zona 1: y = 65..185)
    logo_path = BASE_DIR / "assets" / "logo" / "logo_oficial.png"
    if logo_path.exists():
        logo = Image.open(logo_path).convert("RGBA").resize((120, 120), Image.Resampling.LANCZOS)
        img.paste(logo, ((WIDTH - 120) // 2, fy + 45), logo)
        
    # Cabeçalho da pasta
    draw.text((WIDTH // 2, fy + 195), "CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL", fill=COLOR_AMBER, font=get_font(20, bold=True), anchor="mm")
    draw.text((WIDTH // 2, fy + 235), "REGISTRO FORENSE Nº 09 · EASTMAN KODAK COMPANY", fill=COLOR_WHITE, font=get_font(26, bold=True, serif=True), anchor="mm")
    draw.line([(fx + 120, fy + 265), (fx + fold_w - 120, fy + 265)], fill=(120, 85, 55), width=2)
    
    # Carimbo DOSSIÊ ENCERRADO em vermelho sangue
    stamp = Image.new("RGBA", (700, 150), (0, 0, 0, 0))
    st_draw = ImageDraw.Draw(stamp)
    st_draw.rectangle([6, 6, 694, 144], outline=(200, 20, 20, 240), width=6)
    st_draw.text((350, 45), "DOSSIÊ ENCERRADO", fill=(200, 20, 20, 250), font=get_font(38, bold=True), anchor="mm")
    st_draw.text((350, 95), "CASO KODAK (1975 — 2012) · LIÇÃO SUPREMA REGISTRADA", fill=(200, 20, 20, 240), font=get_font(18, bold=True), anchor="mm")
    stamp = stamp.rotate(-4, expand=True)
    img.paste(stamp, ((WIDTH - stamp.width) // 2, fy + 320), stamp)
    
    # O Veredito Editorial
    verdict_lines = [
        "VEREDITO EDITORIAL DO CONSELHO:",
        "\"O maior perigo no capitalismo moderno não é errar ao inovar.",
        "É inventar o futuro com pioneirismo absoluto e ter medo de executá-lo.",
        "A empresa que se recusa a canibalizar seus próprios lucros de hoje",
        "será impiedosamente devorada pela concorrência amanhã.\""
    ]
    vy = fy + 520
    for i, line in enumerate(verdict_lines):
        color = COLOR_GOLD if i == 0 else COLOR_WHITE
        font = get_font(20, bold=True) if i == 0 else get_font(22, bold=False, serif=True)
        draw.text((WIDTH // 2, vy + i * 36), line, fill=color, font=font, anchor="mm")
        
    draw_corner_brackets(draw, 35, 35, WIDTH - 35, HEIGHT - 35, arm_len=50, color=COLOR_KODAK_YELLOW)
    out_path = BRUTO_DIR / "dossie_encerrado_kodak.jpg"
    img.save(out_path, quality=95)
    print(f"✓ Dossiê Encerrado Kodak gerado: {out_path.name}")

def gerar_tela_final_cta_kodak():
    """Gera a Tela Final interativa (c5_f.jpg) com a tríade de engajamento e recomendações."""
    # Fundo oficial da identidade do canal
    banner_path = BASE_DIR / "assets" / "identidade" / "00 - Banner Oficial 2560x1440 - Paleta Vermelho Carimbo.jpg"
    if banner_path.exists():
        bg = Image.open(banner_path).convert("RGB")
        bg = ImageOps.fit(bg, (WIDTH, HEIGHT), centering=(0.5, 0.5))
        dimmer = Image.new("RGBA", (WIDTH, HEIGHT), (8, 12, 18, 165))
        bg.paste(dimmer, (0, 0), dimmer)
        img = bg
    else:
        img = Image.new("RGB", (WIDTH, HEIGHT), (10, 14, 22))
        
    draw = ImageDraw.Draw(img)
    draw_corner_brackets(draw, 35, 35, WIDTH - 35, HEIGHT - 35, arm_len=50, color=COLOR_GOLD)
    
    # Logo Oficial Circular (y = 55..155)
    logo_path = BASE_DIR / "assets" / "logo" / "logo_oficial.png"
    if logo_path.exists():
        logo = Image.open(logo_path).convert("RGBA").resize((100, 100), Image.Resampling.LANCZOS)
        img.paste(logo, ((WIDTH - 100) // 2, 55), logo)
        
    # Cabeçalho
    draw.text((WIDTH // 2, 185), "CÓDICE CORPORATIVO · DOSSIÊS DO PODER", fill=COLOR_AMBER, font=get_font(18, bold=True), anchor="mm")
    draw.text((WIDTH // 2, 225), "GOSTOU DESTE DOSSIÊ? FAÇA PARTE DO NOSSO CONSELHO", fill=COLOR_WHITE, font=get_font(28, bold=True, serif=True), anchor="mm")
    
    # Tríade de Botões Visuais em Destaque
    buttons = [
        (320, 280, 360, 56, "👍 DEIXE O SEU LIKE", COLOR_CARMINE),
        (780, 280, 360, 56, "💬 COMENTE O QUE ACHOU", COLOR_GOLD),
        (1240, 280, 360, 56, "🔔 INSCREVA-SE NO CANAL", COLOR_CARMINE)
    ]
    for bx, by, bw, bh, btext, bcol in buttons:
        draw.rectangle([bx, by, bx + bw, by + bh], fill=(15, 20, 30, 240), outline=bcol, width=3)
        draw.text((bx + bw // 2, by + bh // 2), btext, fill=COLOR_WHITE if bcol == COLOR_CARMINE else COLOR_GOLD, font=get_font(18, bold=True), anchor="mm")
        
    # Zona de Recomendações de Vídeos (2 Molduras 16:9 para End Screen do YouTube)
    card_w = 560
    card_h = 315
    cy = 400
    
    # Card 1: Ep 08 Sony vs Nintendo
    cx1 = 340
    draw.rectangle([cx1, cy, cx1 + card_w, cy + card_h], fill=(12, 18, 28, 230), outline=COLOR_GOLD, width=3)
    draw_corner_brackets(draw, cx1 + 10, cy + 10, cx1 + card_w - 10, cy + card_h - 10, arm_len=25, color=COLOR_CARMINE)
    draw.text((cx1 + card_w // 2, cy + 50), "RECOMENDAÇÃO 01 · EPISÓDIO 08", fill=COLOR_GOLD, font=get_font(16, bold=True), anchor="mm")
    draw.text((cx1 + card_w // 2, cy + 120), "A TRAIÇÃO DE 1991", fill=COLOR_WHITE, font=get_font(26, bold=True, serif=True), anchor="mm")
    draw.text((cx1 + card_w // 2, cy + 165), "Como a Nintendo Criou o PlayStation", fill=COLOR_AMBER, font=get_font(18, bold=True), anchor="mm")
    draw.rectangle([cx1 + 120, cy + 225, cx1 + card_w - 120, cy + 270], fill=COLOR_CARMINE)
    draw.text((cx1 + card_w // 2, cy + 248), "ASSISTIR AGORA ▶", fill=COLOR_WHITE, font=get_font(16, bold=True), anchor="mm")
    
    # Card 2: Ep 02 Ferrari vs Lamborghini
    cx2 = 1020
    draw.rectangle([cx2, cy, cx2 + card_w, cy + card_h], fill=(12, 18, 28, 230), outline=COLOR_GOLD, width=3)
    draw_corner_brackets(draw, cx2 + 10, cy + 10, cx2 + card_w - 10, cy + card_h - 10, arm_len=25, color=COLOR_CARMINE)
    draw.text((cx2 + card_w // 2, cy + 50), "RECOMENDAÇÃO 02 · EPISÓDIO 02", fill=COLOR_GOLD, font=get_font(16, bold=True), anchor="mm")
    draw.text((cx2 + card_w // 2, cy + 120), "A GUERRA DO CAVALO E DO TOURO", fill=COLOR_WHITE, font=get_font(24, bold=True, serif=True), anchor="mm")
    draw.text((cx2 + card_w // 2, cy + 165), "O Insulto que Fez Nascer a Lamborghini", fill=COLOR_AMBER, font=get_font(18, bold=True), anchor="mm")
    draw.rectangle([cx2 + 120, cy + 225, cx2 + card_w - 120, cy + 270], fill=COLOR_CARMINE)
    draw.text((cx2 + card_w // 2, cy + 248), "ASSISTIR AGORA ▶", fill=COLOR_WHITE, font=get_font(16, bold=True), anchor="mm")
    
    # Rodapé institucional
    draw.text((WIDTH // 2, HEIGHT - 85), "INVESTIGAÇÕES SEMANAIS DE PODER, DINHEIRO E ESTRATÉGIA CORPORATIVA", fill=COLOR_GRAY, font=get_font(16, bold=False), anchor="mm")
    draw.text((WIDTH // 2, HEIGHT - 55), "CÓDICE CORPORATIVO · TODOS OS DIREITOS RESERVADOS", fill=COLOR_AMBER, font=get_font(14, bold=True), anchor="mm")
    
    out_path = BRUTO_DIR / "tela_final_cta_kodak.jpg"
    img.save(out_path, quality=95)
    print(f"✓ Tela Final CTA Kodak gerada: {out_path.name}")

if __name__ == "__main__":
    print("=======================================================")
    print("🏛️ GERANDO DOCUMENTOS FORENSES E GRÁFICOS (EPISÓDIO 09)")
    print("=======================================================")
    gerar_patente_us_4131919()
    gerar_relatorio_larry_matteson_1981()
    gerar_peticao_falencia_chapter11_2012()
    gerar_grafico_acoes_kodak_1997_2012()
    gerar_grafico_colapso_filme()
    gerar_joy_marshall_primeira_foto_1975()
    gerar_dossie_encerrado_kodak()
    gerar_tela_final_cta_kodak()
    print("\n✓ Todos os documentos forenses e gráficos foram gerados com sucesso!")
