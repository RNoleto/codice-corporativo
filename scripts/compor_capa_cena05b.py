import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_IMG = BASE_DIR / "producao" / "ato1" / "imagens" / "cena_05_b_dossie_mesa.jpg"
OUT_DIR = BASE_DIR / "producao" / "ato1" / "imagens"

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

def generate_versions():
    raw = Image.open(RAW_IMG).convert("RGB")
    
    # Redimensionar para 1920x1080 preservando a proporção exata com preenchimento sutil
    orig_w, orig_h = raw.size
    ratio = max(WIDTH / orig_w, HEIGHT / orig_h)
    new_w, new_h = int(orig_w * ratio), int(orig_h * ratio)
    resized = raw.resize((new_w, new_h), Image.Resampling.LANCZOS)
    left = (new_w - WIDTH) // 2
    top = (new_h - HEIGHT) // 2
    cropped = resized.crop((left, top, left + WIDTH, top + HEIGHT))
    
    # Tratamento de nitidez e contraste sutil
    enh_c = ImageEnhance.Contrast(cropped).enhance(1.06)
    enh_s = ImageEnhance.Sharpness(enh_c).enhance(1.15)
    
    # 1. Versão Pura
    pure_path = OUT_DIR / "cena_05_b_pura.jpg"
    enh_s.save(pure_path, quality=98)
    print(f"✓ Salva versão pura: {pure_path.name}")
    
    # 2. Versão com Identidade Tática Códice Corporativo (Capa Dossiê)
    comp = enh_s.convert("RGBA")
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_over = ImageDraw.Draw(overlay)
    
    # Gradiente sutil no topo (y: 0 a 120) para legibilidade dos metadados
    for y in range(120):
        alpha = int(160 * (1.0 - y / 120.0) ** 1.6)
        d_over.line([0, y, WIDTH, y], fill=(7, 9, 13, alpha))
        
    # Gradiente na base (y: 840 a 1080) para dar sustentação ao título
    for y in range(840, HEIGHT):
        p = (y - 840) / (HEIGHT - 840)
        alpha = int(210 * (p ** 1.4))
        d_over.line([0, y, WIDTH, y], fill=(6, 8, 12, alpha))
        
    comp.alpha_composite(overlay)
    draw = ImageDraw.Draw(comp)
    
    # Moldura tática e cantoneiras vermelhas
    margin = 38
    draw.rectangle([margin, margin, WIDTH - margin, HEIGHT - margin], outline=(*COLOR_RED, 70), width=1)
    draw_corner_brackets(draw, margin, margin, WIDTH - margin, HEIGHT - margin, arm_len=32, thickness=3, color=(*COLOR_RED, 220))
    
    # Header Topo Esquerdo
    f_tag = get_font(11, bold=True)
    f_header = get_font(14, bold=True)
    
    tag_w = 175
    draw.rectangle([margin + 20, margin + 18, margin + 20 + tag_w, margin + 44], fill=(22, 10, 10, 220), outline=(*COLOR_RED, 190), width=1)
    draw.ellipse([margin + 32, margin + 28, margin + 40, margin + 36], fill=(*COLOR_RED, 255))
    draw.text((margin + 48, margin + 31), "DOSSIÊ CLASSIFICADO", fill=(*COLOR_SCARLET, 255), font=f_tag, anchor="lm")
    
    draw.text((margin + 20 + tag_w + 18, margin + 31), "ARQUIVO 001 · CASO DASSLER (ADIDAS vs PUMA)", fill=(*COLOR_WHITE, 240), font=f_header, anchor="lm")
    
    # Header Topo Direito
    f_meta = get_font(12, bold=False)
    draw.text((WIDTH - margin - 25, margin + 31), "SISTEMA INVESTIGATIVO · CÓDICE CORPORATIVO", fill=(*COLOR_GRAY, 210), font=f_meta, anchor="rm")
    
    # Bloco Inferior de Título do Dossiê (Centralizado com base elegante)
    f_title = get_font(42, bold=True, serif=True)
    f_ep = get_font(18, bold=True)
    f_sub = get_font(15, bold=False)
    
    # Linha tática central
    draw.line([WIDTH // 2 - 320, HEIGHT - margin - 96, WIDTH // 2 + 320, HEIGHT - margin - 96], fill=(*COLOR_RED, 160), width=1)
    
    # Título principal
    for dx, dy in [(-2, 0), (2, 0), (0, -2), (0, 2), (-1, -1), (1, 1)]:
        draw.text((WIDTH // 2 + dx, HEIGHT - margin - 58 + dy), "CÓDICE CORPORATIVO", fill=(0, 0, 0, 250), font=f_title, anchor="mm")
    draw.text((WIDTH // 2, HEIGHT - margin - 58), "CÓDICE CORPORATIVO", fill=(*COLOR_WHITE, 255), font=f_title, anchor="mm")
    
    # Subtítulo oficial
    sub_text = "EPISÓDIO 01 · A GUERRA DE ADIDAS E PUMA · A ANATOMIA DO ÓDIO MAIS LUCRATIVO"
    for dx, dy in [(-1, 0), (1, 0), (0, 1)]:
        draw.text((WIDTH // 2 + dx, HEIGHT - margin - 22 + dy), sub_text, fill=(0, 0, 0, 240), font=f_sub, anchor="mm")
    draw.text((WIDTH // 2, HEIGHT - margin - 22), sub_text, fill=(*COLOR_SCARLET, 240), font=f_sub, anchor="mm")
    
    comp_final = comp.convert("RGB")
    comp_path = OUT_DIR / "cena_05_b_composta.jpg"
    comp_final.save(comp_path, quality=98)
    print(f"✓ Salva versão composta: {comp_path.name}")

if __name__ == "__main__":
    generate_versions()
