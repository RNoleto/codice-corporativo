"""
Gerador de Imagem Totalmente Nova: Mesa de Investigação Forense · Episódio 06
Códice Corporativo: A Espiã que Derrubou a Nvidia

Cria uma cena 100% nova, cinematográfica, fotorrealista e limpa:
- Superfície de mesa de madeira maciça escura com iluminação chiaroscuro de luminária de latão.
- Pasta dossiê manila física aberta com carimbo circular autêntico 'CONFIDENCIAL · CÓDICE CORPORATIVO · ARQUIVO 006'.
- Mural de evidências com fotos reais de Jensen Huang (CEO Nvidia) e Alice Huang (Foto real de arquivo), conectadas por fios vermelhos tensionados e alfinetes 3D à rota de contrabando em Singapura.
- Blueprint técnico da arquitetura Nvidia Hopper GH100 com silício sob a lente de vidro de uma lupa de latão.
- Recortes do The Wall Street Journal e Financial Times (outubro de 2023) sobre o embargo de chips para a China.
- Memorando oficial do Departamento de Comércio dos EUA (BIS) e Post-it amarelo investigativo.
- Caneta tinteiro executiva preta e dourada, cinzeiro, manchas de café e clipes de papel.
- HUD documental limpo e oficial do Códice Corporativo (sem duplicidades nem resquícios de outros episódios).
"""

import math
from pathlib import Path
import numpy as np
from PIL import Image, ImageOps, ImageEnhance, ImageChops, ImageDraw, ImageFont, ImageFilter

BASE_DIR = Path(__file__).resolve().parent.parent
ACERVO = BASE_DIR / "producao" / "ep06" / "acervo_bruto"
OUTPUT_DIR = BASE_DIR / "episodios" / "ep06_a_espia_que_derrubou_a_nvidia" / "thumbnails"

WIDTH = 1920
HEIGHT = 1080

def get_font(name, size):
    fonts_dir = Path("C:/Windows/Fonts")
    font_map = {
        "georgia_bold": fonts_dir / "georgiab.ttf",
        "georgia": fonts_dir / "georgia.ttf",
        "arial_bold": fonts_dir / "arialbd.ttf",
        "arial": fonts_dir / "arial.ttf",
        "consolas": fonts_dir / "consola.ttf",
        "consolas_bold": fonts_dir / "consolab.ttf",
        "times_bold": fonts_dir / "timesbd.ttf",
        "times": fonts_dir / "times.ttf",
    }
    p = font_map.get(name, fonts_dir / "arialbd.ttf")
    if p.exists():
        try:
            return ImageFont.truetype(str(p), size)
        except Exception:
            pass
    return ImageFont.load_default()

def draw_curved_text(base_img, center_x, center_y, radius, text, font, fill, start_angle_deg, is_clockwise=True):
    total_chars = len(text)
    if total_chars == 0:
        return
    char_widths = [font.getlength(c) for c in text]
    avg_w = sum(char_widths) / total_chars
    arc_per_char = (avg_w / radius) * (180.0 / math.pi) * 1.15
    total_arc = arc_per_char * (total_chars - 1)
    
    current_angle = start_angle_deg - (total_arc / 2.0) if is_clockwise else start_angle_deg + (total_arc / 2.0)
    for c in text:
        rad = math.radians(current_angle)
        x = center_x + radius * math.sin(rad)
        y = center_y - radius * math.cos(rad)
        rot = current_angle if is_clockwise else current_angle + 180.0
        
        char_canvas = Image.new("RGBA", (50, 50), (0, 0, 0, 0))
        cdraw = ImageDraw.Draw(char_canvas)
        cw = font.getlength(c)
        cdraw.text(((50 - cw) / 2.0, 10), c, font=font, fill=fill)
        rot_c = char_canvas.rotate(-rot, resample=Image.Resampling.BICUBIC, expand=True)
        base_img.paste(rot_c, (int(x - rot_c.width / 2.0), int(y - rot_c.height / 2.0)), rot_c)
        current_angle += arc_per_char if is_clockwise else -arc_per_char

def add_drop_shadow(element_img, offset=(12, 16), blur=14, opacity=140):
    """Cria uma sombra suave direcional a partir da fonte de luz do canto superior esquerdo."""
    w, h = element_img.size
    shadow_w = w + abs(offset[0]) + blur * 2
    shadow_h = h + abs(offset[1]) + blur * 2
    
    shadow_canvas = Image.new("RGBA", (shadow_w, shadow_h), (0, 0, 0, 0))
    # Máscara do elemento
    alpha = element_img.split()[-1]
    shadow_mask = Image.new("RGBA", (w, h), (10, 8, 6, opacity))
    shadow_mask.putalpha(alpha)
    
    sx = blur + max(0, offset[0])
    sy = blur + max(0, offset[1])
    shadow_canvas.paste(shadow_mask, (sx, sy), shadow_mask)
    shadow_canvas = shadow_canvas.filter(ImageFilter.GaussianBlur(blur // 2))
    
    # Cola o elemento sobre a sombra
    ex = blur + max(0, -offset[0])
    ey = blur + max(0, -offset[1])
    shadow_canvas.paste(element_img, (ex, ey), element_img)
    return shadow_canvas, (ex, ey)

# -------------------------------------------------------------------------
# CONSTRUÇÃO DO FUNDO DE MESA DE MADEIRA RÚSTICA COM ILUMINAÇÃO CHIAROSCURO
# -------------------------------------------------------------------------
def create_noir_desk_background():
    """Gera mesa de mogno nobre escuro com veios de madeira, iluminação focal de abajur e vinheta."""
    print("Criando fundo de mesa de madeira escura com iluminação de cinema noir...")
    # Base de madeira com veios simulados
    arr = np.zeros((HEIGHT, WIDTH, 3), dtype=np.float32)
    
    # Cor base: mogno nobre escuro
    # x percorre veios, y percorre tábuas
    np.random.seed(42)
    # Veios de madeira horizontais
    y_coords = np.linspace(0, 15, HEIGHT)[:, None]
    x_coords = np.linspace(0, 4, WIDTH)[None, :]
    grain = np.sin(y_coords * 8 + np.sin(x_coords * 3) * 2) * 12
    fine_noise = np.random.normal(0, 4, (HEIGHT, WIDTH))
    
    r_channel = np.clip(38 + grain * 0.8 + fine_noise, 18, 65)
    g_channel = np.clip(24 + grain * 0.5 + fine_noise * 0.8, 12, 45)
    b_channel = np.clip(16 + grain * 0.3 + fine_noise * 0.6, 8, 30)
    
    arr[:, :, 0] = r_channel
    arr[:, :, 1] = g_channel
    arr[:, :, 2] = b_channel
    
    wood_img = Image.fromarray(arr.astype(np.uint8)).convert("RGB")
    
    # Tábuas de madeira (linhas horizontais sutis)
    d_wood = ImageDraw.Draw(wood_img)
    for plank_y in range(180, HEIGHT, 240):
        d_wood.line([(0, plank_y), (WIDTH, plank_y)], fill=(12, 8, 4), width=3)
        d_wood.line([(0, plank_y + 3), (WIDTH, plank_y + 3)], fill=(55, 38, 24), width=1)
        
    # Iluminação dramática chiaroscuro de luminária de latão (canto superior esquerdo: cx=220, cy=180)
    light_map = Image.new("L", (WIDTH, HEIGHT), 0)
    d_lm = ImageDraw.Draw(light_map)
    
    lamp_x, lamp_y = 220, 180
    # Círculos concêntricos de calor âmbar
    for r in range(1200, 0, -20):
        lum = int(255 * (1.0 - (r / 1200.0) ** 0.85))
        d_lm.ellipse([(lamp_x - r, lamp_y - r), (lamp_x + r, lamp_y + r)], fill=lum)
        
    light_map = light_map.filter(ImageFilter.GaussianBlur(40))
    
    # Aplica calor de luz âmbar/dourada
    amber_light = Image.new("RGB", (WIDTH, HEIGHT), (120, 85, 35))
    wood_img = ImageChops.screen(wood_img, ImageChops.multiply(amber_light, ImageOps.colorize(light_map, (0,0,0), (255,255,255))))
    
    # Vinheta dramática nos 4 cantos
    vignette = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_vig = ImageDraw.Draw(vignette)
    
    for r in range(1300, 500, -30):
        alpha = int(190 * ((r - 500) / 800.0) ** 1.3)
        d_vig.ellipse([(WIDTH//2 - r, HEIGHT//2 - r * 0.7), (WIDTH//2 + r, HEIGHT//2 + r * 0.7)], outline=(4, 3, 2, alpha), width=35)
        
    vignette = vignette.filter(ImageFilter.GaussianBlur(50))
    wood_composite = Image.alpha_composite(wood_img.convert("RGBA"), vignette)
    
    # Desenho da luminária de latão vintage no canto superior esquerdo (abajur clássico de banqueiro)
    d_lamp = ImageDraw.Draw(wood_composite)
    # Haste e cúpula de latão dourado
    d_lamp.ellipse([(lamp_x - 130, lamp_y - 120), (lamp_x + 130, lamp_y + 40)], fill=(160, 125, 45, 230), outline=(230, 195, 90, 255), width=3)
    d_lamp.ellipse([(lamp_x - 90, lamp_y - 90), (lamp_x + 90, lamp_y + 10)], fill=(210, 175, 75, 255))
    # Brilho central da lâmpada
    d_lamp.ellipse([(lamp_x - 50, lamp_y - 50), (lamp_x + 50, lamp_y - 10)], fill=(255, 245, 200, 255))
    # Base de latão
    d_lamp.ellipse([(lamp_x - 70, lamp_y + 120), (lamp_x + 70, lamp_y + 170)], fill=(110, 80, 25, 255), outline=(180, 140, 50, 255), width=3)
    d_lamp.line([(lamp_x, lamp_y + 20), (lamp_x, lamp_y + 140)], fill=(190, 150, 60, 255), width=16)
    d_lamp.line([(lamp_x + 2, lamp_y + 20), (lamp_x + 2, lamp_y + 140)], fill=(255, 230, 140, 255), width=4)
    
    return wood_composite

# -------------------------------------------------------------------------
# ELEMENTO 1: PASTA DOSSIÊ MANILA ABERTA NO CENTRO DA MESA
# -------------------------------------------------------------------------
def create_manila_dossier():
    """Gera pasta manila física aberta com abas esquerda e direita, vinco central e textura de papelão pardo."""
    w, h = 1040, 690
    folder = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(folder)
    
    # Papel manila envelhecido
    color_manila = (235, 218, 182, 255)
    color_border = (165, 145, 110, 255)
    
    # Aba esquerda
    d.rounded_rectangle([(10, 20), (w // 2 - 4, h - 20)], radius=12, fill=color_manila, outline=color_border, width=2)
    # Aba direita
    d.rounded_rectangle([(w // 2 + 4, 20), (w - 10, h - 20)], radius=12, fill=(230, 212, 175, 255), outline=color_border, width=2)
    # Vinco central escuro da dobra
    d.line([(w // 2, 20), (w // 2, h - 20)], fill=(125, 105, 75, 230), width=6)
    d.line([(w // 2 + 3, 20), (w // 2 + 3, h - 20)], fill=(255, 240, 210, 180), width=2) # reflexo do vinco
    
    # Orelha/aba superior de arquivo na esquerda
    d.polygon([(40, 20), (60, 4), (240, 4), (260, 20)], fill=color_manila, outline=color_border)
    f_tab = get_font("consolas_bold", 9)
    d.text((70, 7), "ARQUIVO 006 · CASO NVIDIA // CLASSIFICADO", font=f_tab, fill=(90, 75, 55))
    
    # Fundo de cortiça/cartão na aba direita para alfinetes
    d.rounded_rectangle([(w // 2 + 20, 36), (w - 26, h - 36)], radius=6, fill=(215, 192, 155, 255), outline=(160, 135, 95, 255), width=1)
    
    # Mancha circular de café na aba esquerda
    coffee = Image.new("RGBA", (150, 150), (0, 0, 0, 0))
    d_cf = ImageDraw.Draw(coffee)
    d_cf.ellipse([(12, 12), (138, 138)], outline=(115, 75, 35, 80), width=7)
    d_cf.ellipse([(16, 16), (134, 134)], outline=(90, 55, 25, 50), width=3)
    coffee = coffee.filter(ImageFilter.GaussianBlur(1.2))
    folder.paste(coffee, (40, 470), coffee)
    
    # CARIMBO CIRCULAR AUTÊNTICO DO CÓDICE NA ABA ESQUERDA
    stamp_diameter = 270
    stamp = Image.new("RGBA", (stamp_diameter, stamp_diameter), (0, 0, 0, 0))
    d_st = ImageDraw.Draw(stamp)
    cx, cy = stamp_diameter // 2, stamp_diameter // 2
    r_out = stamp_diameter // 2 - 8
    r_in = r_out - 16
    c_red = (185, 28, 28, 235)
    
    d_st.ellipse([(cx - r_out, cy - r_out), (cx + r_out, cy + r_out)], outline=c_red, width=4)
    d_st.ellipse([(cx - r_in, cy - r_in), (cx + r_in, cy + r_in)], outline=c_red, width=2)
    
    # Pontilhado
    for i in range(40):
        ang = (2 * math.pi / 40) * i
        px = cx + (r_in - 8) * math.cos(ang)
        py = cy + (r_in - 8) * math.sin(ang)
        d_st.ellipse([(px - 1, py - 1), (px + 1, py + 1)], fill=c_red)
        
    f_arc1 = get_font("georgia_bold", 13)
    draw_curved_text(stamp, cx, cy, r_in - 22, "★ CÓDICE CORPORATIVO ★ DOSSIÊ", f_arc1, c_red, start_angle_deg=0, is_clockwise=True)
    
    banner_y = cy - 20
    d_st.line([(cx - r_in + 12, banner_y), (cx + r_in - 12, banner_y)], fill=c_red, width=2)
    d_st.line([(cx - r_in + 12, banner_y + 40), (cx + r_in - 12, banner_y + 40)], fill=c_red, width=2)
    f_mid = get_font("georgia_bold", 24)
    mid_txt = "CONFIDENCIAL"
    mw = f_mid.getlength(mid_txt)
    d_st.text((cx - mw // 2, banner_y + 8), mid_txt, font=f_mid, fill=c_red)
    
    f_arc2 = get_font("consolas_bold", 13)
    draw_curved_text(stamp, cx, cy, r_in - 22, "ARQUIVO 006 · CASO NVIDIA", f_arc2, c_red, start_angle_deg=180, is_clockwise=False)
    
    # Rotaciona carimbo com ângulo natural (~9 graus)
    rot_stamp = stamp.rotate(9, expand=True, resample=Image.Resampling.BICUBIC)
    folder.paste(rot_stamp, (100, 190), rot_stamp)
    
    # Clipes metálicos na borda superior esquerda
    d.rounded_rectangle([(60, 8), (82, 55)], radius=7, outline=(180, 185, 195, 255), width=3)
    d.rounded_rectangle([(65, 16), (77, 48)], radius=5, outline=(140, 145, 155, 255), width=2)
    
    return folder

# -------------------------------------------------------------------------
# FOTOS POLAROID DOS INVESTIGADOS COM TRATAMENTO ANALÓGICO
# -------------------------------------------------------------------------
def create_polaroid_evidence(img_path, target_w=175, target_h=215, label="", sublabel=""):
    """Gera fotografia polaroid com moldura de papel cartão, fotografia P&B e legenda datilografada."""
    src = Image.open(img_path).convert("RGBA")
    src = ImageOps.exif_transpose(src)
    if src.mode == "RGBA":
        bg = Image.new("RGBA", src.size, (25, 28, 35, 255))
        bg.paste(src, (0, 0), src)
        src = bg.convert("RGB")
        
    src_gray = ImageOps.grayscale(src)
    src_gray = ImageEnhance.Contrast(src_gray).enhance(1.3)
    src_thumb = ImageOps.fit(src_gray, (target_w, target_h), Image.Resampling.LANCZOS, centering=(0.5, 0.2))
    
    # Tonalização quente sutil
    tint = Image.new("RGB", (target_w, target_h), (242, 238, 228))
    src_thumb = ImageChops.multiply(src_thumb.convert("RGB"), tint)
    
    # Granulação analógica
    arr = np.array(src_thumb, dtype=np.float32)
    noise = np.random.normal(0, 3.0, arr.shape)
    arr = np.clip(arr + noise, 0, 255).astype(np.uint8)
    src_thumb = Image.fromarray(arr).convert("RGBA")
    
    border_s, border_t, border_b = 10, 10, 42
    card_w = target_w + border_s * 2
    card_h = target_h + border_t + border_b
    
    card = Image.new("RGBA", (card_w, card_h), (246, 243, 234, 255))
    card.paste(src_thumb, (border_s, border_t))
    
    d_c = ImageDraw.Draw(card)
    d_c.rectangle([(0, 0), (card_w - 1, card_h - 1)], outline=(195, 185, 170, 255), width=1)
    
    if label:
        f_lbl = get_font("consolas_bold", 10)
        d_c.text((border_s + 2, target_h + border_t + 8), label, font=f_lbl, fill=(30, 30, 30))
    if sublabel:
        f_sub = get_font("consolas", 8)
        d_c.text((border_s + 2, target_h + border_t + 24), sublabel, font=f_sub, fill=(160, 20, 20))
        
    return card

def make_3d_pushpin(size=26):
    """Gera alfinete vermelho forense com relevo esférico e brilho especular 3D."""
    pin = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(pin)
    r = size // 2 - 2
    cx, cy = size // 2, size // 2
    d.ellipse([(cx - r + 1, cy - r + 2), (cx + r + 1, cy + r + 2)], fill=(20, 5, 5, 130))
    d.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=(215, 25, 25, 255), outline=(120, 10, 10, 255), width=2)
    d.ellipse([(cx - r//2 - 1, cy - r//2 - 1), (cx, cy)], fill=(255, 140, 140, 230))
    d.ellipse([(cx - r//3, cy - r//3), (cx - 1, cy - 1)], fill=(255, 255, 255, 250))
    return pin

# -------------------------------------------------------------------------
# ELEMENTO 2: BLUEPRINT TÉCNICO NVIDIA H100 (FOLHA MILIMETRADA)
# -------------------------------------------------------------------------
def create_h100_blueprint(width=420, height=480):
    """Gera folha milimetrada técnica com a arquitetura GH100 Hopper e carimbo de embargo."""
    sheet = Image.new("RGBA", (width, height), (247, 243, 228, 255))
    d = ImageDraw.Draw(sheet)
    
    # Grade milimetrada fina
    grid_c = (225, 215, 195, 180)
    for x in range(0, width, 16):
        d.line([(x, 0), (x, height)], fill=grid_c, width=1)
    for y in range(0, height, 16):
        d.line([(0, y), (width, y)], fill=grid_c, width=1)
        
    d.rectangle([(8, 8), (width - 9, height - 9)], outline=(160, 140, 110, 255), width=2)
    
    # Cabeçalho
    f_h = get_font("consolas_bold", 12)
    d.text((18, 16), "NVIDIA® GH100 HOPPER ARCHITECTURE", font=f_h, fill=(25, 25, 25))
    f_sub = get_font("consolas", 8)
    d.text((18, 34), "SPEC: 144 SMs · 80GB HBM3 · TSMC 4N PROCESS · DIE: 814mm²", font=f_sub, fill=(65, 65, 65))
    d.line([(18, 48), (width - 18, 48)], fill=(130, 110, 85), width=1)
    
    # Imagem esquemática da placa H100
    h100_src = ACERVO / "h100_board.png"
    if h100_src.exists():
        im_chip = Image.open(h100_src).convert("RGBA")
        im_chip = ImageOps.fit(im_chip, (width - 50, 220), Image.Resampling.LANCZOS)
        chip_gray = ImageOps.grayscale(im_chip)
        chip_gray = ImageEnhance.Contrast(chip_gray).enhance(1.4)
        sheet.paste(chip_gray.convert("RGBA"), (25, 60))
        d.rectangle([(25, 60), (width - 25, 280)], outline=(140, 120, 95), width=1)
        
    f_tag = get_font("consolas_bold", 10)
    f_val = get_font("consolas", 8)
    d.text((25, 292), "▶ GH100 SILICON DIE [TSMC TAIWAN]", font=f_tag, fill=(185, 28, 28))
    d.text((25, 308), "▶ 6x HBM3 MEMORY STACKS // 3.35 TB/s BANDWIDTH", font=f_val, fill=(45, 45, 45))
    d.text((25, 324), "▶ 4th GEN TENSOR CORES (FP8 ENGINE)", font=f_val, fill=(45, 45, 45))
    d.text((25, 340), "▶ CLASSIFIED TARGET: CHINESE MILITARY AI LABS", font=f_tag, fill=(185, 28, 28))
    
    # Carimbo de Embargo US BIS
    d.rectangle([(20, 368), (width - 20, 440)], outline=(220, 38, 38, 240), width=2)
    d.rectangle([(23, 371), (width - 23, 437)], outline=(220, 38, 38, 160), width=1)
    d.text((30, 378), "RESTRICTED EXPORT ASSET // US BIS ORDER", font=get_font("consolas_bold", 11), fill=(185, 28, 28))
    d.text((30, 398), "ECCN 3A090.a · EMBARGO IMPLEMENTED: 17 OCT 2023", font=get_font("consolas", 8), fill=(150, 25, 25))
    d.text((30, 414), "SURVEILLANCE INQUIRY: DOJ / SEC / FBI ENFORCEMENT", font=get_font("consolas", 8), fill=(80, 80, 80))
    
    return sheet

# -------------------------------------------------------------------------
# ELEMENTO 3: LUPA DE LATÃO COM SILÍCIO REAL AMPLIADO
# -------------------------------------------------------------------------
def create_magnifying_glass(diameter=195):
    """Gera lupa realista com lente de vidro examinando o silício real da Nvidia H100."""
    glass = Image.new("RGBA", (diameter + 130, diameter + 150), (0, 0, 0, 0))
    r = diameter // 2
    cx, cy = r + 15, r + 15
    
    die_path = ACERVO / "nvidia_chip_die.jpg"
    if die_path.exists():
        im_die = Image.open(die_path).convert("RGB")
        dw, dh = im_die.size
        crop_die = im_die.crop((int(dw * 0.38), int(dh * 0.38), int(dw * 0.62), int(dh * 0.62)))
        crop_die = ImageOps.fit(crop_die, (diameter, diameter), Image.Resampling.LANCZOS)
        crop_die = ImageEnhance.Contrast(crop_die).enhance(1.4)
        crop_die = ImageEnhance.Color(crop_die).enhance(1.2)
        
        mask = Image.new("L", (diameter, diameter), 0)
        d_mask = ImageDraw.Draw(mask)
        d_mask.ellipse([(0, 0), (diameter - 1, diameter - 1)], fill=255)
        glass.paste(crop_die.convert("RGBA"), (cx - r, cy - r), mask)
        
    d = ImageDraw.Draw(glass)
    # Reflexo de vidro ótico (crescente branco)
    d.arc([(cx - r + 8, cy - r + 8), (cx + r - 8, cy + r - 8)], start=205, end=315, fill=(255, 255, 255, 210), width=5)
    d.arc([(cx - r + 12, cy - r + 12), (cx + r - 12, cy + r - 12)], start=215, end=305, fill=(255, 255, 255, 130), width=3)
    
    # Aro de latão polido 3D
    for i in range(7):
        shade = 175 + i * 10
        d.ellipse([(cx - r - i, cy - r - i), (cx + r + i, cy + r + i)], outline=(shade, shade - 45, 60, 255), width=2)
    d.ellipse([(cx - r - 7, cy - r - 7), (cx + r + 7, cy + r + 7)], outline=(70, 50, 25, 255), width=2)
    
    # Cabo de madeira nobre torneada apontando para diagonal inferior esquerda
    handle_len = 120
    h_rad = math.radians(135)
    hx_end = cx + int(handle_len * math.cos(h_rad))
    hy_end = cy + int(handle_len * math.sin(h_rad))
    
    d.line([(cx - r + 6, cy + r - 6), (cx - r - 10, cy + r + 10)], fill=(215, 170, 75, 255), width=12)
    d.line([(cx - r - 10, cy + r + 10), (hx_end, hy_end)], fill=(45, 26, 16, 255), width=14)
    d.line([(cx - r - 10, cy + r + 10), (hx_end, hy_end)], fill=(125, 80, 48, 255), width=6)
    d.ellipse([(hx_end - 8, hy_end - 8), (hx_end + 8, hy_end + 8)], fill=(195, 150, 65, 255))
    
    return glass

# -------------------------------------------------------------------------
# ELEMENTO 4: JORNAIS, MEMORANDOS E POST-IT (OUTUBRO DE 2023)
# -------------------------------------------------------------------------
def create_wsj_clipping(width=390, height=185):
    """Gera recorte de jornal The Wall Street Journal de 17 out 2023."""
    clip = Image.new("RGBA", (width, height), (245, 242, 233, 255))
    d = ImageDraw.Draw(clip)
    d.rectangle([(0, 0), (width - 1, height - 1)], outline=(190, 185, 170, 255), width=1)
    
    f_wsj = get_font("times_bold", 19)
    d.text((width // 2, 20), "THE WALL STREET JOURNAL.", font=f_wsj, fill=(20, 20, 20), anchor="mm")
    d.line([(15, 34), (width - 15, 34)], fill=(0, 0, 0), width=1)
    
    f_date = get_font("times", 8)
    d.text((18, 40), "TUESDAY, OCTOBER 17, 2023 · VOL. CCLXXXII NO. 89", font=f_date, fill=(60, 60, 60))
    d.line([(15, 50), (width - 15, 50)], fill=(0, 0, 0), width=1)
    
    f_head = get_font("times_bold", 14)
    d.text((18, 58), "U.S. RESTRICTS ADVANCED A.I. CHIPS", font=f_head, fill=(10, 10, 10))
    d.text((18, 74), "AS SMUGGLING RING IS UNCOVERED", font=f_head, fill=(10, 10, 10))
    d.line([(18, 92), (width - 25, 92)], fill=(220, 38, 38, 220), width=3)
    
    body_txt = (
        "WASHINGTON — The Commerce Department expanded export curbs on\n"
        "Nvidia's high-end computing chips, citing secret diversion routes\n"
        "funneling advanced Hopper GPUs into Chinese military labs.\n"
        "Investigators focus on Singapore-based Megaspeed International."
    )
    d.multiline_text((18, 102), body_txt, font=get_font("times", 9), fill=(40, 40, 40), spacing=3)
    return clip

def create_ft_clipping(width=410, height=130):
    """Gera recorte do Financial Times em papel salmão clássico."""
    ft = Image.new("RGBA", (width, height), (247, 230, 218, 255))
    d = ImageDraw.Draw(ft)
    d.rectangle([(0, 0), (width - 1, height - 1)], outline=(200, 170, 150), width=1)
    
    d.text((width // 2, 18), "FINANCIAL TIMES", font=get_font("times_bold", 16), fill=(20, 20, 20), anchor="mm")
    d.line([(15, 30), (width - 15, 30)], fill=(80, 60, 50), width=1)
    
    f_h = get_font("times_bold", 12)
    d.text((15, 38), "The $3 Trillion Fall: Silicon Valley Emperor", font=f_h, fill=(20, 20, 20))
    d.text((15, 54), "Caught in Crossfire of China Chip Espionage", font=f_h, fill=(20, 20, 20))
    
    f_sub = get_font("times", 9)
    d.text((15, 76), "Jensen Huang's empire faces unprecedented federal scrutiny.", font=f_sub, fill=(60, 40, 30))
    d.text((15, 92), "Allegations of covert romantic ties to Singapore conduit.", font=f_sub, fill=(185, 28, 28))
    return ft

def create_bis_subpoena(width=340, height=140):
    """Gera memorando oficial do Bureau of Industry and Security (BIS)."""
    memo = Image.new("RGBA", (width, height), (248, 246, 240, 255))
    d = ImageDraw.Draw(memo)
    d.rectangle([(0, 0), (width - 1, height - 1)], outline=(180, 175, 160), width=1)
    
    f_mhead = get_font("consolas_bold", 10)
    d.text((15, 12), "U.S. DEPT OF COMMERCE · BIS ENFORCEMENT", font=f_mhead, fill=(30, 30, 30))
    d.text((15, 28), "CASE: US-DOJ-2023-NV800 · EXPORT ORDER", font=f_mhead, fill=(185, 28, 28))
    d.line([(15, 44), (width - 15, 44)], fill=(120, 120, 120), width=1)
    
    f_mtxt = get_font("consolas", 8)
    txt = (
        "SUBJECT: EMBARGO VIOLATION / H100 GPU ROUTE\n"
        "TARGET: ALICE HUANG (MEGASPEED / MSS)\n"
        "CARGO: 12,000 GH100 UNITS // SHENZHEN\n"
        "STATUS: INTERCEPTION ORDER ACTIVE // FVEY"
    )
    d.multiline_text((15, 52), txt, font=f_mtxt, fill=(50, 50, 50), spacing=3)
    return memo

def create_postit(width=180, height=220):
    """Gera post-it amarelo com notas datilografadas e dados de 17 out 2023."""
    pi = Image.new("RGBA", (width, height), (255, 249, 185, 255))
    d = ImageDraw.Draw(pi)
    d.rectangle([(0, 0), (width - 1, height - 1)], outline=(210, 200, 130), width=1)
    d.rectangle([(0, 0), (width - 1, 16)], fill=(245, 235, 160, 255)) # cola
    
    f_title = get_font("consolas_bold", 10)
    d.text((12, 24), "DOSSIÊ: CÓDICE CORP.", font=f_title, fill=(30, 30, 30))
    d.text((12, 38), "DATA: 17 OUT 2023", font=f_title, fill=(185, 28, 28))
    d.line([(12, 52), (width - 12, 52)], fill=(180, 170, 110), width=1)
    
    f_notes = get_font("consolas", 8)
    notes_txt = (
        "NOTAS DE CAMPO:\n"
        "• Alvo: Jensen Huang\n"
        "• Espiã: Alice Huang\n"
        "• Fachada: Megaspeed SG\n"
        "• Carga: 12.000 H100s\n"
        "• Rota: SG ➔ MY ➔ Pequim\n"
        "• Violação: US BIS ECCN\n"
        "• Status: CLASSIFICADO"
    )
    d.multiline_text((12, 58), notes_txt, font=f_notes, fill=(40, 40, 40), spacing=3)
    d.text((width - 65, height - 20), "Agente C-6", font=get_font("georgia", 9), fill=(130, 20, 20))
    return pi

def create_fountain_pen(length=220):
    """Gera caneta tinteiro executiva de luxo preta com acabamentos em ouro."""
    pen = Image.new("RGBA", (length, 28), (0, 0, 0, 0))
    d = ImageDraw.Draw(pen)
    
    # Corpo preto laqueado
    d.rounded_rectangle([(30, 8), (length - 10, 20)], radius=4, fill=(18, 18, 22, 255), outline=(40, 40, 45, 255), width=1)
    # Brilho cilíndrico
    d.line([(35, 11), (length - 15, 11)], fill=(75, 75, 85, 255), width=2)
    # Anel dourado
    d.rectangle([(length // 2 - 8, 7), (length // 2 + 8, 21)], fill=(215, 175, 75, 255))
    # Pena de ouro
    d.polygon([(30, 8), (8, 14), (30, 20)], fill=(235, 195, 90, 255), outline=(170, 130, 45, 255))
    d.line([(8, 14), (24, 14)], fill=(40, 40, 40, 255), width=1)
    # Clipe da tampa
    d.line([(length - 50, 7), (length - 15, 7)], fill=(225, 185, 80, 255), width=3)
    return pen

# -------------------------------------------------------------------------
# COMPOSIÇÃO TOTALMENTE NOVA DA MESA DE INVESTIGAÇÃO
# -------------------------------------------------------------------------
def render_full_investigation_desk():
    print("Montando cena totalmente nova de mesa de investigação em 1920x1080...")
    
    # 1. Base da mesa de madeira escura com iluminação chiaroscuro
    canvas = create_noir_desk_background()
    
    # 2. Documentos de fundo (acima da pasta central)
    # 2.1. Memorando do BIS
    memo_bis = create_bis_subpoena()
    rot_memo = memo_bis.rotate(-3, expand=True, resample=Image.Resampling.BICUBIC)
    sh_memo, (ex, ey) = add_drop_shadow(rot_memo, offset=(10, 14), blur=12, opacity=130)
    canvas.paste(sh_memo, (740 - ex, 150 - ey), sh_memo)
    
    # 2.2. Recorte do Financial Times
    ft_clip = create_ft_clipping()
    rot_ft = ft_clip.rotate(2, expand=True, resample=Image.Resampling.BICUBIC)
    sh_ft, (ex, ey) = add_drop_shadow(rot_ft, offset=(12, 16), blur=14, opacity=140)
    canvas.paste(sh_ft, (1080 - ex, 145 - ey), sh_ft)
    
    # 3. Lado Esquerdo da Mesa: Recorte do WSJ e Blueprint do Chip H100
    # 3.1. The Wall Street Journal
    wsj = create_wsj_clipping()
    rot_wsj = wsj.rotate(-4, expand=True, resample=Image.Resampling.BICUBIC)
    sh_wsj, (ex, ey) = add_drop_shadow(rot_wsj, offset=(12, 16), blur=16, opacity=150)
    canvas.paste(sh_wsj, (50 - ex, 380 - ey), sh_wsj)
    
    # 3.2. Blueprint do Chip Nvidia H100
    bp = create_h100_blueprint()
    rot_bp = bp.rotate(4.5, expand=True, resample=Image.Resampling.BICUBIC)
    sh_bp, (ex, ey) = add_drop_shadow(rot_bp, offset=(14, 18), blur=18, opacity=160)
    canvas.paste(sh_bp, (70 - ex, 470 - ey), sh_bp)
    
    # 3.3. Lupa de Latão examinando o silício real
    mag = create_magnifying_glass()
    sh_mag, (ex, ey) = add_drop_shadow(mag, offset=(16, 20), blur=20, opacity=170)
    canvas.paste(sh_mag, (95 - ex, 550 - ey), sh_mag)
    
    # 4. Centro da Mesa: Pasta Dossiê Manila Aberta
    folder = create_manila_dossier()
    folder_x, folder_y = 510, 245
    sh_folder, (ex, ey) = add_drop_shadow(folder, offset=(16, 22), blur=24, opacity=170)
    canvas.paste(sh_folder, (folder_x - ex, folder_y - ey), sh_folder)
    
    # 5. Dentro da Pasta Manila (Aba Direita): Mural de Evidências com Fotos Reais
    # 5.1. Foto Polaroid 1: Jensen Huang
    jensen_path = ACERVO / "jensen_huang_close_face.jpg"
    card_jensen = create_polaroid_evidence(jensen_path, target_w=175, target_h=215, label="JENSEN HUANG · ALVO", sublabel="CEO NVIDIA CORP · c. 2023")
    rot_j = card_jensen.rotate(3, expand=True, resample=Image.Resampling.BICUBIC)
    sh_j, (ex, ey) = add_drop_shadow(rot_j, offset=(8, 12), blur=12, opacity=140)
    pos_j = (1050, 265)
    canvas.paste(sh_j, (pos_j[0] - ex, pos_j[1] - ey), sh_j)
    
    # 5.2. Foto Polaroid 2: Alice Huang (FOTO REAL DO USUÁRIO)
    alice_real_path = ACERVO / "alice_huang_user_1.png"
    if not alice_real_path.exists():
        alice_real_path = ACERVO / "alice_huang_user_2.png"
    card_alice = create_polaroid_evidence(alice_real_path, target_w=175, target_h=215, label="ALICE HUANG · ESPIÃ", sublabel="MEGASPEED / MSS PEQUIM")
    rot_a = card_alice.rotate(-4, expand=True, resample=Image.Resampling.BICUBIC)
    sh_a, (ex, ey) = add_drop_shadow(rot_a, offset=(8, 12), blur=12, opacity=140)
    pos_a = (1275, 260)
    canvas.paste(sh_a, (pos_a[0] - ex, pos_a[1] - ey), sh_a)
    
    # 5.3. Foto Polaroid 3: Fachada Megaspeed Singapura (Rota de Contrabando)
    route_path = ACERVO / "singapore_megaspeed_building.jpg"
    card_route = create_polaroid_evidence(route_path, target_w=185, target_h=150, label="FACHADA MEGASPEED", sublabel="ROTA: SG ➔ MY ➔ SHENZHEN")
    rot_r = card_route.rotate(2, expand=True, resample=Image.Resampling.BICUBIC)
    sh_r, (ex, ey) = add_drop_shadow(rot_r, offset=(8, 12), blur=12, opacity=140)
    pos_r = (1270, 565)
    canvas.paste(sh_r, (pos_r[0] - ex, pos_r[1] - ey), sh_r)
    
    # 5.4. Post-it Amarelo com Dados de 17 out 2023
    postit = create_postit()
    rot_p = postit.rotate(-2.5, expand=True, resample=Image.Resampling.BICUBIC)
    sh_p, (ex, ey) = add_drop_shadow(rot_p, offset=(8, 10), blur=10, opacity=120)
    pos_p = (1050, 565)
    canvas.paste(sh_p, (pos_p[0] - ex, pos_p[1] - ey), sh_p)
    
    # 5.5. Fios Vermelhos Forenses conectando os Alfinetes 3D
    pin_jensen = (pos_j[0] + 98, pos_j[1] + 18)
    pin_alice = (pos_a[0] + 98, pos_a[1] + 16)
    pin_route = (pos_r[0] + 102, pos_r[1] + 18)
    
    d_canvas = ImageDraw.Draw(canvas)
    # Sombras dos fios
    d_canvas.line([(pin_jensen[0] + 4, pin_jensen[1] + 6), (pin_alice[0] + 4, pin_alice[1] + 6)], fill=(25, 10, 10, 120), width=3)
    d_canvas.line([(pin_alice[0] + 4, pin_alice[1] + 6), (pin_route[0] + 4, pin_route[1] + 6)], fill=(25, 10, 10, 120), width=3)
    # Fios vermelhos de tensão
    d_canvas.line([pin_jensen, pin_alice], fill=(225, 30, 30, 245), width=3)
    d_canvas.line([pin_alice, pin_route], fill=(225, 30, 30, 245), width=3)
    
    # Alfinetes 3D sobre as fotos
    pin_3d = make_3d_pushpin(size=26)
    canvas.paste(pin_3d, (pin_jensen[0] - 13, pin_jensen[1] - 13), pin_3d)
    canvas.paste(pin_3d, (pin_alice[0] - 13, pin_alice[1] - 13), pin_3d)
    canvas.paste(pin_3d, (pin_route[0] - 13, pin_route[1] - 13), pin_3d)
    
    # 6. Lado Direito da Mesa: Caneta Tinteiro e Cinzeiro
    pen = create_fountain_pen()
    rot_pen = pen.rotate(75, expand=True, resample=Image.Resampling.BICUBIC)
    sh_pen, (ex, ey) = add_drop_shadow(rot_pen, offset=(10, 14), blur=12, opacity=150)
    canvas.paste(sh_pen, (1610 - ex, 480 - ey), sh_pen)
    
    # Cinzeiro de vidro e cigarro soltando fita de fumaça
    ashtray = Image.new("RGBA", (140, 140), (0, 0, 0, 0))
    d_ash = ImageDraw.Draw(ashtray)
    d_ash.ellipse([(10, 10), (130, 130)], fill=(30, 35, 45, 180), outline=(130, 140, 155, 220), width=6)
    d_ash.ellipse([(25, 25), (115, 115)], fill=(18, 20, 25, 220), outline=(80, 90, 100, 200), width=2)
    # Cinzas
    d_ash.ellipse([(50, 50), (90, 90)], fill=(75, 75, 75, 200))
    # Cigarro
    d_ash.line([(40, 80), (120, 40)], fill=(240, 240, 240, 255), width=6)
    d_ash.line([(100, 50), (120, 40)], fill=(200, 140, 60, 255), width=6) # filtro
    d_ash.ellipse([(38, 78), (44, 84)], fill=(255, 120, 30, 255)) # brasa acesa
    
    sh_ash, (ex, ey) = add_drop_shadow(ashtray, offset=(14, 18), blur=16, opacity=160)
    canvas.paste(sh_ash, (1640 - ex, 230 - ey), sh_ash)
    
    # 7. HUD Documental Oficial do Códice Corporativo (Sem Duplicidades!)
    # 7.1. HUD Superior
    hud_top_y = 35
    hud_box = [(25, hud_top_y - 10), (WIDTH - 25, hud_top_y + 26)]
    d_canvas.rectangle(hud_box, fill=(8, 8, 12, 210), outline=(185, 28, 28, 230), width=1)
    d_canvas.text((45, hud_top_y - 2), "• DOSSIÊ CLASSIFICADO  |  ARQUIVO 006 · CASO NVIDIA (A ESPIÃ CHINESA)", font=get_font("consolas_bold", 13), fill=(254, 202, 202))
    tag_r = "SISTEMA INVESTIGATIVO · CÓDICE CORPORATIVO"
    tr_w = get_font("consolas", 12).getlength(tag_r)
    d_canvas.text((WIDTH - 45 - tr_w, hud_top_y - 2), tag_r, font=get_font("consolas", 12), fill=(148, 163, 184))
    
    # 7.2. HUD Inferior
    bot_y = 960
    overlay_bot = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_ob = ImageDraw.Draw(overlay_bot)
    d_ob.rectangle([(0, bot_y - 20), (WIDTH, HEIGHT)], fill=(7, 7, 10, 240))
    d_ob.line([(0, bot_y - 20), (WIDTH, bot_y - 20)], fill=(185, 28, 28, 245), width=2)
    canvas = Image.alpha_composite(canvas, overlay_bot)
    
    draw_final = ImageDraw.Draw(canvas)
    brand = "CÓDICE CORPORATIVO"
    b_w = get_font("georgia_bold", 32).getlength(brand)
    draw_final.text(((WIDTH - b_w) // 2, bot_y - 10), brand, font=get_font("georgia_bold", 32), fill=(255, 255, 255))
    
    sub_t = "EPISÓDIO 06 · A ESPIÃ QUE DERRUBOU A NVIDIA · A ARMADILHA DE US$ 3 TRILHÕES"
    st_w = get_font("consolas_bold", 13).getlength(sub_t)
    draw_final.text(((WIDTH - st_w) // 2, bot_y + 36), sub_t, font=get_font("consolas_bold", 13), fill=(248, 113, 113))
    
    out_file = OUTPUT_DIR / "01_Capa_Dossie_Mesa_Forense_Ep06.jpg"
    canvas.convert("RGB").save(str(out_file), quality=96)
    print(f"✓ IMAGEM TOTALMENTE NOVA SALVA COM SUCESSO: {out_file.name}")
    return out_file

if __name__ == "__main__":
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    render_full_investigation_desk()
