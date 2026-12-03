"""
Compositor da Thumbnail Oficial do YouTube · Códice Corporativo
Episódio 01 · A Guerra dos Irmãos Dassler: Adidas vs. Puma
Conceito: O Duelo de Sangue (Alta Taxa de Clique / Mobile Optimized 1280x720 / 1920x1080)
"""

import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps

BASE_DIR = Path(__file__).resolve().parent.parent
OUT_THUMB = BASE_DIR / "assets" / "thumbnail_oficial.jpg"
OUT_THUMB_YOUTUBE = BASE_DIR / "thumbnail_youtube.jpg"

WIDTH = 1920
HEIGHT = 1080

COLOR_RED = (220, 38, 38)            # Vermelho Carimbo #DC2626
COLOR_YELLOW = (255, 230, 0)         # Amarelo Alta Visibilidade #FFE600
COLOR_WHITE = (255, 255, 255)
COLOR_DARK = (8, 11, 16)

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

def compose():
    print("Gerando Thumbnail Oficial do YouTube...")
    
    # 1. Carregar arte base cinematográfica de alta resolução
    # Usar a arte épica de confronto dos irmãos e fábricas
    art_path = BASE_DIR / "producao" / "ato3" / "imagens" / "capa_ato3_arte_pura.jpg"
    if not art_path.exists():
        art_path = BASE_DIR / "producao" / "ato1" / "imagens" / "cena_05_confronto_imperios.jpg"
        
    bg = Image.open(art_path).convert("RGB")
    ratio = max(WIDTH / bg.size[0], HEIGHT / bg.size[1])
    bw, bh = int(bg.size[0] * ratio), int(bg.size[1] * ratio)
    bg_res = bg.resize((bw, bh), Image.Resampling.LANCZOS)
    bg_crop = bg_res.crop(((bw - WIDTH)//2, (bh - HEIGHT)//2, (bw - WIDTH)//2 + WIDTH, (bh - HEIGHT)//2 + HEIGHT))
    
    # Tratamento de contraste brutal e saturação para estourar no feed mobile
    enh_c = ImageEnhance.Contrast(bg_crop).enhance(1.22)
    enh_s = ImageEnhance.Sharpness(enh_c).enhance(1.30)
    enh_col = ImageEnhance.Color(enh_s).enhance(1.18)
    
    comp = enh_col.convert("RGBA")
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_over = ImageDraw.Draw(overlay)
    
    # Vinhetas dramáticas nas bordas
    for y in range(HEIGHT):
        # Escurecer base e topo
        if y < 160:
            a = int(220 * (1.0 - y / 160.0)**1.5)
            d_over.line([0, y, WIDTH, y], fill=(6, 8, 12, a))
        elif y > HEIGHT - 320:
            a = int(240 * ((y - (HEIGHT - 320)) / 320.0)**1.3)
            d_over.line([0, y, WIDTH, y], fill=(6, 8, 12, a))
            
    # Linha divisória e rachadura central vermelha de choque
    cx = WIDTH // 2
    for offset in range(-25, 26):
        alpha = int(180 * (1.0 - abs(offset) / 25.0))
        d_over.line([cx + offset, 0, cx + offset, HEIGHT], fill=(*COLOR_RED, alpha))
    d_over.line([cx, 0, cx, HEIGHT], fill=(255, 255, 255, 230), width=3)
    
    comp.alpha_composite(overlay)
    draw = ImageDraw.Draw(comp)
    
    # Logotipos/Badges táticos nos dois cantos superiores
    f_badge = get_font(32)
    
    # Lado Esquerdo: ADIDAS
    draw.rounded_rectangle([70, 60, 70 + 260, 60 + 64], radius=8, fill=(10, 14, 20, 235), outline=(*COLOR_RED, 180), width=2)
    draw.text((70 + 130, 60 + 32), "ADIDAS", fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    # Lado Direito: PUMA
    draw.rounded_rectangle([WIDTH - 70 - 260, 60, WIDTH - 70, 60 + 64], radius=8, fill=(10, 14, 20, 235), outline=(*COLOR_RED, 180), width=2)
    draw.text((WIDTH - 70 - 130, 60 + 32), "PUMA", fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    # TAG DE TOPO CENTRAL: "HISTÓRIA REAL"
    f_top = get_font(24)
    draw.rounded_rectangle([cx - 130, 50, cx + 130, 95], radius=6, fill=(185, 28, 28, 240), outline=(255, 255, 255, 220), width=2)
    draw.text((cx, 72), "HISTÓRIA REAL", fill=COLOR_WHITE, font=f_top, anchor="mm")
    
    # TEXTO PRINCIPAL DE IMPACTO NA BASE (2 LINHAS GIGANTES - 100% LEGÍVEL NO CELULAR)
    # Linha 1: "IRMÃOS INIMIGOS"
    # Linha 2: "RIVALIDADE DE 50 BILHÕES"
    f_huge = get_font(128)
    f_sub = get_font(76)
    
    txt1 = "IRMÃOS INIMIGOS"
    txt2 = "O IMPÉRIO DE 50 BILHÕES"
    
    y_txt1 = HEIGHT - 230
    y_txt2 = HEIGHT - 95
    
    # Efeito Sombra e Traçado Preto Pesado (Drop Shadow + Stroke)
    for ox in range(-6, 7):
        for oy in range(-6, 7):
            if ox != 0 or oy != 0:
                draw.text((cx + ox, y_txt1 + oy), txt1, fill=(0, 0, 0), font=f_huge, anchor="mm")
                draw.text((cx + ox, y_txt2 + oy), txt2, fill=(0, 0, 0), font=f_sub, anchor="mm")
                
    # Texto Frontal: Amarelo Ouro (#FFE600) na Linha 1 e Branco Puro na Linha 2
    draw.text((cx, y_txt1), txt1, fill=COLOR_YELLOW, font=f_huge, anchor="mm")
    draw.text((cx, y_txt2), txt2, fill=COLOR_WHITE, font=f_sub, anchor="mm")
    
    # Moldura Vermelha Fina nas bordas extremas (Estilo Dossiê)
    draw.rectangle([0, 0, WIDTH - 1, HEIGHT - 1], outline=COLOR_RED, width=6)
    
    # Salvar nos dois destinos
    final_img = comp.convert("RGB")
    final_img.save(OUT_THUMB, quality=95)
    final_img.save(OUT_THUMB_YOUTUBE, quality=95)
    
    print(f"✓ Thumbnail Oficial gerada com sucesso em: {OUT_THUMB} ({OUT_THUMB.stat().st_size / 1024:.1f} KB)")
    print(f"✓ Thumbnail salva na raiz para o YouTube em: {OUT_THUMB_YOUTUBE}")

if __name__ == "__main__":
    compose()
