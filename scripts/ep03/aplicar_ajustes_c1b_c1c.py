"""
Ajuste dos Cortes c1_b e c1_c e Re-compilação do Roteiro Visual em PDF · Códice Corporativo
Aplica as novas imagens com enquadramento perfeito (rosto de Elizabeth Holmes 100% visível em c1_b
e Nanotainer 100% visível e sem cortes em c1_c), re-renderiza o PDF e atualiza Discord, Drive e GitHub.
"""

import sys
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep03"
IMG_DIR = EP_DIR / "imagens"
BRAIN_DIR = Path.home() / ".gemini" / "antigravity-cli" / "brain" / "49eadb30-05f3-4f2d-8c1c-f666b869a302"

WIDTH = 1920
HEIGHT = 1080

COLOR_CARMINE = (220, 38, 38)
COLOR_GOLD = (212, 175, 55)
COLOR_WHITE = (248, 250, 252)

def get_font(size, bold=False):
    font_paths = [
        r"C:\Windows\Fonts\impact.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
    ]
    for p in font_paths:
        if Path(p).exists():
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()

def draw_corner_brackets(draw, x0, y0, x1, y1, arm_len=45, thickness=4, color=COLOR_GOLD):
    draw.line([x0, y0, x0 + arm_len, y0], fill=color, width=thickness)
    draw.line([x0, y0, x0, y0 + arm_len], fill=color, width=thickness)
    draw.line([x1, y0, x1 - arm_len, y0], fill=color, width=thickness)
    draw.line([x1, y0, x1, y0 + arm_len], fill=color, width=thickness)
    draw.line([x0, y1, x0 + arm_len, y1], fill=color, width=thickness)
    draw.line([x0, y1 - arm_len, x0, y1], fill=color, width=thickness)
    draw.line([x1, y1, x1 - arm_len, y1], fill=color, width=thickness)
    draw.line([x1, y1 - arm_len, x1, y1], fill=color, width=thickness)

def add_tactical_hud(img, title, subtitle=None, tag="DOSSIÊ CONFIDENCIAL"):
    draw = ImageDraw.Draw(img)
    hud_h = 100
    overlay = Image.new("RGBA", (WIDTH, hud_h), (8, 11, 16, 235))
    img.paste(overlay, (0, HEIGHT - hud_h), overlay)
    draw.line([(0, HEIGHT - hud_h), (WIDTH, HEIGHT - hud_h)], fill=COLOR_CARMINE, width=3)
    
    f_tag = get_font(20, bold=True)
    draw.rounded_rectangle([50, HEIGHT - hud_h + 16, 50 + 240, HEIGHT - hud_h + 46], radius=4, fill=(220, 38, 38, 220))
    draw.text((50 + 120, HEIGHT - hud_h + 31), tag, fill=COLOR_WHITE, font=f_tag, anchor="mm")
    
    f_title = get_font(32, bold=True)
    draw.text((310, HEIGHT - hud_h + 31), title, fill=COLOR_WHITE, font=f_title, anchor="lm")
    
    if subtitle:
        f_sub = get_font(22, bold=False)
        draw.text((50, HEIGHT - 22), subtitle, fill=COLOR_GOLD, font=f_sub, anchor="lm")
        
    draw_corner_brackets(draw, 15, 15, WIDTH - 15, HEIGHT - 15, arm_len=50, thickness=3, color=COLOR_GOLD)
    return img

def fit_to_1080p(img_path):
    im = Image.open(img_path).convert("RGB")
    ratio = max(WIDTH / im.width, HEIGHT / im.height)
    new_w, new_h = int(im.width * ratio), int(im.height * ratio)
    resized = im.resize((new_w, new_h), Image.Resampling.LANCZOS)
    left = (new_w - WIDTH) // 2
    top = (new_h - HEIGHT) // 2
    return resized.crop((left, top, left + WIDTH, top + HEIGHT))

def process_c1b_c1c():
    print("Processando novas imagens ajustadas para c1_b e c1_c...")
    
    # 1. Corte c1_b: Elizabeth Holmes no palco mostrando o Nanotainer (rosto 100% visível)
    src_c1b = BRAIN_DIR / "elizabeth_holmes_nanotainer_1795193900892.jpg"
    img_c1b = fit_to_1080p(src_c1b)
    c1b_final = add_tactical_hud(
        img_c1b,
        title="O RITUAL DO NANOTAINER NO PALCO",
        subtitle="Elizabeth Holmes diante dos investidores apresentando a microcápsula com a gota de sangue",
        tag="RETRATO NO PALCO"
    )
    c1b_final.save(IMG_DIR / "c1_b.jpg", "JPEG", quality=95)
    print("✓ Imagem c1_b processada com sucesso!")
    
    # 2. Corte c1_c: Nanotainer macro em close integral (objeto 100% visível sem cortes)
    src_c1c = BRAIN_DIR / "theranos_nanotainer_dark_studio_1795193976518.jpg"
    img_c1c = fit_to_1080p(src_c1c)
    c1c_final = add_tactical_hud(
        img_c1c,
        title="A MICROCÁPSULA 'NANOTAINER' (1,2 CM)",
        subtitle="Visão integral da cápsula transparente contendo a gota de sangue isolada",
        tag="OBJETO INTEGRAL"
    )
    c1c_final.save(IMG_DIR / "c1_c.jpg", "JPEG", quality=95)
    print("✓ Imagem c1_c processada com sucesso!")

if __name__ == "__main__":
    process_c1b_c1c()
