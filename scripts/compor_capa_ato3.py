"""
Compositor da Capa Oficial do Ato 3 · Códice Corporativo
Paleta: Vermelho Carimbo Confidencial (#DC2626) & Ônix Profundo
"""

import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

BASE_DIR = Path(__file__).resolve().parent.parent
PROD_IMG_DIR = BASE_DIR / "producao" / "ato3" / "imagens"
ASSETS_DIR = BASE_DIR / "assets" / "capas"

RAW_ART_PATH = PROD_IMG_DIR / "capa_ato3_arte_pura.jpg"

WIDTH = 1920
HEIGHT = 1080

COLOR_RED = (220, 38, 38)            # Vermelho Carimbo #DC2626
COLOR_RED_DIM = (185, 28, 28)        # #B91C1C
COLOR_SCARLET = (252, 165, 165)      # #FCA5A5
COLOR_WHITE = (248, 250, 252)        # Branco Platina
COLOR_GRAY = (148, 163, 184)         # Cinza Dossiê

def get_font(size, bold=False, serif=False):
    if serif:
        paths = [
            r"C:\Windows\Fonts\georgiab.ttf" if bold else r"C:\Windows\Fonts\georgia.ttf",
            r"C:\Windows\Fonts\timesbd.ttf" if bold else r"C:\Windows\Fonts\times.ttf",
        ]
    else:
        paths = [
            r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
            r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
        ]
    for p in paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except:
                pass
    return ImageFont.load_default()

def draw_corner_brackets(draw, x0, y0, x1, y1, arm_len=36, thickness=3, color=COLOR_RED):
    draw.line([x0, y0, x0 + arm_len, y0], fill=color, width=thickness)
    draw.line([x0, y0, x0, y0 + arm_len], fill=color, width=thickness)
    draw.line([x1, y0, x1 - arm_len, y0], fill=color, width=thickness)
    draw.line([x1, y0, x1, y0 + arm_len], fill=color, width=thickness)
    draw.line([x0, y1, x0 + arm_len, y1], fill=color, width=thickness)
    draw.line([x0, y1, x0, y1 - arm_len], fill=color, width=thickness)
    draw.line([x1, y1, x1 - arm_len, y1], fill=color, width=thickness)
    draw.line([x1, y1, x1, y1 - arm_len], fill=color, width=thickness)

def compose_cover():
    print("Carregando artwork cinematográfica do Ato 3...")
    raw = Image.open(RAW_ART_PATH).convert("RGB")
    
    orig_w, orig_h = raw.size
    ratio = max(WIDTH / orig_w, HEIGHT / orig_h)
    new_w, new_h = int(orig_w * ratio), int(orig_h * ratio)
    resized = raw.resize((new_w, new_h), Image.Resampling.LANCZOS)
    left = (new_w - WIDTH) // 2
    top = (new_h - HEIGHT) // 2
    cropped = resized.crop((left, top, left + WIDTH, top + HEIGHT))
    
    # Tratamento de contraste e nitidez cinematográfica
    enh_c = ImageEnhance.Contrast(cropped).enhance(1.05)
    enh_s = ImageEnhance.Sharpness(enh_c).enhance(1.15)
    
    comp = enh_s.convert("RGBA")
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_over = ImageDraw.Draw(overlay)
    
    # Gradiente no Topo (y: 0 a 140)
    for y in range(140):
        alpha = int(180 * (1.0 - y / 140.0) ** 1.6)
        d_over.line([0, y, WIDTH, y], fill=(7, 9, 13, alpha))
        
    # Gradiente na Base (y: 650 a 1080)
    for y in range(650, HEIGHT):
        p = (y - 650) / (HEIGHT - 650)
        alpha = int(225 * (p ** 1.3))
        d_over.line([0, y, WIDTH, y], fill=(6, 8, 12, alpha))
        
    comp.alpha_composite(overlay)
    draw = ImageDraw.Draw(comp)
    
    margin = 40
    # Moldura e cantoneiras vermelhas
    draw.rectangle([margin, margin, WIDTH - margin, HEIGHT - margin], outline=(*COLOR_RED, 70), width=1)
    draw_corner_brackets(draw, margin, margin, WIDTH - margin, HEIGHT - margin, arm_len=36, thickness=3, color=(*COLOR_RED, 230))
    
    # Header Topo Esquerdo
    f_tag = get_font(12, bold=True)
    f_head = get_font(15, bold=True)
    
    tag_w = 145
    draw.rectangle([margin + 24, margin + 20, margin + 24 + tag_w, margin + 48], fill=(22, 10, 10, 220), outline=(*COLOR_RED, 200), width=1)
    draw.ellipse([margin + 36, margin + 31, margin + 44, margin + 39], fill=(*COLOR_RED, 255))
    draw.text((margin + 52, margin + 34), "CAPÍTULO 03", fill=(*COLOR_SCARLET, 255), font=f_tag, anchor="lm")
    
    draw.text((margin + 24 + tag_w + 18, margin + 34), "A FALHA OCULTA & O INCÊNDIO DA GUERRA", fill=(*COLOR_WHITE, 250), font=f_head, anchor="lm")
    
    # Header Topo Direito
    f_meta = get_font(13, bold=False)
    draw.text((WIDTH - margin - 25, margin + 34), "DOSSIÊ HISTÓRICO · CÓDICE CORPORATIVO", fill=(*COLOR_GRAY, 220), font=f_meta, anchor="rm")
    
    # Bloco Inferior de Título do Ato
    f_eyebrow = get_font(15, bold=True)
    f_title = get_font(46, bold=True, serif=True)
    f_sub = get_font(16, bold=False)
    f_badges = get_font(12, bold=True)
    
    # Linha divisória tática
    draw.line([WIDTH // 2 - 380, HEIGHT - margin - 150, WIDTH // 2 + 380, HEIGHT - margin - 150], fill=(*COLOR_RED, 160), width=1)
    
    # Eyebrow
    draw.text((WIDTH // 2, HEIGHT - margin - 128), "1939 — 1948 · SEGUNDA GUERRA MUNDIAL", fill=(*COLOR_SCARLET, 230), font=f_eyebrow, anchor="mm")
    
    # Título Principal
    t_main = "A FALHA OCULTA & A RUPTURA"
    for dx, dy in [(-2, 0), (2, 0), (0, -2), (0, 2), (-1, -1), (1, 1)]:
        draw.text((WIDTH // 2 + dx, HEIGHT - margin - 85 + dy), t_main, fill=(0, 0, 0, 255), font=f_title, anchor="mm")
    draw.text((WIDTH // 2, HEIGHT - margin - 85), t_main, fill=(*COLOR_WHITE, 255), font=f_title, anchor="mm")
    
    # Subtítulo Histórico
    t_sub = "O Abrigo Antiaéreo de 1943 · O Esforço Bélico do Panzerschreck · A Grande Cisão de 1948"
    for dx, dy in [(-1, 0), (1, 0), (0, 1)]:
        draw.text((WIDTH // 2 + dx, HEIGHT - margin - 44 + dy), t_sub, fill=(0, 0, 0, 240), font=f_sub, anchor="mm")
    draw.text((WIDTH // 2, HEIGHT - margin - 44), t_sub, fill=(*COLOR_SCARLET, 240), font=f_sub, anchor="mm")
    
    # Badges táticas de rodapé
    b_y = HEIGHT - margin - 18
    b_text = "HERZOGENAURACH · FRONTE ORIENTAL · HAMMELBURG · RIO AURACH"
    draw.text((WIDTH // 2, b_y), b_text, fill=(*COLOR_GRAY, 190), font=f_badges, anchor="mm")
    
    comp_final = comp.convert("RGB")
    
    out_prod = PROD_IMG_DIR / "capa_ato3.jpg"
    out_assets = ASSETS_DIR / "capa_ato3.jpg"
    
    comp_final.save(out_prod, quality=98)
    comp_final.save(out_assets, quality=98)
    
    print(f"✓ Capa do Ato 3 composta salva em: {out_prod.name} e {out_assets.name}")

if __name__ == "__main__":
    compose_cover()
