import math
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw, ImageFont
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
ACERVO_DIR = BASE_DIR / "producao" / "ep04" / "acervo_bruto"
OUT_THUMB = BASE_DIR / "thumbnail_ep04_youtube.jpg"

WIDTH = 1920
HEIGHT = 1080

COLOR_GOLD = (255, 234, 0)      # Hi-Vis Yellow #FFEA00
COLOR_RED = (239, 68, 68)       # Bright Fire Red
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

def draw_3d_text(draw, pos, text, font, fill_color, shadow_color=(0, 0, 0), shadow_depth=8):
    x, y = pos
    # Sombra 3D profunda
    for d in range(shadow_depth, 0, -1):
        draw.text((x + d, y + d), text, font=font, fill=shadow_color, anchor="mm")
    # Contorno grosso preto ao redor do texto principal
    for ox in range(-3, 4):
        for oy in range(-3, 4):
            if ox != 0 or oy != 0:
                draw.text((x + ox, y + oy), text, font=font, fill=(0, 0, 0), anchor="mm")
    # Texto frontal
    draw.text((x, y), text, font=font, fill=fill_color, anchor="mm")

def main():
    print("🎨 Gerando miniatura oficial de confronto para Ep 04 (Netflix vs. Blockbuster)...")
    
    # Imagens base
    hastings_path = ACERVO_DIR / "reed_hastings.jpg"
    antioco_path = ACERVO_DIR / "john_antioco.jpg"
    
    im_hastings = Image.open(hastings_path).convert("RGB")
    im_antioco = Image.open(antioco_path).convert("RGB")
    
    # Metade Esquerda: Reed Hastings (Netflix - Iluminação Vermelho Netflix / Frio)
    half_w = WIDTH // 2
    
    # Scale Hastings
    h_h = HEIGHT
    h_w = int(im_hastings.width * (h_h / im_hastings.height))
    if h_w < half_w:
        h_w = half_w
        h_h = int(im_hastings.height * (h_w / im_hastings.width))
    fit_h = im_hastings.resize((h_w, h_h), Image.Resampling.LANCZOS)
    left_crop = fit_h.crop(((h_w - half_w)//2, 0, (h_w - half_w)//2 + half_w, HEIGHT))
    # Efeito dramático Netflix Red Tint
    enh_h = ImageEnhance.Contrast(left_crop).enhance(1.25)
    
    # Metade Direita: John Antioco (Blockbuster - Iluminação Ouro / Amarelo Blockbuster)
    a_h = HEIGHT
    a_w = int(im_antioco.width * (a_h / im_antioco.height))
    if a_w < half_w:
        a_w = half_w
        a_h = int(im_antioco.height * (a_w / im_antioco.width))
    fit_a = im_antioco.resize((a_w, a_h), Image.Resampling.LANCZOS)
    right_crop = fit_a.crop(((a_w - half_w)//2, 0, (a_w - half_w)//2 + half_w, HEIGHT))
    enh_a = ImageEnhance.Contrast(right_crop).enhance(1.20)
    
    canvas = Image.new("RGB", (WIDTH, HEIGHT))
    canvas.paste(enh_h, (0, 0))
    canvas.paste(enh_a, (half_w, 0))
    
    # Vignette escurecida nas bordas e gradiente para leitura de texto
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_over = ImageDraw.Draw(overlay)
    
    # Sombra inferior e central para o título
    for y in range(HEIGHT // 2, HEIGHT):
        alpha = int(220 * ((y - HEIGHT // 2) / (HEIGHT // 2.0))**1.4)
        d_over.line([(0, y), (WIDTH, y)], fill=(8, 12, 18, alpha))
        
    canvas.paste(overlay, (0, 0), overlay)
    draw = ImageDraw.Draw(canvas)
    
    # Linha divisória de choque central (Vermelho de um lado, Amarelo do outro)
    for offset in range(-8, 9):
        alpha_val = int(200 * (1.0 - abs(offset) / 8.0))
        color_line = (239, 68, 68) if offset < 0 else (255, 234, 0)
        draw.line([(half_w + offset, 0), (half_w + offset, HEIGHT)], fill=color_line, width=1)
    draw.line([(half_w, 0), (half_w, HEIGHT)], fill=COLOR_WHITE, width=4)
    
    # Badges nos rodapés
    # Lado A: REED HASTINGS · NETFLIX
    f_badge = get_font(26, bold=True)
    draw.rounded_rectangle([30, HEIGHT - 90, 480, HEIGHT - 30], radius=8, fill=(18, 24, 38, 240), outline=COLOR_RED, width=3)
    draw.text((255, HEIGHT - 60), "CRIOU O STREAMING", fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    # Lado B: JOHN ANTIOCO · BLOCKBUSTER
    draw.rounded_rectangle([WIDTH - 480, HEIGHT - 90, WIDTH - 30, HEIGHT - 30], radius=8, fill=(18, 24, 38, 240), outline=COLOR_GOLD, width=3)
    draw.text((WIDTH - 255, HEIGHT - 60), "FALIU COM 1 BILHÃO", fill=COLOR_GOLD, font=f_badge, anchor="mm")
    
    # Tag superior HISTÓRIA REAL
    f_tag = get_font(22, bold=True)
    draw.rounded_rectangle([half_w - 140, 25, half_w + 140, 75], radius=6, fill=(10, 14, 22, 245), outline=COLOR_GOLD, width=2)
    draw.text((half_w, 50), "HISTÓRIA REAL", fill=COLOR_GOLD, font=f_tag, anchor="mm")
    
    # Tipografia Central de Impacto Brutal:
    # Linha 1: VISÃO (Branco) + VS (Amarelo Hi-Vis 3D) + SOBERBA (Vermelho Fogo 3D)
    f_main = get_font(105, bold=True)
    y_main = 730
    
    # "VISÃO" (Lado Netflix / Reed Hastings)
    draw_3d_text(draw, (half_w - 360, y_main), "VISÃO", f_main, COLOR_WHITE, shadow_depth=9)
    # "VS"
    f_vs = get_font(95, bold=True)
    draw_3d_text(draw, (half_w, y_main), "VS", f_vs, COLOR_GOLD, shadow_depth=9)
    # "SOBERBA" (Lado Blockbuster / John Antioco)
    draw_3d_text(draw, (half_w + 360, y_main), "SOBERBA", f_main, COLOR_RED, shadow_depth=9)
    
    # Linha 2 de Apoio: A RECUSA DE 50 MILHÕES QUE MATOU A BLOCKBUSTER
    f_sub = get_font(38, bold=True)
    draw_3d_text(draw, (half_w, 835), "A RECUSA DE 50 MILHÕES QUE MATOU A BLOCKBUSTER", f_sub, COLOR_GOLD, shadow_depth=6)
    
    # Moldura de cantoneiras táticas douradas nas bordas externas
    draw.rectangle([0, 0, WIDTH - 1, HEIGHT - 1], outline=COLOR_GOLD, width=4)
    
    canvas.save(OUT_THUMB, "JPEG", quality=95)
    print(f"✓ Miniatura oficial gerada com sucesso: {OUT_THUMB} ({OUT_THUMB.stat().st_size / 1024:.1f} KB)")

if __name__ == "__main__":
    main()
