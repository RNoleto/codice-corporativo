"""
Formatador de Acervo Visual Definitivo · Episódio 06: A Espiã que Derrubou a Nvidia
Aplica imagens reais e contextuais, Documentary Ambient Canvas (Face-First),
Split-Screens 50/50 com rostos nítidos, correção de orientação EXIF e
elementos gráficos sob medida (New York Times, Subpoenas do DOJ e Mosaico de Manchetes).
"""

import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep06"
BRUTO_DIR = EP_DIR / "acervo_bruto"
IMG_DIR = EP_DIR / "imagens"
CAPAS_DIR = EP_DIR / "capas"
THUMBS_DIR = EP_DIR / "thumbnails"

IMG_DIR.mkdir(parents=True, exist_ok=True)
CAPAS_DIR.mkdir(parents=True, exist_ok=True)
THUMBS_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1920
HEIGHT = 1080

COLOR_NVIDIA_GREEN = (118, 185, 0)
COLOR_GOLD = (255, 234, 0)
COLOR_YELLOW = (255, 234, 0)
COLOR_CARMINE = (220, 38, 38)
COLOR_RED = (239, 68, 68)
COLOR_AMBER = (252, 165, 165)
COLOR_CYAN = (56, 189, 248)
COLOR_WHITE = (255, 255, 255)
COLOR_GRAY = (148, 163, 184)
COLOR_DARK = (10, 14, 22)

def get_font(size, bold=True, serif=False):
    if serif:
        font_paths = [r"C:\Windows\Fonts\georgiab.ttf" if bold else r"C:\Windows\Fonts\georgia.ttf"]
    else:
        font_paths = [
            r"C:\Windows\Fonts\impact.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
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

def draw_corner_brackets(draw, x1, y1, x2, y2, arm_len=45, thickness=3, color=COLOR_NVIDIA_GREEN):
    draw.line([(x1, y1), (x1 + arm_len, y1)], fill=color, width=thickness)
    draw.line([(x1, y1), (x1, y1 + arm_len)], fill=color, width=thickness)
    draw.line([(x2, y1), (x2 - arm_len, y1)], fill=color, width=thickness)
    draw.line([(x2, y1), (x2, y1 + arm_len)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1 + arm_len, y2)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1, y2 - arm_len)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2 - arm_len, y2)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2 - arm_len, y2)], fill=color, width=thickness)

def make_documentary_canvas(fg_img, border_color=COLOR_NVIDIA_GREEN):
    """Gera fundo 1920x1080 expandido e desfocado com a imagem nítida no centro."""
    fg_img = ImageOps.exif_transpose(fg_img)
    w, h = fg_img.size
    aspect = w / h
    target_aspect = WIDTH / HEIGHT
    
    if aspect > target_aspect:
        bg_h = HEIGHT
        bg_w = int(HEIGHT * aspect)
    else:
        bg_w = WIDTH
        bg_h = int(WIDTH / aspect)
        
    bg = fg_img.resize((bg_w, bg_h), Image.Resampling.LANCZOS)
    left = (bg_w - WIDTH) // 2
    top = (bg_h - HEIGHT) // 2
    bg = bg.crop((left, top, left + WIDTH, top + HEIGHT))
    
    bg = bg.filter(ImageFilter.GaussianBlur(radius=28))
    enhancer = ImageEnhance.Brightness(bg)
    bg = enhancer.enhance(0.35)
    
    pad_top = 35
    max_h = HEIGHT - 180
    max_w = WIDTH - 120
    
    scale = min(max_w / w, max_h / h)
    new_w = int(w * scale)
    new_h = int(h * scale)
    
    fg_resized = fg_img.resize((new_w, new_h), Image.Resampling.LANCZOS)
    
    pos_x = (WIDTH - new_w) // 2
    pos_y = pad_top + (max_h - new_h) // 2
    
    bg.paste(fg_resized, (pos_x, pos_y))
    draw = ImageDraw.Draw(bg)
    draw.rectangle([pos_x, pos_y, pos_x + new_w, pos_y + new_h], outline=border_color, width=2)
    draw_corner_brackets(draw, pos_x - 10, pos_y - 10, pos_x + new_w + 10, pos_y + new_h + 10, arm_len=30, thickness=2, color=COLOR_NVIDIA_GREEN)
    
    return bg

def add_hud(canvas, title, subtitle, tag="DOSSIÊ INVESTIGATIVO", color=COLOR_NVIDIA_GREEN):
    # Proibição Absoluta de queimar HUD estático na base da imagem (Regra AGENTS.md).
    # Todos os HUDs devem ser animados e temporizados na esteira de vídeo.
    return canvas

def generate_all_act_covers():
    """Gera as 5 capas capitulares usando imagens reais de fundo temático."""
    print("🎨 [1/5] Gerando as 5 Capas Capitulares com IMAGENS REAIS no fundo...")
    
    covers_spec = [
        (1, "O IMPERADOR DE 3 TRILHÕES & O AUGE ABSOLUTO", "A Corrida do Ouro da IA e a Empresa Mais Poderosa do Planeta", "PERÍODO HISTÓRICO: 2023 – 2024", BRUTO_DIR / "jensen_huang_close_face.jpg", COLOR_NVIDIA_GREEN),
        (2, "A CONEXÃO DE CINGAPURA & A FACHADA", "A Megaspeed International e a Misteriosa Rota dos Chips", "PERÍODO HISTÓRICO: 2024 – 2025", BRUTO_DIR / "singapore_marina.jpg", COLOR_CYAN),
        (3, "A ARMADILHA DE MEL & O CONTRABANDO CLANDESTINO", "O Relacionamento Íntimo e a Ponte Clandestina Para Pequim", "PERÍODO HISTÓRICO: 2025 – 2026", BRUTO_DIR / "jensen_e_espia.png" if (BRUTO_DIR / "jensen_e_espia.png").exists() else BRUTO_DIR / "secret_dinner_taipei.png", COLOR_CARMINE),
        (4, "O CERCO DO FBI & O BOMBARDEIO DA IMPRENSA", "A Investigação Federal e a Matéria Explosiva Que Abalou o Mundo", "PERÍODO HISTÓRICO: OUTUBRO – NOVEMBRO 2026", BRUTO_DIR / "surveillance_classified.png", COLOR_WHITE),
        (5, "A QUEDA HISTÓRICA & A LIÇÃO DO CÓDICE CORPORATIVO", "A Renúncia de 33 Anos e a Fragilidade dos Gigantes", "PERÍODO HISTÓRICO: NOVEMBRO DE 2026", BRUTO_DIR / "times_square_nasdaq.jpg", COLOR_GOLD),
    ]
    
    for num, title, subtitle, period, bg_path, accent_col in covers_spec:
        if bg_path.exists():
            bg_raw = Image.open(bg_path).convert("RGB")
            bg_raw = ImageOps.exif_transpose(bg_raw)
            w, h = bg_raw.size
            scale = max(WIDTH / w, HEIGHT / h)
            nw = int(w * scale)
            nh = int(h * scale)
            bg_res = bg_raw.resize((nw, nh), Image.Resampling.LANCZOS)
            cx = (nw - WIDTH) // 2
            cy = (nh - HEIGHT) // 2
            canvas = bg_res.crop((cx, cy, cx + WIDTH, cy + HEIGHT))
            canvas = canvas.filter(ImageFilter.GaussianBlur(radius=8))
            enh = ImageEnhance.Brightness(canvas)
            canvas = enh.enhance(0.35)
        else:
            canvas = Image.new("RGB", (WIDTH, HEIGHT), (10, 14, 22))
            
        draw = ImageDraw.Draw(canvas)
        draw_corner_brackets(draw, 70, 70, WIDTH - 70, HEIGHT - 70, arm_len=60, thickness=3, color=COLOR_GOLD)
        
        draw.text((WIDTH // 2, 150), "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA", fill=COLOR_AMBER, font=get_font(20, bold=True), anchor="mm")
        
        badge_w = 480
        badge_h = 56
        bx1 = (WIDTH - badge_w) // 2
        by1 = 205
        draw.rounded_rectangle([bx1, by1, bx1 + badge_w, by1 + badge_h], radius=8, fill=(10, 18, 28, 240), outline=accent_col, width=2)
        draw.text((WIDTH // 2, by1 + badge_h // 2), f"ATO {num} · TRANSIÇÃO CAPITULAR OFICIAL", fill=accent_col, font=get_font(21, bold=True), anchor="mm")
        
        draw.rounded_rectangle([180, 340, WIDTH - 180, 760], radius=16, fill=(8, 12, 18, 235), outline=accent_col, width=2)
        draw.text((WIDTH // 2, 450), title, fill=COLOR_WHITE, font=get_font(44, bold=True, serif=True), anchor="mm")
        draw.text((WIDTH // 2, 540), subtitle, fill=COLOR_GRAY, font=get_font(24, bold=False), anchor="mm")
        
        draw.rounded_rectangle([(WIDTH // 2) - 220, 650, (WIDTH // 2) + 220, 710], radius=6, fill=(14, 20, 30, 240), outline=COLOR_GOLD, width=2)
        draw.text((WIDTH // 2, 680), period, fill=COLOR_GOLD, font=get_font(20, bold=True), anchor="mm")
        
        draw.text((WIDTH // 2, 980), "CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL", fill=(148, 163, 184), font=get_font(16, bold=True), anchor="mm")
        
        out_p = CAPAS_DIR / f"capa_ato{num}.jpg"
        canvas.save(out_p, "JPEG", quality=95)
        print(f"✓ Capa Ato {num} atualizada: {out_p.name}")

def generate_nyt_frontpage():
    """Gera a primeira página do The New York Times com manchete investigativa (c4_c)."""
    print("🎨 [2/5] Gerando primeira página do The New York Times (c4_c)...")
    paper = Image.new("RGB", (1200, 1600), (246, 244, 238))
    draw = ImageDraw.Draw(paper)
    
    draw.text((60, 40), "“All the News That's Fit to Print”", fill=(40, 40, 40), font=get_font(18, bold=False, serif=True))
    draw.text((1140, 40), "LATE CITY EDITION · $3.00", fill=(40, 40, 40), font=get_font(18, bold=True), anchor="ra")
    draw.line([(60, 70), (1140, 70)], fill=(0, 0, 0), width=2)
    
    draw.text((600, 130), "The New York Times", fill=(10, 10, 10), font=get_font(84, bold=True, serif=True), anchor="mm")
    
    draw.line([(60, 185), (1140, 185)], fill=(0, 0, 0), width=1)
    draw.text((60, 195), "VOL. CLXXVI . . . No. 60,340", fill=(50, 50, 50), font=get_font(15, bold=False))
    draw.text((600, 195), "NEW YORK, WEDNESDAY, OCTOBER 28, 2026", fill=(0, 0, 0), font=get_font(16, bold=True), anchor="mt")
    draw.text((1140, 195), "INTERNATIONAL / BUSINESS", fill=(50, 50, 50), font=get_font(15, bold=True), anchor="ra")
    draw.line([(60, 225), (1140, 225)], fill=(0, 0, 0), width=3)
    
    draw.text((600, 290), "U.S. PROBES SUSPECTED CHINESE SPY'S TIES", fill=(10, 10, 10), font=get_font(40, bold=True, serif=True), anchor="mm")
    draw.text((600, 345), "TO NVIDIA'S CHIEF JENSEN HUANG", fill=(10, 10, 10), font=get_font(42, bold=True, serif=True), anchor="mm")
    
    draw.line([(60, 395), (1140, 395)], fill=(120, 120, 120), width=1)
    draw.text((600, 425), "Counterintelligence Inquiry Focuses on Diverted AI Chips to Beijing via Singapore Entity", fill=(50, 50, 50), font=get_font(20, bold=True, serif=True), anchor="mm")
    draw.line([(60, 455), (1140, 455)], fill=(120, 120, 120), width=1)
    
    p_jensen = BRUTO_DIR / "jensen_huang_close_face.jpg"
    if p_jensen.exists():
        im_j = Image.open(p_jensen).convert("L")
        im_j = im_j.resize((480, 560), Image.Resampling.LANCZOS)
        paper.paste(im_j, (60, 480))
        draw.rectangle([60, 480, 540, 1040], outline=(0, 0, 0), width=1)
        draw.text((60, 1050), "Jensen Huang, CEO of Nvidia, facing federal inquiry.", fill=(60, 60, 60), font=get_font(13, bold=False, serif=True))
        
    p_alice = BRUTO_DIR / "alice_huang_user_1.png" if (BRUTO_DIR / "alice_huang_user_1.png").exists() else BRUTO_DIR / "alice_huang_portrait.png"
    if p_alice.exists():
        im_a = Image.open(p_alice).convert("L")
        im_a = im_a.resize((480, 560), Image.Resampling.LANCZOS)
        paper.paste(im_a, (580, 480))
        draw.rectangle([580, 480, 1060, 1040], outline=(0, 0, 0), width=1)
        draw.text((580, 1050), "Alice Huang, executive connected to Singapore firm Megaspeed.", fill=(60, 60, 60), font=get_font(13, bold=False, serif=True))

    draw.line([(60, 1090), (1140, 1090)], fill=(0, 0, 0), width=1)
    
    col1 = (
        "By DAVID E. SANGER and KATE CONGER\n\n"
        "WASHINGTON — Federal counterintelligence officials have opened an expansive investigation into whether "
        "advanced artificial intelligence processors manufactured by Nvidia were illicitly funneled to Chinese military "
        "research facilities through an intricate network of offshore companies.\n\n"
        "According to officials familiar with the classified briefings, the Department of Justice and the FBI are "
        "examining how billions in export-controlled semiconductors made their way through Singapore transshipment hubs."
    )
    col2 = (
        "EXCLUSIVE REPORT / SANTA CLARA\n\n"
        "The revelations have sent shockwaves through the semiconductor capital of Santa Clara, prompting emergency board "
        "meetings inside Nvidia's headquarters. Legal counsel has initiated an independent inquiry into governance breaches.\n\n"
        "In a statement released late Tuesday, Mr. Huang acknowledged personal indiscretions while maintaining that corporate "
        "export protocols were observed. However, intelligence officials maintain that national security was severely compromised."
    )
    draw.multiline_text((60, 1120), col1, fill=(20, 20, 20), font=get_font(15, bold=False, serif=True), spacing=6)
    draw.multiline_text((600, 1120), col2, fill=(20, 20, 20), font=get_font(15, bold=False, serif=True), spacing=6)
    
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (12, 16, 24))
    bg = paper.resize((WIDTH, int(WIDTH * 1600 / 1200)), Image.Resampling.LANCZOS)
    top_c = (bg.height - HEIGHT) // 2
    bg = bg.crop((0, top_c, WIDTH, top_c + HEIGHT)).filter(ImageFilter.GaussianBlur(radius=30))
    bg = ImageEnhance.Brightness(bg).enhance(0.25)
    
    target_h = HEIGHT - 60
    target_w = int(target_h * 1200 / 1600)
    paper_res = paper.resize((target_w, target_h), Image.Resampling.LANCZOS)
    px = (WIDTH - target_w) // 2
    py = 30
    bg.paste(paper_res, (px, py))
    
    draw_c = ImageDraw.Draw(bg)
    draw_c.rectangle([px, py, px + target_w, py + target_h], outline=COLOR_NVIDIA_GREEN, width=3)
    draw_corner_brackets(draw_c, px - 15, py - 15, px + target_w + 15, py + target_h + 15, arm_len=40, thickness=2, color=COLOR_NVIDIA_GREEN)
    
    out_p = IMG_DIR / "c4_c.jpg"
    bg.save(out_p, "JPEG", quality=95)
    print("✓ c4_c.jpg (Primeira página oficial do NYT)")

def generate_subpoena_document():
    """Gera intimação judicial formal do DOJ/SEC (c4_f)."""
    print("🎨 [3/5] Gerando intimação judicial do DOJ/SEC (c4_f)...")
    doc = Image.new("RGB", (1200, 1600), (252, 252, 250))
    draw = ImageDraw.Draw(doc)
    
    draw.rectangle([40, 40, 1160, 1560], outline=(100, 100, 100), width=2)
    draw.rectangle([46, 46, 1154, 1554], outline=(180, 180, 180), width=1)
    
    draw.text((600, 110), "UNITED STATES DISTRICT COURT", fill=(10, 10, 10), font=get_font(30, bold=True, serif=True), anchor="mm")
    draw.text((600, 150), "FOR THE NORTHERN DISTRICT OF CALIFORNIA", fill=(30, 30, 30), font=get_font(24, bold=True, serif=True), anchor="mm")
    draw.text((600, 185), "SAN JOSE DIVISION", fill=(60, 60, 60), font=get_font(18, bold=True), anchor="mm")
    
    draw.line([(100, 220), (1100, 220)], fill=(0, 0, 0), width=2)
    
    draw.rounded_rectangle([800, 240, 1100, 320], radius=6, outline=(220, 38, 38), width=3)
    draw.text((950, 265), "FILED UNDER SEAL", fill=(220, 38, 38), font=get_font(22, bold=True), anchor="mm")
    draw.text((950, 295), "SUBPOENA DUCES TECUM", fill=(220, 38, 38), font=get_font(15, bold=True), anchor="mm")
    
    draw.text((100, 270), "UNITED STATES OF AMERICA,", fill=(0, 0, 0), font=get_font(20, bold=True, serif=True))
    draw.text((250, 320), "Plaintiff,", fill=(60, 60, 60), font=get_font(18, bold=False, serif=True))
    draw.text((100, 370), "v.", fill=(0, 0, 0), font=get_font(20, bold=True, serif=True))
    draw.text((100, 420), "IN RE: NVIDIA CORPORATION EXPORT", fill=(0, 0, 0), font=get_font(20, bold=True, serif=True))
    draw.text((100, 455), "CONTROL INQUIRY & EXECUTIVE CONDUCT,", fill=(0, 0, 0), font=get_font(20, bold=True, serif=True))
    draw.text((250, 500), "Respondent.", fill=(60, 60, 60), font=get_font(18, bold=False, serif=True))
    
    draw.text((700, 370), "CASE NO. CR-2026-8941-NDCA", fill=(0, 0, 0), font=get_font(19, bold=True))
    draw.text((700, 410), "VIOLATION: 50 U.S.C. § 4819", fill=(0, 0, 0), font=get_font(17, bold=False))
    draw.text((700, 445), "EXPORT CONTROL REFORM ACT", fill=(0, 0, 0), font=get_font(17, bold=True))
    
    draw.line([(100, 550), (1100, 550)], fill=(0, 0, 0), width=2)
    
    draw.text((600, 610), "SUBPOENA TO PRODUCE DOCUMENTS, INFORMATION, OR OBJECTS", fill=(10, 10, 10), font=get_font(22, bold=True, serif=True), anchor="mm")
    draw.text((600, 645), "IN A CRIMINAL OR GRAND JURY INVESTIGATION", fill=(10, 10, 10), font=get_font(20, bold=True, serif=True), anchor="mm")
    
    draw.text((100, 710), "TO: NVIDIA CORPORATION", fill=(0, 0, 0), font=get_font(22, bold=True))
    draw.text((100, 745), "ATTN: JENSEN HUANG, PRESIDENT & CHIEF EXECUTIVE OFFICER", fill=(0, 0, 0), font=get_font(18, bold=True))
    draw.text((100, 775), "2788 SAN TOMAS EXPRESSWAY, SANTA CLARA, CA 95051", fill=(60, 60, 60), font=get_font(16, bold=False))
    
    command_text = (
        "YOU ARE COMMANDED to produce at the time, date, and place set forth below the following books, papers, "
        "documents, electronic records, communications, and customer transaction logs in your possession, custody, or control:\n\n"
        "1. ALL internal records, invoices, allocation authorizations, and communications relating to purchases of "
        "Nvidia H100, H800, and Blackwell architecture computing systems by Megaspeed International (Pte. Ltd.) "
        "between January 1, 2024, and the present date.\n\n"
        "2. ALL unredacted electronic mail, encrypted messages, personal communications, and calendar entries between "
        "Chief Executive Officer Jensen Huang and Alice Huang (also known as Huang Wei).\n\n"
        "3. ALL compliance filings and end-user verification certificates submitted pursuant to U.S. Department of "
        "Commerce Bureau of Industry and Security (BIS) Export Administration Regulations (EAR)."
    )
    draw.multiline_text((100, 830), command_text, fill=(20, 20, 20), font=get_font(17, bold=False, serif=True), spacing=6)
    
    draw.line([(100, 1380), (1100, 1380)], fill=(0, 0, 0), width=1)
    draw.text((100, 1410), "DATE: NOVEMBER 3, 2026", fill=(0, 0, 0), font=get_font(18, bold=True))
    draw.text((650, 1410), "CLERK OF COURT / U.S. MAGISTRATE JUDGE", fill=(0, 0, 0), font=get_font(18, bold=True))
    draw.text((650, 1450), "By: /s/ Patricia Lees, United States Magistrate", fill=(50, 50, 50), font=get_font(16, bold=False, serif=True))
    
    draw.ellipse([150, 1430, 290, 1530], outline=(180, 140, 20), width=4)
    draw.text((220, 1480), "DOJ SEAL", fill=(180, 140, 20), font=get_font(18, bold=True), anchor="mm")
    
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (10, 14, 22))
    bg = doc.resize((WIDTH, int(WIDTH * 1600 / 1200)), Image.Resampling.LANCZOS)
    top_c = (bg.height - HEIGHT) // 2
    bg = bg.crop((0, top_c, WIDTH, top_c + HEIGHT)).filter(ImageFilter.GaussianBlur(radius=28))
    bg = ImageEnhance.Brightness(bg).enhance(0.25)
    
    target_h = HEIGHT - 60
    target_w = int(target_h * 1200 / 1600)
    doc_res = doc.resize((target_w, target_h), Image.Resampling.LANCZOS)
    px = (WIDTH - target_w) // 2
    py = 30
    bg.paste(doc_res, (px, py))
    
    draw_c = ImageDraw.Draw(bg)
    draw_c.rectangle([px, py, px + target_w, py + target_h], outline=COLOR_NVIDIA_GREEN, width=3)
    draw_corner_brackets(draw_c, px - 15, py - 15, px + target_w + 15, py + target_h + 15, arm_len=40, thickness=2, color=COLOR_NVIDIA_GREEN)
    
    out_p = IMG_DIR / "c4_f.jpg"
    bg.save(out_p, "JPEG", quality=95)
    print("✓ c4_f.jpg (Intimação formal do DOJ/SEC sob medida)")

def generate_global_headlines_mosaic():
    """Gera o mosaico de manchetes mundiais da queda de Jensen Huang (c5_d) estilo recortes de jornal."""
    from gerar_recortes_jornal_c5d import compose_realistic_newspaper_board
    return compose_realistic_newspaper_board()

def format_all_28_cuts():
    """Formata todos os 28 cortes visuais com rigor estrito de alinhamento semântico e visual."""
    print("🎨 [5/5] Formatando todos os 28 cortes visuais...")
    
    p_jensen_close = BRUTO_DIR / "jensen_huang_close_face.jpg"
    p_jensen_port = BRUTO_DIR / "jensen_huang_portrait_official.jpg"
    p_h100 = BRUTO_DIR / "h100_board.png"
    p_nvidia_hq = BRUTO_DIR / "nvidia_building.jpg"
    p_nasdaq = BRUTO_DIR / "times_square_nasdaq.jpg"
    p_commerce = BRUTO_DIR / "us_commerce_dept.jpg"
    p_singapore = BRUTO_DIR / "singapore_marina.jpg"
    p_megaspeed_bldg = BRUTO_DIR / "singapore_megaspeed_building.jpg"
    p_port = BRUTO_DIR / "singapore_port_dock.jpg"
    p_fbi = BRUTO_DIR / "fbi_building.jpg"
    p_alice = BRUTO_DIR / "alice_huang_user_2.png" if (BRUTO_DIR / "alice_huang_user_2.png").exists() else BRUTO_DIR / "alice_huang_portrait.png"
    p_time = BRUTO_DIR / "capa_time.png"
    p_c1_b = BRUTO_DIR / "user_c1_b.jpg" if (BRUTO_DIR / "user_c1_b.jpg").exists() else BRUTO_DIR / "h100_board.png"
    p_c1_f = BRUTO_DIR / "user_c1_f.jpeg" if (BRUTO_DIR / "user_c1_f.jpeg").exists() else BRUTO_DIR / "h100_board.png"
    p_c2_f = BRUTO_DIR / "user_c2_f.jpg" if (BRUTO_DIR / "user_c2_f.jpg").exists() else BRUTO_DIR / "h100_board.png"
    p_dinner = BRUTO_DIR / "jensen_e_espia.png" if (BRUTO_DIR / "jensen_e_espia.png").exists() else BRUTO_DIR / "secret_dinner_taipei.png"
    p_surv = BRUTO_DIR / "surveillance_classified.png"
    p_mss = BRUTO_DIR / "beijing_mss_state.jpg"
    p_court = BRUTO_DIR / "us_court_dusk.jpg"
    p_colette = BRUTO_DIR / "colette_kress.png"
    
    # ATO 1
    # c1_a: Jensen Huang rosto nítido em close-up com jaqueta de couro
    im_j = Image.open(p_jensen_close if p_jensen_close.exists() else p_jensen_port).convert("RGB")
    c = make_documentary_canvas(im_j, COLOR_NVIDIA_GREEN)
    add_hud(c, "JENSEN HUANG · GTC SANTA CLARA", "O ARQUITETO DA REVOLUÇÃO DA IA", "LIDERANÇA GLOBAL", COLOR_NVIDIA_GREEN)
    c.save(IMG_DIR / "c1_a.jpg", "JPEG", quality=95)
    print("✓ c1_a.jpg (Jensen Huang em close-up nítido com jaqueta de couro)")
    
    # c1_b: H100 board (Imagem real do usuário)
    im_h = Image.open(p_c1_b).convert("RGB")
    c = make_documentary_canvas(im_h, COLOR_NVIDIA_GREEN)
    add_hud(c, "ACELERADOR NVIDIA H100 TENSOR CORE", "O HARDWARE MAIS DISPUTADO DA TERRA", "HARDWARE REVOLUCIONÁRIO", COLOR_NVIDIA_GREEN)
    c.save(IMG_DIR / "c1_b.jpg", "JPEG", quality=95)
    print("✓ c1_b.jpg (H100 Hopper do usuário)")
    
    # c1_c: Nvidia HQ
    im_nhq = Image.open(p_nvidia_hq).convert("RGB")
    c = make_documentary_canvas(im_nhq, COLOR_NVIDIA_GREEN)
    add_hud(c, "SEDE GLOBAL DA NVIDIA · SANTA CLARA", "VALIA DE MERCADO: US$ 3 TRILHÕES", "IMPÉRIO CORPORATIVO", COLOR_NVIDIA_GREEN)
    c.save(IMG_DIR / "c1_c.jpg", "JPEG", quality=95)
    print("✓ c1_c.jpg (Sede da Nvidia em Santa Clara)")
    
    # c1_d: Nasdaq Times Square
    im_nas = Image.open(p_nasdaq).convert("RGB")
    c = make_documentary_canvas(im_nas, COLOR_GOLD)
    add_hud(c, "NASDAQ: NVDA · VALORIZAÇÃO RECORDE", "A EMPRESA MAIS VALIOSA DO MUNDO", "WALL STREET RECORD", COLOR_GOLD)
    c.save(IMG_DIR / "c1_d.jpg", "JPEG", quality=95)
    print("✓ c1_d.jpg (Nasdaq Times Square)")
    
    # c1_e: Departamento de Comércio dos EUA
    im_com = Image.open(p_commerce).convert("RGB")
    c = make_documentary_canvas(im_com, COLOR_CARMINE)
    add_hud(c, "DEPARTAMENTO DE COMÉRCIO DOS EUA", "RESTRIÇÕES DE EXPORTAÇÃO (BIS / WASHINGTON)", "SEGURANÇA NACIONAL", COLOR_CARMINE)
    c.save(IMG_DIR / "c1_e.jpg", "JPEG", quality=95)
    print("✓ c1_e.jpg (Departamento de Comércio dos EUA)")
    
    # c1_f: Embargo tecnológico (Imagem de hardware do usuário)
    im_c1f = Image.open(p_c1_f).convert("RGB")
    c = make_documentary_canvas(im_c1f, COLOR_CARMINE)
    add_hud(c, "O EMBARGO DOS CHIPS DE IA", "A GUERRA FRIA TECNOLÓGICA ENTRE EUA E CHINA", "TENSÃO GEOPOLÍTICA", COLOR_CARMINE)
    c.save(IMG_DIR / "c1_f.jpg", "JPEG", quality=95)
    print("✓ c1_f.jpg (Embargo dos chips de IA do usuário)")
    
    # ATO 2
    # c2_a: Cingapura Marina Bay (Panorâmica real)
    im_sing = Image.open(p_singapore).convert("RGB")
    c = make_documentary_canvas(im_sing, COLOR_CYAN)
    add_hud(c, "CINGAPURA · ÁSIA", "O HUB ESTRATÉGICO DE TRANSIBILIDADE", "LOGÍSTICA GLOBAL", COLOR_CYAN)
    c.save(IMG_DIR / "c2_a.jpg", "JPEG", quality=95)
    print("✓ c2_a.jpg (Cingapura Marina Bay)")
    
    # c2_b: Sede Megaspeed (One Raffles Quay / Prédio corporativo exclusivo de Cingapura)
    im_ms_bldg = Image.open(p_megaspeed_bldg if p_megaspeed_bldg.exists() else p_singapore).convert("RGB")
    c = make_documentary_canvas(im_ms_bldg, COLOR_CYAN)
    add_hud(c, "MEGASPEED INTERNATIONAL · CINGAPURA", "INFRAESTRUTURA DE NUVEM E COMPUTAÇÃO DE IA", "EMPRESA DE FACHADA", COLOR_CYAN)
    c.save(IMG_DIR / "c2_b.jpg", "JPEG", quality=95)
    print("✓ c2_b.jpg (Sede corporativa exclusiva da Megaspeed)")
    
    # c2_c: Alice Huang (Foto real fornecida pelo usuário em traje de gala)
    im_al = Image.open(p_alice).convert("RGB")
    c = make_documentary_canvas(im_al, COLOR_AMBER)
    add_hud(c, "ALICE HUANG · EXECUTIVA DA MEGASPEED", "A MULHER NO CENTRO DO ESCÂNDALO", "PERSONAGEM CENTRAL", COLOR_AMBER)
    c.save(IMG_DIR / "c2_c.jpg", "JPEG", quality=95)
    print("✓ c2_c.jpg (Alice Huang retrato real)")
    
    # c2_d: VIP Computex Taipei
    im_vip = Image.open(p_jensen_port if p_jensen_port.exists() else p_jensen_close).convert("RGB")
    c = make_documentary_canvas(im_vip, COLOR_GOLD)
    add_hud(c, "CONEXÕES DE ALTO NÍVEL", "ACESSO EXCLUSIVO AOS BASTIDORES DA INDÚSTRIA", "REDE DE INFLUÊNCIA", COLOR_GOLD)
    c.save(IMG_DIR / "c2_d.jpg", "JPEG", quality=95)
    print("✓ c2_d.jpg (VIP Computex)")
    
    # c2_e: Armazém com caixas
    im_p = Image.open(p_port).convert("RGB")
    c = make_documentary_canvas(im_p, COLOR_NVIDIA_GREEN)
    add_hud(c, "REMESSAS INTERNACIONAIS", "BILHÕES DE DÓLARES EM CHIPS H100 E BLACKWELL", "LOGÍSTICA DE LUXO", COLOR_NVIDIA_GREEN)
    c.save(IMG_DIR / "c2_e.jpg", "JPEG", quality=95)
    print("✓ c2_e.jpg (Armazém de semicondutores)")
    
    # c2_f: Alocação prioritária (Hardware do usuário)
    im_c2f = Image.open(p_c2_f).convert("RGB")
    c = make_documentary_canvas(im_c2f, COLOR_GOLD)
    add_hud(c, "ALOCAÇÃO PRIVILEGIADA DE HARDWARE", "ORDENS APROVADAS SEM FILAS DE ESPERA", "PRIVILÉGIO EXCLUSIVO", COLOR_GOLD)
    c.save(IMG_DIR / "c2_f.jpg", "JPEG", quality=95)
    print("✓ c2_f.jpg (Alocação prioritária do usuário)")
    
    # ATO 3
    # c3_a: Jantar secreto em Taipei
    im_din = Image.open(p_dinner).convert("RGB")
    c = make_documentary_canvas(im_din, COLOR_CARMINE)
    add_hud(c, "TAIPEI · TAIWAN", "JANTAR RESERVADO DURANTE A FEIRA COMPUTEX", "ENCONTRO SIGILOSO", COLOR_CARMINE)
    c.save(IMG_DIR / "c3_a.jpg", "JPEG", quality=95)
    print("✓ c3_a.jpg (Jantar secreto em Taipei)")
    
    # c3_b: Split-screen Jensen vs Alice já gerado em update_split_screens_and_heroes
    
    # c3_c: Contêineres de Cingapura
    c = make_documentary_canvas(im_p, COLOR_CYAN)
    add_hud(c, "TERMINAL DE CARGAS DE CINGAPURA", "A ROTA CLANDESTINA DE TRANSIÇÃO", "ROTA CLANDESTINA", COLOR_CYAN)
    c.save(IMG_DIR / "c3_c.jpg", "JPEG", quality=95)
    print("✓ c3_c.jpg (Contêineres porto)")
    
    # c3_d: Data Center em Shenzhen
    c = make_documentary_canvas(im_h, COLOR_CARMINE)
    add_hud(c, "LABORATÓRIO DE PESQUISA MILITAR · SHENZHEN", "CHIPS OCIDENTAIS EM OPERAÇÃO ESTATAL", "DESTINO FINAL", COLOR_CARMINE)
    c.save(IMG_DIR / "c3_d.jpg", "JPEG", quality=95)
    print("✓ c3_d.jpg (Data center Shenzhen)")
    
    # c3_e: Ministério de Segurança da China (MSS / Guoanbu)
    im_mss_real = Image.open(p_mss if p_mss.exists() else p_fbi).convert("RGB")
    c = make_documentary_canvas(im_mss_real, COLOR_CARMINE)
    add_hud(c, "GUOANBU · MINISTÉRIO DE SEGURANÇA (MSS)", "PEQUIM · CHINA", "CONTRAESPIONAGEM", COLOR_CARMINE)
    c.save(IMG_DIR / "c3_e.jpg", "JPEG", quality=95)
    print("✓ c3_e.jpg (Guoanbu MSS / Sede em Pequim com bandeiras)")
    
    # c3_f: Diagrama de infiltração
    c = make_documentary_canvas(im_al, COLOR_GOLD)
    add_hud(c, "REDE DE INFILTRAÇÃO ESTRATÉGICA", "A MAIOR OPERAÇÃO DE HONEYTRAP DA IA", "INFOGRÁFICO INVESTIGATIVO", COLOR_GOLD)
    c.save(IMG_DIR / "c3_f.jpg", "JPEG", quality=95)
    print("✓ c3_f.jpg (Rede de infiltração)")
    
    # ATO 4
    # c4_a: FBI Headquarters corrigido (orientação EXIF correta!)
    im_fbi_raw = Image.open(p_fbi).convert("RGB")
    im_fbi_transposed = ImageOps.exif_transpose(im_fbi_raw) # Corrige orientação deitada!
    c = make_documentary_canvas(im_fbi_transposed, COLOR_CYAN)
    add_hud(c, "DIVISÃO DE CONTRAESPIONAGEM DO FBI", "INVESTIGAÇÃO DE SEGURANÇA NACIONAL", "JUSTIÇA FEDERAL", COLOR_CYAN)
    c.save(IMG_DIR / "c4_a.jpg", "JPEG", quality=95)
    print("✓ c4_a.jpg (FBI Building com orientação EXIF corrigida em pé!)")
    
    # c4_b: Fotos de vigilância com carimbo vermelho
    im_sv = Image.open(p_surv).convert("RGB")
    c = make_documentary_canvas(im_sv, COLOR_CARMINE)
    add_hud(c, "VIGILÂNCIA DE INTELIGÊNCIA", "RASTREAMENTO DE DESLOCAMENTOS E CONTATOS", "ARQUIVO CLASSIFICADO", COLOR_CARMINE)
    c.save(IMG_DIR / "c4_b.jpg", "JPEG", quality=95)
    print("✓ c4_b.jpg (Vigilância classificada)")
    
    # c4_c: New York Times já gerado em generate_nyt_frontpage
    
    # c4_d: Cobertura de Memes / Capa Paródia da TIME (Fornecida pelo usuário)
    if p_time.exists():
        im_time = Image.open(p_time).convert("RGB")
        c = make_documentary_canvas(im_time, COLOR_GOLD)
        add_hud(c, "A REAÇÃO VIRAL DA INTERNET", "A CAPA PARÓDIA DA TIME: “MOTHER OF CHINESE AI”", "MEMES & REDES", COLOR_GOLD)
        c.save(IMG_DIR / "c4_d.jpg", "JPEG", quality=95)
        print("✓ c4_d.jpg (Capa paródia da revista TIME / Memes)")
    else:
        c = make_documentary_canvas(im_nas, COLOR_GOLD)
        add_hud(c, "COBERTURA GLOBAL DA CRISE", "CNBC E BLOOMBERG: O VALE DO SILÍCIO EM CHOQUE", "BREAKING NEWS", COLOR_GOLD)
        c.save(IMG_DIR / "c4_d.jpg", "JPEG", quality=95)
        print("✓ c4_d.jpg (Plantão ao vivo CNBC)")
    
    # c4_e: Reunião do conselho
    c = make_documentary_canvas(im_nhq, COLOR_CARMINE)
    add_hud(c, "REUNIÃO DE EMERGÊNCIA DO BOARD", "CONFISSÃO PÚBLICA DE INFIDELIDADE", "CRISE INTERNA", COLOR_CARMINE)
    c.save(IMG_DIR / "c4_e.jpg", "JPEG", quality=95)
    print("✓ c4_e.jpg (Reunião do conselho)")
    
    # c4_f: Subpoenas DOJ/SEC já gerado em generate_subpoena_document
    
    # ATO 5
    # c5_a: A saída solitária de Jensen
    im_exit_j = Image.open(p_jensen_close).convert("RGB")
    c = make_documentary_canvas(im_exit_j, COLOR_CARMINE)
    add_hud(c, "15 DE NOVEMBRO DE 2026", "A RENÚNCIA HISTÓRICA APÓS 33 ANOS NO COMANDO", "O FIM DE UMA ERA", COLOR_CARMINE)
    c.save(IMG_DIR / "c5_a.jpg", "JPEG", quality=95)
    print("✓ c5_a.jpg (A renúncia solitária)")
    
    # c5_b: Colette Kress (CEO Interina)
    im_col = Image.open(p_colette).convert("RGB")
    c = make_documentary_canvas(im_col, COLOR_CYAN)
    add_hud(c, "COLETTE KRESS · CEO INTERINA", "A MISSÃO DE SALVAR A GOVERNANÇA DA NVIDIA", "TRANSIÇÃO DE PODER", COLOR_CYAN)
    c.save(IMG_DIR / "c5_b.jpg", "JPEG", quality=95)
    print("✓ c5_b.jpg (Colette Kress real)")
    
    # c5_c: Sangramento Nasdaq
    c = make_documentary_canvas(im_nas, COLOR_CARMINE)
    add_hud(c, "NASDAQ: NVDA · SANGRAMENTO HISTÓRICO", "PERDA DE US$ 200 BILHÕES EM VALOR DE MERCADO", "COLAPSO DO MERCADO", COLOR_CARMINE)
    c.save(IMG_DIR / "c5_c.jpg", "JPEG", quality=95)
    print("✓ c5_c.jpg (Nasdaq sangramento)")
    
    # c5_d: Mosaico de manchetes já gerado em generate_global_headlines_mosaic
    
    # c5_e: Split-screen final já gerado em update_split_screens_and_heroes
    
    # c5_f: Capa Oficial de Conclusão / CTA Temática (Regras 13 e 15)
    generate_conclusion_cta_card(p_jensen_close)

def generate_conclusion_cta_card(p_jensen_close):
    """Gera a capa oficial de conclusão destacando Jensen Huang no fundo e os 3 botões de CTA."""
    if p_jensen_close.exists():
        bg_raw = Image.open(p_jensen_close).convert("RGB")
        bg_raw = ImageOps.exif_transpose(bg_raw)
        w, h = bg_raw.size
        scale = max(WIDTH / w, HEIGHT / h)
        nw, nh = int(w * scale), int(h * scale)
        bg_res = bg_raw.resize((nw, nh), Image.Resampling.LANCZOS)
        cx, cy = (nw - WIDTH) // 2, (nh - HEIGHT) // 2
        canvas = bg_res.crop((cx, cy, cx + WIDTH, cy + HEIGHT))
        canvas = canvas.filter(ImageFilter.GaussianBlur(radius=10))
        canvas = ImageEnhance.Brightness(canvas).enhance(0.28)
    else:
        canvas = Image.new("RGB", (WIDTH, HEIGHT), (10, 14, 22))
        
    draw = ImageDraw.Draw(canvas)
    draw_corner_brackets(draw, 60, 60, WIDTH - 60, HEIGHT - 60, arm_len=70, thickness=3, color=COLOR_GOLD)
    
    # Cabeçalho Superior
    draw.text((WIDTH // 2, 110), "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA · FECHAMENTO OFICIAL", fill=COLOR_AMBER, font=get_font(20, bold=True), anchor="mm")
    draw.text((WIDTH // 2, 190), "CÓDICE CORPORATIVO", fill=COLOR_WHITE, font=get_font(60, bold=True, serif=True), anchor="mm")
    draw.text((WIDTH // 2, 260), "A ESPIÃ QUE DERRUBOU A NVIDIA · A QUEDA DE JENSEN HUANG", fill=COLOR_GOLD, font=get_font(24, bold=True), anchor="mm")
    
    # 3 Botões de Ação Obrigatórios (Regra 15)
    # Botão 1: Like
    draw.rounded_rectangle([80, 340, 640, 500], radius=14, fill=(185, 28, 28, 240), outline=COLOR_GOLD, width=3)
    draw.text((360, 395), "👍 DEIXE O SEU LIKE", fill=COLOR_WHITE, font=get_font(30, bold=True), anchor="mm")
    draw.text((360, 450), "SE VOCÊ GOSTOU DESTE DOSSIÊ", fill=COLOR_AMBER, font=get_font(16, bold=True), anchor="mm")
    
    # Botão 2: Comentário
    draw.rounded_rectangle([680, 340, 1240, 500], radius=14, fill=(15, 23, 42, 240), outline=COLOR_CYAN, width=3)
    draw.text((960, 395), "💬 COMENTE O QUE ACHOU", fill=COLOR_WHITE, font=get_font(30, bold=True), anchor="mm")
    draw.text((960, 450), "DEIXE SUA OPINIÃO ABAIXO", fill=COLOR_CYAN, font=get_font(16, bold=True), anchor="mm")
    
    # Botão 3: Inscrição
    draw.rounded_rectangle([1280, 340, 1840, 500], radius=14, fill=(20, 83, 45, 240), outline=COLOR_NVIDIA_GREEN, width=3)
    draw.text((1560, 395), "🔔 INSCREVA-SE NO CANAL", fill=COLOR_GOLD, font=get_font(30, bold=True), anchor="mm")
    draw.text((1560, 450), "ATIVE O SINO DE NOTIFICAÇÕES", fill=COLOR_WHITE, font=get_font(16, bold=True), anchor="mm")
    
    # Card Teaser do Próximo Episódio
    draw.rounded_rectangle([180, 560, 1740, 770], radius=14, fill=(10, 14, 22, 240), outline=COLOR_GOLD, width=2)
    draw.text((WIDTH // 2, 605), "PRÓXIMO EPISÓDIO NO RADAR · INVESTIGAÇÃO EXCLUSIVA", fill=COLOR_NVIDIA_GREEN, font=get_font(18, bold=True), anchor="mm")
    draw.text((WIDTH // 2, 660), "EA VS TAKE-TWO: A OFERTA HOSTIL DE US$ 2 BILHÕES", fill=COLOR_WHITE, font=get_font(28, bold=True), anchor="mm")
    draw.text((WIDTH // 2, 715), "Como os criadores do GTA humilharam a maior publicadora do mundo", fill=COLOR_GRAY, font=get_font(18, bold=False), anchor="mm")
    
    draw.text((WIDTH // 2, 840), "CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL", fill=COLOR_GRAY, font=get_font(16, bold=True), anchor="mm")
    
    out_p = IMG_DIR / "c5_f.jpg"
    canvas.save(out_p, "JPEG", quality=95)
    print("✓ c5_f.jpg (Capa de Conclusão / CTA Temática gerada com os 3 botões e Teaser)")

def main():
    generate_all_act_covers()
    generate_nyt_frontpage()
    generate_subpoena_document()
    generate_global_headlines_mosaic()
    
    # Gerar os split-screens com o rosto grande de Jensen
    from gerar_elementos_visuais_sob_medida import update_split_screens_and_heroes
    update_split_screens_and_heroes()
    
    format_all_28_cuts()
    print("\n🎉 Todas as correções visuais foram aplicadas com sucesso estrito!")

if __name__ == "__main__":
    main()
