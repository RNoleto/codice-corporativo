"""
Gerador de Miniaturas de Alto CTR (Mobile Feed Optimized) · Episódio 08: Sony vs. Nintendo
Códice Corporativo
Gera 3 opções de miniatura de duelo polarizado 50/50 e alta curiosidade (Regra 10).
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep08"
THUMBS_DIR = EP_DIR / "thumbnails"
BRUTO_DIR = EP_DIR / "acervo_bruto"

THUMBS_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1280
HEIGHT = 720

COLOR_GOLD = (255, 234, 0)      # #FFEA00 Hi-Vis Yellow
COLOR_CARMINE = (220, 38, 38)   # Bright Red
COLOR_WHITE = (255, 255, 255)
COLOR_BLACK = (0, 0, 0)
COLOR_PS_BLUE = (0, 70, 180)    # Royal Blue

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
    """Opção A: Confronto Polarizado 50/50 Kutaragi vs Yamauchi com Linha de Choque."""
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (6, 10, 16))
    half_w = WIDTH // 2
    
    # Lado A (Esquerda: Ken Kutaragi · Luz Azul PlayStation)
    left_img = BRUTO_DIR / "ken_kutaragi_portrait.jpg"
    if left_img.exists():
        im_l = Image.open(left_img).convert("RGB")
        im_l = ImageOps.fit(im_l, (half_w, HEIGHT), centering=(0.5, 0.25))
        blue_tint = Image.new("RGBA", (half_w, HEIGHT), (0, 40, 100, 70))
        im_l.paste(blue_tint, (0, 0), blue_tint)
        canvas.paste(im_l, (0, 0))
        
    # Lado B (Direita: Hiroshi Yamauchi · Luz Vermelha Nintendo)
    right_img = BRUTO_DIR / "hiroshi_yamauchi.png"
    if right_img.exists():
        im_r = Image.open(right_img).convert("RGB")
        im_r = ImageOps.fit(im_r, (half_w, HEIGHT), centering=(0.5, 0.25))
        red_tint = Image.new("RGBA", (half_w, HEIGHT), (90, 10, 20, 80))
        im_r.paste(red_tint, (0, 0), red_tint)
        canvas.paste(im_r, (half_w, 0))
        
    draw = ImageDraw.Draw(canvas)
    
    # Linha divisória de choque central
    draw.line([(half_w - 3, 0), (half_w - 3, HEIGHT)], fill=COLOR_CARMINE, width=4)
    draw.line([(half_w + 3, 0), (half_w + 3, HEIGHT)], fill=COLOR_GOLD, width=4)
    
    # Badges dos Personagens
    # Esquerda: Kutaragi
    draw.rectangle([40, HEIGHT - 150, 360, HEIGHT - 90], fill=(0, 40, 110, 240), outline=COLOR_WHITE, width=2)
    draw.text((200, HEIGHT - 120), "CRIOU O PLAYSTATION", font=get_font(24), fill=COLOR_WHITE, anchor="mm")
    # Direita: Yamauchi
    draw.rectangle([WIDTH - 380, HEIGHT - 150, WIDTH - 40, HEIGHT - 90], fill=(150, 15, 25, 240), outline=COLOR_WHITE, width=2)
    draw.text((WIDTH - 210, HEIGHT - 120), "A TRAIÇÃO DE 1991", font=get_font(24), fill=COLOR_GOLD, anchor="mm")
    
    # Tag superior HISTÓRIA REAL
    draw.rectangle([half_w - 120, 30, half_w + 120, 75], fill=(220, 38, 38), outline=COLOR_WHITE, width=2)
    draw.text((half_w, 52), "HISTÓRIA REAL", font=get_font(24), fill=COLOR_WHITE, anchor="mm")
    
    # Tipografia Central de Impacto Brutal
    font_main = get_font(76)
    font_sub = get_font(48)
    draw_text_with_3d_stroke(draw, "A TRAIÇÃO DE 1991", half_w, 240, font_main, COLOR_GOLD, stroke_width=10)
    draw_text_with_3d_stroke(draw, "SONY VS NINTENDO", half_w, 330, font_sub, COLOR_WHITE, stroke_width=8)
    draw_text_with_3d_stroke(draw, "COMO A HUMILHAÇÃO CRIOU O PLAYSTATION", half_w, 400, get_font(32), (56, 189, 248), stroke_width=6)
    
    out = THUMBS_DIR / "thumbnail_ep08_opcao_a_confronto.jpg"
    canvas.save(out, quality=95)
    print(f"✓ Miniatura Opção A salva: {out.name}")
    return out

def gerar_opcao_b():
    """Opção B: Curiosidade Extrema com o Protótipo 'Play Station'."""
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (8, 12, 18))
    
    proto_img = BRUTO_DIR / "nintendo_playstation_prototype.jpg"
    if proto_img.exists():
        im = Image.open(proto_img).convert("RGB")
        im = ImageOps.fit(im, (WIDTH, HEIGHT), centering=(0.5, 0.4))
        # Escurecimento nas bordas
        vignette = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 130))
        im.paste(vignette, (0, 0), vignette)
        canvas.paste(im, (0, 0))
        
    draw = ImageDraw.Draw(canvas)
    
    # Tag superior
    draw.rectangle([WIDTH // 2 - 160, 35, WIDTH // 2 + 160, 80], fill=(0, 55, 145), outline=COLOR_GOLD, width=2)
    draw.text((WIDTH // 2, 57), "O PROTÓTIPO PROIBIDO", font=get_font(24), fill=COLOR_GOLD, anchor="mm")
    
    # Tipografia Gigante
    font_huge = get_font(84)
    font_med = get_font(52)
    draw_text_with_3d_stroke(draw, "O MAIOR ERRO", WIDTH // 2, 220, font_huge, COLOR_GOLD, stroke_width=10)
    draw_text_with_3d_stroke(draw, "DA HISTÓRIA DOS GAMES", WIDTH // 2, 310, font_med, COLOR_WHITE, stroke_width=8)
    
    # Badge inferior
    draw.rectangle([WIDTH // 2 - 280, HEIGHT - 130, WIDTH // 2 + 280, HEIGHT - 65], fill=(220, 38, 38, 240), outline=COLOR_WHITE, width=3)
    draw.text((WIDTH // 2, HEIGHT - 97), "O CONSOLE QUE A NINTENDO CANCELOU", font=get_font(26), fill=COLOR_WHITE, anchor="mm")
    
    out = THUMBS_DIR / "thumbnail_ep08_opcao_b_prototipo.jpg"
    canvas.save(out, quality=95)
    print(f"✓ Miniatura Opção B salva: {out.name}")
    return out

def gerar_opcao_c():
    """Opção C: O Golpe de $299 na E3 de 1995."""
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (8, 12, 18))
    
    e3_img = BRUTO_DIR / "e3_1995_steve_race.jpg"
    if e3_img.exists():
        im = Image.open(e3_img).convert("RGB")
        im = ImageOps.fit(im, (WIDTH, HEIGHT), centering=(0.5, 0.35))
        dim = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 140))
        im.paste(dim, (0, 0), dim)
        canvas.paste(im, (0, 0))
        
    draw = ImageDraw.Draw(canvas)
    
    # Tipografia central de impacto
    draw_text_with_3d_stroke(draw, "$ 299 DÓLARES", WIDTH // 2, 210, get_font(96), COLOR_GOLD, stroke_width=12)
    draw_text_with_3d_stroke(draw, "O GOLPE DE 3 PALAVRAS", WIDTH // 2, 320, get_font(56), COLOR_WHITE, stroke_width=9)
    draw_text_with_3d_stroke(draw, "QUE DESTRUIU A CONCORRÊNCIA", WIDTH // 2, 390, get_font(36), COLOR_CARMINE, stroke_width=7)
    
    out = THUMBS_DIR / "thumbnail_ep08_opcao_c_golpe299.jpg"
    canvas.save(out, quality=95)
    print(f"✓ Miniatura Opção C salva: {out.name}")
    return out

def main():
    print("=======================================================")
    print("🎨 GERANDO MINIATURAS DE ALTO CTR · EPISÓDIO 08")
    print("=======================================================")
    opt_a = gerar_opcao_a()
    gerar_opcao_b()
    gerar_opcao_c()
    
    # Promove Opção A como miniatura padrão oficial
    official_thumb = BASE_DIR / "thumbnail_ep08_youtube.jpg"
    im_a = Image.open(opt_a)
    im_a.save(official_thumb, quality=95)
    print(f"✓ Miniatura Oficial definida: {official_thumb.name}")

if __name__ == "__main__":
    main()
