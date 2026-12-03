"""
Compositor de Thumbnails de Alto CTR · Códice Corporativo
Episódio 02 · Ferrari vs. Lamborghini: A Guerra do Cavalo e do Touro
Gera variações cinematográficas de miniatura com contraste brutal, tipografia pesada e tratamento mobile.
"""

import os
import sys
import argparse
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter

WIDTH = 1920
HEIGHT = 1080

COLOR_CARMINE = (220, 38, 38)        # Vermelho Ferrari / Dossiê
COLOR_GOLD = (234, 179, 8)           # Amarelo Ouro Lamborghini
COLOR_YELLOW = (255, 234, 0)         # Amarelo Alta Visibilidade CTR (#FFEA00)
COLOR_WHITE = (255, 255, 255)
COLOR_DARK = (7, 9, 14)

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
            except Exception:
                pass
    return ImageFont.load_default()

def compose_thumbnail(
    bg_path: Path,
    output_path: Path,
    title_line1: str = "A VINGANÇA",
    title_line2: str = "DO TRATOR",
    top_badge: str = "HISTÓRIA REAL",
    show_brand_tags: bool = True
):
    print(f"Processando imagem base: {bg_path}")
    bg = Image.open(bg_path).convert("RGB")
    
    # 1. Enquadramento e Resize para 1920x1080
    ratio = max(WIDTH / bg.size[0], HEIGHT / bg.size[1])
    bw, bh = int(bg.size[0] * ratio), int(bg.size[1] * ratio)
    bg_res = bg.resize((bw, bh), Image.Resampling.LANCZOS)
    cx_crop = (bw - WIDTH) // 2
    cy_crop = (bh - HEIGHT) // 2
    comp_base = bg_res.crop((cx_crop, cy_crop, cx_crop + WIDTH, cy_crop + HEIGHT))
    
    # 2. Tratamento agressivo de cor e contraste cinematográfico para Feed do YouTube
    enh_c = ImageEnhance.Contrast(comp_base).enhance(1.25)
    enh_s = ImageEnhance.Sharpness(enh_c).enhance(1.35)
    enh_col = ImageEnhance.Color(enh_s).enhance(1.20)
    
    comp = enh_col.convert("RGBA")
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_over = ImageDraw.Draw(overlay)
    
    # 3. Vinhetas e gradientes escuros (topo e rodapé) para garantir 100% de contraste na leitura
    for y in range(HEIGHT):
        if y < 180:
            a = int(210 * (1.0 - y / 180.0)**1.4)
            d_over.line([0, y, WIDTH, y], fill=(5, 7, 10, a))
        elif y > HEIGHT - 380:
            a = int(245 * ((y - (HEIGHT - 380)) / 380.0)**1.2)
            d_over.line([0, y, WIDTH, y], fill=(4, 6, 8, a))
            
    # 4. Linha de choque e faísca central (Duelo Ferrari vs Lamborghini)
    cx = WIDTH // 2
    for offset in range(-20, 21):
        alpha = int(140 * (1.0 - abs(offset) / 20.0))
        # Gradiente vermelho na esquerda, dourado na direita
        col = COLOR_CARMINE if offset < 0 else COLOR_GOLD
        d_over.line([cx + offset, 0, cx + offset, HEIGHT], fill=(*col, alpha))
    d_over.line([cx, 0, cx, HEIGHT], fill=(255, 255, 255, 220), width=3)
    
    comp.alpha_composite(overlay)
    draw = ImageDraw.Draw(comp)
    
    # 5. Badges das marcas no topo
    if show_brand_tags:
        f_badge = get_font(34)
        
        # Lado Esquerdo: FERRARI (com glow vermelho)
        draw.rounded_rectangle([60, 50, 60 + 280, 50 + 64], radius=8, fill=(10, 12, 16, 230), outline=(*COLOR_CARMINE, 220), width=3)
        draw.text((60 + 140, 50 + 32), "FERRARI", fill=COLOR_WHITE, font=f_badge, anchor="mm")
        
        # Lado Direito: LAMBORGHINI (com glow dourado)
        draw.rounded_rectangle([WIDTH - 60 - 330, 50, WIDTH - 60, 50 + 64], radius=8, fill=(10, 12, 16, 230), outline=(*COLOR_GOLD, 220), width=3)
        draw.text((WIDTH - 60 - 165, 50 + 32), "LAMBORGHINI", fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    # 6. Tag Central Superior (Ex: "HISTÓRIA REAL" ou "DUELO DE TITÃS")
    if top_badge:
        f_top = get_font(26)
        draw.rounded_rectangle([cx - 150, 42, cx + 150, 92], radius=6, fill=(185, 28, 28, 240), outline=(255, 255, 255, 220), width=2)
        draw.text((cx, 67), top_badge, fill=COLOR_WHITE, font=f_top, anchor="mm")
        
    # 7. Tipografia de Alto CTR na Base
    f_huge1 = get_font(132)
    f_huge2 = get_font(108)
    
    y_l1 = HEIGHT - 250
    y_l2 = HEIGHT - 110
    
    # Drop Shadow 3D e Contorno Preto Extremo (Garante leitura em qualquer tela de celular)
    for ox in range(-7, 8):
        for oy in range(-7, 8):
            if ox != 0 or oy != 0:
                draw.text((cx + ox, y_l1 + oy), title_line1, fill=(0, 0, 0), font=f_huge1, anchor="mm")
                draw.text((cx + ox, y_l2 + oy), title_line2, fill=(0, 0, 0), font=f_huge2, anchor="mm")
                
    # Cores dos textos: Amarelo Hi-Vis (#FFEA00) e Branco Puro
    draw.text((cx, y_l1), title_line1, fill=COLOR_YELLOW, font=f_huge1, anchor="mm")
    draw.text((cx, y_l2), title_line2, fill=COLOR_WHITE, font=f_huge2, anchor="mm")
    
    # Moldura Tática Carmim/Ouro nas bordas (Estilo Dossiê Sombrio / Códice Corporativo)
    draw.rectangle([0, 0, WIDTH - 1, HEIGHT - 1], outline=COLOR_CARMINE, width=5)
    
    # Cantoneiras douradas nos 4 cantos
    cw, ch, cth = 80, 80, 5
    # Canto sup esq
    draw.line([(0, 0), (cw, 0)], fill=COLOR_GOLD, width=cth)
    draw.line([(0, 0), (0, ch)], fill=COLOR_GOLD, width=cth)
    # Canto sup dir
    draw.line([(WIDTH - cw, 0), (WIDTH, 0)], fill=COLOR_GOLD, width=cth)
    draw.line([(WIDTH, 0), (WIDTH, ch)], fill=COLOR_GOLD, width=cth)
    # Canto inf esq
    draw.line([(0, HEIGHT), (cw, HEIGHT)], fill=COLOR_GOLD, width=cth)
    draw.line([(0, HEIGHT - ch), (0, HEIGHT)], fill=COLOR_GOLD, width=cth)
    # Canto inf dir
    draw.line([(WIDTH - cw, HEIGHT), (WIDTH, HEIGHT)], fill=COLOR_GOLD, width=cth)
    draw.line([(WIDTH, HEIGHT - ch), (WIDTH, HEIGHT)], fill=COLOR_GOLD, width=cth)
    
    # Salvar
    output_path.parent.mkdir(parents=True, exist_ok=True)
    res = comp.convert("RGB")
    res.save(output_path, "JPEG", quality=95)
    print(f"✓ Thumbnail gerada com sucesso em: {output_path} ({output_path.stat().st_size / 1024:.1f} KB)")
    return output_path

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=str, default=str(Path(__file__).resolve().parent.parent.parent / "producao" / "ep02" / "ato3" / "imagens" / "c3_f_split_touro_vs_cavallino_marcas.jpg"))
    parser.add_argument("--output", type=str, default=str(Path(__file__).resolve().parent.parent.parent / "thumbnail_confronto_opcao1.jpg"))
    parser.add_argument("--line1", type=str, default="A VINGANÇA")
    parser.add_argument("--line2", type=str, default="DO TRATOR")
    parser.add_argument("--badge", type=str, default="HISTÓRIA REAL")
    args = parser.parse_args()
    
    compose_thumbnail(
        Path(args.input),
        Path(args.output),
        title_line1=args.line1,
        title_line2=args.line2,
        top_badge=args.badge
    )
