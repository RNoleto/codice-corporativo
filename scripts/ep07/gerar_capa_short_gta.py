import shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = Path(__file__).resolve().parent.parent.parent
RAW_SRC = Path.home() / ".gemini" / "antigravity-cli" / "brain" / "9a840998-2860-4efd-87b6-1f7ec00b2460" / "capa_short_gta_raw_1795539551538.jpg"

SHORTS_DIR = BASE_DIR / "producao" / "ep07" / "shorts"
EP_THUMB_DIR = BASE_DIR / "episodios" / "ep07_a_recusa_de_2_bilhoes_ea_vs_take_two" / "thumbnails"
SHORTS_DIR.mkdir(parents=True, exist_ok=True)
EP_THUMB_DIR.mkdir(parents=True, exist_ok=True)

RAW_DEST = SHORTS_DIR / "capa_short_gta_raw.jpg"
shutil.copy2(RAW_SRC, RAW_DEST)

W, H = 1080, 1920

# Carregar e ajustar para 1080x1920 exato
img = Image.open(RAW_SRC).convert("RGBA")
src_w, src_h = img.size
scale = max(W / src_w, H / src_h)
new_w, new_h = int(src_w * scale), int(src_h * scale)
img = img.resize((new_w, new_h), Image.Resampling.LANCZOS)
left = (new_w - W) // 2
top = (new_h - H) // 2
img = img.crop((left, top, left + W, top + H))

# Vinheta sutil no quadrante inferior esquerdo para contraste maximo da tipografia
overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
odraw = ImageDraw.Draw(overlay)
for y in range(1000, 1680):
    alpha = int(145 * ((y - 1000) / 680) ** 1.2)
    odraw.line([(0, y), (W, y)], fill=(7, 9, 14, alpha))
for y in range(1680, H):
    odraw.line([(0, y), (W, y)], fill=(7, 9, 14, 155))
img = Image.alpha_composite(img, overlay)

# Fontes
font_impact = r"C:\Windows\Fonts\impact.ttf"
font_bold = r"C:\Windows\Fonts\segoeuib.ttf"
font_arial_bold = r"C:\Windows\Fonts\arialbd.ttf"

f_stamp = ImageFont.truetype(font_impact, 40)
f_stamp_sub = ImageFont.truetype(font_bold, 21)
f_badge = ImageFont.truetype(font_bold, 23)
f_t1 = ImageFont.truetype(font_impact, 76)
f_t2 = ImageFont.truetype(font_impact, 120)
f_sub = ImageFont.truetype(font_impact, 36)
f_tag = ImageFont.truetype(font_arial_bold, 21)

# 1. Estampar contrato rasgado sem tocar a linha do rasgo
stamp_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sdraw = ImageDraw.Draw(stamp_layer)
sdraw.text((295, 725), "US$ 2 BI", font=f_stamp, fill=(22, 22, 28, 220))
sdraw.text((293, 773), "PROPOSTA EA", font=f_stamp_sub, fill=(185, 28, 28, 230))
stamp_layer = stamp_layer.rotate(-6, center=(380, 755), resample=Image.Resampling.BICUBIC)
img = Image.alpha_composite(img, stamp_layer)

def draw_outlined_text(draw_obj, pos, text, font, fill, outline_color=(0, 0, 0, 255), stroke_w=7, shadow_offset=(0, 8)):
    x, y = pos
    if shadow_offset:
        sx, sy = shadow_offset
        draw_obj.text((x + sx, y + sy), text, font=font, fill=(0, 0, 0, 200), stroke_width=stroke_w, stroke_fill=(0, 0, 0, 200))
    draw_obj.text((x, y), text, font=font, fill=fill, stroke_width=stroke_w, stroke_fill=outline_color)

def draw_pill_centered(base_img, x, y, text, font, pad_x, pad_y, bg_fill, border_fill, border_w, text_fill, outline=False):
    tmp_draw = ImageDraw.Draw(base_img)
    bbox = tmp_draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    pw = tw + pad_x * 2
    ph = th + pad_y * 2

    pill_layer = Image.new("RGBA", base_img.size, (0, 0, 0, 0))
    pdraw = ImageDraw.Draw(pill_layer)
    pdraw.rounded_rectangle([x, y, x + pw, y + ph], radius=8, fill=bg_fill, outline=border_fill, width=border_w)
    out_img = Image.alpha_composite(base_img, pill_layer)

    tdraw = ImageDraw.Draw(out_img)
    tx = x + pad_x - bbox[0]
    ty = y + pad_y - bbox[1]
    if outline:
        draw_outlined_text(tdraw, (tx, ty), text, font, fill=text_fill, stroke_w=3, shadow_offset=(2, 3))
    else:
        tdraw.text((tx, ty), text, font=font, fill=text_fill)
    return out_img, pw, ph

# 2. HUD Badge superior (vidro fume + borda ouro)
bx, by = 52, 1110
img, bw, bh = draw_pill_centered(
    img, bx, by,
    "CÓDICE CORPORATIVO · CASO REAL",
    f_badge, pad_x=20, pad_y=12,
    bg_fill=(10, 14, 22, 230),
    border_fill=(212, 175, 55, 240),
    border_w=2,
    text_fill=(243, 229, 171, 255)
)

# 3. Bloco de Titulo Principal estilo GTA Box Art (alinhado na zona segura sem invadir terno/rosto da direita)
draw = ImageDraw.Draw(img)
y_l1 = by + bh + 18
draw_outlined_text(draw, (52, y_l1), "A RECUSA DE", f_t1, fill=(255, 255, 255, 255), stroke_w=7, shadow_offset=(4, 7))

y_l2 = y_l1 + 78
draw_outlined_text(draw, (50, y_l2), "2 BILHÕES", f_t2, fill=(255, 224, 27, 255), stroke_w=9, shadow_offset=(5, 9))

# 4. Selo Carmim compacto (DONA DO GTA HUMILHOU A EA)
sy = y_l2 + 144
img, sw, sh = draw_pill_centered(
    img, 52, sy,
    "DONA DO GTA HUMILHOU A EA",
    f_sub, pad_x=22, pad_y=13,
    bg_fill=(200, 24, 24, 245),
    border_fill=(212, 175, 55, 240),
    border_w=3,
    text_fill=(255, 255, 255, 255),
    outline=True
)

# 5. Selo inferior de impacto
ty = sy + sh + 14
img, tw, th = draw_pill_centered(
    img, 52, ty,
    "DE US$ 2 BI PARA IMPÉRIO DE US$ 30 BI",
    f_tag, pad_x=18, pad_y=11,
    bg_fill=(14, 19, 27, 230),
    border_fill=(212, 175, 55, 210),
    border_w=2,
    text_fill=(255, 234, 0, 255)
)

# Salvar versoes finais
out_1 = SHORTS_DIR / "capa_short_gta_oficial_9x16.jpg"
out_2 = EP_THUMB_DIR / "capa_short_gta_oficial_9x16.jpg"
out_3 = BASE_DIR / "capa_short_ep07_gta.jpg"

final_rgb = img.convert("RGB")
for out_p in [out_1, out_2, out_3]:
    final_rgb.save(out_p, "JPEG", quality=95)
    print(f"✓ Capa salva em: {out_p} ({out_p.stat().st_size // 1024} KB)")
