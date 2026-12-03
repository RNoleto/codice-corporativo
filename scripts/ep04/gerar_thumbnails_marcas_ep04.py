import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE_DIR = Path(__file__).resolve().parent.parent.parent
ACERVO_DIR = BASE_DIR / "producao" / "ep04" / "acervo_bruto"
OUT_DIR = BASE_DIR / "producao" / "ep04" / "thumbnails"
OUT_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1920
HEIGHT = 1080

COLOR_GOLD = (255, 234, 0)      # Hi-Vis Yellow #FFEA00
COLOR_RED = (239, 68, 68)       # Bright Fire Red
COLOR_NETFLIX_RED = (229, 9, 20)
COLOR_WHITE = (255, 255, 255)
COLOR_DARK = (10, 14, 22)
COLOR_BLUE = (0, 20, 137)       # Blockbuster Blue
COLOR_GREEN = (34, 197, 94)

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

def build_base_canvas():
    """Cria a base polarizada 50/50: Netflix (Esquerda) vs Blockbuster (Direita)."""
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (10, 14, 22))
    half_w = WIDTH // 2
    
    # 1. Lado Netflix (Esquerda: 0 a 960)
    # Fundo: envelope vermelho escuro texturizado + atmosfera vermelha
    net_bg = None
    env_path = ACERVO_DIR / "netflix_envelope.jpg"
    if env_path.exists():
        im_env = Image.open(env_path).convert("RGB")
        w_fit = half_w
        h_fit = int(im_env.height * (w_fit / im_env.width))
        if h_fit < HEIGHT:
            h_fit = HEIGHT
            w_fit = int(im_env.width * (h_fit / im_env.height))
        im_env = im_env.resize((w_fit, h_fit), Image.Resampling.LANCZOS)
        net_bg = im_env.crop(((w_fit - half_w)//2, (h_fit - HEIGHT)//2, (w_fit - half_w)//2 + half_w, (h_fit - HEIGHT)//2 + HEIGHT))
        net_bg = ImageEnhance.Color(net_bg).enhance(1.4)
        net_bg = ImageEnhance.Brightness(net_bg).enhance(0.40)
        net_bg = net_bg.filter(ImageFilter.GaussianBlur(3))
    else:
        net_bg = Image.new("RGB", (half_w, HEIGHT), (20, 5, 8))
        
    canvas.paste(net_bg, (0, 0))
    
    # Overlay vermelho dramático Netflix com vinheta
    over_net = Image.new("RGBA", (half_w, HEIGHT), (0, 0, 0, 0))
    d_net = ImageDraw.Draw(over_net)
    for x in range(half_w):
        d_net.line([(x, 0), (x, HEIGHT)], fill=(180, 10, 25, 60))
    for y in range(HEIGHT):
        fade_top_bot = abs(y - HEIGHT/2) / (HEIGHT/2)
        alpha_v = int(160 * (fade_top_bot**1.5))
        d_net.line([(0, y), (half_w, y)], fill=(5, 5, 10, alpha_v))
    canvas.paste(over_net, (0, 0), over_net)

    # 2. Lado Blockbuster (Direita: 960 a 1920)
    # Fundo: interior de prateleiras da Blockbuster / azul escuro profundo
    bb_bg = None
    store_path = ACERVO_DIR / "blockbuster_store_interior_aisles.jpg"
    if not store_path.exists():
        store_path = ACERVO_DIR / "blockbuster_store_2009.jpg"
    if store_path.exists():
        im_store = Image.open(store_path).convert("RGB")
        w_fit = half_w
        h_fit = int(im_store.height * (w_fit / im_store.width))
        if h_fit < HEIGHT:
            h_fit = HEIGHT
            w_fit = int(im_store.width * (h_fit / im_store.height))
        im_store = im_store.resize((w_fit, h_fit), Image.Resampling.LANCZOS)
        bb_bg = im_store.crop(((w_fit - half_w)//2, (h_fit - HEIGHT)//2, (w_fit - half_w)//2 + half_w, (h_fit - HEIGHT)//2 + HEIGHT))
        bb_bg = ImageEnhance.Color(bb_bg).enhance(1.3)
        bb_bg = ImageEnhance.Brightness(bb_bg).enhance(0.40)
        bb_bg = bb_bg.filter(ImageFilter.GaussianBlur(3))
    else:
        bb_bg = Image.new("RGB", (half_w, HEIGHT), (5, 15, 45))
        
    canvas.paste(bb_bg, (half_w, 0))
    
    # Overlay azul e amarelo dramático Blockbuster
    over_bb = Image.new("RGBA", (half_w, HEIGHT), (0, 0, 0, 0))
    d_bb = ImageDraw.Draw(over_bb)
    for x in range(half_w):
        d_bb.line([(x, 0), (x, HEIGHT)], fill=(0, 20, 110, 75))
    for y in range(HEIGHT):
        fade_top_bot = abs(y - HEIGHT/2) / (HEIGHT/2)
        alpha_v = int(160 * (fade_top_bot**1.5))
        d_bb.line([(0, y), (half_w, y)], fill=(5, 5, 10, alpha_v))
    canvas.paste(over_bb, (half_w, 0), over_bb)
    
    # Sombra geral no terço inferior para leitura do texto
    shadow_bottom = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_sb = ImageDraw.Draw(shadow_bottom)
    for y in range(HEIGHT // 2 - 50, HEIGHT):
        prog = (y - (HEIGHT // 2 - 50)) / (HEIGHT - (HEIGHT // 2 - 50))
        alpha = int(240 * (prog ** 1.3))
        d_sb.line([(0, y), (WIDTH, y)], fill=(6, 8, 14, alpha))
    canvas.paste(shadow_bottom, (0, 0), shadow_bottom)
    
    # Linha divisória de choque central
    draw = ImageDraw.Draw(canvas)
    for offset in range(-10, 11):
        color = COLOR_RED if offset < 0 else COLOR_GOLD
        alpha = int(220 * (1.0 - abs(offset) / 10.0))
        draw.line([(half_w + offset, 0), (half_w + offset, HEIGHT)], fill=color, width=1)
    draw.line([(half_w, 0), (half_w, HEIGHT)], fill=COLOR_WHITE, width=4)
    
    # Tag superior HISTÓRIA REAL
    f_tag = get_font(22, bold=True)
    draw.rounded_rectangle([half_w - 140, 25, half_w + 140, 75], radius=6, fill=(10, 14, 22, 245), outline=COLOR_GOLD, width=2)
    draw.text((half_w, 50), "HISTÓRIA REAL", fill=COLOR_GOLD, font=f_tag, anchor="mm")
    
    # Moldura dourada externa
    draw.rectangle([0, 0, WIDTH - 1, HEIGHT - 1], outline=COLOR_GOLD, width=4)
    
    return canvas

def place_logos(canvas, y_logo_center=340):
    half_w = WIDTH // 2
    logo_net_path = ACERVO_DIR / "logo_netflix.png"
    logo_bb_path = ACERVO_DIR / "logo_blockbuster.png"
    
    # 1. Logo Netflix
    im_net = Image.open(logo_net_path).convert("RGBA")
    target_net_w = 660
    target_net_h = int(im_net.height * (target_net_w / im_net.width))
    im_net_res = im_net.resize((target_net_w, target_net_h), Image.Resampling.LANCZOS)
    
    glow_net = Image.new("RGBA", (target_net_w + 60, target_net_h + 60), (0, 0, 0, 0))
    glow_net.paste(im_net_res, (30, 30))
    glow_r = glow_net.filter(ImageFilter.GaussianBlur(12))
    
    net_x = (half_w - target_net_w) // 2
    net_y = y_logo_center - target_net_h // 2
    
    canvas.paste(glow_r, (net_x - 30, net_y - 30), glow_r)
    canvas.paste(im_net_res, (net_x, net_y), im_net_res)
    
    # 2. Logo Blockbuster
    im_bb = Image.open(logo_bb_path).convert("RGBA")
    target_bb_w = 680
    target_bb_h = int(im_bb.height * (target_bb_w / im_bb.width))
    im_bb_res = im_bb.resize((target_bb_w, target_bb_h), Image.Resampling.LANCZOS)
    
    glow_bb = Image.new("RGBA", (target_bb_w + 60, target_bb_h + 60), (0, 0, 0, 0))
    glow_bb.paste(im_bb_res, (30, 30))
    glow_b = glow_bb.filter(ImageFilter.GaussianBlur(12))
    
    bb_x = half_w + (half_w - target_bb_w) // 2
    bb_y = y_logo_center - target_bb_h // 2
    
    canvas.paste(glow_b, (bb_x - 30, bb_y - 30), glow_b)
    canvas.paste(im_bb_res, (bb_x, bb_y), im_bb_res)

def add_badges(canvas, badge_left="HOJE: US$ 300 BILHÕES", badge_right="FALIU COM US$ 1 BILHÃO"):
    draw = ImageDraw.Draw(canvas)
    f_badge = get_font(27, bold=True)
    
    # Badge Lado A (Netflix)
    draw.rounded_rectangle([45, HEIGHT - 95, 45 + 470, HEIGHT - 35], radius=8, fill=(18, 22, 34, 245), outline=COLOR_RED, width=3)
    draw.text((45 + 235, HEIGHT - 65), badge_left, fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    # Badge Lado B (Blockbuster)
    draw.rounded_rectangle([WIDTH - 45 - 470, HEIGHT - 95, WIDTH - 45, HEIGHT - 35], radius=8, fill=(18, 22, 34, 245), outline=COLOR_GOLD, width=3)
    draw.text((WIDTH - 45 - 235, HEIGHT - 65), badge_right, fill=COLOR_GOLD, font=f_badge, anchor="mm")

def generate_option_1():
    """Opção 1: 'A RECUSA DE 50 MILHÕES' + 'QUE DESTRUIU A BLOCKBUSTER'."""
    canvas = build_base_canvas()
    place_logos(canvas, y_logo_center=340)
    add_badges(canvas, "HOJE: US$ 300 BILHÕES", "FALIU COM US$ 1 BILHÃO")
    draw = ImageDraw.Draw(canvas)
    
    f_main = get_font(95, bold=True)
    f_sub = get_font(44, bold=True)
    
    draw_3d_text(draw, (WIDTH // 2, 695), "A RECUSA DE 50 MILHÕES", f_main, COLOR_GOLD, shadow_depth=9, stroke_width=5)
    draw_3d_text(draw, (WIDTH // 2, 800), "QUE DESTRUIU A BLOCKBUSTER", f_sub, COLOR_WHITE, shadow_depth=7, stroke_width=4)
    
    out_p = OUT_DIR / "thumb_marcas_opcao1_a_recusa_de_50_milhoes.jpg"
    canvas.save(out_p, "JPEG", quality=95)
    print("✓ Opção 1 gerada:", out_p.name)
    return out_p

def generate_option_2():
    """Opção 2: 'NETFLIX VS BLOCKBUSTER' + 'A RECUSA DE 50 MILHÕES'."""
    canvas = build_base_canvas()
    place_logos(canvas, y_logo_center=340)
    add_badges(canvas, "CRIOU O STREAMING", "9.000 LOJAS FECHADAS")
    draw = ImageDraw.Draw(canvas)
    
    f_main = get_font(96, bold=True)
    f_sub = get_font(40, bold=True)
    half_w = WIDTH // 2
    
    draw_3d_text(draw, (half_w - 430, 695), "NETFLIX", f_main, COLOR_WHITE, shadow_depth=9, stroke_width=5)
    draw_3d_text(draw, (half_w, 695), "VS", get_font(88, bold=True), COLOR_GOLD, shadow_depth=9, stroke_width=5)
    draw_3d_text(draw, (half_w + 430, 695), "BLOCKBUSTER", f_main, COLOR_GOLD, shadow_depth=9, stroke_width=5)
    
    draw_3d_text(draw, (half_w, 800), "A RECUSA DE 50 MILHÕES QUE MATOU O GIGANTE", f_sub, COLOR_WHITE, shadow_depth=7, stroke_width=4)
    
    out_p = OUT_DIR / "thumb_marcas_opcao2_netflix_vs_blockbuster.jpg"
    canvas.save(out_p, "JPEG", quality=95)
    print("✓ Opção 2 gerada:", out_p.name)
    return out_p

def generate_option_3():
    """Opção 3: '300 BILHÕES VS FALÊNCIA' + 'A MAIOR BURRICE DA HISTÓRIA'."""
    canvas = build_base_canvas()
    place_logos(canvas, y_logo_center=340)
    add_badges(canvas, "VALOR: US$ 300 BI", "DÍVIDA: US$ 1 BILHÃO")
    draw = ImageDraw.Draw(canvas)
    
    f_main = get_font(88, bold=True)
    f_sub = get_font(42, bold=True)
    half_w = WIDTH // 2
    
    draw_3d_text(draw, (half_w - 380, 695), "300 BILHÕES", f_main, COLOR_WHITE, shadow_depth=9, stroke_width=5)
    draw_3d_text(draw, (half_w, 695), "VS", get_font(84, bold=True), COLOR_GOLD, shadow_depth=9, stroke_width=5)
    draw_3d_text(draw, (half_w + 380, 695), "FALÊNCIA", f_main, COLOR_RED, shadow_depth=9, stroke_width=5)
    
    draw_3d_text(draw, (half_w, 800), "A MAIOR BURRICE DA HISTÓRIA DOS NEGÓCIOS", f_sub, COLOR_GOLD, shadow_depth=7, stroke_width=4)
    
    out_p = OUT_DIR / "thumb_marcas_opcao3_300_bilhoes_vs_falencia.jpg"
    canvas.save(out_p, "JPEG", quality=95)
    print("✓ Opção 3 gerada:", out_p.name)
    return out_p

def generate_option_4():
    """Opção 4: 'RECUSOU A NETFLIX' + 'E PERDEU TUDO'."""
    canvas = build_base_canvas()
    place_logos(canvas, y_logo_center=340)
    add_badges(canvas, "STREAMING GLOBAL", "1 ÚNICA LOJA RESTANTE")
    draw = ImageDraw.Draw(canvas)
    
    f_main = get_font(95, bold=True)
    f_sub = get_font(44, bold=True)
    half_w = WIDTH // 2
    
    draw_3d_text(draw, (half_w, 695), "RECUSOU A NETFLIX", f_main, COLOR_WHITE, shadow_depth=9, stroke_width=5)
    draw_3d_text(draw, (half_w, 800), "...E PERDEU TUDO: A HISTÓRIA REAL", f_sub, COLOR_GOLD, shadow_depth=7, stroke_width=4)
    
    out_p = OUT_DIR / "thumb_marcas_opcao4_recusou_a_netflix.jpg"
    canvas.save(out_p, "JPEG", quality=95)
    print("✓ Opção 4 gerada:", out_p.name)
    return out_p

def main():
    print("🚀 Gerando 4 variações de miniaturas com as MARCAS OFICIAIS (Netflix vs Blockbuster)...")
    p1 = generate_option_1()
    p2 = generate_option_2()
    p3 = generate_option_3()
    p4 = generate_option_4()
    
    # Copiar a Opção 1 como padrão oficial de YouTube
    default_thumb = BASE_DIR / "thumbnail_ep04_youtube.jpg"
    import shutil
    shutil.copy2(p1, default_thumb)
    print(f"✓ Atualizado default oficial: {default_thumb}")

if __name__ == "__main__":
    main()
