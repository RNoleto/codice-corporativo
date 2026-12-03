import os
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "episodios" / "ep10_a_dinastia_gucci"
IMG_DIR = EP_DIR / "imagens"
CAPAS_DIR = EP_DIR / "capas"
CAPAS_DIR.mkdir(parents=True, exist_ok=True)

MESA_MASTER = BASE_DIR / "assets" / "identidade" / "capa_dossie_mesa_forense_master.jpg"

WIDTH = 1920
HEIGHT = 1080

COLOR_GOLD = (212, 175, 55)
COLOR_CARMINE = (220, 38, 38)
COLOR_CYAN = (56, 189, 248)
COLOR_WHITE = (255, 255, 255)
COLOR_GRAY = (148, 163, 184)
COLOR_DARK_GRAY = (30, 41, 59)
COLOR_GREEN = (16, 185, 129)

def get_font(size, bold=True, mono=False, serif=False):
    fonts_dir = Path("C:/Windows/Fonts")
    if mono:
        p = fonts_dir / "consola.ttf"
    elif serif:
        p = fonts_dir / ("georgiab.ttf" if bold else "georgia.ttf")
    else:
        p = fonts_dir / ("arialbd.ttf" if bold else "arial.ttf")
    if p.exists():
        try:
            return ImageFont.truetype(str(p), size)
        except Exception:
            pass
    return ImageFont.load_default()

def draw_corner_brackets(draw, x0, y0, x1, y1, length=70, color=COLOR_GOLD, width=4):
    # Top-Left
    draw.line([(x0, y0), (x0 + length, y0)], fill=color, width=width)
    draw.line([(x0, y0), (x0, y0 + length)], fill=color, width=width)
    # Top-Right (90 DEGREE ORTHOGONAL)
    draw.line([(x1, y0), (x1 - length, y0)], fill=color, width=width)
    draw.line([(x1, y0), (x1, y0 + length)], fill=color, width=width)
    # Bottom-Left (90 DEGREE ORTHOGONAL)
    draw.line([(x0, y1), (x0 + length, y1)], fill=color, width=width)
    draw.line([(x0, y1), (x0, y1 - length)], fill=color, width=width)
    # Bottom-Right (90 DEGREE ORTHOGONAL)
    draw.line([(x1, y1), (x1 - length, y1)], fill=color, width=width)
    draw.line([(x1, y1), (x1, y1 - length)], fill=color, width=width)

def get_base_desk():
    if MESA_MASTER.exists():
        im = Image.open(MESA_MASTER).convert("RGB")
        im = im.resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS)
        # Darken and enhance contrast for dramatic detective desk
        dark = ImageEnhance.Brightness(im).enhance(0.40)
        contrast = ImageEnhance.Contrast(dark).enhance(1.20)
        desk = contrast.convert("RGBA")
    else:
        desk = Image.new("RGBA", (WIDTH, HEIGHT), (12, 15, 20, 255))
        d = ImageDraw.Draw(desk)
        for x in range(0, WIDTH, 80):
            d.line([(x, 0), (x, HEIGHT)], fill=(20, 25, 35, 255), width=1)
        for y in range(0, HEIGHT, 80):
            d.line([(0, y), (WIDTH, y)], fill=(20, 25, 35, 255), width=1)

    # Left dark gradient to guarantee readability of title texts
    grad = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    dg = ImageDraw.Draw(grad)
    for x in range(0, 850):
        a = int(240 * (1.0 - (x / 850.0)**1.5))
        dg.line([(x, 0), (x, HEIGHT)], fill=(6, 8, 12, a))
    
    desk.alpha_composite(grad)
    return desk

def draw_polaroid(canvas, img_path, center_x, center_y, width, height, title, subtitle, status_badge, angle=0):
    """
    Renders an archival Polaroid-style photograph on the investigation desk with drop shadow and pushpin/tape.
    """
    # Outer polaroid dimensions
    p_w = width
    p_h = height
    # Photo box inside
    margin = 12
    bottom_margin = 65
    photo_w = p_w - 2 * margin
    photo_h = p_h - margin - bottom_margin
    
    # Create polaroid image
    polaroid = Image.new("RGBA", (p_w, p_h), (242, 240, 235, 255))
    dp = ImageDraw.Draw(polaroid)
    
    # Subtle aged border texture
    dp.rectangle([(0, 0), (p_w - 1, p_h - 1)], outline=(190, 185, 175), width=1)
    
    # Inner Photo
    if Path(img_path).exists():
        src = Image.open(img_path).convert("RGB")
        # Cover resize
        src_ratio = src.width / src.height
        target_ratio = photo_w / photo_h
        if src_ratio > target_ratio:
            nh = src.height
            nw = int(nh * target_ratio)
            left = (src.width - nw) // 2
            src = src.crop((left, 0, left + nw, nh))
        else:
            nw = src.width
            nh = int(nw / target_ratio)
            top = (src.height - nh) // 2
            src = src.crop((0, top, nw, top + nh))
        photo_resized = src.resize((photo_w, photo_h), Image.Resampling.LANCZOS)
        polaroid.paste(photo_resized, (margin, margin))
        
        # Subtle photo inner shadow
        dp.rectangle([(margin, margin), (margin + photo_w, margin + photo_h)], outline=(40, 40, 40), width=1)
    else:
        dp.rectangle([(margin, margin), (margin + photo_w, margin + photo_h)], fill=(30, 35, 45))
        dp.text((margin + 20, margin + photo_h // 2), "ACERVO HISTÓRICO", font=get_font(16, bold=True), fill=(200, 200, 200))
    
    # Bottom texts (Typewriter / forensic label style)
    f_t = get_font(13, bold=True, mono=True)
    f_s = get_font(11, bold=False, mono=True)
    f_b = get_font(10, bold=True, mono=True)
    
    text_y = margin + photo_h + 6
    dp.text((margin + 4, text_y), title[:26].upper(), font=f_t, fill=(15, 20, 25))
    dp.text((margin + 4, text_y + 16), subtitle[:32], font=f_s, fill=(70, 75, 85))
    
    # Status Tag Pill on bottom right
    bw = 95
    bh = 18
    bx = p_w - margin - bw
    by = text_y + 30
    dp.rounded_rectangle([(bx, by), (bx + bw, by + bh)], radius=3, fill=(185, 28, 28), outline=(120, 15, 15), width=1)
    dp.text((bx + bw // 2, by + bh // 2), status_badge, font=f_b, fill=(255, 255, 255), anchor="mm")
    
    # Pushpin at top center
    pin_x = p_w // 2
    pin_y = 10
    dp.ellipse([(pin_x - 7, pin_y - 7), (pin_x + 7, pin_y + 7)], fill=(220, 38, 38), outline=(120, 10, 10), width=1)
    dp.ellipse([(pin_x - 3, pin_y - 3), (pin_x + 1, pin_y + 1)], fill=(255, 200, 200)) # highlight
    
    # Shadow and rotation
    if angle != 0:
        polaroid_rot = polaroid.rotate(angle, expand=True, resample=Image.Resampling.BICUBIC)
    else:
        polaroid_rot = polaroid
        
    # Drop shadow
    shadow = Image.new("RGBA", polaroid_rot.size, (0, 0, 0, 0))
    ds = ImageDraw.Draw(shadow)
    # Draw filled mask
    alpha_mask = polaroid_rot.split()[3]
    shadow_mask = alpha_mask.filter(ImageFilter.GaussianBlur(8))
    shadow.paste((0, 0, 0, 140), (0, 0), shadow_mask)
    
    top_left_x = int(center_x - polaroid_rot.width // 2)
    top_left_y = int(center_y - polaroid_rot.height // 2)
    
    canvas.paste(shadow, (top_left_x + 6, top_left_y + 8), shadow)
    canvas.paste(polaroid_rot, (top_left_x, top_left_y), polaroid_rot)
    
    # Return pin world coordinates for red string connections
    pin_world_x = center_x
    pin_world_y = center_y - height // 2 + 10
    return (pin_world_x, pin_world_y)

def draw_cassette(canvas, center_x, center_y, width=280, height=180, label_text="GRAVAÇÃO SECRETA", tape_sub="VIA CONDOTTI · 1982"):
    """
    Renders an authentic compact microcassette tape on the desk.
    """
    c = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    
    # Cassette body (charcoal graphite)
    d.rounded_rectangle([(0, 0), (width, height)], radius=12, fill=(28, 30, 34, 250), outline=(60, 65, 75), width=2)
    # Corner screws
    for sx, sy in [(10, 10), (width - 10, 10), (10, height - 10), (width - 10, height - 10), (width // 2, height - 8)]:
        d.ellipse([(sx - 3, sy - 3), (sx + 3, sy + 3)], fill=(120, 125, 135), outline=(40, 45, 50), width=1)
    
    # White/Aged Label sticker
    lw = width - 40
    lh = height - 50
    lx = 20
    ly = 15
    d.rounded_rectangle([(lx, ly), (lx + lw, ly + lh)], radius=6, fill=(245, 242, 235), outline=(180, 175, 165), width=1)
    # Red stripe on label
    d.rectangle([(lx, ly + 6), (lx + lw, ly + 14)], fill=(185, 28, 28))
    d.text((lx + 8, ly + 18), "CÓDICE RECORDER // EVIDENCE CASSETTE", font=get_font(10, bold=True, mono=True), fill=(185, 28, 28))
    d.text((lx + 8, ly + 32), label_text.upper(), font=get_font(13, bold=True, mono=True), fill=(20, 25, 30))
    d.text((lx + 8, ly + 48), tape_sub, font=get_font(10, bold=False, mono=True), fill=(80, 85, 95))
    
    # Tape Spool Window (dark brown/clear center)
    ww = 140
    wh = 50
    wx = (width - ww) // 2
    wy = ly + 46
    d.rounded_rectangle([(wx, wy), (wx + ww, wy + wh)], radius=4, fill=(15, 12, 10), outline=(100, 95, 90), width=1)
    
    # Left spool & Right spool
    sp1_x = wx + 35
    sp2_x = wx + ww - 35
    sp_y = wy + wh // 2
    for sp_x in [sp1_x, sp2_x]:
        # White gear hub
        d.ellipse([(sp_x - 18, sp_y - 18), (sp_x + 18, sp_y + 18)], fill=(225, 225, 230), outline=(80, 85, 90), width=1)
        d.ellipse([(sp_x - 7, sp_y - 7), (sp_x + 7, sp_y + 7)], fill=(15, 12, 10))
        # Gear teeth
        for a in range(0, 360, 60):
            rad = math.radians(a)
            tx = sp_x + int(12 * math.cos(rad))
            ty = sp_y + int(12 * math.sin(rad))
            d.ellipse([(tx - 2, ty - 2), (tx + 2, ty + 2)], fill=(50, 55, 60))
            
    # Bottom trapezoid indentation of cassette
    trap_y = height - 25
    d.polygon([(40, height), (width - 40, height), (width - 55, trap_y), (55, trap_y)], fill=(20, 22, 26), outline=(50, 55, 65))
    # Magnetic tape head holes
    d.ellipse([(width // 2 - 8, height - 16), (width // 2 + 8, height)], fill=(130, 75, 40)) # exposed brown magnetic tape
    
    # Drop shadow
    shadow = Image.new("RGBA", (width + 20, height + 20), (0, 0, 0, 0))
    ds = ImageDraw.Draw(shadow)
    ds.rounded_rectangle([(10, 10), (width + 10, height + 10)], radius=12, fill=(0, 0, 0, 150))
    shadow = shadow.filter(ImageFilter.GaussianBlur(6))
    
    tl_x = center_x - width // 2
    tl_y = center_y - height // 2
    canvas.paste(shadow, (tl_x + 4, tl_y + 4), shadow)
    canvas.paste(c, (tl_x, tl_y), c)
    return (center_x, tl_y + 8)

def draw_evidence_dossier_folder(canvas, center_x, center_y, width=280, height=200, title="CONFIDENZIALE", sub="REGISTRO FISCAL", stamp="FALSIFICATO"):
    """
    Renders an archival manila legal folder/dossier with official red evidence stamp.
    """
    f = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    d = ImageDraw.Draw(f)
    
    # Folder base (manila/kraft paper)
    d.rounded_rectangle([(0, 0), (width, height)], radius=6, fill=(215, 195, 155), outline=(160, 140, 100), width=2)
    # Folder tab at top
    d.polygon([(0, 0), (90, 0), (105, 18), (0, 18)], fill=(195, 175, 135))
    d.text((8, 3), "DOSSIÊ Nº 10", font=get_font(10, bold=True, mono=True), fill=(80, 60, 30))
    
    # Inner document paper edge
    d.rectangle([(15, 25), (width - 15, height - 15)], fill=(245, 242, 235), outline=(190, 185, 175), width=1)
    
    # Document Header
    d.text((25, 35), "TRIBUNAL DI MILANO // PROVA JUDICIAL", font=get_font(9, bold=True, mono=True), fill=(100, 105, 115))
    d.line([(25, 48), (width - 25, 48)], fill=(180, 180, 180), width=1)
    
    d.text((25, 55), title.upper()[:24], font=get_font(13, bold=True, mono=True), fill=(20, 25, 30))
    d.text((25, 72), sub[:30], font=get_font(10, bold=False, mono=True), fill=(70, 75, 85))
    
    # Fake typewriter lines
    for ly in range(95, height - 30, 12):
        d.line([(25, ly), (width - 35, ly)], fill=(210, 210, 210), width=2)
        
    # Giant Red Rubber Stamp tilted
    stamp_img = Image.new("RGBA", (180, 50), (0, 0, 0, 0))
    ds = ImageDraw.Draw(stamp_img)
    ds.rounded_rectangle([(2, 2), (176, 46)], radius=4, outline=(220, 38, 38, 230), width=3)
    ds.text((90, 24), stamp.upper(), font=get_font(16, bold=True, mono=True), fill=(220, 38, 38, 240), anchor="mm")
    
    stamp_rot = stamp_img.rotate(12, expand=True, resample=Image.Resampling.BICUBIC)
    f.paste(stamp_rot, (width - 190, height - 75), stamp_rot)
    
    # Drop shadow
    shadow = Image.new("RGBA", (width + 20, height + 20), (0, 0, 0, 0))
    dsh = ImageDraw.Draw(shadow)
    dsh.rounded_rectangle([(10, 10), (width + 10, height + 10)], radius=6, fill=(0, 0, 0, 140))
    shadow = shadow.filter(ImageFilter.GaussianBlur(6))
    
    tl_x = center_x - width // 2
    tl_y = center_y - height // 2
    canvas.paste(shadow, (tl_x + 4, tl_y + 4), shadow)
    canvas.paste(f, (tl_x, tl_y), f)
    return (center_x, tl_y + 10)

def draw_red_string(canvas, pt1, pt2, width=3, color=(220, 38, 38, 230)):
    """
    Renders a realistic investigation red string between two evidence pins.
    """
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    
    x1, y1 = pt1
    x2, y2 = pt2
    
    # Calculate curved control point (sagging thread)
    mid_x = (x1 + x2) / 2
    mid_y = (y1 + y2) / 2 + 18 # sag
    
    # Draw quadratic bezier as line segments
    points = []
    for t in [i / 20.0 for i in range(21)]:
        bx = (1 - t)**2 * x1 + 2 * (1 - t) * t * mid_x + t**2 * x2
        by = (1 - t)**2 * y1 + 2 * (1 - t) * t * mid_y + t**2 * y2
        points.append((bx, by))
        
    for i in range(len(points) - 1):
        d.line([points[i], points[i + 1]], fill=color, width=width)
        
    canvas.alpha_composite(overlay)

def render_act_cover(act_num, act_title, act_subtitle, period, time_str, coords, act_code, elements, out_path):
    print(f"\n🎨 Compondo Capa Capitular Exclusiva do ATO {act_num}: '{act_title}'...")
    canvas = get_base_desk()
    draw = ImageDraw.Draw(canvas)
    
    # 1. Top Telemetry Header
    draw.rectangle([(50, 45), (WIDTH - 50, 95)], fill=(10, 14, 20), outline=(35, 45, 60), width=1)
    f_mono_h = get_font(18, bold=True, mono=True)
    draw.text((75, 60), "• DOSSIÊ FORENSE DE INVESTIGAÇÃO // CÓDICE CORPORATIVO", font=f_mono_h, fill=(212, 175, 55))
    draw.text((WIDTH - 480, 60), f"ARQUIVO: CASO-010 // {act_code} // CONFIDENZIALE", font=f_mono_h, fill=(248, 113, 113))
    draw.line([(50, 95), (WIDTH - 50, 95)], fill=(212, 175, 55), width=2)
    
    # 2. Left-Side Dramatic Title Plate
    tx = 80
    ty = 160
    
    # Act Pill
    f_pill = get_font(18, bold=True, mono=True)
    draw.rounded_rectangle([(tx, ty), (tx + 300, ty + 38)], radius=5, fill=(185, 28, 28), outline=(212, 175, 55), width=1)
    draw.text((tx + 150, ty + 19), f"ATO {act_num:02d} · TRANSIÇÃO CAPITULAR", font=f_pill, fill=(255, 255, 255), anchor="mm")
    
    # Big Title
    f_title = get_font(48, bold=True, serif=True)
    draw.text((tx, ty + 65), act_title, font=f_title, fill=COLOR_WHITE)
    
    # Subtitle
    f_sub = get_font(21, bold=False)
    # Wrap subtitle
    words = act_subtitle.split()
    line1 = ""
    line2 = ""
    for w in words:
        if len(line1) + len(w) < 46:
            line1 += w + " "
        else:
            line2 += w + " "
    draw.text((tx, ty + 135), line1.strip(), font=f_sub, fill=COLOR_GRAY)
    if line2:
        draw.text((tx, ty + 168), line2.strip(), font=f_sub, fill=COLOR_GRAY)
        
    # Period & Time
    ty_meta = ty + (215 if line2 else 185)
    f_meta = get_font(16, bold=True, mono=True)
    draw.rectangle([(tx, ty_meta), (tx + 460, ty_meta + 32)], fill=(18, 24, 34), outline=(56, 189, 248), width=1)
    draw.text((tx + 15, ty_meta + 8), f"CRONOLOGIA: {period}  |  {time_str}", font=f_meta, fill=(56, 189, 248))
    
    # Geographic Telemetry
    draw.text((tx, ty_meta + 45), f"GEOLOCALIZAÇÃO: {coords}", font=get_font(14, bold=True, mono=True), fill=(212, 175, 55))
    
    # Red Classified Stamp on Left
    draw.rectangle([(tx, ty_meta + 90), (tx + 320, ty_meta + 145)], fill=(35, 10, 10), outline=(220, 38, 38), width=2)
    draw.text((tx + 160, ty_meta + 117), "AUTENTICADO PELA PERÍCIA", font=get_font(16, bold=True, mono=True), fill=(248, 113, 113), anchor="mm")
    
    # 3. Evidence Board Grid & Placement (Center and Right)
    pin_coords = []
    
    # Render all dedicated elements for this Act
    for el in elements:
        kind = el.get("type", "polaroid")
        cx = el["x"]
        cy = el["y"]
        if kind == "polaroid":
            pin = draw_polaroid(canvas, el["img"], cx, cy, el["w"], el["h"], el["title"], el["sub"], el["badge"], el.get("angle", 0))
            pin_coords.append(pin)
        elif kind == "cassette":
            pin = draw_cassette(canvas, cx, cy, el["w"], el["h"], el["title"], el["sub"])
            pin_coords.append(pin)
        elif kind == "dossier":
            pin = draw_evidence_dossier_folder(canvas, cx, cy, el["w"], el["h"], el["title"], el["sub"], el.get("stamp", "CONFIDENZIALE"))
            pin_coords.append(pin)
            
    # Connect evidence pins with red thread
    if len(pin_coords) >= 2:
        for i in range(len(pin_coords) - 1):
            draw_red_string(canvas, pin_coords[i], pin_coords[i + 1])
            
    # 4. Bottom Status Bar
    draw.rectangle([(50, 970), (WIDTH - 50, 1025)], fill=(10, 14, 20), outline=(35, 45, 60), width=1)
    draw.line([(50, 970), (WIDTH - 50, 970)], fill=(212, 175, 55), width=2)
    draw.text((75, 988), "AUDITORIA FORENSE // PEÇAS PROBATÓRIAS ANALISADAS: 5/5 // BANCO DE DADOS CÓDICE CORPORATIVO", font=get_font(16, bold=False, mono=True), fill=(148, 163, 184))
    draw.text((WIDTH - 380, 988), "STATUS: PROVAS INTEGRADAS", font=get_font(16, bold=True, mono=True), fill=COLOR_GREEN)
    
    # 5. 90-Degree Orthogonal Gold Corner Brackets
    draw_corner_brackets(draw, 40, 35, WIDTH - 40, 1035, length=70, color=COLOR_GOLD, width=4)
    
    # Save Cover
    canvas = canvas.convert("RGB")
    canvas.save(out_path, quality=95)
    print(f"✓ Salvo com sucesso: {out_path.name}")

def main():
    # ─── DEFINIÇÃO DETALHADA DAS 5 CAPAS FORENSES EXCLUSIVAS ───
    
    # ─── ATO 1: O COURO E A FORJA ───
    ato1_elements = [
        {
            "type": "polaroid",
            "img": IMG_DIR / "c1_a.jpg",
            "x": 1020, "y": 320,
            "w": 300, "h": 360,
            "title": "GUCCIO GUCCI (16 ANOS)",
            "sub": "LONDRES 1897 · THE SAVOY HOTEL",
            "badge": "ORIGEM",
            "angle": -4
        },
        {
            "type": "polaroid",
            "img": IMG_DIR / "c1_e.jpg",
            "x": 1580, "y": 340,
            "w": 280, "h": 350,
            "title": "GUCCIO GUCCI (PATRIARCA)",
            "sub": "FLORENÇA 1940 · FUNDADOR DA MARCA",
            "badge": "PATRIARCA",
            "angle": 3
        },
        {
            "type": "polaroid",
            "img": IMG_DIR / "c1_b.jpg",
            "x": 1050, "y": 740,
            "w": 290, "h": 340,
            "title": "BOTTEGA VIA DELLA VIGNA",
            "sub": "FLORENÇA 1921 · SEDE HISTÓRICA",
            "badge": "MATRIZ",
            "angle": 2
        },
        {
            "type": "polaroid",
            "img": IMG_DIR / "c1_d.jpg",
            "x": 1550, "y": 750,
            "w": 290, "h": 340,
            "title": "A BOLSA BAMBOO (1947)",
            "sub": "VARAS CURVADAS NO FOGO // ÍCONE",
            "badge": "PATENTE",
            "angle": -3
        }
    ]
    render_act_cover(
        act_num=1,
        act_title="O COURO E A FORJA",
        act_subtitle="Da portaria do The Savoy Hotel em Londres à fundação da bottega florentina e a discórdia familiar.",
        period="1897 – 1953",
        time_str="⏱️ 00:00 — 03:09",
        coords="43°46'N 11°15'E · FLORENÇA, ITÁLIA",
        act_code="ATO-01-GENESE",
        elements=ato1_elements,
        out_path=CAPAS_DIR / "capa_ato1.jpg"
    )

    # ─── ATO 2: O IMPÉRIO DA 5ª AVENIDA ───
    ato2_elements = [
        {
            "type": "polaroid",
            "img": IMG_DIR / "c2_a.jpg",
            "x": 1020, "y": 320,
            "w": 290, "h": 360,
            "title": "ALDO GUCCI (PRESIDENTE)",
            "sub": "MANHATTAN 1953 · EXPANSÃO GLOBAL",
            "badge": "GÊNIO",
            "angle": -3
        },
        {
            "type": "polaroid",
            "img": IMG_DIR / "c2_c.jpg",
            "x": 1570, "y": 330,
            "w": 300, "h": 360,
            "title": "JACKIE KENNEDY ONASSIS",
            "sub": "CAPRI 1961 · THE JACKIE BAG",
            "badge": "JET SET",
            "angle": 4
        },
        {
            "type": "polaroid",
            "img": IMG_DIR / "c2_e.jpg",
            "x": 1040, "y": 740,
            "w": 280, "h": 340,
            "title": "LOJA DA 5ª AVENIDA",
            "sub": "NOVA YORK 1970 · IMPÉRIO DO LUXO",
            "badge": "TEMPLO",
            "angle": 2
        },
        {
            "type": "polaroid",
            "img": IMG_DIR / "c2_b.jpg",
            "x": 1560, "y": 740,
            "w": 290, "h": 340,
            "title": "MOCASSIM HORSEBIT & GG",
            "sub": "FIVELA DOURADA & ACERVO DO MOMA",
            "badge": "STATUS",
            "angle": -2
        }
    ]
    render_act_cover(
        act_num=2,
        act_title="O IMPÉRIO DA 5ª AVENIDA",
        act_subtitle="A conquista de Manhattan por Aldo Gucci, o mocassim Horsebit em Wall Street e o Jet Set global.",
        period="1953 – 1980",
        time_str="⏱️ 03:09 — 06:18",
        coords="40°45'N 73°58'W · NOVA YORK, EUA",
        act_code="ATO-02-EXPANSAO",
        elements=ato2_elements,
        out_path=CAPAS_DIR / "capa_ato2.jpg"
    )

    # ─── ATO 3: O FILHO QUE TRAIU O PAI ───
    ato3_elements = [
        {
            "type": "polaroid",
            "img": IMG_DIR / "c3_a.jpg",
            "x": 1000, "y": 310,
            "w": 280, "h": 350,
            "title": "PAOLO GUCCI (O REBELDE)",
            "sub": "VICE-PRESIDENTE DEPOSTO & DISSIDENTE",
            "badge": "DELATOR",
            "angle": -4
        },
        {
            "type": "polaroid",
            "img": IMG_DIR / "c3_e.jpg",
            "x": 1580, "y": 330,
            "w": 290, "h": 360,
            "title": "ALDO GUCCI (81 ANOS)",
            "sub": "JULGAMENTO PENAL FEDERAL DE NY",
            "badge": "CONDENADO",
            "angle": 3
        },
        {
            "type": "cassette",
            "x": 1040, "y": 740,
            "w": 290, "h": 185,
            "title": "GRAVAÇÃO SECRETA",
            "sub": "VIA CONDOTTI · 1982 // PROVA PERICIAL"
        },
        {
            "type": "dossier",
            "x": 1560, "y": 740,
            "w": 300, "h": 210,
            "title": "DOSSIÊ FISCAL DO IRS",
            "sub": "EVASÃO FISCAL DE US$ 7.4 MILHÕES",
            "stamp": "CULPADO"
        }
    ]
    render_act_cover(
        act_num=3,
        act_title="O FILHO QUE TRAIU O PAI",
        act_subtitle="A rebelião estilística de Paolo Gucci, as fitas secretas gravadas, a delação ao IRS e a prisão do patriarca.",
        period="1980 – 1986",
        time_str="⏱️ 06:18 — 09:27",
        coords="40°42'N 74°00'W · MANHATTAN, NY",
        act_code="ATO-03-TRAICAO",
        elements=ato3_elements,
        out_path=CAPAS_DIR / "capa_ato3.jpg"
    )

    # ─── ATO 4: O ÚLTIMO GOLPE DE MAURIZIO ───
    ato4_elements = [
        {
            "type": "polaroid",
            "img": IMG_DIR / "c4_a.jpg",
            "x": 1010, "y": 320,
            "w": 300, "h": 360,
            "title": "MAURIZIO & PATRIZIA",
            "sub": "CASAMENTO 1972 · A AMBIÇÃO MATRIMONIAL",
            "badge": "DINASTIA",
            "angle": -3
        },
        {
            "type": "dossier",
            "x": 1570, "y": 320,
            "w": 300, "h": 220,
            "title": "AÇÃO Nº 50.474 RODOLFO",
            "sub": "LAUDO PERICIAL GRAFOTÉCNICO DE MILÃO",
            "stamp": "FALSIFICATO"
        },
        {
            "type": "polaroid",
            "img": IMG_DIR / "c4_c.jpg",
            "x": 1040, "y": 740,
            "w": 290, "h": 340,
            "title": "MEGA-IATE CRÉOLE",
            "sub": "65M DE MADEIRA // RUÍNA FINANCEIRA",
            "badge": "MEGALOMANIA",
            "angle": 2
        },
        {
            "type": "polaroid",
            "img": IMG_DIR / "c4_d.jpg",
            "x": 1570, "y": 740,
            "w": 290, "h": 340,
            "title": "INTERVENÇÃO INVESTCORP",
            "sub": "RESGATE DE DÍVIDAS & EXPULSÃO TOTAL",
            "badge": "EXTINÇÃO",
            "angle": -2
        }
    ]
    render_act_cover(
        act_num=4,
        act_title="O ÚLTIMO GOLPE DE MAURIZIO",
        act_subtitle="A assinatura falsificada, a fuga alpina de moto, a megalomania do iate Créole e a expulsão pela Investcorp.",
        period="1986 – 1993",
        time_str="⏱️ 09:27 — 12:36",
        coords="46°29'N 9°50'E · ST. MORITZ, SUÍÇA",
        act_code="ATO-04-RUINA",
        elements=ato4_elements,
        out_path=CAPAS_DIR / "capa_ato4.jpg"
    )

    # ─── ATO 5: QUATRO TIROS NA VIA PALESTRO ───
    ato5_elements = [
        {
            "type": "polaroid",
            "img": IMG_DIR / "c5_a.jpg",
            "x": 1000, "y": 310,
            "w": 300, "h": 350,
            "title": "CENA: VIA PALESTRO 20",
            "sub": "MILÃO 27/03/1995 · PORTARIA DO CRIME",
            "badge": "EMBOSCADA",
            "angle": -4
        },
        {
            "type": "polaroid",
            "img": IMG_DIR / "c5_d.jpg",
            "x": 1570, "y": 320,
            "w": 290, "h": 360,
            "title": "PATRIZIA & CARTOMANTE",
            "sub": "TRIBUNAL 1998 · CONDENAÇÃO A 26 ANOS",
            "badge": "VIÚVA NEGRA",
            "angle": 3
        },
        {
            "type": "dossier",
            "x": 1040, "y": 730,
            "w": 290, "h": 210,
            "title": "DIÁRIO CARTIER: PARADEISOS",
            "sub": "MANUSCRITO NO DIA EXATO DO CRIME",
            "stamp": "CONFISSÃO"
        },
        {
            "type": "polaroid",
            "img": IMG_DIR / "c5_e.jpg",
            "x": 1570, "y": 740,
            "w": 290, "h": 340,
            "title": "TOM FORD & DOMENICO",
            "sub": "RESSURREIÇÃO DO LUXO & ERA PORNO-CHIC",
            "badge": "RENASCENÇA",
            "angle": -2
        }
    ]
    render_act_cover(
        act_num=5,
        act_title="QUATRO TIROS NA VIA PALESTRO",
        act_subtitle="A manhã sangrenta de 27 de março de 1995, o diário com 'PARADEISOS', o julgamento da Viúva Negra e o renascimento com Tom Ford.",
        period="1994 – 1998",
        time_str="⏱️ 12:36 — 15:45",
        coords="45°28'N 9°12'E · MILÃO, ITÁLIA",
        act_code="ATO-05-CRIME",
        elements=ato5_elements,
        out_path=CAPAS_DIR / "capa_ato5.jpg"
    )

    print("\n🎉 Todas as 5 capas forenses personalizadas foram geradas com sucesso!")

if __name__ == "__main__":
    main()
