"""
Gerador de Recortes Realistas de Jornal para c3_b (Episódio 07: EA vs Take-Two)
Cria uma composição fotorrealista de mesa investigativa forense com recortes autênticos
de jornais de época (The Wall Street Journal, Financial Times, Bloomberg Wire)
noticiando a oferta hostil de US$ 2 bilhões da Electronic Arts antes do lançamento de GTA IV.
"""

from pathlib import Path
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep07"
IMG_DIR = EP_DIR / "imagens"
BRUTO_DIR = EP_DIR / "acervo_bruto"

IMG_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1920
HEIGHT = 1080

COLOR_GOLD = (255, 234, 0)
COLOR_CARMINE = (220, 38, 38)
COLOR_AMBER = (252, 165, 165)
COLOR_WHITE = (255, 255, 255)
COLOR_GRAY = (148, 163, 184)

def get_font(font_name, size, bold=False):
    fonts_map = {
        "times": r"C:\Windows\Fonts\timesbd.ttf" if bold else r"C:\Windows\Fonts\times.ttf",
        "georgia": r"C:\Windows\Fonts\georgiab.ttf" if bold else r"C:\Windows\Fonts\georgia.ttf",
        "arial": r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
        "impact": r"C:\Windows\Fonts\impact.ttf",
    }
    path = fonts_map.get(font_name, fonts_map["times"])
    if Path(path).exists():
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            pass
    return ImageFont.load_default()

def draw_corner_brackets(draw, x1, y1, x2, y2, arm_len=45, thickness=3, color=COLOR_GOLD):
    draw.line([(x1, y1), (x1 + arm_len, y1)], fill=color, width=thickness)
    draw.line([(x1, y1), (x1, y1 + arm_len)], fill=color, width=thickness)
    draw.line([(x2, y1), (x2 - arm_len, y1)], fill=color, width=thickness)
    draw.line([(x2, y1), (x2 - arm_len, y1 + arm_len)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1 + arm_len, y2)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1, y2 - arm_len)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2 - arm_len, y2)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2, y2 - arm_len)], fill=color, width=thickness)

def create_investigation_desk_background():
    """Gera fundo escuro com vinheta dramática simulando mesa tática de mogno/madeira."""
    bg = Image.new("RGB", (WIDTH, HEIGHT), (12, 14, 20))
    draw = ImageDraw.Draw(bg)
    
    # Spotlight central suave
    cx, cy = WIDTH // 2, HEIGHT // 2 - 40
    for r in range(950, 0, -35):
        intensity = int(32 * (1 - r / 950))
        draw.ellipse([cx - r * 1.5, cy - r, cx + r * 1.5, cy + r], fill=(12 + intensity, 14 + intensity, 20 + intensity))
        
    bg = bg.filter(ImageFilter.GaussianBlur(radius=35))
    return bg

def make_tape(width, height, angle=0):
    tape = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(tape)
    draw.rectangle([0, 0, width, height], fill=(245, 238, 205, 140))
    for x in range(0, width, 4):
        draw.line([(x, 0), (x + 2, 2)], fill=(230, 220, 180, 180), width=1)
        draw.line([(x, height - 2), (x + 2, height)], fill=(230, 220, 180, 180), width=1)
    if angle != 0:
        tape = tape.rotate(angle, resample=Image.Resampling.BICUBIC, expand=True)
    return tape

def make_push_pin():
    pin = Image.new("RGBA", (40, 40), (0, 0, 0, 0))
    draw = ImageDraw.Draw(pin)
    draw.ellipse([8, 8, 32, 32], fill=(190, 24, 24, 255))
    draw.ellipse([12, 10, 22, 18], fill=(255, 120, 120, 220))
    draw.ellipse([14, 12, 18, 15], fill=(255, 255, 255, 240))
    draw.ellipse([8, 8, 32, 32], outline=(100, 10, 10, 255), width=2)
    return pin

def create_wsj_clipping():
    """Recorte de jornal The Wall Street Journal (Fevereiro de 2008)."""
    w, h = 760, 560
    paper = Image.new("RGBA", (w, h), (246, 243, 234, 255))
    draw = ImageDraw.Draw(paper)
    
    # Cabeçalho do WSJ
    f_header = get_font("times", 38, bold=True)
    f_meta = get_font("times", 13, bold=False)
    f_head = get_font("times", 24, bold=True)
    f_sub = get_font("times", 15, bold=False)
    f_body = get_font("times", 13, bold=False)
    
    draw.line([(25, 20), (w - 25, 20)], fill=(30, 30, 30), width=2)
    draw.text((w // 2, 45), "THE WALL STREET JOURNAL.", font=f_header, fill=(20, 20, 20), anchor="mm")
    draw.line([(25, 68), (w - 25, 68)], fill=(30, 30, 30), width=1)
    draw.text((30, 75), "VOL. CCLI NO. 46 · MONDAY, FEBRUARY 25, 2008", font=f_meta, fill=(60, 60, 60))
    draw.text((w - 30, 75), "TWO DOLLARS", font=f_meta, fill=(60, 60, 60), anchor="ra")
    draw.line([(25, 95), (w - 25, 95)], fill=(30, 30, 30), width=2)
    
    # Manchete Principal
    headline_1 = "EA LAUNCHES $2.0B HOSTILE TAKEOVER"
    headline_2 = "FOR TAKE-TWO BEFORE GTA IV DEBUT"
    draw.text((30, 110), headline_1, font=f_head, fill=(10, 10, 10))
    draw.text((30, 140), headline_2, font=f_head, fill=(10, 10, 10))
    
    # Subtítulo com marca-texto
    sub_text = "Electronic Arts Circumvents Board With $26 Tender Offer as Release Looms"
    
    # Marca-texto amarelo fluorescente
    hl = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    hl_draw = ImageDraw.Draw(hl)
    hl_draw.rectangle([28, 175, 690, 198], fill=(255, 235, 59, 115))
    paper = Image.alpha_composite(paper, hl)
    draw = ImageDraw.Draw(paper)
    
    draw.text((30, 178), sub_text, font=f_sub, fill=(20, 20, 20))
    draw.line([(25, 208), (w - 25, 208)], fill=(180, 180, 180), width=1)
    
    # Coluna de texto + Foto de Riccitiello
    ricci_path = BRUTO_DIR / "john_riccitiello_portrait.jpg"
    if ricci_path.exists():
        try:
            r_img = Image.open(ricci_path).convert("L")
            r_img = ImageOps.fit(r_img, (220, 250), centering=(0.5, 0.3))
            paper.paste(r_img, (30, 220))
            draw.rectangle([29, 219, 251, 471], outline=(50, 50, 50), width=1)
            draw.text((30, 480), "John Riccitiello (EA CEO)", font=f_meta, fill=(50, 50, 50))
        except Exception:
            pass
            
    # Texto da matéria em 2 colunas
    body_x = 270
    paragraphs = [
        "NEW YORK — Electronic Arts Inc. made a hostile $2 billion tender offer for rival game publisher Take-Two Interactive Software Inc., taking its bid directly to shareholders after the board rejected private approaches.",
        "EA CEO John Riccitiello stated the $26-a-share cash offer represents a compelling premium of 64% over the unaffected closing price.",
        "However, Wall Street analysts note the aggressive timing: Take-Two is scheduled to launch Grand Theft Auto IV on April 29, widely expected to be the biggest entertainment launch of the year.",
        "Take-Two Chairman Strauss Zelnick dismissed the bid as 'predatory and opportunistic,' designed to capture the immense commercial value of GTA IV at a discount."
    ]
    
    curr_y = 220
    for p in paragraphs:
        # Quebra simples de linha
        words = p.split()
        line = ""
        for word in words:
            test_line = f"{line} {word}".strip()
            bbox = draw.textbbox((0, 0), test_line, font=f_body)
            if bbox[2] - bbox[0] < 450:
                line = test_line
            else:
                draw.text((body_x, curr_y), line, font=f_body, fill=(40, 40, 40))
                curr_y += 18
                line = word
        if line:
            draw.text((body_x, curr_y), line, font=f_body, fill=(40, 40, 40))
            curr_y += 24
            
    # Sombra do recorte
    paper_shadow = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0))
    s_draw = ImageDraw.Draw(paper_shadow)
    s_draw.rectangle([10, 10, w + 10, h + 10], fill=(0, 0, 0, 120))
    paper_shadow = paper_shadow.filter(ImageFilter.GaussianBlur(10))
    paper_shadow.paste(paper, (0, 0), paper)
    return paper_shadow

def create_ft_clipping():
    """Recorte do Financial Times em papel salmão característico."""
    w, h = 640, 480
    # Papel salmão oficial do Financial Times
    paper = Image.new("RGBA", (w, h), (252, 231, 215, 255))
    draw = ImageDraw.Draw(paper)
    
    f_ft = get_font("georgia", 32, bold=True)
    f_meta = get_font("times", 12, bold=False)
    f_head = get_font("georgia", 22, bold=True)
    f_body = get_font("times", 13, bold=False)
    
    draw.line([(20, 15), (w - 20, 15)], fill=(120, 50, 40), width=2)
    draw.text((w // 2, 40), "FINANCIAL TIMES", font=f_ft, fill=(70, 20, 20), anchor="mm")
    draw.line([(20, 60), (w - 20, 60)], fill=(120, 50, 40), width=1)
    draw.text((25, 68), "WORLD BUSINESS NEWSPAPER · LONDON / NEW YORK", font=f_meta, fill=(100, 50, 40))
    draw.line([(20, 85), (w - 20, 85)], fill=(120, 50, 40), width=1)
    
    # Manchete FT
    draw.text((25, 100), "ZELNICK REJECTS TAKEOVER BID", font=f_head, fill=(30, 20, 20))
    draw.text((25, 128), "AS 'BLATANTLY OPPORTUNISTIC'", font=f_head, fill=(180, 20, 20))
    
    # Foto de Strauss Zelnick
    zelnick_path = BRUTO_DIR / "strauss_zelnick_portrait.jpg"
    if zelnick_path.exists():
        try:
            z_img = Image.open(zelnick_path).convert("L")
            z_img = ImageOps.fit(z_img, (180, 220), centering=(0.5, 0.2))
            paper.paste(z_img, (w - 205, 160))
            draw.rectangle([w - 206, 159, w - 24, 381], outline=(80, 40, 30), width=1)
            draw.text((w - 205, 390), "Strauss Zelnick (Take-Two)", font=f_meta, fill=(80, 40, 30))
        except Exception:
            pass
            
    # Matéria FT
    ft_text = [
        "Take-Two Interactive Chairman Strauss Zelnick took a defiant stance against Electronic Arts' hostile bid, stating:",
        "'EA's proposal is an attempt to acquire Take-Two at a discount before the launch of Grand Theft Auto IV. We will not allow our creative equity to be expropriated.'",
        "Rockstar Games founders Sam and Dan Houser are reported to be adamantly opposed to corporate assimilation by EA.",
        "Wall Street sources confirm major Take-Two institutional investors are standing firmly behind Zelnick's resistance."
    ]
    
    curr_y = 165
    for p in ft_text:
        words = p.split()
        line = ""
        for word in words:
            test_line = f"{line} {word}".strip()
            bbox = draw.textbbox((0, 0), test_line, font=f_body)
            if bbox[2] - bbox[0] < 390:
                line = test_line
            else:
                draw.text((25, curr_y), line, font=f_body, fill=(40, 30, 25))
                curr_y += 18
                line = word
        if line:
            draw.text((25, curr_y), line, font=f_body, fill=(40, 30, 25))
            curr_y += 24
            
    # Carimbo vermelho de evidência / dossiê
    stamp = Image.new("RGBA", (260, 80), (0, 0, 0, 0))
    s_draw = ImageDraw.Draw(stamp)
    s_draw.rectangle([5, 5, 255, 75], outline=(200, 20, 20, 210), width=4)
    s_draw.text((130, 28), "HOSTILE TAKEOVER BID", font=get_font("impact", 20), fill=(200, 20, 20, 220), anchor="mm")
    s_draw.text((130, 52), "INVESTIGATION FILE #07", font=get_font("arial", 13, bold=True), fill=(200, 20, 20, 220), anchor="mm")
    stamp = stamp.rotate(-8, resample=Image.Resampling.BICUBIC, expand=True)
    paper.paste(stamp, (280, 350), stamp)
    
    # Sombra
    paper_shadow = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0))
    s_draw = ImageDraw.Draw(paper_shadow)
    s_draw.rectangle([10, 10, w + 10, h + 10], fill=(0, 0, 0, 120))
    paper_shadow = paper_shadow.filter(ImageFilter.GaussianBlur(10))
    paper_shadow.paste(paper, (0, 0), paper)
    return paper_shadow

def create_bloomberg_wire():
    """Tira de teletipo da Bloomberg com alerta urgente."""
    w, h = 600, 160
    wire = Image.new("RGBA", (w, h), (20, 25, 35, 250))
    draw = ImageDraw.Draw(wire)
    draw.rectangle([0, 0, w - 1, h - 1], outline=(255, 234, 0), width=2)
    
    f_title = get_font("arial", 14, bold=True)
    f_body = get_font("times", 14, bold=False)
    
    draw.rectangle([0, 0, w, 28], fill=(255, 234, 0))
    draw.text((15, 6), "BLOOMBERG NEWS WIRE · BREAKING FINANCIAL FLASH", font=f_title, fill=(10, 10, 10))
    
    draw.text((15, 42), ">> ELECTRONIC ARTS EXTENDS HOSTILE TENDER OFFER TO APRIL 18", font=f_title, fill=(255, 255, 255))
    draw.text((15, 68), ">> TAKE-TWO BOARD UNANIMOUSLY URGES SHAREHOLDERS: DO NOT TENDER", font=f_title, fill=(239, 68, 68))
    draw.text((15, 96), ">> ANALYSTS WARN GTA IV SALES MAY SHATTER ALL HISTORIC BENCHMARKS", font=f_body, fill=(180, 200, 220))
    draw.text((15, 122), ">> REGULATORY SCRUTINY INTENSIFIES OVER INDUSTRY CONSOLIDATION", font=f_body, fill=(140, 160, 180))
    
    # Fita adesiva
    tape1 = make_tape(80, 24, angle=-5)
    wire.paste(tape1, (10, -10), tape1)
    tape2 = make_tape(80, 24, angle=6)
    wire.paste(tape2, (w - 90, -10), tape2)
    return wire

def generate_c3_b_mesa():
    print("Gerando mesa investigativa forense de recortes de jornal para c3_b...")
    canvas = create_investigation_desk_background()
    
    # WSJ Clipping à esquerda levemente rotacionado
    wsj = create_wsj_clipping().rotate(2, resample=Image.Resampling.BICUBIC, expand=True)
    canvas.paste(wsj, (60, 160), wsj)
    
    # Push pin no WSJ
    pin1 = make_push_pin()
    canvas.paste(pin1, (120, 180), pin1)
    
    # FT Clipping à direita sobreposto
    ft = create_ft_clipping().rotate(-3, resample=Image.Resampling.BICUBIC, expand=True)
    canvas.paste(ft, (980, 140), ft)
    
    pin2 = make_push_pin()
    canvas.paste(pin2, (1540, 160), pin2)
    
    # Bloomberg Wire na base central
    wire = create_bloomberg_wire()
    canvas.paste(wire, (580, 680), wire)
    
    # Cantoneiras táticas douradas do canal
    draw = ImageDraw.Draw(canvas)
    draw_corner_brackets(draw, 40, 40, WIDTH - 40, HEIGHT - 40, arm_len=60, thickness=3, color=COLOR_GOLD)
    
    # Selo / Badge Superior
    badge_w, badge_h = 440, 36
    bx = (WIDTH - badge_w) // 2
    draw.rectangle([bx, 45, bx + badge_w, 45 + badge_h], fill=(15, 20, 30, 230), outline=COLOR_GOLD, width=1)
    draw.text((WIDTH // 2, 63), "ACERVO DE IMPRENSA INVESTIGATIVA · FEVEREIRO / MARÇO DE 2008", font=get_font("arial", 12, bold=True), fill=COLOR_GOLD, anchor="mm")
    
    out_file = IMG_DIR / "c3_b.jpg"
    canvas.save(out_file, quality=95)
    print(f"Salvo com sucesso: {out_file.name} ({out_file.stat().st_size} bytes)")

if __name__ == "__main__":
    generate_c3_b_mesa()
