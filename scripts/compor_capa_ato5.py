"""
Compositor da Capa Oficial do Ato 5 · Códice Corporativo
Paleta: Vermelho Carimbo Confidencial (#DC2626) & Ônix Profundo
"""

import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

BASE_DIR = Path(__file__).resolve().parent.parent
PROD_IMG_DIR = BASE_DIR / "producao" / "ato5" / "imagens"
ASSETS_DIR = BASE_DIR / "assets" / "capas"
PROD_IMG_DIR.mkdir(parents=True, exist_ok=True)
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

RAW_ART_PATH = PROD_IMG_DIR / "capa_ato5_arte_pura.jpg"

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
    print("Carregando artwork cinematográfica do Ato 5...")
    if not RAW_ART_PATH.exists():
        # Gerar uma base escura texturizada se não houver arte pura
        raw = Image.new("RGB", (WIDTH, HEIGHT), (12, 16, 22))
        d_raw = ImageDraw.Draw(raw)
        for y in range(HEIGHT):
            d_raw.line([0, y, WIDTH, y], fill=(int(10 + 10 * y / HEIGHT), int(12 + 8 * y / HEIGHT), int(18 + 12 * y / HEIGHT)))
    else:
        raw = Image.open(RAW_ART_PATH).convert("RGB")
    
    orig_w, orig_h = raw.size
    ratio = max(WIDTH / orig_w, HEIGHT / orig_h)
    new_w, new_h = int(orig_w * ratio), int(orig_h * ratio)
    resized = raw.resize((new_w, new_h), Image.Resampling.LANCZOS)
    left = (new_w - WIDTH) // 2
    top = (new_h - HEIGHT) // 2
    cropped = resized.crop((left, top, left + WIDTH, top + HEIGHT))
    
    enh_c = ImageEnhance.Contrast(cropped).enhance(1.05)
    enh_s = ImageEnhance.Sharpness(enh_c).enhance(1.15)
    
    comp = enh_s.convert("RGBA")
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_over = ImageDraw.Draw(overlay)
    
    # Gradiente no Topo
    for y in range(140):
        alpha = int(180 * (1.0 - y / 140.0) ** 1.6)
        d_over.line([0, y, WIDTH, y], fill=(7, 9, 13, alpha))
        
    # Gradiente na Base
    for y in range(650, HEIGHT):
        p = (y - 650) / (HEIGHT - 650)
        alpha = int(235 * (p ** 1.3))
        d_over.line([0, y, WIDTH, y], fill=(6, 8, 12, alpha))
        
    comp.alpha_composite(overlay)
    draw = ImageDraw.Draw(comp)
    
    margin = 40
    draw.rectangle([margin, margin, WIDTH - margin, HEIGHT - margin], outline=(*COLOR_RED, 70), width=1)
    draw_corner_brackets(draw, margin, margin, WIDTH - margin, HEIGHT - margin, arm_len=36, thickness=3, color=(*COLOR_RED, 230))
    
    # Header Topo Esquerdo
    f_tag = get_font(12, bold=True)
    f_head = get_font(15, bold=True)
    
    tag_w = 145
    draw.rectangle([margin + 24, margin + 20, margin + 24 + tag_w, margin + 48], fill=(22, 10, 10, 220), outline=(*COLOR_RED, 200), width=1)
    draw.ellipse([margin + 36, margin + 31, margin + 44, margin + 39], fill=(*COLOR_RED, 255))
    draw.text((margin + 52, margin + 34), "CAPÍTULO 05", fill=(*COLOR_SCARLET, 255), font=f_tag, anchor="lm")
    draw.text((margin + 24 + tag_w + 16, margin + 34), "O DESFECHO & AS TELAS · O FIM DA DINASTIA DASSLER", fill=(*COLOR_WHITE, 240), font=f_head, anchor="lm")
    
    # Header Topo Direito
    f_badge = get_font(12, bold=True)
    badge_text = "CONFIDENCIAL · EPÍLOGO & VEREDITO"
    draw.rectangle([WIDTH - margin - 260, margin + 20, WIDTH - margin - 24, margin + 48], fill=(22, 10, 10, 220), outline=(*COLOR_RED, 180), width=1)
    draw.text((WIDTH - margin - 142, margin + 34), badge_text, fill=(*COLOR_SCARLET, 240), font=f_badge, anchor="mm")
    
    # Bloco Principal Inferior
    y_anchor = 740
    
    # Tag vermelha de fase
    tag_phase = "1970 — PRESENTE · SEPULTURAS OPOSTAS, DUELO DE IRMÃOS (2016) & A LIÇÃO MORAL"
    f_phase = get_font(13, bold=True)
    draw.rectangle([margin + 24, y_anchor - 30, margin + 24 + 640, y_anchor], fill=(22, 10, 10, 230), outline=(*COLOR_RED, 200), width=1)
    draw.text((margin + 36, y_anchor - 15), tag_phase, fill=(*COLOR_SCARLET, 255), font=f_phase, anchor="lm")
    
    # Título Principal (Serifado Dramático)
    f_title = get_font(52, bold=True, serif=True)
    draw.text((margin + 24, y_anchor + 38), "A RUÍNA PESSOAL &", fill=(*COLOR_WHITE, 255), font=f_title, anchor="lm")
    draw.text((margin + 24, y_anchor + 94), "O JULGAMENTO DO TEMPO", fill=(*COLOR_RED, 255), font=f_title, anchor="lm")
    
    # Linha divisória horizontal
    draw.line([margin + 24, y_anchor + 130, margin + 740, y_anchor + 130], fill=(*COLOR_RED, 220), width=2)
    
    # Subtítulo explicativo
    f_sub = get_font(18, bold=False)
    sub_text = "O ódio que sobreviveu à própria carne, o desfecho nas telas de cinema e o verdadeiro preço do império."
    draw.text((margin + 24, y_anchor + 158), sub_text, fill=(*COLOR_GRAY, 250), font=f_sub, anchor="lm")
    
    # Badges Técnicos no Canto Inferior Direito
    f_stat_val = get_font(18, bold=True)
    f_stat_lbl = get_font(11, bold=False)
    
    bx = WIDTH - margin - 380
    by = y_anchor + 60
    
    draw.rectangle([bx, by, bx + 170, by + 75], fill=(14, 19, 26, 230), outline=(*COLOR_RED, 120), width=1)
    draw.text((bx + 85, by + 28), "1974 / 1978", fill=(*COLOR_WHITE, 255), font=f_stat_val, anchor="mm")
    draw.text((bx + 85, by + 52), "TÚMULOS OPOSTOS", fill=(*COLOR_GRAY, 220), font=f_stat_lbl, anchor="mm")
    
    draw.rectangle([bx + 185, by, bx + 355, by + 75], fill=(14, 19, 26, 230), outline=(*COLOR_RED, 120), width=1)
    draw.text((bx + 270, by + 28), "2016", fill=(*COLOR_RED, 255), font=f_stat_val, anchor="mm")
    draw.text((bx + 270, by + 52), "DUELO DE IRMÃOS", fill=(*COLOR_SCARLET, 220), font=f_stat_lbl, anchor="mm")
    
    # Salvar Capa
    final_img = comp.convert("RGB")
    out_prod = PROD_IMG_DIR / "capa_ato5.jpg"
    out_assets = ASSETS_DIR / "capa_ato5.jpg"
    
    final_img.save(out_prod, quality=95)
    final_img.save(out_assets, quality=95)
    print(f"✓ Capa do Ato 5 salva em: {out_prod}")
    print(f"✓ Capa do Ato 5 salva em: {out_assets}")
    return True

if __name__ == "__main__":
    compose_cover()
