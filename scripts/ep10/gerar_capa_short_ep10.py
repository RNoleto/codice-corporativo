"""Gera a Capa Oficial 9:16 do Short Ep10 (A Dinastia Gucci) · Códice Corporativo."""

import shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP10_DIR = BASE_DIR / "episodios" / "ep10_a_dinastia_gucci"
SHORTS_DIR = BASE_DIR / "producao" / "ep10" / "shorts"
EP_THUMB_DIR = EP10_DIR / "thumbnails"
SHORTS_DIR.mkdir(parents=True, exist_ok=True)
EP_THUMB_DIR.mkdir(parents=True, exist_ok=True)

W, H = 1080, 1920

font_impact = r"C:\Windows\Fonts\impact.ttf"
font_bold = r"C:\Windows\Fonts\segoeuib.ttf"
font_arial_bold = r"C:\Windows\Fonts\arialbd.ttf"

f_badge = ImageFont.truetype(font_bold, 24)
f_t1 = ImageFont.truetype(font_impact, 84)
f_t2 = ImageFont.truetype(font_impact, 128)
f_sub = ImageFont.truetype(font_impact, 38)
f_tag = ImageFont.truetype(font_arial_bold, 22)


def draw_outlined_text(draw_obj, pos, text, font, fill, outline_color=(0, 0, 0, 255), stroke_w=7, shadow_offset=(4, 8), anchor="la"):
    x, y = pos
    if shadow_offset:
        sx, sy = shadow_offset
        draw_obj.text((x + sx, y + sy), text, font=font, fill=(0, 0, 0, 210), stroke_width=stroke_w, stroke_fill=(0, 0, 0, 210), anchor=anchor)
    draw_obj.text((x, y), text, font=font, fill=fill, stroke_width=stroke_w, stroke_fill=outline_color, anchor=anchor)


def draw_pill_centered(base_img, cx, y, text, font, pad_x, pad_y, bg_fill, border_fill, border_w, text_fill, outline=False):
    tmp_draw = ImageDraw.Draw(base_img)
    bbox = tmp_draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    pw = tw + pad_x * 2
    ph = th + pad_y * 2
    x = cx - pw // 2

    pill_layer = Image.new("RGBA", base_img.size, (0, 0, 0, 0))
    pdraw = ImageDraw.Draw(pill_layer)
    pdraw.rounded_rectangle([x, y, x + pw, y + ph], radius=10, fill=bg_fill, outline=border_fill, width=border_w)
    out_img = Image.alpha_composite(base_img, pill_layer)

    tdraw = ImageDraw.Draw(out_img)
    tx = x + pad_x - bbox[0]
    ty = y + pad_y - bbox[1]
    if outline:
        draw_outlined_text(tdraw, (tx, ty), text, font, fill=text_fill, stroke_w=3, shadow_offset=(2, 3))
    else:
        tdraw.text((tx, ty), text, font=font, fill=text_fill)
    return out_img, pw, ph


def make_polaroid(src_path: Path, size: tuple[int, int], label: str, angle: float, accent=(220, 38, 38), cx_ratio: float = 0.5) -> Image.Image:
    im = Image.open(src_path).convert("RGB")
    im = ImageEnhance.Color(im).enhance(0.25)
    im = ImageEnhance.Contrast(im).enhance(1.28)
    pw, ph = size
    # Crop preservando topo do rosto
    scale = max(pw / im.width, ph / im.height)
    nw, nh = int(im.width * scale), int(im.height * scale)
    im = im.resize((nw, nh), Image.Resampling.LANCZOS)
    cx = max(0, min(int((nw - pw) * cx_ratio), nw - pw))
    cy = max(0, min(int((nh - ph) * 0.14), nh - ph))
    face = im.crop((cx, cy, cx + pw, cy + ph))

    pad = 16
    bot_pad = 54
    card = Image.new("RGBA", (pw + pad * 2, ph + pad + bot_pad), (242, 238, 228, 255))
    card.paste(face.convert("RGBA"), (pad, pad))
    cd = ImageDraw.Draw(card)
    cd.rectangle([0, 0, card.width - 1, card.height - 1], outline=(212, 175, 55, 220), width=2)
    cd.text((card.width // 2, ph + pad + bot_pad // 2), label, font=ImageFont.truetype(font_arial_bold, 20), fill=accent, anchor="mm")
    return card.rotate(angle, expand=True, resample=Image.Resampling.BICUBIC)


def main():
    # Base chiaroscuro da mesa forense (c5_c.jpg: Diario PARADEISOS)
    bg_src = EP10_DIR / "imagens" / "c5_c.jpg"
    bg = Image.open(bg_src).convert("RGB")
    scale = max(W / bg.width, H / bg.height)
    nw, nh = int(bg.width * scale), int(bg.height * scale)
    bg = bg.resize((nw, nh), Image.Resampling.LANCZOS)
    left_bg = max(0, min(int((nw - W) * 0.42), nw - W))
    bg = bg.crop((left_bg, (nh - H) // 2, left_bg + W, (nh - H) // 2 + H))
    bg = ImageEnhance.Brightness(ImageEnhance.Contrast(bg).enhance(1.18)).enhance(0.74)

    canvas = bg.convert("RGBA")

    # Vinheta dramatica no topo e metade inferior para contraste maximo
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    for y in range(0, 320):
        a = int(175 * (1.0 - y / 320) ** 1.3)
        od.line([(0, y), (W, y)], fill=(7, 9, 14, a))
    for y in range(980, H):
        a = int(215 * ((y - 980) / (H - 980)) ** 1.15)
        od.line([(0, y), (W, y)], fill=(7, 9, 14, a))
    canvas = Image.alpha_composite(canvas, ov)

    # Polaroids investigativas ligadas por fio vermelho (Maurizio vs Patrizia)
    pol_left_src = EP10_DIR / "acervo_bruto_originais" / "c4_a.jpg" if (EP10_DIR / "acervo_bruto_originais" / "c4_a.jpg").exists() else EP10_DIR / "imagens" / "c4_a.jpg"
    pol_left = make_polaroid(pol_left_src, (340, 410), "MAURIZIO · 4 TIROS", -6.5, accent=(22, 24, 30), cx_ratio=0.18)
    pol_right = make_polaroid(EP10_DIR / "imagens" / "c5_d.jpg", (340, 410), "PATRIZIA · 29 ANOS", 6.5, accent=(185, 28, 28), cx_ratio=0.50)

    canvas.alpha_composite(pol_left, (78, 255))
    canvas.alpha_composite(pol_right, (W - pol_right.width - 78, 275))

    # Fio vermelho conectando os alfinetes
    ld = ImageDraw.Draw(canvas)
    pin1 = (275, 280)
    pin2 = (W - 275, 300)
    ld.line([pin1, pin2], fill=(220, 38, 38, 235), width=5)
    for px, py in (pin1, pin2):
        ld.ellipse([px - 10, py - 10, px + 10, py + 10], fill=(220, 38, 38, 255), outline=(255, 234, 0, 255), width=2)

    # Logo oficial no topo central
    logo_p = BASE_DIR / "assets" / "logo" / "logo_capa_100.png"
    if not logo_p.exists():
        logo_p = BASE_DIR / "assets" / "logo" / "logo_oficial.png"
    if logo_p.exists():
        lg = Image.open(logo_p).convert("RGBA").resize((104, 104), Image.Resampling.LANCZOS)
        canvas.alpha_composite(lg, (W // 2 - 52, 74))

    # HUD Badge centralizado
    canvas, _, bh = draw_pill_centered(
        canvas, W // 2, 1085,
        "CÓDICE CORPORATIVO · CASO REAL",
        f_badge, pad_x=24, pad_y=12,
        bg_fill=(10, 14, 22, 235),
        border_fill=(212, 175, 55, 240),
        border_w=2,
        text_fill=(243, 229, 171, 255),
    )

    # Tipografia principal de impacto 3D
    td = ImageDraw.Draw(canvas)
    y_l1 = 1085 + bh + 54
    draw_outlined_text(td, (W // 2, y_l1), "A VINGANÇA DA", f_t1, fill=(255, 255, 255, 255), stroke_w=8, shadow_offset=(4, 8), anchor="mm")

    y_l2 = y_l1 + 112
    draw_outlined_text(td, (W // 2, y_l2), "VIÚVA NEGRA", f_t2, fill=(255, 224, 27, 255), stroke_w=10, shadow_offset=(5, 10), anchor="mm")

    # Selo carmim de impacto
    sy = y_l2 + 95
    canvas, _, sh = draw_pill_centered(
        canvas, W // 2, sy,
        "4 TIROS NO HERDEIRO DA GUCCI",
        f_sub, pad_x=26, pad_y=14,
        bg_fill=(200, 24, 24, 248),
        border_fill=(212, 175, 55, 245),
        border_w=3,
        text_fill=(255, 255, 255, 255),
        outline=True,
    )

    # Rodape institucional limpo
    td2 = ImageDraw.Draw(canvas)
    draw_outlined_text(td2, (W // 2, sy + sh + 48), "EPISÓDIO 10 · A DINASTIA GUCCI", f_tag, fill=(203, 213, 225, 255), stroke_w=4, shadow_offset=(2, 3), anchor="mm")

    out_shorts = SHORTS_DIR / "capa_short_ep10_gucci_9x16.jpg"
    out_thumb = EP_THUMB_DIR / "capa_short_ep10_gucci_9x16.jpg"
    out_root = BASE_DIR / "capa_short_ep10_gucci.jpg"

    rgb = canvas.convert("RGB")
    rgb.save(out_shorts, "JPEG", quality=95)
    shutil.copy2(out_shorts, out_thumb)
    shutil.copy2(out_shorts, out_root)
    print(f"✓ Capa 9:16 gerada: {out_shorts}")


if __name__ == "__main__":
    main()
