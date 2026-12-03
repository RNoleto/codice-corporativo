"""
Compositor de Thumbnails de Alto CTR · YouTube · Códice Corporativo
Episódio 03: A Queda da Theranos: A Farsa de 9 Bilhões de Elizabeth Holmes
Gera variações cinematográficas otimizadas para o feed mobile com tipografia 3D e contraste agressivo.
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep03"
BRAIN_DIR = Path(r"C:\Users\ramon\.gemini\antigravity-cli\brain\49eadb30-05f3-4f2d-8c1c-f666b869a302")
ACERVO_DIR = EP_DIR / "acervo_bruto"

WIDTH = 1920
HEIGHT = 1080

COLOR_CARMINE = (220, 38, 38)
COLOR_GOLD = (234, 179, 8)
COLOR_YELLOW = (255, 234, 0) # #FFEA00 Hi-Vis CTR
COLOR_WHITE = (255, 255, 255)
COLOR_DARK = (6, 8, 12)

def get_font(size, bold=True):
    font_paths = [
        r"C:\Windows\Fonts\impact.ttf",
        r"C:\Windows\Fonts\arialbd.ttf",
        r"C:\Windows\Fonts\segoeuib.ttf",
    ]
    for p in font_paths:
        p_obj = Path(p)
        if p_obj.exists():
            try:
                return ImageFont.truetype(str(p_obj), size)
            except Exception:
                pass
    return ImageFont.load_default()

def draw_corner_brackets(draw, x0, y0, x1, y1, arm_len=90, thickness=6, color=COLOR_GOLD):
    draw.line([x0, y0, x0 + arm_len, y0], fill=color, width=thickness)
    draw.line([x0, y0, x0, y0 + arm_len], fill=color, width=thickness)
    draw.line([x1, y0, x1 - arm_len, y0], fill=color, width=thickness)
    draw.line([x1, y0, x1, y0 + arm_len], fill=color, width=thickness)
    draw.line([x0, y1, x0 + arm_len, y1], fill=color, width=thickness)
    draw.line([x0, y1 - arm_len, x0, y1], fill=color, width=thickness)
    draw.line([x1, y1, x1 - arm_len, y1], fill=color, width=thickness)
    draw.line([x1, y1 - arm_len, x1, y1], fill=color, width=thickness)

def fit_to_canvas(im, target_w, target_h):
    ratio = max(target_w / im.width, target_h / im.height)
    new_w, new_h = int(im.width * ratio), int(im.height * ratio)
    resized = im.resize((new_w, new_h), Image.Resampling.LANCZOS)
    left = (new_w - target_w) // 2
    top = (new_h - target_h) // 2
    return resized.crop((left, top, left + target_w, top + target_h))

def compose_thumb(bg_img_path, line1, line2, tag_brand="THERANOS", tag_value="US$ 9 BILHÕES", out_path=None):
    im = Image.open(bg_img_path).convert("RGB")
    
    # 1. Background tratado
    bg = fit_to_canvas(im, WIDTH, HEIGHT)
    bg_blur = bg.filter(ImageFilter.GaussianBlur(16))
    bg_dark = ImageEnhance.Brightness(bg_blur).enhance(0.35)
    
    # 2. Retrato nítido em primeiro plano (metade direita / centro)
    fg_h = 1080
    fg_w = int(im.width * (fg_h / im.height))
    fg = im.resize((fg_w, fg_h), Image.Resampling.LANCZOS)
    # Aumentar nitidez e contraste de Elizabeth Holmes
    fg = ImageEnhance.Contrast(fg).enhance(1.22)
    fg = ImageEnhance.Sharpness(fg).enhance(1.30)
    
    canvas = bg_dark.convert("RGBA")
    # Posicionar retrato na direita com respiro
    fg_x = WIDTH - fg_w + 120
    canvas.paste(fg.convert("RGBA"), (fg_x, 0))
    
    # 3. Gradiente escuro agressivo da esquerda para a direita para leitura de texto 100% limpa
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_over = ImageDraw.Draw(overlay)
    for x in range(WIDTH):
        if x < 1250:
            alpha = int(245 * (1.0 - (x / 1250.0)**1.7))
            d_over.line([(x, 0), (x, HEIGHT)], fill=(5, 7, 10, alpha))
            
    # Linha divisória de choque tático carmim/ouro
    cx = 1100
    for offset in range(-25, 26):
        a = int(140 * (1.0 - abs(offset) / 25.0))
        d_over.line([(cx + offset, 0), (cx + offset, HEIGHT)], fill=(*COLOR_CARMINE, a))
    d_over.line([(cx, 0), (cx, HEIGHT)], fill=(255, 255, 255, 220), width=3)
    
    # Vinheta superior e inferior
    for y in range(HEIGHT):
        if y < 140:
            a = int(210 * (1.0 - y / 140.0)**1.3)
            d_over.line([(0, y), (WIDTH, y)], fill=(4, 6, 9, a))
        elif y > HEIGHT - 180:
            a = int(230 * ((y - (HEIGHT - 180)) / 180.0)**1.3)
            d_over.line([(0, y), (WIDTH, y)], fill=(4, 6, 9, a))
            
    canvas.alpha_composite(overlay)
    draw = ImageDraw.Draw(canvas)
    
    # 4. Badges superiores
    f_badge = get_font(32, bold=True)
    # Badge 1: Marca
    draw.rounded_rectangle([70, 50, 70 + 280, 50 + 64], radius=8, fill=(10, 12, 18, 235), outline=COLOR_CARMINE, width=3)
    draw.text((70 + 140, 50 + 32), tag_brand, fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    # Badge 2: Valor
    draw.rounded_rectangle([390, 50, 390 + 310, 50 + 64], radius=8, fill=(10, 12, 18, 235), outline=COLOR_GOLD, width=3)
    draw.text((390 + 155, 50 + 32), tag_value, fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    # Badge 3: HISTÓRIA REAL (Canto Direito)
    f_top = get_font(26, bold=True)
    draw.rounded_rectangle([WIDTH - 70 - 240, 50, WIDTH - 70, 50 + 64], radius=6, fill=(185, 28, 28, 245), outline=COLOR_WHITE, width=2)
    draw.text((WIDTH - 70 - 120, 50 + 32), "HISTÓRIA REAL", fill=COLOR_WHITE, font=f_top, anchor="mm")
    
    # 5. Tipografia Gigante de Impacto Mobile
    # Linha 1: Amarelo Hi-Vis
    # Linha 2: Branco Puro
    f_huge1 = get_font(132, bold=True)
    f_huge2 = get_font(102, bold=True)
    
    y1 = HEIGHT - 250
    y2 = HEIGHT - 110
    
    # Sombra 3D de 7px preta profunda
    for ox in range(-7, 8):
        for oy in range(-7, 8):
            if ox != 0 or oy != 0:
                draw.text((540 + ox, y1 + oy), line1, fill=(0, 0, 0), font=f_huge1, anchor="mm")
                draw.text((540 + ox, y2 + oy), line2, fill=(0, 0, 0), font=f_huge2, anchor="mm")
                
    draw.text((540, y1), line1, fill=COLOR_YELLOW, font=f_huge1, anchor="mm")
    draw.text((540, y2), line2, fill=COLOR_WHITE, font=f_huge2, anchor="mm")
    
    # Moldura heráldica e cantoneiras douradas
    draw.rectangle([0, 0, WIDTH - 1, HEIGHT - 1], outline=COLOR_CARMINE, width=6)
    draw_corner_brackets(draw, 20, 20, WIDTH - 20, HEIGHT - 20, arm_len=90, thickness=6, color=COLOR_GOLD)
    
    res = canvas.convert("RGB")
    if out_path:
        res.save(out_path, "JPEG", quality=95)
        print(f"✓ Thumbnail salva em: {out_path}")
    return res

def main():
    print("Gerando as 3 opções de Miniatura de Alto CTR para o YouTube...")
    
    # Opção 1: A Maior Fraude do Vale do Silício (com foto real de Elizabeth Holmes)
    real_holmes = ACERVO_DIR / "elizabeth_holmes.jpg"
    out1 = EP_DIR / "thumb_opcao1_maior_fraude.jpg"
    compose_thumb(
        real_holmes,
        line1="A MAIOR FRAUDE",
        line2="DO VALE DO SILÍCIO",
        tag_brand="THERANOS",
        tag_value="US$ 9 BILHÕES",
        out_path=out1
    )
    
    # Opção 2: 9 Bilhões no Lixo (com Elizabeth Holmes segurando o Nanotainer)
    nanotainer_holmes = BRAIN_DIR / "c1_b_ajustado.jpg"
    out2 = EP_DIR / "thumb_opcao2_9_bilhoes_lixo.jpg"
    compose_thumb(
        nanotainer_holmes,
        line1="9 BILHÕES",
        line2="NO LIXO",
        tag_brand="ELIZABETH HOLMES",
        tag_value="FARSA MÉDICA",
        out_path=out2
    )
    
    # Opção 3: A Farsa do Sangue (com Elizabeth Holmes no tribunal)
    court_holmes = BRAIN_DIR / "c5_b_holmes_courtroom_1795196552022.jpg"
    out3 = EP_DIR / "thumb_opcao3_a_farsa_do_sangue.jpg"
    compose_thumb(
        court_holmes,
        line1="A FARSA DO SANGUE",
        line2="CONDENADA A 11 ANOS",
        tag_brand="CASO THERANOS",
        tag_value="JULGAMENTO",
        out_path=out3
    )
    
    # Definir Opção 1 como Oficial Master
    im1 = Image.open(out1)
    im1.save(EP_DIR / "thumbnail_oficial.jpg", "JPEG", quality=95)
    im1.save(BASE_DIR / "thumbnail_ep03_youtube.jpg", "JPEG", quality=95)
    im1.save(BRAIN_DIR / "thumbnail_oficial_ep03.jpg", "JPEG", quality=95)
    
    # Também salvar cópias das outras opções no brain
    Image.open(out2).save(BRAIN_DIR / "thumb_opcao2_9_bilhoes_lixo.jpg", "JPEG", quality=95)
    Image.open(out3).save(BRAIN_DIR / "thumb_opcao3_a_farsa_do_sangue.jpg", "JPEG", quality=95)
    
    print("\n🎉 Miniatura oficial e variações geradas com sucesso!")

if __name__ == "__main__":
    main()
