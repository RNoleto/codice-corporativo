"""
Gerador de Miniaturas Oficiais de Alto CTR (Estilo GTA VI Sinistro) · Episódio 05
Códice Corporativo
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE_DIR = Path(__file__).resolve().parent.parent.parent
ACERVO_DIR = BASE_DIR / "producao" / "ep05" / "acervo_bruto"
OUT_DIR = BASE_DIR / "producao" / "ep05" / "thumbnails"
OUT_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1920
HEIGHT = 1080

COLOR_GOLD = (255, 234, 0)       # Hi-Vis Yellow #FFEA00
COLOR_RED = (239, 68, 68)        # Bright Fire Red
COLOR_NEON_PINK = (244, 63, 154) # Vice City Pink
COLOR_WHITE = (255, 255, 255)
COLOR_DARK = (10, 14, 22)
COLOR_CYAN = (56, 189, 248)

def get_font(size, bold=True):
    font_paths = [
        r"C:\Windows\Fonts\impact.ttf",
        r"C:\Windows\Fonts\ariblk.ttf",
        r"C:\Windows\Fonts\arialbd.ttf"
    ]
    for p in font_paths:
        if Path(p).exists():
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()

def draw_3d_text(draw, pos, text, font, fill_color, shadow_color=(0, 0, 0), shadow_depth=8, stroke_width=4, stroke_fill=(0,0,0)):
    x, y = pos
    # Sombra 3D profunda
    for d in range(shadow_depth, 0, -1):
        draw.text((x + d, y + d), text, font=font, fill=shadow_color, anchor="mm")
    # Contorno grosso preto
    for ox in range(-stroke_width, stroke_width + 1):
        for oy in range(-stroke_width, stroke_width + 1):
            if ox != 0 or oy != 0:
                draw.text((x + ox, y + oy), text, font=font, fill=stroke_fill, anchor="mm")
    # Texto frontal
    draw.text((x, y), text, font=font, fill=fill_color, anchor="mm")

def build_base_sinister_canvas():
    art_path = ACERVO_DIR / "gta6_sinister_thumbnail_art.png"
    im_art = Image.open(art_path).convert("RGB")
    im_scaled = im_art.resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS)
    
    # Aumentar contraste e saturação para a paleta Vice City estourar no feed mobile
    enh_c = ImageEnhance.Contrast(im_scaled).enhance(1.22)
    enh_s = ImageEnhance.Color(enh_c).enhance(1.28)
    
    # Adicionar vinheta escura no terço inferior para leitura do texto
    canvas = enh_s.copy()
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_ov = ImageDraw.Draw(overlay)
    
    # Sombra inferior gradual
    for y in range(HEIGHT // 2 - 40, HEIGHT):
        prog = (y - (HEIGHT // 2 - 40)) / (HEIGHT - (HEIGHT // 2 - 40))
        alpha = int(245 * (prog ** 1.35))
        d_ov.line([(0, y), (WIDTH, y)], fill=(6, 8, 14, alpha))
        
    # Sombra superior sutil para o logo e tag
    for y in range(0, 160):
        prog = 1.0 - (y / 160.0)
        alpha = int(140 * (prog ** 1.2))
        d_ov.line([(0, y), (WIDTH, y)], fill=(6, 8, 14, alpha))
        
    canvas.paste(overlay, (0, 0), overlay)
    
    # Logo do GTA VI no canto superior esquerdo
    gta_logo_path = ACERVO_DIR / "gta6_wordmark.png"
    if not gta_logo_path.exists():
        gta_logo_path = ACERVO_DIR / "gta6_logo.png"
    if gta_logo_path.exists():
        im_logo = Image.open(gta_logo_path).convert("RGBA")
        lw = 460
        lh = int(im_logo.height * (lw / im_logo.width))
        im_logo_res = im_logo.resize((lw, lh), Image.Resampling.LANCZOS)
        
        # Sombra no logo
        glow = Image.new("RGBA", (lw + 40, lh + 40), (0, 0, 0, 0))
        glow.paste(im_logo_res, (20, 20))
        glow_blur = glow.filter(ImageFilter.GaussianBlur(10))
        canvas.paste(glow_blur, (45 - 20, 40 - 20), glow_blur)
        canvas.paste(im_logo_res, (45, 40), im_logo_res)
        
    draw = ImageDraw.Draw(canvas)
    
    # Tag superior HISTÓRIA REAL (lado direito ou centro)
    f_tag = get_font(22, bold=True)
    draw.rounded_rectangle([WIDTH - 320, 35, WIDTH - 45, 85], radius=6, fill=(10, 14, 22, 245), outline=COLOR_GOLD, width=2)
    draw.text((WIDTH - 182, 60), "HISTÓRIA REAL", fill=COLOR_GOLD, font=f_tag, anchor="mm")
    
    # Moldura externa em Amarelo Hi-Vis
    draw.rectangle([0, 0, WIDTH - 1, HEIGHT - 1], outline=COLOR_GOLD, width=4)
    
    return canvas

def generate_option_1():
    """Opção 1: 'O HACK DO SÉCULO' + 'ROUBOU O GTA 6' (Curiosidade Máxima)."""
    canvas = build_base_sinister_canvas()
    draw = ImageDraw.Draw(canvas)
    
    # Badges nos rodapés
    f_badge = get_font(26, bold=True)
    draw.rounded_rectangle([45, HEIGHT - 95, 45 + 470, HEIGHT - 35], radius=8, fill=(18, 22, 34, 245), outline=COLOR_NEON_PINK, width=3)
    draw.text((45 + 235, HEIGHT - 65), "A FORTALEZA DE US$ 2 BI", fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    draw.rounded_rectangle([WIDTH - 45 - 470, HEIGHT - 95, WIDTH - 45, HEIGHT - 35], radius=8, fill=(18, 22, 34, 245), outline=COLOR_GOLD, width=3)
    draw.text((WIDTH - 45 - 235, HEIGHT - 65), "O HARDWARE DE US$ 40", fill=COLOR_GOLD, font=f_badge, anchor="mm")
    
    # Tipografia Central
    f_main = get_font(102, bold=True)
    f_sub = get_font(44, bold=True)
    
    draw_3d_text(draw, (WIDTH // 2, 695), "O HACK DO SÉCULO", f_main, COLOR_WHITE, shadow_depth=10, stroke_width=6)
    draw_3d_text(draw, (WIDTH // 2, 805), "ROUBOU O GTA 6 COM UM APARELHO DE US$ 40", f_sub, COLOR_GOLD, shadow_depth=8, stroke_width=5)
    
    out_p = OUT_DIR / "thumb_sinistra_opcao1_o_hack_do_seculo.jpg"
    canvas.save(out_p, "JPEG", quality=95)
    print("✓ Miniatura Sinistra Opção 1 gerada:", out_p.name)
    return out_p

def generate_option_2():
    """Opção 2: '2 BILHÕES ROUBADOS' + 'COMO ELE PAROU O GTA 6' (Impacto Financeiro Brutal)."""
    canvas = build_base_sinister_canvas()
    draw = ImageDraw.Draw(canvas)
    
    f_badge = get_font(26, bold=True)
    draw.rounded_rectangle([45, HEIGHT - 95, 45 + 470, HEIGHT - 35], radius=8, fill=(18, 22, 34, 245), outline=COLOR_RED, width=3)
    draw.text((45 + 235, HEIGHT - 65), "90 VÍDEOS VAZADOS", fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    draw.rounded_rectangle([WIDTH - 45 - 470, HEIGHT - 95, WIDTH - 45, HEIGHT - 35], radius=8, fill=(18, 22, 34, 245), outline=COLOR_GOLD, width=3)
    draw.text((WIDTH - 45 - 235, HEIGHT - 65), "CONDENADO À PRISÃO", fill=COLOR_GOLD, font=f_badge, anchor="mm")
    
    f_main = get_font(100, bold=True)
    f_sub = get_font(44, bold=True)
    
    draw_3d_text(draw, (WIDTH // 2, 695), "O SEGREDO DE 2 BILHÕES", f_main, COLOR_GOLD, shadow_depth=10, stroke_width=6)
    draw_3d_text(draw, (WIDTH // 2, 805), "COMO UM GAROTO DE 17 ANOS QUEBROU A ROCKSTAR", f_sub, COLOR_WHITE, shadow_depth=8, stroke_width=5)
    
    out_p = OUT_DIR / "thumb_sinistra_opcao2_segredo_2_bilhoes.jpg"
    canvas.save(out_p, "JPEG", quality=95)
    print("✓ Miniatura Sinistra Opção 2 gerada:", out_p.name)
    return out_p

def generate_option_3():
    """Opção 3: 'INVADIU O GTA 6' + 'E COLOCOU O MUNDO EM PÂNICO' (Foco na Ação)."""
    canvas = build_base_sinister_canvas()
    draw = ImageDraw.Draw(canvas)
    
    f_badge = get_font(26, bold=True)
    draw.rounded_rectangle([45, HEIGHT - 95, 45 + 470, HEIGHT - 35], radius=8, fill=(18, 22, 34, 245), outline=COLOR_NEON_PINK, width=3)
    draw.text((45 + 235, HEIGHT - 65), "PROJETO MAIS CARO DO MUNDO", fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    draw.rounded_rectangle([WIDTH - 45 - 470, HEIGHT - 95, WIDTH - 45, HEIGHT - 35], radius=8, fill=(18, 22, 34, 245), outline=COLOR_RED, width=3)
    draw.text((WIDTH - 45 - 235, HEIGHT - 65), "DE UM QUARTO DE HOTEL", fill=COLOR_RED, font=f_badge, anchor="mm")
    
    f_main = get_font(102, bold=True)
    f_sub = get_font(44, bold=True)
    
    draw_3d_text(draw, (WIDTH // 2, 695), "INVADIU O GTA 6", f_main, COLOR_WHITE, shadow_depth=10, stroke_width=6)
    draw_3d_text(draw, (WIDTH // 2, 805), "A HISTÓRIA REAL DA MAIOR INVASÃO DE WALL STREET", f_sub, COLOR_GOLD, shadow_depth=8, stroke_width=5)
    
    out_p = OUT_DIR / "thumb_sinistra_opcao3_invadiu_o_gta6.jpg"
    canvas.save(out_p, "JPEG", quality=95)
    print("✓ Miniatura Sinistra Opção 3 gerada:", out_p.name)
    return out_p

def main():
    print("🚀 Gerando variações de miniaturas sinister/dark no estilo GTA VI...")
    p1 = generate_option_1()
    p2 = generate_option_2()
    p3 = generate_option_3()
    
    # Salvar p1 como oficial
    oficial_thumb = BASE_DIR / "thumbnail_ep05_youtube.jpg"
    import shutil
    shutil.copy2(p1, oficial_thumb)
    print(f"✓ Atualizado padrão oficial: {oficial_thumb}")

if __name__ == "__main__":
    main()
