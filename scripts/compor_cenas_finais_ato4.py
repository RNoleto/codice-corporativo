"""
Compositor Cinematográfico das Cenas 05 e 06 do Ato 4
Identidade Visual: Códice Corporativo (Vermelho Carimbo & Ônix)
"""

import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps

BASE_DIR = Path(__file__).resolve().parent.parent
ATO4_IMG_DIR = BASE_DIR / "producao" / "ato4" / "imagens"
ATO4_IMG_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1920
HEIGHT = 1080

COLOR_RED = (220, 38, 38)            # Vermelho Carimbo #DC2626
COLOR_RED_DIM = (185, 28, 28)        # #B91C1C
COLOR_SCARLET = (252, 165, 165)      # #FCA5A5
COLOR_WHITE = (248, 250, 252)        # Branco Platina
COLOR_GRAY = (148, 163, 184)         # Cinza Dossiê
COLOR_DARK = (10, 14, 20)            # Ônix Profundo

def get_font(size, bold=False, serif=False):
    if serif:
        paths = [
            r"C:\Windows\Fonts\georgiab.ttf" if bold else r"C:\Windows\Fonts\georgia.ttf",
            r"C:\Windows\Fonts\timesbd.ttf" if bold else r"C:\Windows\Fonts\times.ttf",
        ]
    else:
        paths = [
            r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
            r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
        ]
    for p in paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except:
                pass
    return ImageFont.load_default()

def find_file(name):
    p1 = BASE_DIR / name
    if p1.exists():
        return p1
    p2 = Path(str(Path.home())) / name
    if p2.exists():
        return p2
    return Path(name)

def compose_cena_05():
    print("Compondo Cena 05: A Segunda Geração & O Pacto Pelé...")
    canvas = Image.new("RGB", (WIDTH, HEIGHT), COLOR_DARK)
    
    # 1. Carregar fotos históricas
    im_horst = Image.open(find_file("horst.jpg")).convert("RGB")
    im_armin = Image.open(find_file("armin.jpg")).convert("RGB")
    
    # Redimensionar e enquadrar Horst (Esquerda)
    target_box = (620, 780)
    ratio_h = max(target_box[0] / im_horst.size[0], target_box[1] / im_horst.size[1])
    h_w, h_h = int(im_horst.size[0] * ratio_h), int(im_horst.size[1] * ratio_h)
    im_h_res = im_horst.resize((h_w, h_h), Image.Resampling.LANCZOS)
    im_h_crop = im_h_res.crop(((h_w - target_box[0])//2, 0, (h_w - target_box[0])//2 + target_box[0], target_box[1]))
    # Tratamento estilo dossiê histórico
    im_h_bw = ImageOps.grayscale(im_h_crop).convert("RGB")
    im_h_enh = ImageEnhance.Contrast(im_h_bw).enhance(1.25)
    
    # Redimensionar e enquadrar Armin (Direita)
    ratio_a = max(target_box[0] / im_armin.size[0], target_box[1] / im_armin.size[1])
    a_w, a_h = int(im_armin.size[0] * ratio_a), int(im_armin.size[1] * ratio_a)
    im_a_res = im_armin.resize((a_w, a_h), Image.Resampling.LANCZOS)
    im_a_crop = im_a_res.crop(((a_w - target_box[0])//2, 0, (a_w - target_box[0])//2 + target_box[0], target_box[1]))
    im_a_bw = ImageOps.grayscale(im_a_crop).convert("RGB")
    im_a_enh = ImageEnhance.Contrast(im_a_bw).enhance(1.25)
    
    # Colar no canvas
    y_photo = 150
    canvas.paste(im_h_enh, (100, y_photo))
    canvas.paste(im_a_enh, (WIDTH - 100 - target_box[0], y_photo))
    
    # Vinhetas e sombras sobre as fotos
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_over = ImageDraw.Draw(overlay)
    
    # Sombra para Horst
    for i in range(120):
        alpha = int(255 * (1.0 - i / 120.0))
        d_over.line([100 + target_box[0] - i, y_photo, 100 + target_box[0] - i, y_photo + target_box[1]], fill=(10, 14, 20, alpha))
        d_over.line([100 + i, y_photo, 100 + i, y_photo + target_box[1]], fill=(10, 14, 20, int(alpha * 0.7)))
        
    # Sombra para Armin
    for i in range(120):
        alpha = int(255 * (1.0 - i / 120.0))
        d_over.line([WIDTH - 100 - target_box[0] + i, y_photo, WIDTH - 100 - target_box[0] + i, y_photo + target_box[1]], fill=(10, 14, 20, alpha))
        d_over.line([WIDTH - 100 - i, y_photo, WIDTH - 100 - i, y_photo + target_box[1]], fill=(10, 14, 20, int(alpha * 0.7)))
        
    # Gradiente no topo e base
    for y in range(180):
        a = int(230 * (1.0 - y / 180.0))
        d_over.line([0, y, WIDTH, y], fill=(10, 14, 20, a))
    for y in range(880, HEIGHT):
        a = int(240 * ((y - 880) / 200.0))
        d_over.line([0, y, WIDTH, y], fill=(10, 14, 20, a))
        
    # Bloco Central: O Pacto Pelé (Dossiê Confidencial)
    center_w = 680
    center_x = (WIDTH - center_w) // 2
    center_y = 200
    center_h = 680
    
    d_over.rounded_rectangle([center_x, center_y, center_x + center_w, center_y + center_h], radius=12, fill=(14, 19, 26, 245), outline=(*COLOR_RED, 140), width=2)
    
    # Carimbo CONFIDENCIAL / PACTO PELÉ
    d_over.rounded_rectangle([center_x + 40, center_y + 35, center_x + center_w - 40, center_y + 105], radius=6, fill=(35, 12, 12, 230), outline=(*COLOR_RED, 220), width=2)
    
    canvas_rgba = canvas.convert("RGBA")
    canvas_rgba.alpha_composite(overlay)
    draw = ImageDraw.Draw(canvas_rgba)
    
    f_stamp = get_font(22, bold=True)
    draw.text((WIDTH // 2, center_y + 70), "ARMISTÍCIO SECRETO · THE PELÉ PACT (1970)", fill=(*COLOR_SCARLET, 255), font=f_stamp, anchor="mm")
    
    # Texto do acordo no dossiê
    f_body_bold = get_font(16, bold=True)
    f_body = get_font(14, bold=False)
    f_label = get_font(13, bold=True)
    
    # Labels nas fotos
    draw.rectangle([100, y_photo + target_box[1] - 45, 100 + target_box[0], y_photo + target_box[1]], fill=(14, 19, 26, 235))
    draw.text((100 + target_box[0] // 2, y_photo + target_box[1] - 22), "HORST DASSLER · COMANDO ADIDAS (FRANÇA)", fill=(*COLOR_WHITE, 255), font=f_label, anchor="mm")
    
    draw.rectangle([WIDTH - 100 - target_box[0], y_photo + target_box[1] - 45, WIDTH - 100, y_photo + target_box[1]], fill=(14, 19, 26, 235))
    draw.text((WIDTH - 100 - target_box[0] // 2, y_photo + target_box[1] - 22), "ARMIN DASSLER · DIRETORIA PUMA (ALEMANHA)", fill=(*COLOR_WHITE, 255), font=f_label, anchor="mm")
    
    # Termos no Dossiê Central
    ty = center_y + 140
    draw.text((center_x + 50, ty), "TERMO DE TRÉGUA E NÃO-AGRESSÃO COMERCIAL", fill=(*COLOR_WHITE, 255), font=f_body_bold, anchor="lm")
    draw.line([center_x + 50, ty + 18, center_x + center_w - 50, ty + 18], fill=(*COLOR_RED, 180), width=1)
    
    terms = [
        "• CLÁUSULA 1: Nenhuma marca assinará ou fará propostas para Edson Arantes do Nascimento (Pelé).",
        "• CLÁUSULA 2: O leilão financeiro pelo camisa 10 da Seleção levaria ambas as diretorias à falência.",
        "• CLÁUSULA 3: Trégua compulsória nas Vilas Olímpicas e copas mundiais até o encerramento do ciclo de 1970.",
        "• SANÇÃO: A quebra do pacto acarretará retaliação comercial e destruição imediata da trégua.",
    ]
    
    curr_y = ty + 50
    for term in terms:
        # Quebrar linhas se necessário
        draw.text((center_x + 50, curr_y), term[:48], fill=(*COLOR_GRAY, 255), font=f_body, anchor="lm")
        if len(term) > 48:
            curr_y += 24
            draw.text((center_x + 65, curr_y), term[48:], fill=(*COLOR_GRAY, 255), font=f_body, anchor="lm")
        curr_y += 38
        
    # Carimbo vermelho carmim na diagonal "TOP SECRET / AUDITADO"
    stamp_txt = "TOP SECRET · QUEBRADO NO MÉXICO"
    draw.rounded_rectangle([center_x + 100, curr_y + 20, center_x + center_w - 100, curr_y + 75], radius=6, fill=(45, 10, 10, 240), outline=(*COLOR_RED, 240), width=2)
    draw.text((WIDTH // 2, curr_y + 47), stamp_txt, fill=(*COLOR_SCARLET, 255), font=f_stamp, anchor="mm")
    
    final_c5 = canvas_rgba.convert("RGB")
    out_path = ATO4_IMG_DIR / "cena_05_segunda_geracao_pacto_pele.jpg"
    final_c5.save(out_path, quality=95)
    print(f"✓ Cena 05 salva em: {out_path}")

def compose_cena_06():
    print("Compondo Cena 06: A Traição do México 1970 & Pelé...")
    canvas = Image.new("RGB", (WIDTH, HEIGHT), COLOR_DARK)
    
    # 1. Carregar fotos históricas
    im_pele = Image.open(find_file("pele_1970.jpg")).convert("RGB")
    im_boot = Image.open(find_file("puma_king_sample.jpg")).convert("RGB")
    
    # Base: Pelé em 1970 em tamanho grande no lado esquerdo (3000x1926)
    ratio_p = max(WIDTH / im_pele.size[0], HEIGHT / im_pele.size[1])
    pw, ph = int(im_pele.size[0] * ratio_p), int(im_pele.size[1] * ratio_p)
    im_p_res = im_pele.resize((pw, ph), Image.Resampling.LANCZOS)
    im_p_crop = im_p_res.crop(((pw - WIDTH)//2, (ph - HEIGHT)//2, (pw - WIDTH)//2 + WIDTH, (ph - HEIGHT)//2 + HEIGHT))
    
    # Ajustar tom technicolor dos anos 70
    enh_color = ImageEnhance.Color(im_p_crop).enhance(1.15)
    enh_contrast = ImageEnhance.Contrast(enh_color).enhance(1.10)
    canvas.paste(enh_contrast, (0, 0))
    
    # Inset da Chuteira Puma King no lado direito
    boot_box = (680, 540)
    ratio_b = max(boot_box[0] / im_boot.size[0], boot_box[1] / im_boot.size[1])
    bw, bh = int(im_boot.size[0] * ratio_b), int(im_boot.size[1] * ratio_b)
    im_b_res = im_boot.resize((bw, bh), Image.Resampling.LANCZOS)
    im_b_crop = im_b_res.crop(((bw - boot_box[0])//2, (bh - boot_box[1])//2, (bw - boot_box[0])//2 + boot_box[0], (bh - boot_box[1])//2 + boot_box[1]))
    
    # Overlays escuros para legibilidade cinematográfica
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_over = ImageDraw.Draw(overlay)
    
    # Sombra escura gradual cobrindo o lado direito para abrigar a chuteira e os dados
    for x in range(WIDTH - 850, WIDTH):
        p = (x - (WIDTH - 850)) / 850.0
        alpha = int(240 * (p ** 1.1))
        d_over.line([x, 0, x, HEIGHT], fill=(8, 12, 18, alpha))
        
    # Gradiente na base
    for y in range(700, HEIGHT):
        p = (y - 700) / (HEIGHT - 700)
        alpha = int(230 * (p ** 1.2))
        d_over.line([0, y, WIDTH, y], fill=(6, 8, 12, alpha))
        
    canvas_rgba = canvas.convert("RGBA")
    canvas_rgba.alpha_composite(overlay)
    
    # Colar o quadro da chuteira Puma King no canto direito
    bx = WIDTH - boot_box[0] - 60
    by = 180
    
    # Borda tática do card da chuteira
    d_frame = ImageDraw.Draw(canvas_rgba)
    d_frame.rounded_rectangle([bx - 6, by - 6, bx + boot_box[0] + 6, by + boot_box[1] + 6], radius=10, fill=(14, 19, 26, 240), outline=(*COLOR_RED, 180), width=2)
    canvas_rgba.paste(im_b_crop, (bx, by))
    
    draw = ImageDraw.Draw(canvas_rgba)
    
    # Tag da Chuteira
    f_tag = get_font(13, bold=True)
    draw.rectangle([bx, by + boot_box[1] - 45, bx + boot_box[0], by + boot_box[1]], fill=(14, 19, 26, 230))
    draw.text((bx + boot_box[0]//2, by + boot_box[1] - 22), "A CHUTEIRA DO REI · PUMA KING 1970 (DESIGN ORIGINAL)", fill=(*COLOR_SCARLET, 255), font=f_tag, anchor="mm")
    
    # Overlay estilo Gravação de Câmera de TV ao Vivo no topo
    f_rec = get_font(14, bold=True)
    draw.rectangle([50, 40, 50 + 440, 85], fill=(14, 19, 26, 220), outline=(*COLOR_RED, 160), width=1)
    draw.ellipse([65, 55, 77, 67], fill=(*COLOR_RED, 255))
    draw.text((90, 62), "TRANSMISSÃO AO VIVO VIA SATÉLITE · 1970", fill=(*COLOR_WHITE, 255), font=f_rec, anchor="lm")
    
    # Bloco Informativo de Impacto Inferior Direito
    f_title = get_font(28, bold=True)
    f_sub = get_font(16, bold=False)
    
    iy = by + boot_box[1] + 35
    draw.text((bx, iy), "14 DE JUNHO DE 1970 · ESTÁDIO JALISCO", fill=(*COLOR_RED, 255), font=f_title, anchor="lm")
    draw.text((bx, iy + 36), "Pelé ajoelha no círculo central e amarra os cadarços.", fill=(*COLOR_WHITE, 255), font=f_sub, anchor="lm")
    draw.text((bx, iy + 62), "10 segundos de close da Puma King para 500 milhões de lares.", fill=(*COLOR_GRAY, 250), font=f_sub, anchor="lm")
    
    final_c6 = canvas_rgba.convert("RGB")
    out_path = ATO4_IMG_DIR / "cena_06_traicao_mexico_1970.jpg"
    final_c6.save(out_path, quality=95)
    print(f"✓ Cena 06 salva em: {out_path}")

if __name__ == "__main__":
    compose_cena_05()
    compose_cena_06()
