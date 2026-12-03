from PIL import Image, ImageFilter, ImageEnhance, ImageDraw, ImageFont
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
IMG_DIR = BASE_DIR / "producao" / "ep03" / "imagens"
ACERVO_DIR = BASE_DIR / "producao" / "ep03" / "acervo_bruto"

WIDTH = 1920
HEIGHT = 1080
COLOR_GOLD = (234, 179, 8)
COLOR_CARMINE = (220, 38, 38)
COLOR_WHITE = (255, 255, 255)
COLOR_GRAY = (180, 186, 196)

def get_font(size, bold=False, serif=False):
    try:
        if serif:
            font_path = "C:/Windows/Fonts/georgiab.ttf" if bold else "C:/Windows/Fonts/georgia.ttf"
        else:
            font_path = "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf"
        return ImageFont.truetype(font_path, size)
    except Exception:
        return ImageFont.load_default()

def draw_corner_brackets(draw, x1, y1, x2, y2, arm_len=40, thickness=2, color=COLOR_GOLD):
    # Top-Left
    draw.line([(x1, y1), (x1 + arm_len, y1)], fill=color, width=thickness)
    draw.line([(x1, y1), (x1, y1 + arm_len)], fill=color, width=thickness)
    # Top-Right
    draw.line([(x2, y1), (x2 - arm_len, y1)], fill=color, width=thickness)
    draw.line([(x2, y1), (x2, y1 + arm_len)], fill=color, width=thickness)
    # Bottom-Left
    draw.line([(x1, y2), (x1 + arm_len, y2)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1, y2 - arm_len)], fill=color, width=thickness)
    # Bottom-Right
    draw.line([(x2, y2), (x2 - arm_len, y2)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2, y2 - arm_len)], fill=color, width=thickness)

def frame_official_poster(poster_path, title, subtitle, tag, media_type="SÉRIE ORIGINAL"):
    im = Image.open(poster_path).convert("RGB")
    
    # 1. Background: Imagem expandida desfocada e escurecida (Documentary Ambient Canvas)
    ratio_w = WIDTH / im.width
    ratio_h = HEIGHT / im.height
    scale = max(ratio_w, ratio_h)
    new_w = int(im.width * scale)
    new_h = int(im.height * scale)
    bg = im.resize((new_w, new_h), Image.Resampling.LANCZOS)
    
    left = (new_w - WIDTH) // 2
    top = (new_h - HEIGHT) // 2
    bg_cropped = bg.crop((left, top, left + WIDTH, top + HEIGHT))
    
    bg_blur = bg_cropped.filter(ImageFilter.GaussianBlur(35))
    bg_dark = ImageEnhance.Brightness(bg_blur).enhance(0.25)
    
    canvas = bg_dark.copy()
    
    # 2. Pôster Oficial nítido centralizado em alta resolução
    target_h = 920
    target_w = int(im.width * (target_h / im.height))
    poster_crisp = im.resize((target_w, target_h), Image.Resampling.LANCZOS)
    
    px = (WIDTH - target_w) // 2
    py = (HEIGHT - target_h) // 2 - 25
    
    # Sombra projetada
    shadow = Image.new("RGBA", (target_w + 60, target_h + 60), (0, 0, 0, 230))
    shadow_blur = shadow.filter(ImageFilter.GaussianBlur(20))
    canvas.paste(shadow_blur, (px - 30, py - 30), shadow_blur)
    canvas.paste(poster_crisp, (px, py))
    
    draw = ImageDraw.Draw(canvas)
    # Moldura dourada
    draw.rectangle([px, py, px + target_w, py + target_h], outline=COLOR_GOLD, width=3)
    # Cantoneiras no cartaz
    draw_corner_brackets(draw, px - 12, py - 12, px + target_w + 12, py + target_h + 12, arm_len=35, thickness=2, color=COLOR_CARMINE)
    
    # 3. Badge Superior Centralizado acima do Pôster
    f_badge = get_font(19, bold=True)
    badge_w = int(f_badge.getlength(media_type)) + 40
    badge_x1 = px + (target_w - badge_w) // 2
    draw.rounded_rectangle([badge_x1, py - 46, badge_x1 + badge_w, py - 10], radius=5, fill=(14, 20, 32, 245), outline=COLOR_CARMINE, width=2)
    draw.text((badge_x1 + badge_w // 2, py - 28), media_type, fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    # 4. HUD Lower-Third Elegante no Rodapé
    hud_h = 100
    hud_y = HEIGHT - hud_h - 18
    hud_w = WIDTH - 160
    hud_x = 80
    
    overlay_hud = Image.new("RGBA", (hud_w, hud_h), (8, 11, 16, 245))
    canvas.paste(overlay_hud, (hud_x, hud_y), overlay_hud)
    draw.rectangle([hud_x, hud_y, hud_x + hud_w, hud_y + hud_h], outline=COLOR_CARMINE, width=2)
    draw.line([(hud_x, hud_y), (hud_x + hud_w, hud_y)], fill=COLOR_GOLD, width=3)
    
    # Tag dinâmica com largura automática
    f_tag = get_font(17, bold=True)
    tag_text_w = int(f_tag.getlength(tag))
    tag_box_w = tag_text_w + 32
    draw.rounded_rectangle([hud_x + 20, hud_y + 16, hud_x + 20 + tag_box_w, hud_y + 50], radius=4, fill=(220, 38, 38, 220), outline=COLOR_WHITE, width=1)
    draw.text((hud_x + 20 + tag_box_w // 2, hud_y + 33), tag, fill=COLOR_WHITE, font=f_tag, anchor="mm")
    
    # Título do HUD logo após a tag
    f_title = get_font(27, bold=True)
    draw.text((hud_x + 20 + tag_box_w + 20, hud_y + 33), title, fill=COLOR_WHITE, font=f_title, anchor="lm")
    
    # Subtítulo do HUD
    f_sub = get_font(19, bold=False)
    draw.text((hud_x + 25, hud_y + 75), subtitle, fill=COLOR_GRAY, font=f_sub, anchor="lm")
    
    # Cantoneiras táticas globais de tela
    draw_corner_brackets(draw, 20, 20, WIDTH - 20, HEIGHT - 20, arm_len=50, thickness=2, color=COLOR_GOLD)
    
    return canvas

def main():
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    
    # 1. The Dropout (c5_f.jpg)
    dropout_poster = ACERVO_DIR / "poster_the_dropout.jpg"
    im_dropout = frame_official_poster(
        dropout_poster,
        title="SÉRIE: THE DROPOUT (2022) · PÔSTER OFICIAL",
        subtitle="Star+ / Hulu · Estrelando Amanda Seyfried (Emmy de Melhor Atriz) · Referência Audiovisual",
        tag="REFERÊNCIA CINEMATOGRÁFICA",
        media_type="MINISSÉRIE OFICIAL"
    )
    c5_f_path = IMG_DIR / "c5_f.jpg"
    im_dropout.save(c5_f_path, "JPEG", quality=95)
    print(f"✓ c5_f.jpg gerado com sucesso!")
    
    # 2. The Inventor / A Inventora (c5_g.jpg)
    inventor_poster = ACERVO_DIR / "poster_the_inventor.jpg"
    im_inventor = frame_official_poster(
        inventor_poster,
        title="DOCUMENTÁRIO: A INVENTORA (2019) · PÔSTER OFICIAL",
        subtitle="HBO Documentary Films · Direção: Alex Gibney · Áudios Secretos e Bastidores da Fraude",
        tag="REFERÊNCIA DOCUMENTAL",
        media_type="DOCUMENTÁRIO HBO"
    )
    c5_g_path = IMG_DIR / "c5_g.jpg"
    im_inventor.save(c5_g_path, "JPEG", quality=95)
    print(f"✓ c5_g.jpg gerado com sucesso!")

if __name__ == "__main__":
    main()
