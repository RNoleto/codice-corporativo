"""
Gerador de Capas e Aberturas · Episódio 06: A Espiã que Derrubou a Nvidia
Cria os 3 modelos oficiais:
1. Capa Dossiê Forense de Abertura (Mesa Investigativa 100% Nova e Limpa do Zero)
2. Miniatura de Duelo 50/50 Polarizado (Campeão de CTR no Feed Mobile do YouTube, com foto real de Alice)
3. Capa de Curiosidade / Prova Proibida (Foco no Chip H100 sob Embargo Governamental)
"""

from pathlib import Path
from PIL import Image, ImageOps, ImageEnhance, ImageDraw, ImageFont, ImageFilter

import sys
BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

ACERVO = BASE_DIR / "producao" / "ep06" / "acervo_bruto"
OUTPUT_DIR = BASE_DIR / "episodios" / "ep06_a_espia_que_derrubou_a_nvidia" / "thumbnails"

try:
    from tools.gerar_nova_mesa_investigativa_ep06 import render_full_investigation_desk
except ImportError:
    render_full_investigation_desk = None

def get_font(name, size):
    fonts_dir = Path("C:/Windows/Fonts")
    font_map = {
        "georgia_bold": fonts_dir / "georgiab.ttf",
        "georgia": fonts_dir / "georgia.ttf",
        "arial_bold": fonts_dir / "arialbd.ttf",
        "arial_black": fonts_dir / "ariblk.ttf",
        "arial": fonts_dir / "arial.ttf",
        "consolas": fonts_dir / "consola.ttf",
        "consolas_bold": fonts_dir / "consolab.ttf",
        "times_bold": fonts_dir / "timesbd.ttf",
        "times": fonts_dir / "times.ttf",
    }
    p = font_map.get(name, fonts_dir / "arialbd.ttf")
    if p.exists():
        try:
            return ImageFont.truetype(str(p), size)
        except Exception:
            pass
    return ImageFont.load_default()

def gerar_modelo_1_dossie():
    print("Carregando Modelo 1: Capa Dossiê Forense (Modelo Master de Referência Oficial)...")
    master_ref = BASE_DIR / "assets" / "identidade" / "modelo_referencia_mesa_forense_1080p.jpg"
    out_file = OUTPUT_DIR / "01_Capa_Dossie_Mesa_Forense_Ep06.jpg"
    if master_ref.exists():
        im = Image.open(master_ref)
        im.save(out_file, quality=98)
        print(f"✓ Modelo 1 Oficial atualizado a partir da referência: {out_file.name}")
        return out_file
    return render_full_investigation_desk()

def gerar_modelo_2_confronto():
    print("Gerando Modelo 2: Duelo Polarizado 50/50 (com Foto Real de Alice)...")
    final = Image.new("RGBA", (1920, 1080), (10, 10, 14, 255))

    jensen_path = ACERVO / "jensen_huang_close_face.jpg"
    alice_real_path = ACERVO / "alice_huang_user_1.png"
    if not alice_real_path.exists():
        alice_real_path = ACERVO / "alice_huang_user_2.png"

    if jensen_path.exists():
        j_img = Image.open(jensen_path).convert("RGBA")
        j_crop = ImageOps.fit(j_img, (960, 1080), Image.Resampling.LANCZOS, centering=(0.5, 0.25))
        enhancer = ImageEnhance.Color(j_crop)
        j_crop = enhancer.enhance(0.8)
        tint_j = Image.new("RGBA", (960, 1080), (16, 185, 129, 35))
        j_crop = Image.alpha_composite(j_crop, tint_j)
        final.paste(j_crop, (0, 0))

    if alice_real_path.exists():
        a_img = Image.open(alice_real_path).convert("RGBA")
        a_crop = ImageOps.fit(a_img, (960, 1080), Image.Resampling.LANCZOS, centering=(0.5, 0.2))
        tint_a = Image.new("RGBA", (960, 1080), (220, 38, 38, 55))
        a_crop = Image.alpha_composite(a_crop, tint_a)
        final.paste(a_crop, (960, 0))

    grad = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    d_grad = ImageDraw.Draw(grad)
    d_grad.rectangle([(0, 0), (1920, 220)], fill=(0, 0, 0, 170))
    d_grad.rectangle([(0, 680), (1920, 1080)], fill=(0, 0, 0, 220))
    d_grad.rectangle([(930, 0), (990, 1080)], fill=(0, 0, 0, 140))
    final = Image.alpha_composite(final, grad)

    d_line = ImageDraw.Draw(final)
    d_line.line([(960, 0), (960, 1080)], fill=(255, 234, 0, 180), width=6)
    d_line.line([(960, 0), (960, 1080)], fill=(255, 255, 255, 255), width=2)

    f_badge = get_font("consolas_bold", 15)
    b1_text = "JENSEN HUANG · O HOMEM DE US$ 3 TRI"
    b1_w = f_badge.getlength(b1_text)
    d_line.rectangle([(70, 720), (70 + b1_w + 24, 755)], fill=(10, 10, 14, 220), outline=(16, 185, 129, 240), width=2)
    d_line.text((82, 728), b1_text, font=f_badge, fill=(167, 243, 208))

    b2_text = "ALICE HUANG · A ESPIÃ DE PEQUIM"
    b2_w = f_badge.getlength(b2_text)
    b2_x = 1920 - 70 - b2_w - 24
    d_line.rectangle([(b2_x, 720), (b2_x + b2_w + 24, 755)], fill=(10, 10, 14, 220), outline=(220, 38, 38, 240), width=2)
    d_line.text((b2_x + 12, 728), b2_text, font=f_badge, fill=(254, 202, 202))

    draw = ImageDraw.Draw(final)
    f_top_vs = get_font("arial_black", 72)
    f_sub_3d = get_font("arial_black", 52)

    part_a = "O GÊNIO "
    part_vs = "VS "
    part_b = "A ESPIÃ"
    w_a = f_top_vs.getlength(part_a)
    w_vs = f_top_vs.getlength(part_vs)
    w_b = f_top_vs.getlength(part_b)
    tot_w = w_a + w_vs + w_b
    start_x = (1920 - tot_w) // 2
    y_line1 = 800

    for dx in range(-6, 7):
        for dy in range(2, 9):
            draw.text((start_x + dx, y_line1 + dy), part_a, font=f_top_vs, fill=(0, 0, 0, 255))
            draw.text((start_x + w_a + dx, y_line1 + dy), part_vs, font=f_top_vs, fill=(0, 0, 0, 255))
            draw.text((start_x + w_a + w_vs + dx, y_line1 + dy), part_b, font=f_top_vs, fill=(0, 0, 0, 255))

    draw.text((start_x, y_line1), part_a, font=f_top_vs, fill=(255, 255, 255))
    draw.text((start_x + w_a, y_line1), part_vs, font=f_top_vs, fill=(255, 234, 0))
    draw.text((start_x + w_a + w_vs, y_line1), part_b, font=f_top_vs, fill=(239, 68, 68))

    line2_text = "A ARMADILHA DE US$ 3 TRILHÕES"
    l2_w = f_sub_3d.getlength(line2_text)
    l2_x = (1920 - l2_w) // 2
    y_line2 = 910

    for dx in range(-5, 6):
        for dy in range(2, 8):
            draw.text((l2_x + dx, y_line2 + dy), line2_text, font=f_sub_3d, fill=(0, 0, 0, 255))
    draw.text((l2_x, y_line2), line2_text, font=f_sub_3d, fill=(255, 255, 255))

    tag_box = [(60, 50), (270, 92)]
    draw.rectangle(tag_box, fill=(220, 38, 38, 230), outline=(255, 234, 0, 240), width=2)
    draw.text((82, 59), "HISTÓRIA REAL", font=get_font("arial_black", 20), fill=(255, 255, 255))

    out_file = OUTPUT_DIR / "02_Capa_Confronto_50_50_Alto_CTR_Ep06.jpg"
    final.convert("RGB").save(str(out_file), quality=96)
    print(f"✓ Modelo 2 gerado: {out_file.name}")
    return out_file

def gerar_modelo_3_curiosidade():
    print("Gerando Modelo 3: Variante Curiosidade / O Chip Proibido...")
    final = Image.new("RGBA", (1920, 1080), (7, 7, 10, 255))

    chip_path = ACERVO / "h100_board.png"
    court_path = ACERVO / "beijing_mss_state.jpg"

    if court_path.exists():
        c_bg = Image.open(court_path).convert("RGBA")
        c_bg = ImageOps.fit(c_bg, (1920, 1080), Image.Resampling.LANCZOS)
        c_bg = c_bg.filter(ImageFilter.GaussianBlur(15))
        dark_ov = Image.new("RGBA", (1920, 1080), (5, 5, 8, 200))
        c_bg = Image.alpha_composite(c_bg, dark_ov)
        final.paste(c_bg, (0, 0))

    if chip_path.exists():
        h100 = Image.open(chip_path).convert("RGBA")
        h100 = ImageOps.fit(h100, (1100, 620), Image.Resampling.LANCZOS)
        h100_x, h100_y = (1920 - 1100) // 2, 160
        draw_sh = ImageDraw.Draw(final)
        draw_sh.ellipse([(h100_x + 50, h100_y + 550), (h100_x + 1050, h100_y + 650)], fill=(0, 0, 0, 220))
        final.paste(h100, (h100_x, h100_y), h100)

    # Cantoneiras
    draw = ImageDraw.Draw(final)
    x0, y0, x1, y1 = (1920 - 1140) // 2, 140, (1920 + 1140) // 2, 790
    length, color, width = 40, (255, 234, 0, 240), 3
    draw.line([(x0, y0), (x0 + length, y0)], fill=color, width=width)
    draw.line([(x0, y0), (x0, y0 + length)], fill=color, width=width)
    draw.line([(x1, y0), (x1 - length, y0)], fill=color, width=width)
    draw.line([(x1, y0), (x1, y0 + length)], fill=color, width=width)
    draw.line([(x0, y1), (x0 + length, y1)], fill=color, width=width)
    draw.line([(x0, y1), (x0, y1 - length)], fill=color, width=width)
    draw.line([(x1, y1), (x1 - length, y1)], fill=color, width=width)
    draw.line([(x1, y1), (x1 - length, y1)], fill=color, width=width)

    stamp_txt = "EMBARGO GOVERNAMENTAL · CONFIDENCIAL"
    f_st = get_font("consolas_bold", 22)
    st_img = Image.new("RGBA", (620, 90), (0, 0, 0, 0))
    d_s = ImageDraw.Draw(st_img)
    d_s.rectangle([(5, 5), (615, 85)], outline=(220, 38, 38, 255), width=4)
    d_s.text((25, 28), stamp_txt, font=f_st, fill=(239, 68, 68, 255))
    st_rot = st_img.rotate(-10, expand=True, resample=Image.Resampling.BICUBIC)
    final.paste(st_rot, (220, 230), st_rot)

    f_t1 = get_font("arial_black", 68)
    f_t2 = get_font("arial_black", 48)

    t1 = "O CHIP PROIBIDO DE US$ 40.000"
    t1_w = f_t1.getlength(t1)
    y1 = 810
    for dx in range(-6, 7):
        for dy in range(2, 8):
            draw.text(((1920 - t1_w) // 2 + dx, y1 + dy), t1, font=f_t1, fill=(0, 0, 0, 255))
    draw.text(((1920 - t1_w) // 2, y1), t1, font=f_t1, fill=(255, 234, 0))

    t2 = "COMO PEQUIM BURLOU A MAIOR POTÊNCIA DO MUNDO"
    t2_w = f_t2.getlength(t2)
    y2 = 910
    for dx in range(-5, 6):
        for dy in range(2, 7):
            draw.text(((1920 - t2_w) // 2 + dx, y2 + dy), t2, font=f_t2, fill=(0, 0, 0, 255))
    draw.text(((1920 - t2_w) // 2, y2), t2, font=f_t2, fill=(255, 255, 255))

    draw.rectangle([(60, 50), (330, 92)], fill=(16, 185, 129, 230), outline=(255, 255, 255, 240), width=2)
    draw.text((78, 59), "INVESTIGAÇÃO OFICIAL", font=get_font("arial_black", 18), fill=(255, 255, 255))

    out_file = OUTPUT_DIR / "03_Capa_Curiosidade_Chip_Proibido_Ep06.jpg"
    final.convert("RGB").save(str(out_file), quality=96)
    print(f"✓ Modelo 3 gerado: {out_file.name}")
    return out_file

def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    print("=" * 70)
    print("🎨 GERADOR DE CAPAS DEFINITIVO · EPISÓDIO 06: NVIDIA")
    print("=" * 70)
    
    m1 = gerar_modelo_1_dossie()
    m2 = gerar_modelo_2_confronto()
    m3 = gerar_modelo_3_curiosidade()
    
    print("\n" + "=" * 70)
    print("✓ Todos os 3 modelos foram gerados com sucesso!")
    print(f"Diretório de saída: {OUTPUT_DIR}")
    print("=" * 70)

if __name__ == "__main__":
    main()
