"""
Gerador de Miniaturas de Alto CTR (Mobile First) · Episódio 07: EA vs. Take-Two
Códice Corporativo
Gera 3 opções de miniatura de duelo arquetípico 50/50 otimizadas para feed de celular.
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep07"
THUMBS_DIR = EP_DIR / "thumbnails"
BRUTO_DIR = EP_DIR / "acervo_bruto"

THUMBS_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1280
HEIGHT = 720

COLOR_GOLD = (255, 234, 0)      # #FFEA00 Hi-Vis Yellow
COLOR_CARMINE = (220, 38, 38)   # Bright Red
COLOR_WHITE = (255, 255, 255)
COLOR_BLACK = (0, 0, 0)
COLOR_BLUE = (14, 165, 233)     # Cyan/Tech Blue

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
    # Efeito 3D de relevo e sombra forte
    for ox in range(-stroke_width, stroke_width + 1):
        for oy in range(-stroke_width, stroke_width + 1):
            if ox * ox + oy * oy <= stroke_width * stroke_width:
                draw.text((x + ox, y + oy + 4), text, font=font, fill=stroke_color, anchor=anchor)
    # Texto principal
    draw.text((x, y), text, font=font, fill=fill_color, anchor=anchor)

def create_base_duel_canvas(left_img_path, right_img_path):
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (6, 10, 16))
    half_w = WIDTH // 2
    
    # Lado A (Esquerda: Zelnick / Criador)
    if Path(left_img_path).exists():
        im_l = Image.open(left_img_path).convert("RGB")
        im_l = ImageOps.fit(im_l, (half_w, HEIGHT), centering=(0.5, 0.2))
        # Filtro frio azulado
        blue_overlay = Image.new("RGBA", (half_w, HEIGHT), (10, 40, 80, 80))
        im_l.paste(blue_overlay, (0, 0), blue_overlay)
        canvas.paste(im_l, (0, 0))
        
    # Lado B (Direita: Riccitiello / Predador EA)
    if Path(right_img_path).exists():
        im_r = Image.open(right_img_path).convert("RGB")
        im_r = ImageOps.fit(im_r, (half_w, HEIGHT), centering=(0.5, 0.25))
        # Filtro dramático vermelho carmim
        red_overlay = Image.new("RGBA", (half_w, HEIGHT), (140, 15, 15, 90))
        im_r.paste(red_overlay, (0, 0), red_overlay)
        canvas.paste(im_r, (half_w, 0))
        
    draw = ImageDraw.Draw(canvas)
    
    # Linha divisória de choque no centro
    draw.line([(half_w - 3, 0), (half_w - 3, HEIGHT)], fill=COLOR_CARMINE, width=4)
    draw.line([(half_w + 2, 0), (half_w + 2, HEIGHT)], fill=COLOR_GOLD, width=4)
    
    # Efeito de choque / faíscas luminosas no centro
    cy = HEIGHT // 2
    draw.ellipse([half_w - 25, cy - 90, half_w + 25, cy + 90], fill=(255, 255, 255, 210))
    draw.ellipse([half_w - 12, cy - 45, half_w + 12, cy + 45], fill=(255, 234, 0, 255))
    
    # Tag Superior: HISTÓRIA REAL
    tag_w, tag_h = 240, 38
    tx = (WIDTH - tag_w) // 2
    draw.rounded_rectangle([tx, 22, tx + tag_w, 22 + tag_h], radius=6, fill=(10, 14, 22, 240), outline=COLOR_GOLD, width=2)
    draw.text((WIDTH // 2, 40), "HISTÓRIA REAL", font=get_font(20), fill=COLOR_GOLD, anchor="mm")
    
    return canvas

def generate_thumb_option_1():
    """Opção 1: GÊNIO VS PREDADOR (A RECUSA DE 2 BILHÕES)"""
    canvas = create_base_duel_canvas(
        BRUTO_DIR / "strauss_zelnick_portrait.jpg",
        BRUTO_DIR / "john_riccitiello_portrait.jpg"
    )
    draw = ImageDraw.Draw(canvas)
    
    # Badges dos Personagens nos rodapés
    # Esquerda: Zelnick
    draw.rounded_rectangle([30, HEIGHT - 120, 520, HEIGHT - 55], radius=8, fill=(10, 14, 22, 240), outline=COLOR_BLUE, width=3)
    draw.text((275, HEIGHT - 88), "STRAUSS ZELNICK · TAKE-TWO", font=get_font(22), fill=COLOR_WHITE, anchor="mm")
    
    # Direita: Riccitiello
    draw.rounded_rectangle([WIDTH - 520, HEIGHT - 120, WIDTH - 30, HEIGHT - 55], radius=8, fill=(10, 14, 22, 240), outline=COLOR_CARMINE, width=3)
    draw.text((WIDTH - 275, HEIGHT - 88), "JOHN RICCITIELLO · EA", font=get_font(22), fill=COLOR_WHITE, anchor="mm")
    
    # Tipografia Central de Impacto Brutal
    # Linha 1: GÊNIO (Branco) + VS (Amarelo 3D) + PREDADOR (Vermelho Fogo)
    f_huge = get_font(72)
    f_vs = get_font(84)
    
    draw_text_with_3d_stroke(draw, "GÊNIO", WIDTH // 2 - 210, 320, f_huge, COLOR_WHITE, stroke_width=9)
    draw_text_with_3d_stroke(draw, "VS", WIDTH // 2, 320, f_vs, COLOR_GOLD, stroke_width=11)
    draw_text_with_3d_stroke(draw, "PREDADOR", WIDTH // 2 + 230, 320, f_huge, COLOR_CARMINE, stroke_width=9)
    
    # Linha 2: A RECUSA DE US$ 2 BILHÕES
    f_sub = get_font(52)
    draw_text_with_3d_stroke(draw, "A RECUSA DE US$ 2 BILHÕES", WIDTH // 2, 420, f_sub, COLOR_GOLD, stroke_width=8)
    
    # Salva oficial
    out_1 = THUMBS_DIR / "thumb_opcao1_genio_vs_predador.jpg"
    out_yt = BASE_DIR / "thumbnail_ep07_youtube.jpg"
    canvas.save(out_1, "JPEG", quality=95)
    canvas.save(out_yt, "JPEG", quality=95)
    print(f"✓ Thumbnail Opção 1: {out_1.name} e {out_yt.name}")

def generate_thumb_option_2():
    """Opção 2: HUMILHOU A EA (DONO DO GTA)"""
    canvas = create_base_duel_canvas(
        BRUTO_DIR / "strauss_zelnick_portrait.jpg",
        BRUTO_DIR / "ea_redwood_city.jpg"
    )
    draw = ImageDraw.Draw(canvas)
    
    # Badges
    draw.rounded_rectangle([30, HEIGHT - 120, 520, HEIGHT - 55], radius=8, fill=(10, 14, 22, 240), outline=COLOR_GOLD, width=3)
    draw.text((275, HEIGHT - 88), "TAKE-TWO · DONA DO GTA", font=get_font(22), fill=COLOR_GOLD, anchor="mm")
    
    draw.rounded_rectangle([WIDTH - 520, HEIGHT - 120, WIDTH - 30, HEIGHT - 55], radius=8, fill=(10, 14, 22, 240), outline=COLOR_CARMINE, width=3)
    draw.text((WIDTH - 275, HEIGHT - 88), "ELECTRONIC ARTS · DERROTADA", font=get_font(22), fill=COLOR_WHITE, anchor="mm")
    
    # Tipografia
    f_line1 = get_font(76)
    f_line2 = get_font(56)
    
    draw_text_with_3d_stroke(draw, "HUMILHOU A EA!", WIDTH // 2, 330, f_line1, COLOR_GOLD, stroke_width=10)
    draw_text_with_3d_stroke(draw, "COMO SALVARAM O GTA", WIDTH // 2, 425, f_line2, COLOR_WHITE, stroke_width=8)
    
    out_2 = THUMBS_DIR / "thumb_opcao2_humilhou_a_ea.jpg"
    canvas.save(out_2, "JPEG", quality=95)
    print(f"✓ Thumbnail Opção 2: {out_2.name}")

def generate_thumb_option_3():
    """Opção 3: NUNCA VENDA! (VALIA US$ 2B · HOJE VALE US$ 30B)"""
    canvas = create_base_duel_canvas(
        BRUTO_DIR / "strauss_zelnick_portrait.jpg",
        BRUTO_DIR / "john_riccitiello_stage.jpg"
    )
    draw = ImageDraw.Draw(canvas)
    
    draw.rounded_rectangle([30, HEIGHT - 120, 520, HEIGHT - 55], radius=8, fill=(10, 14, 22, 240), outline=COLOR_GOLD, width=3)
    draw.text((275, HEIGHT - 88), "HOJE VALE US$ 30 BILHÕES", font=get_font(22), fill=COLOR_GOLD, anchor="mm")
    
    draw.rounded_rectangle([WIDTH - 520, HEIGHT - 120, WIDTH - 30, HEIGHT - 55], radius=8, fill=(10, 14, 22, 240), outline=COLOR_CARMINE, width=3)
    draw.text((WIDTH - 275, HEIGHT - 88), "OFERECEU US$ 2 BILHÕES", font=get_font(22), fill=COLOR_CARMINE, anchor="mm")
    
    f_line1 = get_font(84)
    f_line2 = get_font(48)
    
    draw_text_with_3d_stroke(draw, "NUNCA VENDA!", WIDTH // 2, 330, f_line1, COLOR_CARMINE, stroke_width=10)
    draw_text_with_3d_stroke(draw, "A MAIOR RECUSA DA HISTÓRIA", WIDTH // 2, 425, f_line2, COLOR_GOLD, stroke_width=8)
    
    out_3 = THUMBS_DIR / "thumb_opcao3_nunca_venda.jpg"
    canvas.save(out_3, "JPEG", quality=95)
    print(f"✓ Thumbnail Opção 3: {out_3.name}")

if __name__ == "__main__":
    print("🎨 Gerando miniaturas oficiais de alto CTR para o Episódio 07...")
    generate_thumb_option_1()
    generate_thumb_option_2()
    generate_thumb_option_3()
    print("🎉 Todas as 3 opções de miniatura foram criadas!")
