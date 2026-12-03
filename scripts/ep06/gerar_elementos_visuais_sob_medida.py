"""
Gerador de Elementos Visuais Sob Medida · Episódio 06: A Espiã que Derrubou a Nvidia
Gera:
1. Capa realística do The New York Times (c4_c)
2. Intimação judicial formal do DOJ e SEC (c4_f)
3. Painel de manchetes mundiais da queda de Jensen Huang (c5_d)
4. As 5 capas capitulares com imagens reais de fundo temático
5. Miniatura oficial de alto CTR com o rosto nítido de Jensen Huang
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

def draw_corner_brackets(draw, x1, y1, x2, y2, arm_len=45, thickness=3, color=COLOR_GOLD):
    draw.line([(x1, y1), (x1 + arm_len, y1)], fill=color, width=thickness)
    draw.line([(x1, y1), (x1, y1 + arm_len)], fill=color, width=thickness)
    draw.line([(x2, y1), (x2 - arm_len, y1)], fill=color, width=thickness)
    draw.line([(x2, y1), (x2, y1 + arm_len)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1 + arm_len, y2)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1, y2 - arm_len)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2 - arm_len, y2)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2 - arm_len, y2)], fill=color, width=thickness)

def generate_nyt_frontpage():
    """Gera a primeira página do The New York Times com manchete investigativa (c4_c)."""
    paper = Image.new("RGB", (1200, 1600), (246, 244, 238)) # Tom envelhecido leve de jornal
    draw = ImageDraw.Draw(paper)
    
    # 1. Cabeçalho / Ears
    draw.text((60, 40), "“All the News That's Fit to Print”", fill=(40, 40, 40), font=get_font(18, bold=False, serif=True))
    draw.text((1140, 40), "LATE CITY EDITION · $3.00", fill=(40, 40, 40), font=get_font(18, bold=True), anchor="ra")
    draw.line([(60, 70), (1140, 70)], fill=(0, 0, 0), width=2)
    
    # 2. Logotipo clássico do The New York Times
    draw.text((600, 130), "The New York Times", fill=(10, 10, 10), font=get_font(84, bold=True, serif=True), anchor="mm")
    
    # 3. Barra de data
    draw.line([(60, 185), (1140, 185)], fill=(0, 0, 0), width=1)
    draw.text((60, 195), "VOL. CLXXVI . . . No. 60,340", fill=(50, 50, 50), font=get_font(15, bold=False))
    draw.text((600, 195), "NEW YORK, WEDNESDAY, OCTOBER 28, 2026", fill=(0, 0, 0), font=get_font(16, bold=True), anchor="mt")
    draw.text((1140, 195), "INTERNATIONAL / BUSINESS", fill=(50, 50, 50), font=get_font(15, bold=True), anchor="ra")
    draw.line([(60, 225), (1140, 225)], fill=(0, 0, 0), width=3)
    
    # 4. Super Manchete de Impacto
    draw.text((600, 290), "U.S. PROBES SUSPECTED CHINESE SPY'S TIES", fill=(10, 10, 10), font=get_font(42, bold=True, serif=True), anchor="mm")
    draw.text((600, 345), "TO NVIDIA'S CHIEF JENSEN HUANG", fill=(10, 10, 10), font=get_font(44, bold=True, serif=True), anchor="mm")
    
    draw.line([(60, 395), (1140, 395)], fill=(120, 120, 120), width=1)
    
    # 5. Submanchete
    draw.text((600, 425), "Counterintelligence Inquiry Focuses on Diverted AI Chips to Beijing via Singapore Entity", fill=(50, 50, 50), font=get_font(21, bold=True, serif=True), anchor="mm")
    draw.line([(60, 455), (1140, 455)], fill=(120, 120, 120), width=1)
    
    # 6. Foto de Jensen Huang e Alice Huang no jornal
    p_jensen = BRUTO_DIR / "jensen_huang_close_face.jpg"
    if p_jensen.exists():
        im_j = Image.open(p_jensen).convert("L") # Escala de cinza de jornal
        im_j = im_j.resize((480, 560), Image.Resampling.LANCZOS)
        paper.paste(im_j, (60, 480))
        draw.rectangle([60, 480, 540, 1040], outline=(0, 0, 0), width=1)
        draw.text((60, 1050), "Jensen Huang, CEO of Nvidia, at a recent appearance in Silicon Valley.", fill=(60, 60, 60), font=get_font(13, bold=False, serif=True))
        
    p_alice = BRUTO_DIR / "alice_huang_user_1.png" if (BRUTO_DIR / "alice_huang_user_1.png").exists() else BRUTO_DIR / "alice_huang_portrait.png"
    if p_alice.exists():
        im_a = Image.open(p_alice).convert("L")
        im_a = im_a.resize((480, 560), Image.Resampling.LANCZOS)
        paper.paste(im_a, (580, 480))
        draw.rectangle([580, 480, 1060, 1040], outline=(0, 0, 0), width=1)
        draw.text((580, 1050), "Alice Huang, executive connected to Singapore firm Megaspeed International.", fill=(60, 60, 60), font=get_font(13, bold=False, serif=True))

    # 7. Colunas de texto de jornal simuladas
    draw.line([(60, 1090), (1140, 1090)], fill=(0, 0, 0), width=1)
    
    sample_article = (
        "WASHINGTON — Federal counterintelligence officials have opened an expansive investigation into whether advanced "
        "artificial intelligence processors manufactured by Nvidia were illicitly funneled to Chinese military research "
        "facilities through an intricate network of shell companies and personal relationships.\n\n"
        "At the center of the inquiry is Alice Huang, a Chinese national and former executive at Megaspeed International, "
        "a Singapore-based computing firm that rapidly became one of Nvidia's most prolific foreign purchasers. "
        "Investigators allege that an undisclosed romantic relationship between Ms. Huang and Nvidia Chief Executive "
        "Jensen Huang provided critical leverage to secure priority allocations of restricted H100 and Blackwell chips."
    )
    
    # Desenhar colunas simuladas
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
    
    # Enquadrar no Documentary Canvas 1920x1080
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (12, 16, 24))
    
    # Fundo desfocado do próprio jornal
    bg = paper.resize((WIDTH, int(WIDTH * 1600 / 1200)), Image.Resampling.LANCZOS)
    top_c = (bg.height - HEIGHT) // 2
    bg = bg.crop((0, top_c, WIDTH, top_c + HEIGHT))
    bg = bg.filter(ImageFilter.GaussianBlur(radius=30))
    enh = ImageEnhance.Brightness(bg)
    bg = enh.enhance(0.25)
    
    # Jornal central nítido
    target_h = HEIGHT - 60
    target_w = int(target_h * 1200 / 1600)
    paper_res = paper.resize((target_w, target_h), Image.Resampling.LANCZOS)
    
    px = (WIDTH - target_w) // 2
    py = 30
    bg.paste(paper_res, (px, py))
    
    draw_c = ImageDraw.Draw(bg)
    draw_c.rectangle([px, py, px + target_w, py + target_h], outline=COLOR_GOLD, width=3)
    draw_corner_brackets(draw_c, px - 15, py - 15, px + target_w + 15, py + target_h + 15, arm_len=40, thickness=2, color=COLOR_NVIDIA_GREEN)
    
    out_p = IMG_DIR / "c4_c.jpg"
    bg.save(out_p, "JPEG", quality=95)
    print("✓ c4_c.jpg (Primeira página oficial do The New York Times com manchete)")

def generate_subpoena_document():
    """Gera a intimação judicial oficial do DOJ / SEC para a Nvidia (c4_f)."""
    doc = Image.new("RGB", (1200, 1600), (252, 252, 250))
    draw = ImageDraw.Draw(doc)
    
    # Borda dupla jurídica
    draw.rectangle([40, 40, 1160, 1560], outline=(100, 100, 100), width=2)
    draw.rectangle([46, 46, 1154, 1554], outline=(180, 180, 180), width=1)
    
    # Cabeçalho Federal
    draw.text((600, 110), "UNITED STATES DISTRICT COURT", fill=(10, 10, 10), font=get_font(30, bold=True, serif=True), anchor="mm")
    draw.text((600, 150), "FOR THE NORTHERN DISTRICT OF CALIFORNIA", fill=(30, 30, 30), font=get_font(24, bold=True, serif=True), anchor="mm")
    draw.text((600, 185), "SAN JOSE DIVISION", fill=(60, 60, 60), font=get_font(18, bold=True), anchor="mm")
    
    draw.line([(100, 220), (1100, 220)], fill=(0, 0, 0), width=2)
    
    # Carimbo Judicial Vermelho
    draw.rounded_rectangle([800, 240, 1100, 320], radius=6, outline=(220, 38, 38), width=3)
    draw.text((950, 265), "FILED UNDER SEAL", fill=(220, 38, 38), font=get_font(22, bold=True), anchor="mm")
    draw.text((950, 295), "SUBPOENA DUCES TECUM", fill=(220, 38, 38), font=get_font(15, bold=True), anchor="mm")
    
    # Tabela de Caption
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
    
    # Título do Mandado
    draw.text((600, 610), "SUBPOENA TO PRODUCE DOCUMENTS, INFORMATION, OR OBJECTS", fill=(10, 10, 10), font=get_font(22, bold=True, serif=True), anchor="mm")
    draw.text((600, 645), "IN A CRIMINAL OR GRAND JURY INVESTIGATION", fill=(10, 10, 10), font=get_font(20, bold=True, serif=True), anchor="mm")
    
    # Destinatário
    draw.text((100, 710), "TO: NVIDIA CORPORATION", fill=(0, 0, 0), font=get_font(22, bold=True))
    draw.text((100, 745), "ATTN: JENSEN HUANG, PRESIDENT & CHIEF EXECUTIVE OFFICER", fill=(0, 0, 0), font=get_font(18, bold=True))
    draw.text((100, 775), "2788 SAN TOMAS EXPRESSWAY, SANTA CLARA, CA 95051", fill=(60, 60, 60), font=get_font(16, bold=False))
    
    # Ordem Judicial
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
    
    # Rodapé de Assinatura e Selo Dourado
    draw.line([(100, 1380), (1100, 1380)], fill=(0, 0, 0), width=1)
    draw.text((100, 1410), "DATE: NOVEMBER 3, 2026", fill=(0, 0, 0), font=get_font(18, bold=True))
    draw.text((650, 1410), "CLERK OF COURT / U.S. MAGISTRATE JUDGE", fill=(0, 0, 0), font=get_font(18, bold=True))
    draw.text((650, 1450), "By: /s/ Patricia Lees, United States Magistrate", fill=(50, 50, 50), font=get_font(16, bold=False, serif=True))
    
    # Selo circular do Departamento de Justiça simulado
    draw.ellipse([150, 1430, 290, 1530], outline=(180, 140, 20), width=4)
    draw.text((220, 1480), "DOJ SEAL", fill=(180, 140, 20), font=get_font(18, bold=True), anchor="mm")
    
    # Enquadrar no Documentary Canvas
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (10, 14, 22))
    bg = doc.resize((WIDTH, int(WIDTH * 1600 / 1200)), Image.Resampling.LANCZOS)
    top_c = (bg.height - HEIGHT) // 2
    bg = bg.crop((0, top_c, WIDTH, top_c + HEIGHT)).filter(ImageFilter.GaussianBlur(radius=28))
    enh = ImageEnhance.Brightness(bg)
    bg = enh.enhance(0.25)
    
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

def generate_rich_act_covers():
    """Gera as 5 capas capitulares usando imagens reais temáticas no fundo."""
    print("🎨 Gerando as 5 Capas Capitulares com IMAGENS REAIS no fundo...")
    
    covers_spec = [
        (1, "O IMPERADOR DE 3 TRILHÕES & O AUGE ABSOLUTO", "A Corrida do Ouro da IA e a Empresa Mais Poderosa do Planeta", "PERÍODO HISTÓRICO: 2023 – 2024", BRUTO_DIR / "jensen_huang_close_face.jpg", COLOR_NVIDIA_GREEN),
        (2, "A CONEXÃO DE CINGAPURA & A FACHADA", "A Megaspeed International e a Misteriosa Rota dos Chips", "PERÍODO HISTÓRICO: 2024 – 2025", BRUTO_DIR / "singapore_marina.jpg", COLOR_CYAN),
        (3, "A ARMADILHA DE MEL & O CONTRABANDO CLANDESTINO", "O Relacionamento Íntimo e a Ponte Clandestina Para Pequim", "PERÍODO HISTÓRICO: 2025 – 2026", BRUTO_DIR / "jensen_e_espia.png" if (BRUTO_DIR / "jensen_e_espia.png").exists() else BRUTO_DIR / "secret_dinner_taipei.png", COLOR_CARMINE),
        (4, "O CERCO DO FBI & O BOMBARDEIO DA IMPRENSA", "A Investigação Federal e a Matéria Explosiva Que Abalou o Mundo", "PERÍODO HISTÓRICO: OUTUBRO – NOVEMBRO 2026", BRUTO_DIR / "surveillance_classified.png", COLOR_WHITE),
        (5, "A QUEDA HISTÓRICA & A LIÇÃO DO CÓDICE CORPORATIVO", "A Renúncia de 33 Anos e a Fragilidade dos Gigantes", "PERÍODO HISTÓRICO: NOVEMBRO DE 2026", BRUTO_DIR / "times_square_nasdaq.jpg", COLOR_GOLD),
    ]
    
    for num, title, subtitle, period, bg_path, accent_col in covers_spec:
        # Carregar imagem real de fundo
        if bg_path.exists():
            bg_raw = Image.open(bg_path).convert("RGB")
            bg_raw = ImageOps.exif_transpose(bg_raw)
            # Escalar para cobrir 1920x1080
            w, h = bg_raw.size
            scale = max(WIDTH / w, HEIGHT / h)
            nw = int(w * scale)
            nh = int(h * scale)
            bg_res = bg_raw.resize((nw, nh), Image.Resampling.LANCZOS)
            # Crop central
            cx = (nw - WIDTH) // 2
            cy = (nh - HEIGHT) // 2
            canvas = bg_res.crop((cx, cy, cx + WIDTH, cy + HEIGHT))
            
            # Desfoque sutil e vinheta escura para garantir legibilidade perfeita
            canvas = canvas.filter(ImageFilter.GaussianBlur(radius=8))
            enh = ImageEnhance.Brightness(canvas)
            canvas = enh.enhance(0.35)
        else:
            canvas = Image.new("RGB", (WIDTH, HEIGHT), (10, 14, 22))
            
        draw = ImageDraw.Draw(canvas)
        draw_corner_brackets(draw, 70, 70, WIDTH - 70, HEIGHT - 70, arm_len=60, thickness=3, color=COLOR_GOLD)
        
        # Cabeçalho Superior
        draw.text((WIDTH // 2, 150), "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA", fill=COLOR_AMBER, font=get_font(20, bold=True), anchor="mm")
        
        # Badge Central do Ato
        badge_w = 480
        badge_h = 56
        bx1 = (WIDTH - badge_w) // 2
        by1 = 205
        draw.rounded_rectangle([bx1, by1, bx1 + badge_w, by1 + badge_h], radius=8, fill=(10, 18, 28, 240), outline=accent_col, width=2)
        draw.text((WIDTH // 2, by1 + badge_h // 2), f"ATO {num} · TRANSIÇÃO CAPITULAR OFICIAL", fill=accent_col, font=get_font(21, bold=True), anchor="mm")
        
        # Card escuro para contraste do texto
        draw.rounded_rectangle([200, 340, WIDTH - 200, 760], radius=16, fill=(8, 12, 18, 235), outline=accent_col, width=2)
        
        # Título Serifado
        draw.text((WIDTH // 2, 450), title, fill=COLOR_WHITE, font=get_font(44, bold=True, serif=True), anchor="mm")
        
        # Subtítulo
        draw.text((WIDTH // 2, 540), subtitle, fill=COLOR_GRAY, font=get_font(24, bold=False), anchor="mm")
        
        # Barra de Período
        draw.rounded_rectangle([(WIDTH // 2) - 220, 650, (WIDTH // 2) + 220, 710], radius=6, fill=(14, 20, 30, 240), outline=COLOR_GOLD, width=2)
        draw.text((WIDTH // 2, 680), period, fill=COLOR_GOLD, font=get_font(20, bold=True), anchor="mm")
        
        # Rodapé
        draw.text((WIDTH // 2, 980), "CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL", fill=(148, 163, 184), font=get_font(16, bold=True), anchor="mm")
        
        out_p = CAPAS_DIR / f"capa_ato{num}.jpg"
        canvas.save(out_p, "JPEG", quality=95)
        print(f"✓ Capa Ato {num} atualizada com imagem real de fundo: {out_p.name}")

def update_split_screens_and_heroes():
    """Gera miniaturas e split-screens com o rosto de Jensen Huang 100% nítido e visível."""
    print("🎨 Gerando Split-Screens e Miniatura com ROSTO NÍTIDO de Jensen Huang...")
    
    p_jensen = BRUTO_DIR / "jensen_huang_close_face.jpg"
    p_alice = BRUTO_DIR / "alice_huang_user_1.png" if (BRUTO_DIR / "alice_huang_user_1.png").exists() else BRUTO_DIR / "alice_huang_portrait.png"
    p_court = BRUTO_DIR / "us_court_dusk.jpg"
    
    im_j_raw = Image.open(p_jensen).convert("RGB")
    im_j_raw = ImageOps.exif_transpose(im_j_raw)
    
    im_a_raw = Image.open(p_alice).convert("RGB")
    im_a_raw = ImageOps.exif_transpose(im_a_raw)
    
    half_w = WIDTH // 2
    
    # 1. Recorte Focado no Rosto de Jensen Huang (Metade Esquerda 960x1080)
    # Jensen está centralizado no topo de jensen_huang_close_face.jpg
    jw, jh = im_j_raw.size
    # Queremos os 80% superiores centralizados
    crop_w = int(jh * half_w / HEIGHT)
    if crop_w > jw:
        crop_w = jw
        crop_h = int(jw * HEIGHT / half_w)
    else:
        crop_h = jh
    
    # Crop focado no rosto (topo-centro)
    left_j = (jw - crop_w) // 2
    top_j = int(jh * 0.05) # Headroom adequado
    im_j_cropped = im_j_raw.crop((left_j, top_j, left_j + crop_w, top_j + crop_h)).resize((half_w, HEIGHT), Image.Resampling.LANCZOS)
    
    # 2. Recorte Focado no Rosto de Alice Huang (Metade Direita 960x1080)
    aw, ah = im_a_raw.size
    crop_aw = int(ah * half_w / HEIGHT)
    if crop_aw > aw:
        crop_aw = aw
        crop_ah = int(aw * HEIGHT / half_w)
    else:
        crop_ah = ah
    left_a = (aw - crop_aw) // 2
    top_a = int(ah * 0.05)
    im_a_cropped = im_a_raw.crop((left_a, top_a, left_a + crop_aw, top_a + crop_ah)).resize((half_w, HEIGHT), Image.Resampling.LANCZOS)
    
    # Montar Split-Screen Jensen vs Alice (c3_b)
    c3_b = Image.new("RGB", (WIDTH, HEIGHT), (6, 9, 14))
    c3_b.paste(im_j_cropped, (0, 0))
    c3_b.paste(im_a_cropped, (half_w, 0))
    
    draw_3b = ImageDraw.Draw(c3_b)
    # Linha divisória carmim e ouro
    draw_3b.line([(half_w - 2, 0), (half_w - 2, HEIGHT)], fill=COLOR_CARMINE, width=3)
    draw_3b.line([(half_w + 1, 0), (half_w + 1, HEIGHT)], fill=COLOR_GOLD, width=3)
    
    # Badges
    draw_3b.rounded_rectangle([60, HEIGHT - 180, half_w - 60, HEIGHT - 70], radius=8, fill=(10, 25, 14, 240), outline=COLOR_NVIDIA_GREEN, width=3)
    draw_3b.text((half_w // 2, HEIGHT - 145), "JENSEN HUANG · CEO DA NVIDIA", fill=COLOR_WHITE, font=get_font(24, bold=True), anchor="mm")
    draw_3b.text((half_w // 2, HEIGHT - 105), "O HOMEM DE 3 TRILHÕES", fill=COLOR_NVIDIA_GREEN, font=get_font(18, bold=True), anchor="mm")
    
    draw_3b.rounded_rectangle([half_w + 60, HEIGHT - 180, WIDTH - 60, HEIGHT - 70], radius=8, fill=(35, 12, 16, 240), outline=COLOR_CARMINE, width=3)
    draw_3b.text((half_w + half_w // 2, HEIGHT - 145), "ALICE HUANG · EXECUTIVA MEGASPEED", fill=COLOR_WHITE, font=get_font(24, bold=True), anchor="mm")
    draw_3b.text((half_w + half_w // 2, HEIGHT - 105), "ARMADILHA DE MEL DA CHINA (MSS)", fill=COLOR_CARMINE, font=get_font(18, bold=True), anchor="mm")
    
    draw_3b.rounded_rectangle([(WIDTH // 2) - 130, 30, (WIDTH // 2) + 130, 85], radius=6, fill=(10, 14, 22, 245), outline=COLOR_GOLD, width=2)
    draw_3b.text((WIDTH // 2, 57), "DUELO HISTÓRICO", fill=COLOR_GOLD, font=get_font(20, bold=True), anchor="mm")
    
    c3_b.save(IMG_DIR / "c3_b.jpg", "JPEG", quality=95)
    print("✓ c3_b.jpg (Split-Screen com rosto nítido de Jensen e Alice)")
    
    # Montar Thumbnail Oficial de Alto CTR (Split-Screen Duelo)
    thumb = c3_b.copy()
    draw_t = ImageDraw.Draw(thumb)
    
    # Super Tipografia Central 3D
    f_t = get_font(74, bold=True)
    t_text = "A ESPIÃ QUE DERRUBOU A NVIDIA"
    for ox in range(-7, 8):
        for oy in range(-7, 8):
            if ox != 0 or oy != 0:
                draw_t.text(((WIDTH // 2) + ox, 430 + oy), t_text, fill=(0, 0, 0), font=f_t, anchor="mm")
    draw_t.text((WIDTH // 2, 430), t_text, fill=COLOR_YELLOW, font=f_t, anchor="mm")
    
    f_sub = get_font(28, bold=True)
    s_text = "COMO O HOMEM DE 3 TRILHÕES CAIU NA ARMADILHA CHINESA"
    for ox in range(-4, 5):
        for oy in range(-4, 5):
            if ox != 0 or oy != 0:
                draw_t.text(((WIDTH // 2) + ox, 530 + oy), s_text, fill=(0, 0, 0), font=f_sub, anchor="mm")
    draw_t.text((WIDTH // 2, 530), s_text, fill=COLOR_WHITE, font=f_sub, anchor="mm")
    
    thumb.save(THUMBS_DIR / "thumb_opcao1_a_espia_que_derrubou_a_nvidia.jpg", "JPEG", quality=95)
    thumb.save(BASE_DIR / "thumbnail_ep06_youtube.jpg", "JPEG", quality=95)
    print("✓ thumbnail_ep06_youtube.jpg (Hero da capa com rosto nítido de Jensen Huang)")
    
    # Montar Split-Screen Final: Império vs Tribunal (c5_e)
    im_court_raw = Image.open(p_court).convert("RGB") if p_court.exists() else im_a_raw
    cw, ch = im_court_raw.size
    scale_c = max(half_w / cw, HEIGHT / ch)
    ncw = int(cw * scale_c)
    nch = int(ch * scale_c)
    im_c_res = im_court_raw.resize((ncw, nch), Image.Resampling.LANCZOS)
    cx_c = (ncw - half_w) // 2
    cy_c = (nch - HEIGHT) // 2
    im_court_cropped = im_c_res.crop((cx_c, cy_c, cx_c + half_w, cy_c + HEIGHT))
    
    c5_e = Image.new("RGB", (WIDTH, HEIGHT), (6, 9, 14))
    c5_e.paste(im_j_cropped, (0, 0))
    c5_e.paste(im_court_cropped, (half_w, 0))
    
    draw_5e = ImageDraw.Draw(c5_e)
    draw_5e.line([(half_w - 2, 0), (half_w - 2, HEIGHT)], fill=COLOR_CARMINE, width=3)
    draw_5e.line([(half_w + 1, 0), (half_w + 1, HEIGHT)], fill=COLOR_GOLD, width=3)
    
    draw_5e.rounded_rectangle([60, HEIGHT - 180, half_w - 60, HEIGHT - 70], radius=8, fill=(10, 25, 14, 240), outline=COLOR_NVIDIA_GREEN, width=3)
    draw_5e.text((half_w // 2, HEIGHT - 145), "O IMPÉRIO DE 3 TRILHÕES", fill=COLOR_WHITE, font=get_font(24, bold=True), anchor="mm")
    draw_5e.text((half_w // 2, HEIGHT - 105), "A AUDÁCIA TECNOLÓGICA", fill=COLOR_NVIDIA_GREEN, font=get_font(18, bold=True), anchor="mm")
    
    draw_5e.rounded_rectangle([half_w + 60, HEIGHT - 180, WIDTH - 60, HEIGHT - 70], radius=8, fill=(35, 12, 16, 240), outline=COLOR_CARMINE, width=3)
    draw_5e.text((half_w + half_w // 2, HEIGHT - 145), "O TRIBUNAL FEDERAL DOS EUA", fill=COLOR_WHITE, font=get_font(24, bold=True), anchor="mm")
    draw_5e.text((half_w + half_w // 2, HEIGHT - 105), "A FRAGILIDADE HUMANA", fill=COLOR_CARMINE, font=get_font(18, bold=True), anchor="mm")
    
    c5_e.save(IMG_DIR / "c5_e.jpg", "JPEG", quality=95)
    print("✓ c5_e.jpg (Split-Screen final com rosto nítido de Jensen vs Tribunal)")

def main():
    generate_nyt_frontpage()
    generate_subpoena_document()
    generate_global_headlines_mosaic()
    generate_rich_act_covers()
    update_split_screens_and_heroes()
    print("\n🎉 Todos os elementos visuais sob medida foram gerados com perfeição!")

if __name__ == "__main__":
    main()
