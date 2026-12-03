"""
Gerador de Recortes Realistas de Jornal para c5_d
Cria uma composição fotorrealista de mesa investigativa com recortes autênticos de jornais
(The Wall Street Journal, Financial Times, The Washington Post, Bloomberg Wire)
com texturas de papel de imprensa, fotos em meio-tom, marcações em caneta vermelha,
marca-texto amarelo fluorescente, fita adesiva e alfinetes 3D.
"""

from pathlib import Path
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep06"
IMG_DIR = EP_DIR / "imagens"
BRUTO_DIR = EP_DIR / "acervo_bruto"

WIDTH = 1920
HEIGHT = 1080

COLOR_NVIDIA_GREEN = (118, 185, 0)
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
    draw.line([(x2, y1), (x2, y1 + arm_len)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1 + arm_len, y2)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1, y2 - arm_len)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2 - arm_len, y2)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2, y2 - arm_len)], fill=color, width=thickness)

def create_investigation_desk_background():
    """Gera fundo escuro com vinheta dramática simulando mesa tática de investigação."""
    bg = Image.new("RGB", (WIDTH, HEIGHT), (14, 17, 24))
    draw = ImageDraw.Draw(bg)
    
    # Gradiente radial suave (spotlight central)
    cx, cy = WIDTH // 2, HEIGHT // 2 - 50
    for r in range(900, 0, -30):
        intensity = int(28 * (1 - r / 900))
        draw.ellipse([cx - r * 1.5, cy - r, cx + r * 1.5, cy + r], fill=(14 + intensity, 17 + intensity, 24 + intensity))
        
    bg = bg.filter(ImageFilter.GaussianBlur(radius=35))
    return bg

def make_tape(width, height, angle=0):
    """Gera um pedaço de fita adesiva amarelada semitransparente."""
    tape = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(tape)
    # Corpo da fita
    draw.rectangle([0, 0, width, height], fill=(245, 238, 205, 140))
    # Bordas serrilhadas ou irregulares
    for x in range(0, width, 4):
        draw.line([(x, 0), (x + 2, 2)], fill=(230, 220, 180, 180), width=1)
        draw.line([(x, height - 2), (x + 2, height)], fill=(230, 220, 180, 180), width=1)
    if angle != 0:
        tape = tape.rotate(angle, resample=Image.Resampling.BICUBIC, expand=True)
    return tape

def make_push_pin():
    """Gera um alfinete vermelho 3D com sombra."""
    pin = Image.new("RGBA", (40, 40), (0, 0, 0, 0))
    draw = ImageDraw.Draw(pin)
    # Cabeça do alfinete vermelho
    draw.ellipse([8, 8, 32, 32], fill=(190, 24, 24, 255))
    # Brilho 3D
    draw.ellipse([12, 10, 22, 18], fill=(255, 120, 120, 220))
    draw.ellipse([14, 12, 18, 15], fill=(255, 255, 255, 240))
    # Borda escura
    draw.ellipse([8, 8, 32, 32], outline=(100, 10, 10, 255), width=2)
    return pin

def create_wsj_clipping():
    """Gera o recorte do The Wall Street Journal com manchete bombástica e foto de Jensen."""
    w, h = 640, 780
    clip = Image.new("RGBA", (w, h), (247, 244, 235, 255))
    draw = ImageDraw.Draw(clip)
    
    # Borda do recorte
    draw.rectangle([0, 0, w - 1, h - 1], outline=(190, 185, 170, 255), width=1)
    
    # Cabeçalho do Jornal
    draw.text((w // 2, 35), "THE WALL STREET JOURNAL.", fill=(20, 20, 20), font=get_font("times", 38, bold=True), anchor="mm")
    draw.line([(30, 60), (w - 30, 60)], fill=(0, 0, 0), width=2)
    draw.text((35, 68), "VOL. CCLXXXVIII NO. 92", fill=(60, 60, 60), font=get_font("times", 11, bold=False))
    draw.text((w // 2, 68), "THURSDAY, NOVEMBER 12, 2026", fill=(40, 40, 40), font=get_font("times", 11, bold=True), anchor="mt")
    draw.text((w - 35, 68), "★ ★ ★ ★ $5.00", fill=(60, 60, 60), font=get_font("times", 11, bold=False), anchor="ra")
    draw.line([(30, 85), (w - 30, 85)], fill=(0, 0, 0), width=1)
    
    # Manchete Principal
    f_head = get_font("times", 24, bold=True)
    draw.text((30, 100), "NVIDIA FOUNDER JENSEN HUANG RESIGNS", fill=(10, 10, 10), font=f_head)
    draw.text((30, 132), "AMID ESCALATING FEDERAL CHINA PROBE", fill=(10, 10, 10), font=f_head)
    
    # Submanchete
    f_sub = get_font("times", 13, bold=True)
    draw.text((30, 175), "Stock Plunges $200 Billion; Board Appoints Colette Kress Interim Chief", fill=(50, 50, 50), font=f_sub)
    draw.line([(30, 198), (w - 30, 198)], fill=(150, 150, 150), width=1)
    
    # Foto PB de Jensen Huang
    p_jensen = BRUTO_DIR / "jensen_huang_close_face.jpg"
    if p_jensen.exists():
        im_j = Image.open(p_jensen).convert("L")
        im_j = ImageOps.exif_transpose(im_j)
        # Crop no rosto
        jw, jh = im_j.size
        im_j = im_j.crop((0, int(jh * 0.05), jw, int(jh * 0.7)))
        im_j = im_j.resize((240, 280), Image.Resampling.LANCZOS)
        # Efeito meio-tom / contraste de jornal
        im_j = ImageEnhance.Contrast(im_j).enhance(1.3)
        clip.paste(im_j, (30, 225))
        draw.rectangle([30, 225, 270, 505], outline=(40, 40, 40), width=1)
        draw.text((30, 512), "Jensen Huang leaving corporate headquarters.", fill=(70, 70, 70), font=get_font("times", 10, bold=False))
        
    # Texto em 2 colunas ao lado da foto e embaixo
    byline = "By DAVE MICHAELS and ASA FITCH\nSANTA CLARA, Calif. —"
    draw.text((285, 225), byline, fill=(20, 20, 20), font=get_font("times", 12, bold=True))
    
    body1 = (
        "Jensen Huang, who transformed Nvidia\n"
        "from a niche gaming chipmaker into the\n"
        "world's most valuable corporation, has\n"
        "abruptly resigned as chief executive.\n\n"
        "The departure follows explosive findings\n"
        "by the Department of Justice and FBI\n"
        "into undisclosed ties with Megaspeed,\n"
        "a Singapore transshipment conduit\n"
        "accused of diverting tens of thousands of\n"
        "advanced Blackwell and H100 computing\n"
        "systems to Chinese state laboratories.\n\n"
        "Shares of Nvidia tumbled 14.8% in\n"
        "after-hours trading, erasing over $200\n"
        "billion in market capitalization."
    )
    draw.multiline_text((285, 260), body1, fill=(30, 30, 30), font=get_font("times", 12, bold=False), spacing=3)
    
    # Colunas inferiores completas
    draw.line([(30, 535), (w - 30, 535)], fill=(180, 180, 180), width=1)
    col_bottom_1 = (
        "“This is the most consequential corporate governance failure\n"
        "in Silicon Valley history,” said a senior regulatory official.\n"
        "“When national security barriers are crossed, not even the\n"
        "most celebrated CEO can withstand the fallout.”"
    )
    col_bottom_2 = (
        "In a brief statement to employees, Huang expressed deep\n"
        "sorrow for personal indiscretions that compromised the\n"
        "company's standing. The board confirmed unanimous\n"
        "acceptance of his resignation effective immediately."
    )
    draw.multiline_text((30, 550), col_bottom_1, fill=(40, 40, 40), font=get_font("times", 12, bold=False), spacing=4)
    draw.multiline_text((330, 550), col_bottom_2, fill=(40, 40, 40), font=get_font("times", 12, bold=False), spacing=4)
    
    # Marcação de caneta vermelha sublinhando a manchete
    draw.line([(28, 160), (510, 160)], fill=(220, 38, 38, 220), width=4)
    
    return clip

def create_ft_clipping():
    """Gera o recorte do Financial Times (papel salmão característico)."""
    w, h = 560, 680
    clip = Image.new("RGBA", (w, h), (246, 230, 216, 255)) # Cor de papel salmão clássica do FT
    draw = ImageDraw.Draw(clip)
    draw.rectangle([0, 0, w - 1, h - 1], outline=(200, 180, 160, 255), width=1)
    
    # Cabeçalho FT
    draw.text((w // 2, 35), "FINANCIAL TIMES", fill=(20, 20, 20), font=get_font("times", 36, bold=True), anchor="mm")
    draw.text((w // 2, 60), "THE WORLD'S LEADING GLOBAL BUSINESS NEWSPAPER", fill=(80, 70, 60), font=get_font("arial", 9, bold=True), anchor="mm")
    draw.line([(25, 75), (w - 25, 75)], fill=(50, 40, 30), width=2)
    
    # Manchete Principal
    f_ft_h = get_font("times", 28, bold=True)
    draw.text((25, 90), "The $3 Trillion Fall: Silicon Valley", fill=(20, 20, 20), font=f_ft_h)
    draw.text((25, 125), "Emperor Toppled by Chinese Honeytrap", fill=(20, 20, 20), font=f_ft_h)
    
    # Destaque com MARCA-TEXTO AMARELO FLUORESCENTE
    highlight = Image.new("RGBA", (520, 34), (255, 255, 0, 120))
    clip.paste(highlight, (25, 125), highlight)
    draw.text((25, 125), "Emperor Toppled by Chinese Honeytrap", fill=(20, 20, 20), font=f_ft_h)
    
    draw.line([(25, 175), (w - 25, 175)], fill=(160, 140, 120), width=1)
    
    # Byline
    draw.text((25, 190), "ANALYSIS / CHIPS & GEOPOLITICS · BY GILLIAN TETT IN NEW YORK", fill=(60, 50, 40), font=get_font("arial", 11, bold=True))
    
    body = (
        "How did the undisputed king of artificial intelligence—a man\n"
        "who dictated the pace of human technological evolution—lose\n"
        "his crown overnight?\n\n"
        "The unraveling of Jensen Huang is not merely a tale of executive\n"
        "hubris; it is a masterclass in modern espionage. Intelligence\n"
        "operatives from Beijing's Ministry of State Security did not breach\n"
        "Nvidia's silicon through quantum decryption. They infiltrated the\n"
        "empire through the oldest vulnerability known to civilization:\n"
        "human intimacy and calculated manipulation.\n\n"
        "By channeling advanced Blackwell architectures through Megaspeed\n"
        "in Singapore, Alice Huang engineered an illicit technological artery\n"
        "that Washington's embargo was designed to prevent.\n\n"
        "As trading opened this morning, Wall Street rendered its verdict:\n"
        "monopolies can survive market recessions, but they cannot survive\n"
        "federal treason inquiries."
    )
    draw.multiline_text((25, 220), body, fill=(30, 25, 20), font=get_font("times", 13, bold=False), spacing=5)
    
    # Caixa de Cotação de Mercado
    draw.rounded_rectangle([25, 520, w - 25, 640], radius=6, fill=(235, 215, 198), outline=(180, 150, 130), width=1)
    draw.text((45, 540), "MARKET SNAPSHOT · NASDAQ: NVDA", fill=(185, 28, 28), font=get_font("arial", 12, bold=True))
    draw.text((45, 565), "NVDA  ▼ $108.40  (-14.8%)", fill=(185, 28, 28), font=get_font("impact", 26, bold=False))
    draw.text((45, 605), "Market Cap Loss: -$212.4 Billion · Volume: 142M shares", fill=(60, 50, 40), font=get_font("times", 12, bold=False))
    
    return clip

def create_wapo_clipping():
    """Gera o recorte do The Washington Post (foco na investigação de segurança nacional)."""
    w, h = 520, 600
    clip = Image.new("RGBA", (w, h), (244, 242, 236, 255))
    draw = ImageDraw.Draw(clip)
    draw.rectangle([0, 0, w - 1, h - 1], outline=(180, 180, 170, 255), width=1)
    
    # Cabeçalho WaPo
    draw.text((w // 2, 30), "The Washington Post", fill=(20, 20, 20), font=get_font("georgia", 32, bold=True), anchor="mm")
    draw.text((w // 2, 54), "Democracy Dies in Darkness", fill=(90, 90, 90), font=get_font("times", 10, bold=False), anchor="mm")
    draw.line([(25, 68), (w - 25, 68)], fill=(0, 0, 0), width=2)
    
    # Manchete
    f_h = get_font("times", 24, bold=True)
    draw.text((25, 80), "DOJ & FBI EXPAND INQUIRY INTO", fill=(10, 10, 10), font=f_h)
    draw.text((25, 110), "SINGAPORE FRONT ENTITY", fill=(10, 10, 10), font=f_h)
    
    # Círculo vermelho desenhado à mão ao redor de SINGAPORE FRONT ENTITY
    draw.ellipse([20, 106, 420, 140], outline=(220, 38, 38, 230), width=3)
    
    draw.line([(25, 155), (w - 25, 155)], fill=(160, 160, 160), width=1)
    
    # Foto de Alice Huang do acervo
    p_alice = BRUTO_DIR / "alice_huang_user_1.png"
    if p_alice.exists():
        im_a = Image.open(p_alice).convert("L")
        im_a = im_a.resize((150, 180), Image.Resampling.LANCZOS)
        im_a = ImageEnhance.Contrast(im_a).enhance(1.25)
        clip.paste(im_a, (25, 175))
        draw.rectangle([25, 175, 175, 355], outline=(50, 50, 50), width=1)
        draw.text((25, 362), "Alice Huang, Megaspeed.", fill=(60, 60, 60), font=get_font("times", 9, bold=False))
        
    body = (
        "WASHINGTON — Federal\n"
        "prosecutors have issued grand\n"
        "jury subpoenas targeting unredacted\n"
        "correspondence between Nvidia\n"
        "executives and Megaspeed Ltd.\n\n"
        "Counterintelligence officials\n"
        "confirmed that the Singapore-based\n"
        "cloud entity was established as an\n"
        "illicit transshipment pipeline\n"
        "for the Guoanbu (Chinese MSS).\n\n"
        "Over 100,000 export-controlled\n"
        "processors were diverted to state\n"
        "labs in Shenzhen and Beijing."
    )
    draw.multiline_text((190, 175), body, fill=(30, 30, 30), font=get_font("times", 11, bold=False), spacing=3)
    
    # Carimbo tático vermelho "EVIDENCE // FILE #8941"
    stamp = Image.new("RGBA", (280, 50), (0, 0, 0, 0))
    d_s = ImageDraw.Draw(stamp)
    d_s.rectangle([0, 0, 276, 46], outline=(190, 24, 24, 220), width=3)
    d_s.text((138, 23), "EVIDENCE // CASE CR-8941", fill=(190, 24, 24, 230), font=get_font("arial", 14, bold=True), anchor="mm")
    stamp = stamp.rotate(-8, resample=Image.Resampling.BICUBIC, expand=True)
    clip.paste(stamp, (180, 420), stamp)
    
    return clip

def create_bloomberg_wire_strip():
    """Gera fita horizontal de terminal Bloomberg / Breaking News Wire."""
    w, h = 920, 68
    strip = Image.new("RGBA", (w, h), (20, 24, 32, 245))
    draw = ImageDraw.Draw(strip)
    draw.rectangle([0, 0, w - 1, h - 1], outline=COLOR_CARMINE, width=2)
    
    # Tag vermelha
    draw.rectangle([10, 10, 180, 58], fill=(185, 28, 28, 255))
    draw.text((95, 34), "FLASH WIRE", fill=COLOR_WHITE, font=get_font("impact", 20, bold=False), anchor="mm")
    
    draw.text((205, 24), "BLOOMBERG TERMINAL · BREAKING NEWS ALERT", fill=COLOR_GOLD, font=get_font("arial", 11, bold=True))
    draw.text((205, 46), "JENSEN HUANG EXITS NVIDIA CORP EFFECTIVE IMMEDIATELY FOLLOWING ESPIONAGE PROBE", fill=COLOR_WHITE, font=get_font("arial", 13, bold=True))
    
    return strip

def compose_realistic_newspaper_board():
    """Monta a composição completa com sobreposições realistas, sombras e alfinetes."""
    print("📰 Gerando composição de recortes de jornal realistas para c5_d...")
    
    desk = create_investigation_desk_background()
    
    # 1. Recorte 3 (Washington Post - Fundo Esquerdo, levemente inclinado -4 graus)
    wapo = create_wapo_clipping()
    wapo_rot = wapo.rotate(-4, resample=Image.Resampling.BICUBIC, expand=True)
    # Sombra
    shadow_wapo = Image.new("RGBA", wapo_rot.size, (0, 0, 0, 140))
    mask_wapo = wapo_rot.split()[3]
    shadow_wapo.putalpha(mask_wapo)
    shadow_wapo = shadow_wapo.filter(ImageFilter.GaussianBlur(radius=14))
    desk.paste(shadow_wapo, (65 + 10, 120 + 12), shadow_wapo)
    desk.paste(wapo_rot, (65, 120), wapo_rot)
    
    # 2. Recorte 1 (Wall Street Journal - Centro-Esquerda Principal, -1.5 graus)
    wsj = create_wsj_clipping()
    wsj_rot = wsj.rotate(-1.5, resample=Image.Resampling.BICUBIC, expand=True)
    shadow_wsj = Image.new("RGBA", wsj_rot.size, (0, 0, 0, 160))
    mask_wsj = wsj_rot.split()[3]
    shadow_wsj.putalpha(mask_wsj)
    shadow_wsj = shadow_wsj.filter(ImageFilter.GaussianBlur(radius=16))
    desk.paste(shadow_wsj, (530 + 12, 60 + 14), shadow_wsj)
    desk.paste(wsj_rot, (530, 60), wsj_rot)
    
    # 3. Recorte 2 (Financial Times Salmão - Direita Sobreposto, +3.5 graus)
    ft = create_ft_clipping()
    ft_rot = ft.rotate(3.5, resample=Image.Resampling.BICUBIC, expand=True)
    shadow_ft = Image.new("RGBA", ft_rot.size, (0, 0, 0, 170))
    mask_ft = ft_rot.split()[3]
    shadow_ft.putalpha(mask_ft)
    shadow_ft = shadow_ft.filter(ImageFilter.GaussianBlur(radius=18))
    desk.paste(shadow_ft, (1160 + 14, 110 + 16), shadow_ft)
    desk.paste(ft_rot, (1160, 110), ft_rot)
    
    # 4. Fita adesiva colando cantos dos recortes
    tape1 = make_tape(140, 36, angle=25)
    desk.paste(tape1, (530, 60), tape1)
    
    tape2 = make_tape(130, 32, angle=-30)
    desk.paste(tape2, (1580, 105), tape2)
    
    # 5. Bloomberg Breaking News Strip na base
    wire = create_bloomberg_wire_strip()
    wire_rot = wire.rotate(-0.8, resample=Image.Resampling.BICUBIC, expand=True)
    shadow_wire = Image.new("RGBA", wire_rot.size, (0, 0, 0, 180))
    shadow_wire.putalpha(wire_rot.split()[3])
    shadow_wire = shadow_wire.filter(ImageFilter.GaussianBlur(radius=12))
    desk.paste(shadow_wire, (480 + 8, 770 + 8), shadow_wire)
    desk.paste(wire_rot, (480, 770), wire_rot)
    
    # 6. Alfinetes 3D vermelhos segurando os papéis
    pin = make_push_pin()
    desk.paste(pin, (110, 110), pin)
    desk.paste(pin, (1130, 60), pin)
    desk.paste(pin, (1680, 130), pin)
    
    # 7. Moldura tática
    draw_desk = ImageDraw.Draw(desk)
    draw_corner_brackets(draw_desk, 40, 40, WIDTH - 40, HEIGHT - 40, arm_len=55, thickness=3, color=COLOR_NVIDIA_GREEN)
    
    out_p = IMG_DIR / "c5_d.jpg"
    desk.save(out_p, "JPEG", quality=95)
    print(f"🎉 c5_d.jpg gerado com estética realista de recortes de jornal: {out_p}")
    return out_p

if __name__ == "__main__":
    compose_realistic_newspaper_board()
