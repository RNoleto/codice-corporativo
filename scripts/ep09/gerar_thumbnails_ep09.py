"""
Gerador de Miniaturas de Alto CTR (Mobile Feed Optimized) · Episódio 09: A Morte da Kodak
Códice Corporativo
Gera 3 opções de miniatura de confronto e curiosidade extrema (Regra 10).
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep09"
THUMBS_DIR = EP_DIR / "thumbnails"
BRUTO_DIR = EP_DIR / "acervo_bruto"

THUMBS_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1280
HEIGHT = 720

COLOR_GOLD = (255, 234, 0)      # #FFEA00 Hi-Vis Yellow
COLOR_KODAK_RED = (227, 24, 55) # #E31837
COLOR_CARMINE = (220, 38, 38)
COLOR_WHITE = (255, 255, 255)
COLOR_BLACK = (0, 0, 0)
COLOR_CYAN = (56, 189, 248)

def get_font(size):
    font_paths = [
        r"C:\Windows\Fonts\impact.ttf",
        r"C:\Windows\Fonts\arialbd.ttf",
        r"C:\Windows\Fonts\segoeuib.ttf"
    ]
    for p in font_paths:
        if Path(p).exists():
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()

def draw_text_with_3d_stroke(draw, text, x, y, font, fill_color, stroke_color=COLOR_BLACK, stroke_width=8, anchor="mm"):
    for ox in range(-stroke_width, stroke_width + 1):
        for oy in range(-stroke_width, stroke_width + 1):
            if ox * ox + oy * oy <= stroke_width * stroke_width:
                draw.text((x + ox, y + oy + 4), text, font=font, fill=stroke_color, anchor=anchor)
    draw.text((x, y), text, font=font, fill=fill_color, anchor=anchor)

def gerar_opcao_a():
    """Opção A: Confronto Polarizado 50/50 O Criador vs A Falência."""
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (6, 10, 16))
    half_w = WIDTH // 2
    
    # Lado A (Esquerda: Steve Sasson e o Protótipo · Luz Dourada Kodak)
    left_img = BRUTO_DIR / "steve_sasson_portrait_hd.jpg"
    if not left_img.exists():
        left_img = BRUTO_DIR / "steve_sasson_camera_proto_hd.png"
    if left_img.exists():
        im_l = Image.open(left_img).convert("RGB")
        im_l = ImageOps.fit(im_l, (half_w, HEIGHT), centering=(0.5, 0.3))
        gold_tint = Image.new("RGBA", (half_w, HEIGHT), (80, 55, 10, 60))
        im_l.paste(gold_tint, (0, 0), gold_tint)
        canvas.paste(im_l, (0, 0))
        
    # Lado B (Direita: Torre Kodak / Falência · Luz Vermelha Sangue)
    right_img = BRUTO_DIR / "kodak_tower_rochester.jpg"
    if right_img.exists():
        im_r = Image.open(right_img).convert("RGB")
        im_r = ImageOps.fit(im_r, (half_w, HEIGHT), centering=(0.5, 0.3))
        red_tint = Image.new("RGBA", (half_w, HEIGHT), (100, 10, 20, 80))
        im_r.paste(red_tint, (0, 0), red_tint)
        canvas.paste(im_r, (half_w, 0))
        
    draw = ImageDraw.Draw(canvas)
    
    # Linha divisória de choque central
    draw.line([(half_w - 3, 0), (half_w - 3, HEIGHT)], fill=COLOR_CARMINE, width=4)
    draw.line([(half_w + 3, 0), (half_w + 3, HEIGHT)], fill=COLOR_GOLD, width=4)
    
    # Badges dos Personagens
    # Esquerda: O Criador
    draw.rectangle([40, HEIGHT - 150, 420, HEIGHT - 90], fill=(20, 25, 35, 240), outline=COLOR_GOLD, width=3)
    draw.text((230, HEIGHT - 120), "INVENTOU O DIGITAL (1975)", font=get_font(24), fill=COLOR_GOLD, anchor="mm")
    
    # Direita: A Consequência
    draw.rectangle([WIDTH - 440, HEIGHT - 150, WIDTH - 40, HEIGHT - 90], fill=(150, 15, 25, 240), outline=COLOR_WHITE, width=3)
    draw.text((WIDTH - 240, HEIGHT - 120), "FALÊNCIA DE US$ 6,7 BI", font=get_font(24), fill=COLOR_WHITE, anchor="mm")
    
    # Tag superior HISTÓRIA REAL
    draw.rectangle([half_w - 120, 30, half_w + 120, 75], fill=COLOR_KODAK_RED, outline=COLOR_WHITE, width=2)
    draw.text((half_w, 52), "HISTÓRIA REAL", font=get_font(24), fill=COLOR_WHITE, anchor="mm")
    
    # Tipografia Central de Impacto Brutal
    font_main = get_font(74)
    font_sub = get_font(52)
    font_tag = get_font(34)
    draw_text_with_3d_stroke(draw, "A INVENÇÃO PROIBIDA", half_w, 230, font_main, COLOR_GOLD, stroke_width=10)
    draw_text_with_3d_stroke(draw, "QUE DESTRUIU A KODAK", half_w, 320, font_sub, COLOR_WHITE, stroke_width=8)
    draw_text_with_3d_stroke(draw, "COMO O MEDO MATOU UM IMPÉRIO DE 100 ANOS", half_w, 395, font_tag, COLOR_CYAN, stroke_width=6)
    
    out = THUMBS_DIR / "thumbnail_ep09_opcao_a_confronto.jpg"
    canvas.save(out, quality=95)
    print(f"✓ Miniatura Opção A salva: {out.name}")
    return out

def gerar_opcao_b():
    """Opção B: Curiosidade Extrema focado na Patente Secreta e no Cofre."""
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (10, 12, 18))
    
    # Imagem de fundo: Steve Sasson e o Protótipo Oficial em HD
    base_img = BRUTO_DIR / "steve_sasson_camera_proto_hd.png"
    if not base_img.exists():
        base_img = BRUTO_DIR / "steve_sasson_camera_proto.jpg"
    if base_img.exists():
        im = Image.open(base_img).convert("RGB")
        im = ImageOps.fit(im, (WIDTH, HEIGHT), centering=(0.5, 0.35))
        dimmer = Image.new("RGBA", (WIDTH, HEIGHT), (10, 12, 20, 130))
        im.paste(dimmer, (0, 0), dimmer)
        canvas.paste(im, (0, 0))
        
    draw = ImageDraw.Draw(canvas)
    
    # Tag superior
    draw.rectangle([WIDTH // 2 - 140, 30, WIDTH // 2 + 140, 75], fill=(200, 20, 20), outline=COLOR_WHITE, width=2)
    draw.text((WIDTH // 2, 52), "ARQUIVO CONFIDENCIAL", font=get_font(22), fill=COLOR_WHITE, anchor="mm")
    
    # Carimbo CLASSIFIED
    stamp = Image.new("RGBA", (340, 90), (0, 0, 0, 0))
    st_draw = ImageDraw.Draw(stamp)
    st_draw.rectangle([4, 4, 336, 86], outline=(220, 20, 20, 240), width=5)
    st_draw.text((170, 45), "TOP SECRET 1975", fill=(220, 20, 20, 250), font=get_font(30), anchor="mm")
    stamp = stamp.rotate(-10, expand=True)
    canvas.paste(stamp, (60, 110), stamp)
    
    # Tipografia Central de Impacto
    draw_text_with_3d_stroke(draw, "A PATENTE DE US$ 100 BI", WIDTH // 2, 270, get_font(72), COLOR_GOLD, stroke_width=10)
    draw_text_with_3d_stroke(draw, "ELES ESCONDERAM DE VOCÊ", WIDTH // 2, 360, get_font(52), COLOR_WHITE, stroke_width=8)
    draw_text_with_3d_stroke(draw, "O PROTÓTIPO QUE FOI TRANCADO NO COFRE", WIDTH // 2, 440, get_font(34), COLOR_CYAN, stroke_width=6)
    
    out = THUMBS_DIR / "thumbnail_ep09_opcao_b_curiosidade.jpg"
    canvas.save(out, quality=95)
    print(f"✓ Miniatura Opção B salva: {out.name}")
    return out

def gerar_opcao_c():
    """Opção C: Duelo Direto Kodak vs Steve Jobs (O Golpe Fatal do iPhone)."""
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (8, 12, 18))
    half_w = WIDTH // 2
    
    # Lado A: Kodak Rochester HQ
    left_img = BRUTO_DIR / "kodak_tower_rochester.jpg"
    if left_img.exists():
        im_l = Image.open(left_img).convert("RGB")
        im_l = ImageOps.fit(im_l, (half_w, HEIGHT), centering=(0.5, 0.3))
        red_tint = Image.new("RGBA", (half_w, HEIGHT), (90, 15, 20, 80))
        im_l.paste(red_tint, (0, 0), red_tint)
        canvas.paste(im_l, (0, 0))
        
    # Lado B: Steve Jobs com iPhone 2007
    right_img = BRUTO_DIR / "steve_jobs_iphone_2007.jpg"
    if right_img.exists():
        im_r = Image.open(right_img).convert("RGB")
        im_r = ImageOps.fit(im_r, (half_w, HEIGHT), centering=(0.5, 0.25))
        blue_tint = Image.new("RGBA", (half_w, HEIGHT), (10, 30, 80, 70))
        im_r.paste(blue_tint, (0, 0), blue_tint)
        canvas.paste(im_r, (half_w, 0))
        
    draw = ImageDraw.Draw(canvas)
    
    # Linha divisória de choque central
    draw.line([(half_w - 3, 0), (half_w - 3, HEIGHT)], fill=COLOR_CARMINE, width=4)
    draw.line([(half_w + 3, 0), (half_w + 3, HEIGHT)], fill=COLOR_CYAN, width=4)
    
    # Badges dos lados
    draw.rectangle([40, HEIGHT - 150, 400, HEIGHT - 90], fill=(150, 15, 25, 240), outline=COLOR_WHITE, width=2)
    draw.text((220, HEIGHT - 120), "KODAK · 145 MIL PESSOAS", font=get_font(24), fill=COLOR_WHITE, anchor="mm")
    
    draw.rectangle([WIDTH - 420, HEIGHT - 150, WIDTH - 40, HEIGHT - 90], fill=(0, 45, 110, 240), outline=COLOR_WHITE, width=2)
    draw.text((WIDTH - 230, HEIGHT - 120), "STEVE JOBS · IPHONE 2007", font=get_font(24), fill=COLOR_CYAN, anchor="mm")
    
    # Tag superior
    draw.rectangle([half_w - 120, 30, half_w + 120, 75], fill=(220, 38, 38), outline=COLOR_WHITE, width=2)
    draw.text((half_w, 52), "DISRUPÇÃO TOTAL", font=get_font(24), fill=COLOR_WHITE, anchor="mm")
    
    # Tipografia Central
    draw_text_with_3d_stroke(draw, "O GOLPE DE MISERICÓRDIA", half_w, 230, get_font(72), COLOR_GOLD, stroke_width=10)
    draw_text_with_3d_stroke(draw, "KODAK VS STEVE JOBS", half_w, 320, get_font(52), COLOR_WHITE, stroke_width=8)
    draw_text_with_3d_stroke(draw, "COMO O IPHONE DESTRUIU AS CÂMERAS", half_w, 395, get_font(34), COLOR_CYAN, stroke_width=6)
    
    out = THUMBS_DIR / "thumbnail_ep09_opcao_c_versus_iphone.jpg"
    canvas.save(out, quality=95)
    print(f"✓ Miniatura Opção C salva: {out.name}")
    return out

if __name__ == "__main__":
    print("=======================================================")
    print("🎯 GERANDO MINIATURAS DE ALTO CTR (EPISÓDIO 09)")
    print("=======================================================")
    gerar_opcao_a()
    gerar_opcao_b()
    gerar_opcao_c()
    # Copia a Opção A como oficial padrão preliminar
    op_a = THUMBS_DIR / "thumbnail_ep09_opcao_a_confronto.jpg"
    if op_a.exists():
        im = Image.open(op_a)
        im.save(EP_DIR / "thumbnail_ep09_youtube.jpg", quality=95)
        print("✓ Opção A promovida a thumbnail_ep09_youtube.jpg")
    print("\n✓ Miniaturas de alto CTR geradas com sucesso!")
