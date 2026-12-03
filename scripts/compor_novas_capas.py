"""
Compositor da Nova Capa e da Nova Miniatura do Vídeo
Códice Corporativo · Episódio 01: Adidas vs. Puma
"""

import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_ART = Path.home() / ".gemini" / "antigravity-cli" / "brain" / "53da6a4b-cc3e-412d-aeae-bfa9a561e4d9" / "capa_documentario_adidas_vs_puma_1795036633032.jpg"

OUT_COVER = BASE_DIR / "assets" / "capa_documentario_completo.jpg"
OUT_THUMB_ASSETS = BASE_DIR / "assets" / "miniatura_youtube_v2.jpg"
OUT_THUMB_ROOT = BASE_DIR / "thumbnail_youtube.jpg"

WIDTH = 1920
HEIGHT = 1080

COLOR_RED = (220, 38, 38)
COLOR_YELLOW = (255, 230, 0)
COLOR_WHITE = (255, 255, 255)
COLOR_DARK = (10, 14, 20)
COLOR_AMBER = (245, 158, 11)
COLOR_CYAN = (56, 189, 248)

def get_font(size, bold=True):
    font_paths = [
        r"C:\Windows\Fonts\impact.ttf",
        r"C:\Windows\Fonts\arialbd.ttf",
        r"C:\Windows\Fonts\segoeuib.ttf",
    ]
    for p in font_paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except:
                pass
    return ImageFont.load_default()

def get_clean_font(size):
    font_paths = [
        r"C:\Windows\Fonts\segoeuib.ttf",
        r"C:\Windows\Fonts\arialbd.ttf",
        r"C:\Windows\Fonts\calibrib.ttf",
    ]
    for p in font_paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except:
                pass
    return ImageFont.load_default()

def load_and_scale_bg():
    raw = Image.open(RAW_ART).convert("RGB")
    ratio = max(WIDTH / raw.size[0], HEIGHT / raw.size[1])
    bw, bh = int(raw.size[0] * ratio), int(raw.size[1] * ratio)
    res = raw.resize((bw, bh), Image.Resampling.LANCZOS)
    cropped = res.crop(((bw - WIDTH)//2, (bh - HEIGHT)//2, (bw - WIDTH)//2 + WIDTH, (bh - HEIGHT)//2 + HEIGHT))
    return cropped

def make_cover_art():
    print("🎨 Criando Imagem de Capa do Documentário (Cover Art)...")
    bg = load_and_scale_bg()
    
    # Tratamento cinematográfico suave
    bg = ImageEnhance.Contrast(bg).enhance(1.15)
    bg = ImageEnhance.Color(bg).enhance(1.10)
    bg = ImageEnhance.Sharpness(bg).enhance(1.25)
    
    comp = bg.convert("RGBA")
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_over = ImageDraw.Draw(overlay)
    
    # Vinheta sutil e sombras cinematográficas superior e inferior
    for y in range(HEIGHT):
        if y < 220:
            a = int(210 * (1.0 - y / 220.0)**1.4)
            d_over.line([0, y, WIDTH, y], fill=(8, 10, 15, a))
        elif y > HEIGHT - 340:
            a = int(235 * ((y - (HEIGHT - 340)) / 340.0)**1.2)
            d_over.line([0, y, WIDTH, y], fill=(8, 10, 15, a))
            
    # Linha sutil de divisão no centro
    cx = WIDTH // 2
    for offset in range(-8, 9):
        alpha = int(120 * (1.0 - abs(offset) / 8.0))
        d_over.line([cx + offset, 0, cx + offset, HEIGHT], fill=(220, 38, 38, alpha))
    d_over.line([cx, 0, cx, HEIGHT], fill=(255, 255, 255, 180), width=1)
    
    comp.alpha_composite(overlay)
    draw = ImageDraw.Draw(comp)
    
    # Identidade no Topo
    f_brand = get_clean_font(28)
    draw.text((cx, 80), "C Ó D I C E   C O R P O R A T I V O", fill=COLOR_WHITE, font=f_brand, anchor="mm")
    # Linha carmesim minimalista
    draw.line([cx - 180, 105, cx + 180, 105], fill=COLOR_RED, width=3)
    
    # Nomes dos Fundadores
    f_names = get_clean_font(32)
    draw.text((WIDTH * 0.25, HEIGHT - 270), "ADOLF DASSLER", fill=COLOR_CYAN, font=f_names, anchor="mm")
    draw.text((WIDTH * 0.75, HEIGHT - 270), "RUDOLF DASSLER", fill=COLOR_AMBER, font=f_names, anchor="mm")
    
    # Título Principal do Documentário na Base
    f_title = get_font(96)
    f_sub = get_clean_font(38)
    
    title_text = "ADIDAS  VS  PUMA"
    sub_text = "A GUERRA DE SANGUE DOS IRMÃOS DASSLER"
    
    y_t = HEIGHT - 180
    y_s = HEIGHT - 90
    
    # Sombras
    for ox in range(-3, 4):
        for oy in range(-3, 4):
            if ox != 0 or oy != 0:
                draw.text((cx + ox, y_t + oy), title_text, fill=(0, 0, 0, 240), font=f_title, anchor="mm")
                draw.text((cx + ox, y_s + oy), sub_text, fill=(0, 0, 0, 240), font=f_sub, anchor="mm")
                
    draw.text((cx, y_t), title_text, fill=COLOR_WHITE, font=f_title, anchor="mm")
    draw.text((cx, y_s), sub_text, fill=(229, 231, 235), font=f_sub, anchor="mm")
    
    # Moldura cinematográfica fina
    draw.rectangle([0, 0, WIDTH - 1, HEIGHT - 1], outline=(40, 45, 55), width=4)
    
    final_cover = comp.convert("RGB")
    final_cover.save(OUT_COVER, quality=95)
    print(f"✓ Capa do Documentário salva com sucesso: {OUT_COVER}")

def make_thumbnail():
    print("🖼️ Criando Imagem de Miniatura para o YouTube (Thumbnail CTR)...")
    bg = load_and_scale_bg()
    
    # Tratamento de alto impacto para telas pequenas (Punch & Clarity)
    bg = ImageEnhance.Contrast(bg).enhance(1.28)
    bg = ImageEnhance.Color(bg).enhance(1.22)
    bg = ImageEnhance.Sharpness(bg).enhance(1.40)
    
    comp = bg.convert("RGBA")
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_over = ImageDraw.Draw(overlay)
    
    # Vinheta nas bordas e escurecimento inferior para garantir legibilidade absoluta do texto
    for y in range(HEIGHT):
        if y < 160:
            a = int(220 * (1.0 - y / 160.0)**1.5)
            d_over.line([0, y, WIDTH, y], fill=(6, 8, 12, a))
        elif y > HEIGHT - 330:
            a = int(245 * ((y - (HEIGHT - 330)) / 330.0)**1.2)
            d_over.line([0, y, WIDTH, y], fill=(6, 8, 12, a))
            
    # Linha divisória e rachadura de choque vermelha no centro
    cx = WIDTH // 2
    for offset in range(-20, 21):
        alpha = int(190 * (1.0 - abs(offset) / 20.0))
        d_over.line([cx + offset, 0, cx + offset, HEIGHT], fill=(*COLOR_RED, alpha))
    d_over.line([cx, 0, cx, HEIGHT], fill=(255, 255, 255, 230), width=3)
    
    comp.alpha_composite(overlay)
    draw = ImageDraw.Draw(comp)
    
    # Badges nos cantos superiores (Mobile Readable)
    f_badge = get_font(34)
    
    # Badge ADIDAS (Azul / Ciano escuro com borda)
    draw.rounded_rectangle([70, 60, 70 + 260, 60 + 64], radius=8, fill=(10, 18, 28, 235), outline=(56, 189, 248, 200), width=2)
    draw.text((70 + 130, 60 + 32), "ADIDAS", fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    # Badge PUMA (Âmbar / Laranja escuro com borda)
    draw.rounded_rectangle([WIDTH - 70 - 260, 60, WIDTH - 70, 60 + 64], radius=8, fill=(28, 18, 10, 235), outline=(245, 158, 11, 200), width=2)
    draw.text((WIDTH - 70 - 130, 60 + 32), "PUMA", fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    # Tag de Topo Central: "HISTÓRIA REAL"
    f_tag = get_clean_font(22)
    draw.rounded_rectangle([cx - 120, 50, cx + 120, 95], radius=6, fill=(185, 28, 28, 245), outline=(255, 255, 255, 220), width=2)
    draw.text((cx, 72), "HISTÓRIA REAL", fill=COLOR_WHITE, font=f_tag, anchor="mm")
    
    # TEXTO DE IMPACTO GIGANTE NA BASE
    # Linha 1: "IRMÃOS INIMIGOS" (Amarelo #FFE600)
    # Linha 2: "O IMPÉRIO DE 50 BILHÕES" (Branco Puro #FFFFFF)
    f_line1 = get_font(132)
    f_line2 = get_font(78)
    
    t1 = "IRMÃOS INIMIGOS"
    t2 = "O IMPÉRIO DE 50 BILHÕES"
    
    y1 = HEIGHT - 225
    y2 = HEIGHT - 92
    
    # Contorno e Sombra Pesada para 100% de contraste
    for ox in range(-6, 7):
        for oy in range(-6, 7):
            if ox != 0 or oy != 0:
                draw.text((cx + ox, y1 + oy), t1, fill=(0, 0, 0), font=f_line1, anchor="mm")
                draw.text((cx + ox, y2 + oy), t2, fill=(0, 0, 0), font=f_line2, anchor="mm")
                
    draw.text((cx, y1), t1, fill=COLOR_YELLOW, font=f_line1, anchor="mm")
    draw.text((cx, y2), t2, fill=COLOR_WHITE, font=f_line2, anchor="mm")
    
    # Borda externa carmesim
    draw.rectangle([0, 0, WIDTH - 1, HEIGHT - 1], outline=COLOR_RED, width=5)
    
    final_thumb = comp.convert("RGB")
    final_thumb.save(OUT_THUMB_ASSETS, quality=95)
    final_thumb.save(OUT_THUMB_ROOT, quality=95)
    print(f"✓ Miniatura do YouTube salva em: {OUT_THUMB_ASSETS}")
    print(f"✓ Miniatura oficial atualizada na raiz: {OUT_THUMB_ROOT}")

if __name__ == "__main__":
    make_cover_art()
    make_thumbnail()
