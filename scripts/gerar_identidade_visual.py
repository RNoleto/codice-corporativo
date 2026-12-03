"""
Gerador da Identidade Visual Oficial · Códice Corporativo
Paleta Oficial Unificada: Vermelho Carimbo Confidencial / Dossiê Noir

Gera:
1. Foto de Perfil (800x800 px) + Preview Circular (Carimbo Confidencial Oficial)
2. Banner do Canal (2560x1440 px) com Safe Area rigorosa (1546x423 px)
3. Marca-d'água do Vídeo (150x150 px PNG transparente)
"""

import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = BASE_DIR / "assets" / "identidade"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

# PALETA CROMÁTICA OFICIAL UNIFICADA · INVESTIGAÇÃO FORENSE & SIGILO
COLOR_RED = (220, 38, 38)            # #DC2626 - Vermelho Carimbo Confidencial Oficial
COLOR_RED_CRIMSON = (185, 28, 28)    # #B91C1C - Carmim Dossiê / Linha Fio Vermelho
COLOR_RED_DARK = (127, 29, 29)       # #7F1D1D - Vinho Profundo / Lacre
COLOR_RED_LIGHT = (252, 165, 165)    # #FCA5A5 - Escarlate Alerta Suave / Destaque
COLOR_WHITE = (248, 250, 252)        # #F8FAFC - Branco Platina
COLOR_GRAY = (148, 163, 184)         # #94A3B8 - Cinza Dossiê
COLOR_ONYX = (9, 12, 16)             # #090C10 - Ônix Profundo

def get_font(size, bold=False, serif=True):
    if serif:
        font_paths = [
            r"C:\Windows\Fonts\georgiab.ttf" if bold else r"C:\Windows\Fonts\georgia.ttf",
            r"C:\Windows\Fonts\cambriab.ttf" if bold else r"C:\Windows\Fonts\cambria.ttc",
        ]
    else:
        font_paths = [
            r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
            r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
        ]
    for p in font_paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except:
                pass
    return ImageFont.load_default()

def gerar_foto_perfil():
    print("🎨 Gerando Foto de Perfil Oficial (Carimbo Dossiê Secreto 800x800)...")
    raw_stamp_path = ASSETS_DIR / "raw_classified_stamp.jpg"
    if not raw_stamp_path.exists():
        raw_stamp_path = ASSETS_DIR / "raw_pfp.jpg"
        
    img = Image.open(raw_stamp_path).convert("RGB")
    w, h = img.size
    min_side = min(w, h)
    cx, cy = w // 2, h // 2
    img_sq = img.crop((cx - min_side // 2, cy - min_side // 2, cx + min_side // 2, cy + min_side // 2))
    
    # Redimensionamento de alta fidelidade
    img_800 = img_sq.resize((800, 800), Image.Resampling.LANCZOS)
    
    # Aprimoramento sutil de contraste e nitidez
    enhancer_contrast = ImageEnhance.Contrast(img_800)
    img_800 = enhancer_contrast.enhance(1.08)
    enhancer_sharp = ImageEnhance.Sharpness(img_800)
    img_800 = enhancer_sharp.enhance(1.15)
    
    out_pfp = ASSETS_DIR / "foto_perfil_800x800.jpg"
    img_800.save(out_pfp, quality=98)
    print(f"✓ Salvo PFP: {out_pfp.name}")
    
    # Gerar versão pré-visualização circular recortada (PNG transparente) com anel vermelho carmim
    mask = Image.new("L", (800, 800), 0)
    d_mask = ImageDraw.Draw(mask)
    d_mask.ellipse((8, 8, 792, 792), fill=255)
    
    ring_img = Image.new("RGBA", (800, 800), (0, 0, 0, 0))
    d_ring = ImageDraw.Draw(ring_img)
    d_ring.ellipse((8, 8, 792, 792), outline=(*COLOR_RED, 255), width=5)
    
    circle_pfp = Image.new("RGBA", (800, 800), (0, 0, 0, 0))
    circle_pfp.paste(img_800, (0, 0), mask=mask)
    circle_pfp.alpha_composite(ring_img)
    
    out_circle = ASSETS_DIR / "foto_perfil_circulo_preview.png"
    circle_pfp.save(out_circle)
    print(f"✓ Salvo preview circular: {out_circle.name}")
    return out_pfp, out_circle

def gerar_banner_canal(bg_filename="raw_investigation_person.jpg", out_name="banner_canal_2560x1440.jpg", qa_name="banner_safe_area_preview.jpg"):
    print(f"🎨 Gerando Banner do Canal com Paleta Vermelho Carimbo ({bg_filename} -> {out_name})...")
    raw_bg_path = ASSETS_DIR / bg_filename
    if not raw_bg_path.exists():
        raw_bg_path = ASSETS_DIR / "raw_banner_bg.jpg"
    bg = Image.open(raw_bg_path).convert("RGB")
    
    # Redimensionar para 2560x1440 preenchendo a tela
    w_target, h_target = 2560, 1440
    orig_w, orig_h = bg.size
    ratio = max(w_target / orig_w, h_target / orig_h)
    new_w, new_h = int(orig_w * ratio), int(orig_h * ratio)
    bg_resized = bg.resize((new_w, new_h), Image.Resampling.LANCZOS)
    
    # Crop centralizado
    crop_x = (new_w - w_target) // 2
    crop_y = (new_h - h_target) // 2
    canvas = bg_resized.crop((crop_x, crop_y, crop_x + w_target, crop_y + h_target)).convert("RGBA")
    
    # Safe Area do YouTube:
    # Largura: 1546px (x: 507 a 2053)
    # Altura: 423px (y: 508 a 931)
    safe_left = 507
    safe_right = 2053
    safe_top = 508
    safe_bottom = 931
    safe_cx = (safe_left + safe_right) // 2
    safe_cy = (safe_top + safe_bottom) // 2
    
    # 1. Aplicar vinheta sombreada suave na faixa horizontal central
    overlay = Image.new("RGBA", (w_target, h_target), (0, 0, 0, 0))
    d_ov = ImageDraw.Draw(overlay)
    
    for dy in range(h_target):
        dist_y = abs(dy - safe_cy)
        if dist_y < 210:
            alpha = int(150 + (1.0 - dist_y / 210.0) * 55) # ~205 max no centro
        elif dist_y < 420:
            p = (dist_y - 210) / 210.0
            alpha = int(150 * (1.0 - p))
        else:
            alpha = 0
        d_ov.line([(0, dy), (w_target, dy)], fill=(*COLOR_ONYX, alpha))
        
    canvas.alpha_composite(overlay)
    
    # 2. Backing escuro sutil focado no bloco de texto da Safe Area para máxima legibilidade
    text_backdrop = Image.new("RGBA", (w_target, h_target), (0, 0, 0, 0))
    d_tb = ImageDraw.Draw(text_backdrop)
    tb_w, tb_h = 1380, 290
    tb_x0, tb_y0 = safe_cx - tb_w // 2, safe_cy - tb_h // 2
    d_tb.rounded_rectangle([tb_x0, tb_y0, tb_x0 + tb_w, tb_y0 + tb_h], radius=24, fill=(9, 12, 16, 110))
    text_backdrop = text_backdrop.filter(ImageFilter.GaussianBlur(18))
    canvas.alpha_composite(text_backdrop)
    
    # Renderização tipográfica na Safe Area
    draw = ImageDraw.Draw(canvas)
    
    f_badge = get_font(18, bold=True, serif=False)
    f_title = get_font(74, bold=True, serif=True)
    f_subtitle = get_font(26, bold=True, serif=False)
    f_footer = get_font(16, bold=False, serif=False)
    
    # 1. Badge superior da safe area (Vermelho Carimbo Confidencial)
    badge_text = "DOSSIÊS DE INVESTIGAÇÃO CORPORATIVA"
    bbox_b = draw.textbbox((0, 0), badge_text, font=f_badge)
    bw = bbox_b[2] - bbox_b[0]
    bx = safe_cx - bw // 2
    by = safe_cy - 120
    
    # Moldura da badge com contorno Vermelho Carimbo
    pad_h = 18
    pad_v = 6
    draw.rectangle([bx - pad_h, by - pad_v, bx + bw + pad_h, by + 24 + pad_v],
                   fill=(14, 19, 26, 230), outline=(*COLOR_RED, 220), width=1)
    draw.text((bx, by + 2), badge_text, fill=(*COLOR_RED_LIGHT, 255), font=f_badge)
    
    # Pontos vermelhos táticos de alerta
    draw.ellipse([bx - pad_h + 6, by + 9, bx - pad_h + 12, by + 15], fill=(*COLOR_RED, 255))
    draw.ellipse([bx + bw + pad_h - 12, by + 9, bx + bw + pad_h - 6, by + 15], fill=(*COLOR_RED, 255))
    
    # 2. Título Monumental: CÓDICE CORPORATIVO (Branco Platina puro sobre sombras ricas)
    title_text = "C Ó D I C E   C O R P O R A T I V O"
    bbox_t = draw.textbbox((0, 0), title_text, font=f_title)
    tw = bbox_t[2] - bbox_t[0]
    tx = safe_cx - tw // 2
    ty = safe_cy - 60
    
    # Sombra rica multidirecional no título (ônix profundo)
    for dx, dy in [(-3, -3), (3, 3), (-3, 3), (3, -3), (0, 4), (0, -4), (4, 0), (-4, 0), (0, 6)]:
        draw.text((tx + dx, ty + dy), title_text, fill=(0, 0, 0, 245), font=f_title)
        
    draw.text((tx, ty), title_text, fill=(*COLOR_WHITE, 255), font=f_title)
    
    # 3. Linha divisória geométrica em Vermelho Carmim (inspirada nos fios vermelhos de investigação)
    line_w = 780
    lx_start = safe_cx - line_w // 2
    lx_end = safe_cx + line_w // 2
    ly = safe_cy + 36
    
    draw.line([(lx_start, ly), (lx_end, ly)], fill=(*COLOR_RED_CRIMSON, 210), width=2)
    # Losango / diamante central vermelho escarlate
    diamond = [
        (safe_cx, ly - 5),
        (safe_cx + 6, ly),
        (safe_cx, ly + 5),
        (safe_cx - 6, ly)
    ]
    draw.polygon(diamond, fill=(*COLOR_RED, 255))
    
    # 4. Slogan Oficial com pontos separadores em vermelho
    sub_parts = ["IMPÉRIOS", "FRAUDES BILIONÁRIAS", "GUERRAS DE MERCADO"]
    dot_symbol = "  ·  "
    full_slogan = "IMPÉRIOS  ·  FRAUDES BILIONÁRIAS  ·  GUERRAS DE MERCADO"
    bbox_s = draw.textbbox((0, 0), full_slogan, font=f_subtitle)
    sw = bbox_s[2] - bbox_s[0]
    sx = safe_cx - sw // 2
    sy = safe_cy + 52
    
    # Sombra no slogan
    for dx, dy in [(-1, -1), (1, 1), (-1, 1), (1, -1), (0, 2)]:
        draw.text((sx + dx, sy + dy), full_slogan, fill=(0, 0, 0, 235), font=f_subtitle)
        
    # Renderização com pontos vermelhos
    curr_x = sx
    for i, part in enumerate(sub_parts):
        draw.text((curr_x, sy), part, fill=(*COLOR_WHITE, 255), font=f_subtitle)
        bbox_part = draw.textbbox((0, 0), part, font=f_subtitle)
        curr_x += (bbox_part[2] - bbox_part[0])
        if i < len(sub_parts) - 1:
            draw.text((curr_x, sy), dot_symbol, fill=(*COLOR_RED, 255), font=f_subtitle)
            bbox_dot = draw.textbbox((0, 0), dot_symbol, font=f_subtitle)
            curr_x += (bbox_dot[2] - bbox_dot[0])
    
    # 5. Tag inferior de formato (sem menção a 4K)
    foot_text = "MINI-DOCUMENTÁRIOS INVESTIGATIVOS"
    bbox_f = draw.textbbox((0, 0), foot_text, font=f_footer)
    fw = bbox_f[2] - bbox_f[0]
    fx = safe_cx - fw // 2
    fy = safe_cy + 98
    
    draw.text((fx, fy), foot_text, fill=(*COLOR_GRAY, 220), font=f_footer)
    
    # Salvar banner final limpo
    banner_final = canvas.convert("RGB")
    out_banner = ASSETS_DIR / out_name
    banner_final.save(out_banner, quality=95)
    print(f"✓ Salvo banner oficial: {out_banner.name}")
    
    # Gerar cópia com marcações visuais da Safe Area para conferência/QA
    qa_canvas = canvas.copy()
    d_qa = ImageDraw.Draw(qa_canvas)
    d_qa.rectangle([safe_left, safe_top, safe_right, safe_bottom], outline=(239, 68, 68, 220), width=3)
    d_qa.text((safe_left + 15, safe_top + 10), "ÁREA SEGURA VISÍVEL EM TODOS OS DISPOSITIVOS (1546 x 423 px)", fill=(239, 68, 68, 255), font=f_badge)
    out_qa = ASSETS_DIR / qa_name
    qa_canvas.convert("RGB").save(out_qa, quality=92)
    print(f"✓ Salvo preview QA Safe Area: {out_qa.name}")
    
    return out_banner, out_qa

def gerar_marca_dagua():
    print("🎨 Gerando Marca-d'água Oficial (Carimbo Confidencial 150x150 PNG)...")
    raw_stamp_path = ASSETS_DIR / "raw_classified_stamp.jpg"
    if not raw_stamp_path.exists():
        raw_stamp_path = ASSETS_DIR / "marca_dagua_carimbo_150x150.png"
        
    img = Image.open(raw_stamp_path).convert("RGB")
    w, h = img.size
    min_side = min(w, h)
    cx, cy = w // 2, h // 2
    img_sq = img.crop((cx - min_side // 2, cy - min_side // 2, cx + min_side // 2, cy + min_side // 2))
    
    wm_150 = img_sq.resize((150, 150), Image.Resampling.LANCZOS)
    enh_c = ImageEnhance.Contrast(wm_150).enhance(1.10)
    enh_s = ImageEnhance.Sharpness(enh_c).enhance(1.15)
    
    wm_mask = Image.new("L", (150, 150), 0)
    d_wm = ImageDraw.Draw(wm_mask)
    d_wm.ellipse((3, 3, 147, 147), fill=255)
    
    wm_ring = Image.new("RGBA", (150, 150), (0, 0, 0, 0))
    d_wr = ImageDraw.Draw(wm_ring)
    d_wr.ellipse((3, 3, 147, 147), outline=(*COLOR_RED, 255), width=2)
    
    # Selo de ação "INSCREVER" em barra inferior vermelha
    sub_tag = Image.new("RGBA", (150, 150), (0, 0, 0, 0))
    d_tag = ImageDraw.Draw(sub_tag)
    d_tag.rectangle([25, 118, 125, 140], fill=(*COLOR_RED_CRIMSON, 240), outline=(*COLOR_RED, 255), width=1)
    
    try:
        f_sub = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 10)
    except:
        f_sub = ImageFont.load_default()
        
    tb = d_tag.textbbox((0, 0), "INSCREVER", font=f_sub)
    tw = tb[2] - tb[0]
    d_tag.text(((150 - tw) // 2, 123), "INSCREVER", fill=(255, 255, 255, 255), font=f_sub)
    
    wm_final = Image.new("RGBA", (150, 150), (0, 0, 0, 0))
    wm_final.paste(enh_s, (0, 0), mask=wm_mask)
    wm_final.alpha_composite(wm_ring)
    wm_final.alpha_composite(sub_tag)
    
    out_watermark = ASSETS_DIR / "marca_dagua_video_150x150.png"
    wm_final.save(out_watermark)
    print(f"✓ Salvo marca-d'água oficial: {out_watermark.name}")
    return out_watermark

def main():
    print("=== GERANDO IDENTIDADE VISUAL UNIFICADA (PALETA VERMELHO CARIMBO) ===")
    gerar_foto_perfil()
    # Banner Oficial Escolhido: Com o Investigador analisando o mural
    gerar_banner_canal(
        bg_filename="raw_investigation_person.jpg",
        out_name="banner_canal_2560x1440.jpg",
        qa_name="banner_safe_area_preview.jpg"
    )
    # Variante de backup: Mesa de investigação vazia
    gerar_banner_canal(
        bg_filename="raw_investigation_empty_desk.jpg",
        out_name="banner_canal_mesa_2560x1440.jpg",
        qa_name="banner_mesa_safe_area_preview.jpg"
    )
    gerar_marca_dagua()
    print("🎉 Todos os arquivos da identidade visual vermelha foram gerados com sucesso!")

if __name__ == "__main__":
    main()
