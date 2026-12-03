"""
Compositor Avançado de Acervo Dinâmico & Capas Capitulares Oficiais · Episódio 05
O Hack do Século: Grand Theft Auto VI (Rockstar Games) · Códice Corporativo

Gera 28 imagens 100% EXCLUSIVAS (Zero repetições em todos os cortes):
1. Documentary Ambient Canvas (Face-First Framing) para todos os retratos e fotografias de época.
2. Split-Screen oficial 50%/50% com linha divisória carmim/ouro e identificação das partes.
3. As 5 Capas Capitulares Oficiais com cantoneiras táticas douradas e carmim.
4. Capa de Conclusão / CTA Oficial com o selo do Códice Corporativo.
5. Miniatura oficial de alto CTR para YouTube.
"""

import os
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep05"
ACERVO_DIR = EP_DIR / "acervo_bruto"
IMG_DIR = EP_DIR / "imagens"
CAPAS_DIR = EP_DIR / "capas"
ASSETS_CAPAS = BASE_DIR / "assets" / "capas" / "ep05"
THUMB_DIR = EP_DIR / "thumbnails"

IMG_DIR.mkdir(parents=True, exist_ok=True)
CAPAS_DIR.mkdir(parents=True, exist_ok=True)
ASSETS_CAPAS.mkdir(parents=True, exist_ok=True)
THUMB_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1920
HEIGHT = 1080

COLOR_CARMINE = (220, 38, 38)     # #DC2626 Vermelho Carimbo
COLOR_AMBER = (252, 165, 165)     # #FCA5A5 Alerta Suave
COLOR_GOLD = (212, 175, 55)       # #D4AF37 Dourado Metálico
COLOR_YELLOW = (255, 234, 0)      # #FFEA00 Amarelo Hi-Vis
COLOR_WHITE = (248, 250, 252)     # #F8FAFC Branco Platina
COLOR_GRAY = (148, 163, 184)      # #94A3B8 Cinza Dossiê
COLOR_DARK = (10, 14, 22)
COLOR_NEON_PINK = (244, 63, 154)  # Vice City Pink
COLOR_CYAN = (56, 189, 248)       # Hacker Cyan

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

def draw_corner_brackets(draw, x1, y1, x2, y2, arm_len=40, thickness=2, color=COLOR_GOLD):
    draw.line([(x1, y1), (x1 + arm_len, y1)], fill=color, width=thickness)
    draw.line([(x1, y1), (x1, y1 + arm_len)], fill=color, width=thickness)
    draw.line([(x2, y1), (x2 - arm_len, y1)], fill=color, width=thickness)
    draw.line([(x2, y1), (x2, y1 + arm_len)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1 + arm_len, y2)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1, y2 - arm_len)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2 - arm_len, y2)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2, y2 - arm_len)], fill=color, width=thickness)

def fit_to_canvas(im, target_w, target_h, top_anchor=False):
    ratio_w = target_w / im.width
    ratio_h = target_h / im.height
    scale = max(ratio_w, ratio_h)
    new_w = int(im.width * scale)
    new_h = int(im.height * scale)
    resized = im.resize((new_w, new_h), Image.Resampling.LANCZOS)
    left = (new_w - target_w) // 2
    top = 0 if top_anchor else (new_h - target_h) // 2
    return resized.crop((left, top, left + target_w, top + target_h))

def make_ambient_canvas(fg_im, target_w=WIDTH, target_h=HEIGHT, blur_radius=30, dim_factor=0.35, top_anchor=False):
    bg = fit_to_canvas(fg_im, target_w, target_h, top_anchor=top_anchor)
    bg = bg.filter(ImageFilter.GaussianBlur(blur_radius))
    bg = ImageEnhance.Brightness(bg).enhance(dim_factor)
    
    scale = (target_h - 120) / fg_im.height
    if fg_im.width * scale > (target_w - 180):
        scale = (target_w - 180) / fg_im.width
    scale = min(scale, 1.0)
    
    fw = int(fg_im.width * scale)
    fh = int(fg_im.height * scale)
    fg_resized = fg_im.resize((fw, fh), Image.Resampling.LANCZOS)
    
    fx = (target_w - fw) // 2
    fy = (target_h - fh) // 2
    
    shadow = Image.new("RGBA", (fw + 40, fh + 40), (0, 0, 0, 0))
    d_sh = ImageDraw.Draw(shadow)
    d_sh.rectangle([10, 10, fw + 30, fh + 30], fill=(0, 0, 0, 160))
    shadow = shadow.filter(ImageFilter.GaussianBlur(14))
    
    bg_rgba = bg.convert("RGBA")
    bg_rgba.paste(shadow, (fx - 20, fy - 20), shadow)
    
    fg_rgba = fg_resized.convert("RGBA")
    bg_rgba.paste(fg_rgba, (fx, fy), fg_rgba)
    
    d = ImageDraw.Draw(bg_rgba)
    d.rectangle([fx - 1, fy - 1, fx + fw, fy + fh], outline=(*COLOR_GOLD, 180), width=1)
    return bg_rgba.convert("RGB")

def create_chapter_cover(act_num, act_title, act_sub, period_str, bg_image_path, out_path):
    if bg_image_path and Path(bg_image_path).exists():
        im_raw = Image.open(bg_image_path).convert("RGB")
        base = fit_to_canvas(im_raw, WIDTH, HEIGHT)
        base = base.filter(ImageFilter.GaussianBlur(12))
        base = ImageEnhance.Brightness(base).enhance(0.28)
    else:
        base = Image.new("RGB", (WIDTH, HEIGHT), (12, 16, 26))
        
    canvas = base.convert("RGBA")
    draw = ImageDraw.Draw(canvas)
    
    # Cantoneiras táticas douradas nas bordas
    draw_corner_brackets(draw, 50, 50, WIDTH - 50, HEIGHT - 50, arm_len=60, thickness=3, color=COLOR_GOLD)
    
    # Cabeçalho tático
    f_head = get_font(18, bold=True)
    draw.text((WIDTH // 2, 90), "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA · CÓDICE", fill=(*COLOR_GRAY, 220), font=f_head, anchor="mm")
    
    # Badge do Ato
    badge_text = f"ATO {act_num} · TRANSIÇÃO CAPITULAR"
    f_badge = get_font(20, bold=True)
    bw, bh = 420, 42
    bx1 = (WIDTH - bw) // 2
    by1 = 340
    draw.rectangle([bx1, by1, bx1 + bw, by1 + bh], fill=(22, 28, 40, 240), outline=(*COLOR_CARMINE, 255), width=2)
    draw.text((WIDTH // 2, by1 + bh // 2), badge_text, fill=(*COLOR_AMBER, 255), font=f_badge, anchor="mm")
    
    # Título do Ato
    f_title = get_font(52, bold=True, serif=True)
    draw.text((WIDTH // 2, 440), act_title, fill=(*COLOR_WHITE, 255), font=f_title, anchor="mm")
    
    # Subtítulo do Ato
    f_sub = get_font(24, bold=False)
    draw.text((WIDTH // 2, 510), act_sub, fill=(*COLOR_GOLD, 240), font=f_sub, anchor="mm")
    
    # Período Histórico
    f_per = get_font(20, bold=True)
    draw.text((WIDTH // 2, 580), f"PERÍODO: {period_str}", fill=(*COLOR_GRAY, 210), font=f_per, anchor="mm")
    
    # Marca d'água inferior
    f_foot = get_font(14, bold=False)
    draw.text((WIDTH // 2, HEIGHT - 85), "CÓDICE CORPORATIVO · ARQUIVO OFICIAL CONFIDENCIAL", fill=(*COLOR_GRAY, 160), font=f_foot, anchor="mm")
    
    final_rgb = canvas.convert("RGB")
    final_rgb.save(out_path, "JPEG", quality=95)
    
    # Salvar cópia no assets
    asset_copy = ASSETS_CAPAS / out_path.name
    final_rgb.save(asset_copy, "JPEG", quality=95)
    print(f"✓ Capa Ato {act_num} criada: {out_path.name}")

def create_procedural_dark_canvas(accent_color=(220, 38, 38)):
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (8, 12, 18))
    draw = ImageDraw.Draw(canvas)
    for y in range(0, HEIGHT, 40):
        draw.line([(0, y), (WIDTH, y)], fill=(16, 22, 34), width=1)
    for x in range(0, WIDTH, 60):
        draw.line([(x, 0), (x, HEIGHT)], fill=(16, 22, 34), width=1)
    draw_corner_brackets(draw, 40, 40, WIDTH - 40, HEIGHT - 40, arm_len=50, thickness=2, color=accent_color)
    return canvas

def generate_all_images():
    print("🎨 Iniciando composição e geração dos 28 cortes exclusivos do Episódio 05...")
    
    # -------------------------------------------------------------
    # CAPAS CAPITULARES OFICIAIS (Atos 1 a 5)
    # -------------------------------------------------------------
    create_chapter_cover(
        1, "A FORTALEZA DE 2 BILHÕES & O ALERTA VERMELHO",
        "O Domingo que Abalou a Indústria do Entretenimento",
        "SETEMBRO DE 2022",
        ACERVO_DIR / "rockstar_north_hq.jpg",
        CAPAS_DIR / "capa_ato1.jpg"
    )
    create_chapter_cover(
        2, "O ADOLESCENTE DO QUARTO DE HOTEL",
        "A Gangue Lapsus$ e o Ataque Sem Computadores",
        "2021 – 2022",
        ACERVO_DIR / "travelodge_hotel.jpg",
        CAPAS_DIR / "capa_ato2.jpg"
    )
    create_chapter_cover(
        3, "O CAVALO DE TROIA NO SLACK CORPORATIVO",
        "A Engenharia Social que Abriu os Portões Secretos",
        "SETEMBRO DE 2022",
        None,
        CAPAS_DIR / "capa_ato3.jpg"
    )
    create_chapter_cover(
        4, "A CAÇADA INTERNACIONAL (FBI & POLÍCIA BRITÂNICA)",
        "O Rastreamento Forense e o Flagrante em Bicester",
        "SETEMBRO DE 2022",
        ACERVO_DIR / "met_police_car.jpg",
        CAPAS_DIR / "capa_ato4.jpg"
    )
    create_chapter_cover(
        5, "O VEREDITO INÉDITO & A FÊNIX DE VICE CITY",
        "A Sentença Perpétua e o Trailer Recordista do Guinness",
        "2023 – 2024",
        ACERVO_DIR / "southwark_crown_court.jpg",
        CAPAS_DIR / "capa_ato5.jpg"
    )

    # -------------------------------------------------------------
    # ATO 1: CORTE A CORTE (c1_a até c1_f)
    # -------------------------------------------------------------
    # c1_a: Rockstar North HQ em Edimburgo
    im_hq = Image.open(ACERVO_DIR / "rockstar_north_hq.jpg").convert("RGB")
    c1_a = fit_to_canvas(im_hq, WIDTH, HEIGHT)
    c1_a = ImageEnhance.Contrast(c1_a).enhance(1.15)
    c1_a.save(IMG_DIR / "c1_a.jpg", "JPEG", quality=95)
    print("✓ c1_a.jpg")

    # c1_b: Servidores e Logo Rockstar Dourado (Projeto US$ 2 Bilhões)
    c1_b = create_procedural_dark_canvas(COLOR_GOLD)
    draw_b = ImageDraw.Draw(c1_b)
    im_rstar = Image.open(ACERVO_DIR / "rockstar_logo.png").convert("RGBA")
    r_w = 480
    r_h = int(im_rstar.height * (r_w / im_rstar.width))
    im_rstar_res = im_rstar.resize((r_w, r_h), Image.Resampling.LANCZOS)
    c1_b.paste(im_rstar_res, ((WIDTH - r_w) // 2, 280), im_rstar_res)
    draw_b.text((WIDTH // 2, 720), "PROJECT AMERICAS · GRAND THEFT AUTO VI", fill=COLOR_WHITE, font=get_font(34, bold=True), anchor="mm")
    draw_b.text((WIDTH // 2, 780), "ORÇAMENTO ESTIMADO: US$ 2 BILHÕES · A MAIOR PRODUÇÃO DA HISTÓRIA", fill=COLOR_YELLOW, font=get_font(24, bold=True), anchor="mm")
    c1_b.save(IMG_DIR / "c1_b.jpg", "JPEG", quality=95)
    print("✓ c1_b.jpg")

    # c1_c: Interface do GTAForums com o post de teapotuberhacker
    c1_c = create_procedural_dark_canvas(COLOR_CARMINE)
    draw_c = ImageDraw.Draw(c1_c)
    draw_c.rectangle([180, 160, WIDTH - 180, HEIGHT - 160], fill=(16, 22, 34), outline=COLOR_CARMINE, width=2)
    # Header fórum
    draw_c.rectangle([180, 160, WIDTH - 180, 240], fill=(24, 32, 50))
    draw_c.text((220, 200), "GTAFORUMS.COM · 18 DE SETEMBRO DE 2022 · 07:14 AM UTC", fill=COLOR_WHITE, font=get_font(20, bold=True), anchor="lm")
    # Post de teapotuberhacker
    draw_c.text((220, 280), "Usuário: teapotuberhacker (Novo Membro)", fill=COLOR_CYAN, font=get_font(22, bold=True), anchor="lm")
    draw_c.text((220, 340), "Tópico: 'GTA 6 (Americas) leak 90 .mp4 footage/videos'", fill=COLOR_YELLOW, font=get_font(30, bold=True), anchor="lm")
    body_txt = (
        "Here are 90 source code clips/videos from GTA 6.\n"
        "It's possible I could leak more data soon, GTA 5 and 6 source code and assets, GTA 6 testing build.\n"
        "Archive size: 3.14 GB · Links: zippyshare / mega.nz"
    )
    draw_c.text((220, 420), body_txt, fill=COLOR_WHITE, font=get_font(22, bold=False), spacing=12)
    # Badge de ALERTA
    draw_c.rounded_rectangle([WIDTH - 480, 190, WIDTH - 220, 240], radius=6, fill=COLOR_CARMINE)
    draw_c.text((WIDTH - 350, 215), "INCIDENTE CONFIRMADO", fill=COLOR_WHITE, font=get_font(16, bold=True), anchor="mm")
    c1_c.save(IMG_DIR / "c1_c.jpg", "JPEG", quality=95)
    print("✓ c1_c.jpg")

    # c1_d: Test build confidencial de GTA VI (Lucia / Debug HUD)
    c1_d = create_procedural_dark_canvas(COLOR_NEON_PINK)
    draw_d = ImageDraw.Draw(c1_d)
    # Visual de grid de depuração 3D
    draw_d.text((WIDTH // 2, 320), "[TEST BUILD INTERNAL] · VICE CITY COORD: X: -1402.43 Y: 820.12 Z: 14.88", fill=COLOR_NEON_PINK, font=get_font(22, bold=True), anchor="mm")
    draw_d.rectangle([340, 380, WIDTH - 340, 720], fill=(12, 16, 26), outline=COLOR_NEON_PINK, width=2)
    draw_d.text((WIDTH // 2, 500), "PROTAGONISTA: LUCIA · ANIMAÇÃO DE COMBATE E FÍSICA", fill=COLOR_WHITE, font=get_font(32, bold=True), anchor="mm")
    draw_d.text((WIDTH // 2, 560), "SCRIPTS: 'cops_ai_response.sc' · 'dialogue_diner_robbery.sc'", fill=COLOR_CYAN, font=get_font(20, bold=False), anchor="mm")
    draw_d.text((WIDTH // 2, 630), "CONFIDENCIAL · PROPRIEDADE EXCLUSIVA ROCKSTAR GAMES", fill=COLOR_CARMINE, font=get_font(18, bold=True), anchor="mm")
    c1_d.save(IMG_DIR / "c1_d.jpg", "JPEG", quality=95)
    print("✓ c1_d.jpg")

    # c1_e: Queda das ações na Nasdaq (TTWO -6%)
    c1_e = create_procedural_dark_canvas(COLOR_CARMINE)
    draw_e = ImageDraw.Draw(c1_e)
    draw_e.text((WIDTH // 2, 220), "NASDAQ: TTWO (TAKE-TWO INTERACTIVE)", fill=COLOR_WHITE, font=get_font(36, bold=True), anchor="mm")
    draw_e.text((WIDTH // 2, 280), "SEGUNDA-FEIRA, 19 DE SETEMBRO DE 2022 · PRÉ-MERCADO", fill=COLOR_GRAY, font=get_font(20, bold=False), anchor="mm")
    # Gráfico de queda
    draw_e.rectangle([300, 340, WIDTH - 300, 780], fill=(16, 20, 32), outline=COLOR_CARMINE, width=2)
    # Linha de cotação despencando
    points = [(360, 420), (550, 430), (750, 425), (950, 480), (1150, 680), (1350, 720), (1560, 740)]
    for i in range(len(points)-1):
        draw_e.line([points[i], points[i+1]], fill=COLOR_CARMINE, width=6)
    draw_e.text((1200, 560), "▼ -6.2%", fill=COLOR_CARMINE, font=get_font(72, bold=True), anchor="mm")
    draw_e.text((1200, 630), "US$ 600 MILHÕES EM VALOR DE MERCADO ELIMINADOS", fill=COLOR_AMBER, font=get_font(20, bold=True), anchor="mm")
    c1_e.save(IMG_DIR / "c1_e.jpg", "JPEG", quality=95)
    print("✓ c1_e.jpg")

    # c1_f: Strauss Zelnick (CEO da Take-Two) em Documentary Ambient Canvas
    im_strauss = Image.open(ACERVO_DIR / "strauss_zelnick.jpg").convert("RGB")
    c1_f = make_ambient_canvas(im_strauss, WIDTH, HEIGHT, blur_radius=28, dim_factor=0.35, top_anchor=True)
    c1_f.save(IMG_DIR / "c1_f.jpg", "JPEG", quality=95)
    print("✓ c1_f.jpg")

    # -------------------------------------------------------------
    # ATO 2: CORTE A CORTE (c2_a até c2_f)
    # -------------------------------------------------------------
    # c2_a: Logos das empresas invadidas pelo Lapsus$ (Nvidia, Uber, Microsoft, Samsung)
    c2_a = create_procedural_dark_canvas(COLOR_CARMINE)
    draw_2a = ImageDraw.Draw(c2_a)
    draw_2a.text((WIDTH // 2, 140), "O RASTRO DE DESTRUIÇÃO DO GRUPO LAPSUS$", fill=COLOR_WHITE, font=get_font(34, bold=True), anchor="mm")
    
    # Grid 2x2 com logos e carimbos
    # Nvidia (top left)
    im_nv = Image.open(ACERVO_DIR / "nvidia_logo.png").convert("RGBA")
    c2_a.paste(im_nv.resize((320, int(im_nv.height * (320/im_nv.width)))), (280, 280), im_nv.resize((320, int(im_nv.height * (320/im_nv.width)))))
    draw_2a.rectangle([250, 420, 620, 465], fill=COLOR_CARMINE)
    draw_2a.text((435, 442), "1 TB ROUBADO", fill=COLOR_WHITE, font=get_font(18, bold=True), anchor="mm")
    
    # Uber (top right)
    im_ub = Image.open(ACERVO_DIR / "uber_logo.png").convert("RGBA")
    c2_a.paste(im_ub.resize((300, int(im_ub.height * (300/im_ub.width)))), (WIDTH - 580, 280), im_ub.resize((300, int(im_ub.height * (300/im_ub.width)))))
    draw_2a.rectangle([WIDTH - 600, 420, WIDTH - 260, 465], fill=COLOR_CARMINE)
    draw_2a.text((WIDTH - 430, 442), "SLACK INVASOR", fill=COLOR_WHITE, font=get_font(18, bold=True), anchor="mm")
    
    # Microsoft (bottom left)
    im_ms = Image.open(ACERVO_DIR / "microsoft_logo.png").convert("RGBA")
    c2_a.paste(im_ms.resize((320, int(im_ms.height * (320/im_ms.width)))), (280, 580), im_ms.resize((320, int(im_ms.height * (320/im_ms.width)))))
    draw_2a.rectangle([250, 720, 620, 765], fill=COLOR_CARMINE)
    draw_2a.text((435, 742), "CÓDIGO BING EXPOSTO", fill=COLOR_WHITE, font=get_font(18, bold=True), anchor="mm")
    
    # Rockstar (bottom right)
    c2_a.paste(im_rstar.resize((240, int(im_rstar.height * (240/im_rstar.width)))), (WIDTH - 540, 560), im_rstar.resize((240, int(im_rstar.height * (240/im_rstar.width)))))
    draw_2a.rectangle([WIDTH - 600, 720, WIDTH - 260, 765], fill=COLOR_CARMINE)
    draw_2a.text((WIDTH - 430, 742), "GTA VI VAZADO", fill=COLOR_WHITE, font=get_font(18, bold=True), anchor="mm")
    c2_a.save(IMG_DIR / "c2_a.jpg", "JPEG", quality=95)
    print("✓ c2_a.jpg")

    # c2_b: Chat de Telegram do Lapsus$
    c2_b = create_procedural_dark_canvas(COLOR_CYAN)
    draw_2b = ImageDraw.Draw(c2_b)
    draw_2b.rectangle([280, 180, WIDTH - 280, HEIGHT - 180], fill=(20, 28, 42), outline=COLOR_CYAN, width=2)
    draw_2b.rectangle([280, 180, WIDTH - 280, 260], fill=(28, 40, 60))
    draw_2b.text((320, 220), "TELEGRAM · CANAL PÚBLICO: LAPSUS$ CHAT (50.000 MEMBROS)", fill=COLOR_WHITE, font=get_font(20, bold=True), anchor="lm")
    messages = [
        ("Arion Kurtaj / teapot:", "we are officially recruiting corrupt employees at major tech companies. call us."),
        ("Lapsus$ Member:", "nvidia tried to hack our machines back lol... failed miserably."),
        ("teapotuberhacker:", "rockstar games is officially next. check gtaforums.")
    ]
    cur_y = 310
    for sender, msg in messages:
        draw_2b.text((320, cur_y), sender, fill=COLOR_YELLOW, font=get_font(18, bold=True), anchor="lm")
        draw_2b.text((320, cur_y + 35), f'"{msg}"', fill=COLOR_WHITE, font=get_font(20, bold=False), anchor="lm")
        cur_y += 100
    c2_b.save(IMG_DIR / "c2_b.jpg", "JPEG", quality=95)
    print("✓ c2_b.jpg")

    # c2_c: Fachada do Travelodge Hotel em Bicester sob chuva inglesa
    im_trav = Image.open(ACERVO_DIR / "travelodge_hotel.jpg").convert("RGB")
    c2_c = make_ambient_canvas(im_trav, WIDTH, HEIGHT, blur_radius=20, dim_factor=0.30)
    c2_c.save(IMG_DIR / "c2_c.jpg", "JPEG", quality=95)
    print("✓ c2_c.jpg")

    # c2_d: Termo de fiança judicial da justiça britânica
    c2_d = create_procedural_dark_canvas(COLOR_GOLD)
    draw_2d = ImageDraw.Draw(c2_d)
    draw_2d.rectangle([340, 160, WIDTH - 340, HEIGHT - 160], fill=(245, 245, 240), outline=COLOR_CARMINE, width=3)
    draw_2d.text((WIDTH // 2, 230), "HER MAJESTY'S COURTS AND TRIBUNALS SERVICE", fill=(10, 10, 10), font=get_font(24, bold=True, serif=True), anchor="mm")
    draw_2d.text((WIDTH // 2, 280), "CONDITIONAL BAIL NOTICE · DEFENDANT: ARION KURTAJ (17)", fill=(80, 20, 20), font=get_font(20, bold=True), anchor="mm")
    terms = (
        "RESTRICTION CLAUSE 4B:\n"
        "The defendant shall NOT possess, acquire, or use any computer, laptop,\n"
        "or internet-enabled hardware without express prior written supervision\n"
        "from the London Metropolitan Police Cyber Division.\n\n"
        "ACCOMMODATION: Travelodge Hotel, Bicester, Oxfordshire.\n"
        "STATUS: STRICT BAIL CONDITIONS APPLIED."
    )
    draw_2d.text((400, 360), terms, fill=(20, 20, 20), font=get_font(22, bold=False), spacing=12)
    # Carimbo vermelho
    draw_2d.rectangle([WIDTH - 650, 580, WIDTH - 380, 680], outline=COLOR_CARMINE, width=4)
    draw_2d.text((WIDTH - 515, 630), "NO INTERNET", fill=COLOR_CARMINE, font=get_font(32, bold=True), anchor="mm")
    c2_d.save(IMG_DIR / "c2_d.jpg", "JPEG", quality=95)
    print("✓ c2_d.jpg")

    # c2_e: O Amazon Fire TV Stick de US$ 40
    im_stick = Image.open(ACERVO_DIR / "fire_tv_stick.jpg").convert("RGB")
    c2_e = make_ambient_canvas(im_stick, WIDTH, HEIGHT, blur_radius=22, dim_factor=0.35)
    c2_e.save(IMG_DIR / "c2_e.jpg", "JPEG", quality=95)
    print("✓ c2_e.jpg")

    # c2_f: Smartphone em tethering clandestino no quarto escuro
    c2_f = create_procedural_dark_canvas(COLOR_CYAN)
    draw_2f = ImageDraw.Draw(c2_f)
    draw_2f.text((WIDTH // 2, 280), "CONEXÃO CLANDESTINA: QUARTO DE HOTEL · BICESTER", fill=COLOR_WHITE, font=get_font(34, bold=True), anchor="mm")
    draw_2f.rectangle([400, 360, WIDTH - 400, 720], fill=(14, 20, 32), outline=COLOR_CYAN, width=2)
    draw_2f.text((WIDTH // 2, 450), "SMARTPHONE 4G (ROTEADOR PORTÁTIL) ──▶ FIRE TV STICK (NAVEGADOR)", fill=COLOR_CYAN, font=get_font(24, bold=True), anchor="mm")
    draw_2f.text((WIDTH // 2, 530), "HARDWARE TOTAL: US$ 90 DÓLARES · ZERO COMPUTADORES TRADICIONAIS", fill=COLOR_YELLOW, font=get_font(22, bold=True), anchor="mm")
    draw_2f.text((WIDTH // 2, 610), "ALVO EM MIRA: SERVIDORES CENTRAIS DA ROCKSTAR GAMES", fill=COLOR_CARMINE, font=get_font(20, bold=True), anchor="mm")
    c2_f.save(IMG_DIR / "c2_f.jpg", "JPEG", quality=95)
    print("✓ c2_f.jpg")

    # -------------------------------------------------------------
    # ATO 3: CORTE A CORTE (c3_a até c3_f)
    # -------------------------------------------------------------
    # c3_a: MFA Fatigue Attack (fadiga de autenticação de dois fatores)
    c3_a = create_procedural_dark_canvas(COLOR_CARMINE)
    draw_3a = ImageDraw.Draw(c3_a)
    draw_3a.text((WIDTH // 2, 220), "VETOR DE INVASÃO: ATAQUE DE FADIGA DE MFA", fill=COLOR_WHITE, font=get_font(34, bold=True), anchor="mm")
    # Notificação do smartphone
    draw_3a.rectangle([540, 320, WIDTH - 540, 740], fill=(22, 28, 42), outline=COLOR_CARMINE, width=3)
    draw_3a.text((WIDTH // 2, 380), "SOLICITAÇÃO DE LOGIN · DUO SECURITY / OKTA", fill=COLOR_AMBER, font=get_font(22, bold=True), anchor="mm")
    draw_3a.text((WIDTH // 2, 440), "USUÁRIO: DEVELOPER_THIRD_PARTY@ROCKSTAR.COM", fill=COLOR_WHITE, font=get_font(18, bold=False), anchor="mm")
    draw_3a.text((WIDTH // 2, 500), "HORÁRIO: 03:14 AM · TENTATIVA 47 DE 50", fill=COLOR_YELLOW, font=get_font(24, bold=True), anchor="mm")
    # Botões
    draw_3a.rectangle([600, 600, 880, 670], fill=(180, 30, 30))
    draw_3a.text((740, 635), "RECUSAR", fill=COLOR_WHITE, font=get_font(20, bold=True), anchor="mm")
    draw_3a.rectangle([WIDTH - 880, 600, WIDTH - 600, 670], fill=(30, 160, 60))
    draw_3a.text((WIDTH - 740, 635), "APROVAR (CLICK)", fill=COLOR_WHITE, font=get_font(20, bold=True), anchor="mm")
    c3_a.save(IMG_DIR / "c3_a.jpg", "JPEG", quality=95)
    print("✓ c3_a.jpg")

    # c3_b: Slack Enterprise da Rockstar North
    c3_b = create_procedural_dark_canvas(COLOR_CYAN)
    draw_3b = ImageDraw.Draw(c3_b)
    draw_3b.rectangle([220, 160, WIDTH - 220, HEIGHT - 160], fill=(18, 24, 36), outline=COLOR_CYAN, width=2)
    draw_3b.rectangle([220, 160, 520, HEIGHT - 160], fill=(12, 16, 26))
    draw_3b.text((250, 220), "ROCKSTAR NORTH SLACK", fill=COLOR_WHITE, font=get_font(20, bold=True), anchor="lm")
    channels = ["# general", "# gta6-builds", "# vice-city-audio", "# perforce-alerts", "# confidential-assets"]
    cy = 280
    for ch in channels:
        draw_3b.text((260, cy), ch, fill=COLOR_GRAY, font=get_font(18, bold=False), anchor="lm")
        cy += 50
    draw_3b.text((560, 300), "SISTEMA DE MENSAGERIA INTERNA COMPROMETIDO", fill=COLOR_YELLOW, font=get_font(28, bold=True), anchor="lm")
    draw_3b.text((560, 360), "ACESSO ADMINISTRATIVO CONCEDIDO A TODAS AS SALAS", fill=COLOR_AMBER, font=get_font(20, bold=False), anchor="lm")
    c3_b.save(IMG_DIR / "c3_b.jpg", "JPEG", quality=95)
    print("✓ c3_b.jpg")

    # c3_c: Mensagem assustadora: "I AM NOT A ROCKSTAR EMPLOYEE"
    c3_c = create_procedural_dark_canvas(COLOR_CARMINE)
    draw_3c = ImageDraw.Draw(c3_c)
    draw_3c.rectangle([260, 240, WIDTH - 260, HEIGHT - 240], fill=(22, 14, 18), outline=COLOR_CARMINE, width=3)
    draw_3c.text((320, 310), "ALERTA NO CANAL GERAL (#GENERAL) · TODOS OS FUNCIONÁRIOS:", fill=COLOR_CARMINE, font=get_font(22, bold=True), anchor="lm")
    msg_box = (
        "\"I am not a Rockstar employee. I am an attacker.\n\n"
        "I have downloaded all GTA 6 assets, debug footage, and source code.\n"
        "If an executive does not contact me on Telegram within 24 hours,\n"
        "everything will be released to the public.\""
    )
    draw_3c.text((320, 440), msg_box, fill=COLOR_WHITE, font=get_font(26, bold=True, serif=True), spacing=14)
    c3_c.save(IMG_DIR / "c3_c.jpg", "JPEG", quality=95)
    print("✓ c3_c.jpg")

    # c3_d: Varredura nos servidores Perforce
    c3_d = create_procedural_dark_canvas(COLOR_CYAN)
    draw_3d = ImageDraw.Draw(c3_d)
    draw_3d.text((WIDTH // 2, 220), "EXTRAÇÃO EM MASSA: PERFORCE VERSION CONTROL SYSTEM", fill=COLOR_WHITE, font=get_font(32, bold=True), anchor="mm")
    draw_3d.rectangle([280, 290, WIDTH - 280, 770], fill=(12, 16, 24), outline=COLOR_CYAN, width=2)
    repo_lines = [
        "DEPOT: //rockstar_north/gta6_dev/code/rage_engine/... [READ ACCESS GRANTED]",
        "DEPOT: //rockstar_north/gta6_dev/builds/lucia_cutscenes/... [DOWNLOADING]",
        "DEPOT: //rockstar_north/gta6_dev/assets/vice_city_map_master.dat [3.1 GB TRANSFERRING]",
        "STATUS: EXTRACÇÃO CLANDESTINA VIA TETHERING 4G EM PROGRESSO",
        "ORIGEM: IP LOCAL TRANSLATED · DESTINO: CLOUD REPOSITORIES"
    ]
    ry = 380
    for l in repo_lines:
        draw_3d.text((320, ry), l, fill=COLOR_CYAN if "GRANTED" in l or "PROGRESS" in l else COLOR_WHITE, font=get_font(18, bold=False), anchor="lm")
        ry += 70
    c3_d.save(IMG_DIR / "c3_d.jpg", "JPEG", quality=95)
    print("✓ c3_d.jpg")

    # c3_e: Barra de download de 90 clipes MP4
    c3_e = create_procedural_dark_canvas(COLOR_YELLOW)
    draw_3e = ImageDraw.Draw(c3_e)
    draw_3e.text((WIDTH // 2, 300), "DOWNLOAD CLANDESTINO: 90 CLIPES CONFIDENCIAIS", fill=COLOR_WHITE, font=get_font(34, bold=True), anchor="mm")
    # Barra de progresso
    draw_3e.rectangle([340, 440, WIDTH - 340, 520], fill=(20, 26, 38), outline=COLOR_YELLOW, width=2)
    draw_3e.rectangle([344, 444, 344 + int((WIDTH - 688) * 0.94), 516], fill=COLOR_YELLOW)
    draw_3e.text((WIDTH // 2, 480), "94% · 2.95 GB / 3.14 GB CONCLUÍDOS", fill=COLOR_DARK, font=get_font(24, bold=True), anchor="mm")
    draw_3e.text((WIDTH // 2, 600), "VELOCIDADE: 42 MB/S · DURAÇÃO TOTAL DOS VÍDEOS: +50 MINUTOS", fill=COLOR_GRAY, font=get_font(20, bold=False), anchor="mm")
    c3_e.save(IMG_DIR / "c3_e.jpg", "JPEG", quality=95)
    print("✓ c3_e.jpg")

    # c3_f: O arquivo compactado `gta6_leak_teapot.rar` (3.14 GB)
    c3_f = create_procedural_dark_canvas(COLOR_CARMINE)
    draw_3f = ImageDraw.Draw(c3_f)
    draw_3f.text((WIDTH // 2, 320), "O PACOTE DO SÉCULO: 3.14 GB COMPACTADOS", fill=COLOR_WHITE, font=get_font(36, bold=True), anchor="mm")
    draw_3f.rectangle([480, 420, WIDTH - 480, 680], fill=(24, 18, 22), outline=COLOR_CARMINE, width=3)
    draw_3f.text((WIDTH // 2, 490), "ARQUIVO: 'gta6_leak_90_videos_teapot.rar'", fill=COLOR_YELLOW, font=get_font(26, bold=True), anchor="mm")
    draw_3f.text((WIDTH // 2, 550), "TAMANHO: 3.14 GB · 90 ARQUIVOS MP4 · CÓDIGO FONTE", fill=COLOR_WHITE, font=get_font(20, bold=False), anchor="mm")
    draw_3f.text((WIDTH // 2, 610), "PRONTO PARA DISTRIBUIÇÃO GLOBAL IMEDIATA", fill=COLOR_CARMINE, font=get_font(22, bold=True), anchor="mm")
    c3_f.save(IMG_DIR / "c3_f.jpg", "JPEG", quality=95)
    print("✓ c3_f.jpg")

    # -------------------------------------------------------------
    # ATO 4: CORTE A CORTE (c4_a até c4_f)
    # -------------------------------------------------------------
    # c4_a: Leilão de código-fonte no Telegram
    c4_a = create_procedural_dark_canvas(COLOR_CARMINE)
    draw_4a = ImageDraw.Draw(c4_a)
    draw_4a.text((WIDTH // 2, 220), "EXTORSÃO INTERNACIONAL VIA TELEGRAM", fill=COLOR_WHITE, font=get_font(34, bold=True), anchor="mm")
    draw_4a.rectangle([340, 310, WIDTH - 340, 730], fill=(18, 22, 32), outline=COLOR_CARMINE, width=2)
    draw_4a.text((390, 370), "CANAL: teapotuberhacker (ANÚNCIO DE LEILÃO)", fill=COLOR_YELLOW, font=get_font(22, bold=True), anchor="lm")
    auction_txt = (
        "OFFERING GTA 5 & GTA 6 SOURCE CODE AND ASSETS.\n\n"
        "• Minimum offer for GTA 5 source code: $10,000 USD (BTC / ETH)\n"
        "• GTA 6 source code not currently for sale... accepting offers above $100k.\n"
        "• Contact me immediately or full leak drops tonight."
    )
    draw_4a.text((390, 480), auction_txt, fill=COLOR_WHITE, font=get_font(22, bold=False), spacing=12)
    c4_a.save(IMG_DIR / "c4_a.jpg", "JPEG", quality=95)
    print("✓ c4_a.jpg")

    # c4_b: Força-tarefa internacional: Brasão da NCA e Selo do FBI
    c4_b = create_procedural_dark_canvas(COLOR_GOLD)
    draw_4b = ImageDraw.Draw(c4_b)
    draw_4b.text((WIDTH // 2, 140), "FORÇA-TAREFA INTERNACIONAL DE CIBERCRIME", fill=COLOR_WHITE, font=get_font(34, bold=True), anchor="mm")
    # Lado A: NCA (UK)
    draw_4b.rectangle([180, 240, WIDTH // 2 - 40, 800], fill=(16, 22, 34), outline=COLOR_GOLD, width=2)
    draw_4b.text((WIDTH // 4 + 70, 320), "NATIONAL CRIME AGENCY", fill=COLOR_GOLD, font=get_font(26, bold=True), anchor="mm")
    draw_4b.text((WIDTH // 4 + 70, 370), "NATIONAL CYBER CRIME UNIT (REINO UNIDO)", fill=COLOR_WHITE, font=get_font(18, bold=False), anchor="mm")
    draw_4b.text((WIDTH // 4 + 70, 560), "INVESTIGAÇÃO TÁTICA EM OXFORDSHIRE", fill=COLOR_GRAY, font=get_font(18, bold=True), anchor="mm")
    # Lado B: FBI Cyber Division
    draw_4b.rectangle([WIDTH // 2 + 40, 240, WIDTH - 180, 800], fill=(16, 22, 34), outline=COLOR_CARMINE, width=2)
    im_fbi = Image.open(ACERVO_DIR / "fbi_seal.png").convert("RGBA")
    fbi_w = 260
    fbi_h = int(im_fbi.height * (fbi_w / im_fbi.width))
    c4_b.paste(im_fbi.resize((fbi_w, fbi_h)), (WIDTH // 2 + (WIDTH // 2 - 180 - fbi_w) // 2 + 40, 440), im_fbi.resize((fbi_w, fbi_h)))
    draw_4b.text((WIDTH // 2 + (WIDTH // 2 - 180) // 2 + 40, 320), "FEDERAL BUREAU OF INVESTIGATION", fill=COLOR_CARMINE, font=get_font(26, bold=True), anchor="mm")
    draw_4b.text((WIDTH // 2 + (WIDTH // 2 - 180) // 2 + 40, 370), "CYBER DIVISION (ESTADOS UNIDOS)", fill=COLOR_WHITE, font=get_font(18, bold=False), anchor="mm")
    c4_b.save(IMG_DIR / "c4_b.jpg", "JPEG", quality=95)
    print("✓ c4_b.jpg")

    # c4_c: Triangulação forense apontando para Bicester
    c4_c = create_procedural_dark_canvas(COLOR_CYAN)
    draw_4c = ImageDraw.Draw(c4_c)
    draw_4c.text((WIDTH // 2, 220), "TRIANGULAÇÃO FORENSE DE METADADOS E LOGS", fill=COLOR_WHITE, font=get_font(32, bold=True), anchor="mm")
    draw_4c.rectangle([340, 300, WIDTH - 340, 760], fill=(12, 18, 28), outline=COLOR_CYAN, width=2)
    draw_4c.text((WIDTH // 2, 400), "IP DE CONEXÃO: 82.132.XXX.XX · OPERADORA: O2 UK MOBILE", fill=COLOR_CYAN, font=get_font(24, bold=True), anchor="mm")
    draw_4c.text((WIDTH // 2, 480), "TORRE CELULAR: BICESTER TOWN CENTER (RAIO: 500M)", fill=COLOR_YELLOW, font=get_font(24, bold=True), anchor="mm")
    draw_4c.text((WIDTH // 2, 560), "PONTO EXATO CONFIRMADO: TRAVELODGE HOTEL · QUARTO SOB FIANÇA", fill=COLOR_CARMINE, font=get_font(24, bold=True), anchor="mm")
    draw_4c.text((WIDTH // 2, 640), "SUSPEITO IDENTIFICADO: ARION KURTAJ (MEMBRO DO LAPSUS$)", fill=COLOR_WHITE, font=get_font(20, bold=False), anchor="mm")
    c4_c.save(IMG_DIR / "c4_c.jpg", "JPEG", quality=95)
    print("✓ c4_c.jpg")

    # c4_d: Viaturas da polícia britânica cercando o hotel
    im_police = Image.open(ACERVO_DIR / "met_police_car.jpg").convert("RGB")
    c4_d = make_ambient_canvas(im_police, WIDTH, HEIGHT, blur_radius=22, dim_factor=0.32)
    c4_d.save(IMG_DIR / "c4_d.jpg", "JPEG", quality=95)
    print("✓ c4_d.jpg")

    # c4_e: Arrombamento da porta do hotel e flagrante
    c4_e = create_procedural_dark_canvas(COLOR_CARMINE)
    draw_4e = ImageDraw.Draw(c4_e)
    draw_4e.text((WIDTH // 2, 240), "22 DE SETEMBRO DE 2022 · FLAGRANTE POLICIAL", fill=COLOR_CARMINE, font=get_font(34, bold=True), anchor="mm")
    draw_4e.rectangle([380, 330, WIDTH - 380, 750], fill=(24, 16, 20), outline=COLOR_CARMINE, width=3)
    draw_4e.text((WIDTH // 2, 420), "BATIDA TÁTICA DA UNIDADE DE CIBERCRIME DA POLÍCIA DE LONDRES", fill=COLOR_WHITE, font=get_font(24, bold=True), anchor="mm")
    draw_4e.text((WIDTH // 2, 500), "TELEVISOR DO HOTEL ENCONTRADO LIGADO COM SESSÃO ATIVA", fill=COLOR_YELLOW, font=get_font(22, bold=True), anchor="mm")
    draw_4e.text((WIDTH // 2, 580), "AMAZON FIRE STICK CONECTADO À PORTA HDMI TRASEIRA", fill=COLOR_AMBER, font=get_font(22, bold=True), anchor="mm")
    draw_4e.text((WIDTH // 2, 660), "SUSPEITO PRESO EM FLAGRANTE DELITO SEM RESISTÊNCIA", fill=COLOR_CARMINE, font=get_font(24, bold=True), anchor="mm")
    c4_e.save(IMG_DIR / "c4_e.jpg", "JPEG", quality=95)
    print("✓ c4_e.jpg")

    # c4_f: Sacola forense com o hardware apreendido
    c4_f = create_procedural_dark_canvas(COLOR_GOLD)
    draw_4f = ImageDraw.Draw(c4_f)
    draw_4f.text((WIDTH // 2, 220), "EVIDÊNCIA POLICIAL FORENSE: METROPOLITAN POLICE", fill=COLOR_WHITE, font=get_font(32, bold=True), anchor="mm")
    draw_4f.rectangle([420, 310, WIDTH - 420, 770], fill=(22, 26, 36), outline=COLOR_GOLD, width=3)
    draw_4f.text((WIDTH // 2, 380), "ITEM 01: AMAZON FIRE TV STICK 4K (SERIAL CONFIRMADO)", fill=COLOR_GOLD, font=get_font(22, bold=True), anchor="mm")
    draw_4f.text((WIDTH // 2, 450), "ITEM 02: SMARTPHONE PRÉ-PAGO (ROTEADOR DE DADOS)", fill=COLOR_WHITE, font=get_font(20, bold=False), anchor="mm")
    draw_4f.text((WIDTH // 2, 520), "ITEM 03: TECLADO E MOUSE SEM FIO USB", fill=COLOR_WHITE, font=get_font(20, bold=False), anchor="mm")
    draw_4f.text((WIDTH // 2, 620), "VALOR DO HARDWARE: US$ 90 DÓLARES", fill=COLOR_YELLOW, font=get_font(28, bold=True), anchor="mm")
    draw_4f.text((WIDTH // 2, 680), "DANO CORPORATIVO ESTIMADO: +US$ 5 MILHÕES", fill=COLOR_CARMINE, font=get_font(24, bold=True), anchor="mm")
    c4_f.save(IMG_DIR / "c4_f.jpg", "JPEG", quality=95)
    print("✓ c4_f.jpg")

    # -------------------------------------------------------------
    # ATO 5: CORTE A CORTE (c5_a até c5_f)
    # -------------------------------------------------------------
    # c5_a: Southwark Crown Court (Londres)
    im_court = Image.open(ACERVO_DIR / "southwark_crown_court.jpg").convert("RGB")
    c5_a = make_ambient_canvas(im_court, WIDTH, HEIGHT, blur_radius=22, dim_factor=0.32)
    c5_a.save(IMG_DIR / "c5_a.jpg", "JPEG", quality=95)
    print("✓ c5_a.jpg")

    # c5_b: Sentença de internação perpétua (Hospital Order Section 37)
    c5_b = create_procedural_dark_canvas(COLOR_CARMINE)
    draw_5b = ImageDraw.Draw(c5_b)
    draw_5b.rectangle([340, 160, WIDTH - 340, HEIGHT - 160], fill=(245, 245, 240), outline=COLOR_CARMINE, width=3)
    draw_5b.text((WIDTH // 2, 230), "SOUTHWARK CROWN COURT · LONDRES", fill=(10, 10, 10), font=get_font(26, bold=True, serif=True), anchor="mm")
    draw_5b.text((WIDTH // 2, 280), "HER MAJESTY'S JUDICIAL SENTENCE · 21 DE DEZEMBRO DE 2023", fill=(80, 20, 20), font=get_font(18, bold=True), anchor="mm")
    verdict_text = (
        "JUDICIAL RULING BY HER HONOUR JUDGE PATRICIA LEES:\n\n"
        "The defendant Arion Kurtaj represents an extreme and ongoing threat\n"
        "to global cybersecurity, having expressed consistent intent to reoffend.\n\n"
        "SENTENCE: Indefinite Hospital Order under Section 37 of the Mental Health Act 1983\n"
        "with Section 41 Restriction Order.\n\n"
        "The defendant shall be detained indefinitely in a secure facility\n"
        "until deemed safe by medical and judicial authorities."
    )
    draw_5b.text((400, 360), verdict_text, fill=(20, 20, 20), font=get_font(20, bold=False), spacing=10)
    draw_5b.rectangle([WIDTH - 680, 600, WIDTH - 380, 700], outline=COLOR_CARMINE, width=4)
    draw_5b.text((WIDTH - 530, 650), "DETENÇÃO PERPÉTUA", fill=COLOR_CARMINE, font=get_font(28, bold=True), anchor="mm")
    c5_b.save(IMG_DIR / "c5_b.jpg", "JPEG", quality=95)
    print("✓ c5_b.jpg")

    # c5_c: Trailer 1 Oficial de GTA VI (Jason & Lucia / Vice City)
    c5_c = create_procedural_dark_canvas(COLOR_NEON_PINK)
    draw_5c = ImageDraw.Draw(c5_c)
    im_gta_wm = Image.open(ACERVO_DIR / "gta6_wordmark.png").convert("RGBA")
    gw_w = 720
    gw_h = int(im_gta_wm.height * (gw_w / im_gta_wm.width))
    im_gta_wm_res = im_gta_wm.resize((gw_w, gw_h), Image.Resampling.LANCZOS)
    c5_c.paste(im_gta_wm_res, ((WIDTH - gw_w) // 2, 320), im_gta_wm_res)
    draw_5c.text((WIDTH // 2, 680), "GRAND THEFT AUTO VI · TRAILER 1 OFICIAL (DEZEMBRO DE 2023)", fill=COLOR_WHITE, font=get_font(32, bold=True), anchor="mm")
    draw_5c.text((WIDTH // 2, 740), "A RESPOSTA TRIUNFANTE DA ROCKSTAR GAMES APÓS O VAZAMENTO", fill=COLOR_NEON_PINK, font=get_font(22, bold=True), anchor="mm")
    c5_c.save(IMG_DIR / "c5_c.jpg", "JPEG", quality=95)
    print("✓ c5_c.jpg")

    # c5_d: Contador de views do YouTube explodindo (93 Milhões / Recorde Guinness)
    c5_d = create_procedural_dark_canvas(COLOR_YELLOW)
    draw_5d = ImageDraw.Draw(c5_d)
    draw_5d.text((WIDTH // 2, 220), "RECORDE MUNDIAL DO GUINNESS NO YOUTUBE", fill=COLOR_WHITE, font=get_font(34, bold=True), anchor="mm")
    draw_5d.rectangle([340, 300, WIDTH - 340, 760], fill=(16, 20, 30), outline=COLOR_YELLOW, width=3)
    draw_5d.text((WIDTH // 2, 390), "GRAND THEFT AUTO VI TRAILER 1", fill=COLOR_WHITE, font=get_font(28, bold=True), anchor="mm")
    draw_5d.text((WIDTH // 2, 490), "93.000.000+", fill=COLOR_YELLOW, font=get_font(84, bold=True), anchor="mm")
    draw_5d.text((WIDTH // 2, 590), "VISUALIZAÇÕES EM APENAS 24 HORAS", fill=COLOR_WHITE, font=get_font(26, bold=True), anchor="mm")
    draw_5d.text((WIDTH // 2, 670), "O VÍDEO NÃO MUSICAL MAIS ASSISTIDO DA HISTÓRIA DA INTERNET", fill=COLOR_GOLD, font=get_font(20, bold=False), anchor="mm")
    c5_d.save(IMG_DIR / "c5_d.jpg", "JPEG", quality=95)
    print("✓ c5_d.jpg")

    # c5_e: Split-Screen Final: Fortaleza de 2 Bilhões vs Fire Stick de US$ 40
    c5_e = Image.new("RGB", (WIDTH, HEIGHT), (10, 14, 22))
    half_w = WIDTH // 2
    # Lado A: Rockstar North HQ
    left_crop = fit_to_canvas(im_hq, half_w, HEIGHT)
    c5_e.paste(left_crop, (0, 0))
    # Lado B: Fire Stick
    right_crop = fit_to_canvas(im_stick, half_w, HEIGHT)
    c5_e.paste(right_crop, (half_w, 0))
    # Linha divisória
    draw_5e = ImageDraw.Draw(c5_e)
    draw_5e.line([(half_w, 0), (half_w, HEIGHT)], fill=COLOR_GOLD, width=4)
    # Badges nos rodapés
    draw_5e.rounded_rectangle([40, HEIGHT - 100, half_w - 40, HEIGHT - 40], radius=6, fill=(16, 20, 30, 240), outline=COLOR_GOLD, width=2)
    draw_5e.text((half_w // 2, HEIGHT - 70), "A FORTALEZA DE US$ 2 BILHÕES", fill=COLOR_WHITE, font=get_font(22, bold=True), anchor="mm")
    draw_5e.rounded_rectangle([half_w + 40, HEIGHT - 100, WIDTH - 40, HEIGHT - 40], radius=6, fill=(16, 20, 30, 240), outline=COLOR_CARMINE, width=2)
    draw_5e.text((half_w + half_w // 2, HEIGHT - 70), "O HARDWARE DE US$ 40", fill=COLOR_YELLOW, font=get_font(22, bold=True), anchor="mm")
    draw_corner_brackets(draw_5e, 20, 20, WIDTH - 20, HEIGHT - 20, arm_len=50, thickness=3, color=COLOR_GOLD)
    c5_e.save(IMG_DIR / "c5_e.jpg", "JPEG", quality=95)
    print("✓ c5_e.jpg")

    # c5_f: Capa de Encerramento / CTA Oficial do Códice Corporativo
    c5_f = create_procedural_dark_canvas(COLOR_GOLD)
    draw_5f = ImageDraw.Draw(c5_f)
    draw_5f.text((WIDTH // 2, 260), "CÓDICE CORPORATIVO", fill=COLOR_WHITE, font=get_font(56, bold=True, serif=True), anchor="mm")
    draw_5f.text((WIDTH // 2, 340), "DOSSIÊS DE INVESTIGAÇÃO CORPORATIVA", fill=COLOR_GOLD, font=get_font(22, bold=True), anchor="mm")
    draw_5f.rectangle([480, 440, WIDTH - 480, 680], fill=(18, 24, 38), outline=COLOR_CARMINE, width=3)
    draw_5f.text((WIDTH // 2, 510), "INSCREVA-SE NO CANAL E ATIVE O SINO", fill=COLOR_WHITE, font=get_font(28, bold=True), anchor="mm")
    draw_5f.text((WIDTH // 2, 580), "PRÓXIMO EPISÓDIO NO RADAR: EA VS TAKE-TWO (A OFERTA DE US$ 2 BILHÕES)", fill=COLOR_YELLOW, font=get_font(20, bold=True), anchor="mm")
    c5_f.save(IMG_DIR / "c5_f.jpg", "JPEG", quality=95)
    print("✓ c5_f.jpg")

    # -------------------------------------------------------------
    # MINIATURA OFICIAL DE CONFRONTO (YOUTUBE)
    # -------------------------------------------------------------
    print("🎨 Gerando miniatura oficial de alto CTR (O Hack do Século)...")
    thumb = Image.new("RGB", (WIDTH, HEIGHT), (10, 14, 22))
    
    # Lado Esquerdo: Rockstar / GTA VI Neon (Rosa e Dourado)
    left_canvas = Image.new("RGB", (half_w, HEIGHT), (22, 10, 26))
    thumb.paste(left_canvas, (0, 0))
    # Colocar logo GTA VI na esquerda
    im_gta_lg = Image.open(ACERVO_DIR / "gta6_logo.png").convert("RGBA")
    gl_w = 480
    gl_h = int(im_gta_lg.height * (gl_w / im_gta_lg.width))
    im_gta_lg_res = im_gta_lg.resize((gl_w, gl_h), Image.Resampling.LANCZOS)
    thumb.paste(im_gta_lg_res, ((half_w - gl_w) // 2, 220), im_gta_lg_res)
    
    # Lado Direito: Terminal Hacker / Fire Stick / Alerta FBI (Azul Hacker e Vermelho)
    right_canvas = Image.new("RGB", (half_w, HEIGHT), (12, 18, 30))
    thumb.paste(right_canvas, (half_w, 0))
    # Colocar Fire Stick e FBI na direita
    st_w = 420
    st_h = int(im_stick.height * (st_w / im_stick.width))
    im_st_res = im_stick.resize((st_w, st_h), Image.Resampling.LANCZOS)
    thumb.paste(im_st_res, (half_w + (half_w - st_w) // 2, 240))
    
    # Linha divisória de choque central
    draw_th = ImageDraw.Draw(thumb)
    for offset in range(-8, 9):
        col = COLOR_NEON_PINK if offset < 0 else COLOR_YELLOW
        draw_th.line([(half_w + offset, 0), (half_w + offset, HEIGHT)], fill=col, width=1)
    draw_th.line([(half_w, 0), (half_w, HEIGHT)], fill=COLOR_WHITE, width=4)
    
    # Sombra inferior pesada para textos
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_ov = ImageDraw.Draw(overlay)
    for y in range(HEIGHT // 2, HEIGHT):
        alpha = int(240 * ((y - HEIGHT // 2) / (HEIGHT // 2.0))**1.3)
        d_ov.line([(0, y), (WIDTH, y)], fill=(6, 8, 14, alpha))
    thumb.paste(overlay, (0, 0), overlay)
    draw_th = ImageDraw.Draw(thumb)
    
    # Badges nos rodapés
    draw_th.rounded_rectangle([45, HEIGHT - 95, 45 + 470, HEIGHT - 35], radius=8, fill=(18, 22, 34, 245), outline=COLOR_NEON_PINK, width=3)
    draw_th.text((45 + 235, HEIGHT - 65), "A FORTALEZA DE US$ 2 BILHÕES", fill=COLOR_WHITE, font=get_font(25, bold=True), anchor="mm")
    
    draw_th.rounded_rectangle([WIDTH - 45 - 470, HEIGHT - 95, WIDTH - 45, HEIGHT - 35], radius=8, fill=(18, 22, 34, 245), outline=COLOR_YELLOW, width=3)
    draw_th.text((WIDTH - 45 - 235, HEIGHT - 65), "O HARDWARE DE US$ 40", fill=COLOR_YELLOW, font=get_font(25, bold=True), anchor="mm")
    
    # Tag superior HISTÓRIA REAL
    draw_th.rounded_rectangle([half_w - 140, 25, half_w + 140, 75], radius=6, fill=(10, 14, 22, 245), outline=COLOR_YELLOW, width=2)
    draw_th.text((half_w, 50), "HISTÓRIA REAL", fill=COLOR_YELLOW, font=get_font(22, bold=True), anchor="mm")
    
    # Tipografia Central de Impacto
    # Linha 1: O HACK DO SÉCULO
    f_main = get_font(98, bold=True)
    draw_th.text((half_w + 5, 705 + 5), "O HACK DO SÉCULO", fill=(0, 0, 0), font=f_main, anchor="mm")
    draw_th.text((half_w, 705), "O HACK DO SÉCULO", fill=COLOR_WHITE, font=f_main, anchor="mm")
    
    # Linha 2: O SEGREDO DE 2 BILHÕES ROUBADO
    f_sub = get_font(42, bold=True)
    draw_th.text((half_w + 4, 805 + 4), "O SEGREDO DE 2 BILHÕES ROUBADO", fill=(0, 0, 0), font=f_sub, anchor="mm")
    draw_th.text((half_w, 805), "O SEGREDO DE 2 BILHÕES ROUBADO", fill=COLOR_YELLOW, font=f_sub, anchor="mm")
    
    draw_th.rectangle([0, 0, WIDTH - 1, HEIGHT - 1], outline=COLOR_YELLOW, width=4)
    
    thumb_path = BASE_DIR / "thumbnail_ep05_youtube.jpg"
    thumb.save(thumb_path, "JPEG", quality=95)
    thumb.save(THUMB_DIR / "thumbnail_confronto.jpg", "JPEG", quality=95)
    print(f"✓ Miniatura oficial criada: {thumb_path}")
    print("\n🎉 Todas as 28 imagens, 5 capas e miniatura foram geradas com sucesso total!")

if __name__ == "__main__":
    generate_all_images()
