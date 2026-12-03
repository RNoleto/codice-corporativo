"""
Compositor das Cenas do Ato 5 · Códice Corporativo
Episódio 01 · A Guerra dos Irmãos Dassler (Adidas vs Puma)
Identidade Visual: Vermelho Carimbo Confidencial (#DC2626) & Ônix Profundo
"""

import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps

BASE_DIR = Path(__file__).resolve().parent.parent
ATO5_IMG_DIR = BASE_DIR / "producao" / "ato5" / "imagens"
ASSETS_DIR = BASE_DIR / "assets" / "identidade"

ATO5_IMG_DIR.mkdir(parents=True, exist_ok=True)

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

def draw_corner_brackets(draw, x0, y0, x1, y1, arm_len=30, thickness=2, color=COLOR_RED):
    draw.line([x0, y0, x0 + arm_len, y0], fill=color, width=thickness)
    draw.line([x0, y0, x0, y0 + arm_len], fill=color, width=thickness)
    draw.line([x1, y0, x1 - arm_len, y0], fill=color, width=thickness)
    draw.line([x1, y0, x1, y0 + arm_len], fill=color, width=thickness)
    draw.line([x0, y1, x0 + arm_len, y1], fill=color, width=thickness)
    draw.line([x0, y1, x0, y1 - arm_len], fill=color, width=thickness)
    draw.line([x1, y1, x1 - arm_len, y1], fill=color, width=thickness)
    draw.line([x1, y1, x1, y1 - arm_len], fill=color, width=thickness)

def fit_to_canvas(img, target_w=WIDTH, target_h=HEIGHT):
    orig_w, orig_h = img.size
    ratio = max(target_w / orig_w, target_h / orig_h)
    new_w, new_h = int(orig_w * ratio), int(orig_h * ratio)
    resized = img.resize((new_w, new_h), Image.Resampling.LANCZOS)
    left = (new_w - target_w) // 2
    top = (new_h - target_h) // 2
    return resized.crop((left, top, left + target_w, top + target_h))

def compose_cena_01():
    print("Compondo Cena 01: Os Cantos Extremos do Cemitério...")
    raw_path = ATO5_IMG_DIR / "capa_ato5_arte_pura.jpg"
    raw = Image.open(raw_path).convert("RGB")
    canvas = fit_to_canvas(raw)
    
    # Tratamento fúnebre cinematográfico (aumentar nitidez, contraste sutil)
    enh_c = ImageEnhance.Contrast(canvas).enhance(1.08)
    enh_s = ImageEnhance.Sharpness(enh_c).enhance(1.20)
    
    # Vinheta sutil nas bordas
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_over = ImageDraw.Draw(overlay)
    
    # Topo escurecido para HUD
    for y in range(160):
        alpha = int(140 * (1.0 - y / 160.0) ** 1.5)
        d_over.line([0, y, WIDTH, y], fill=(6, 8, 12, alpha))
        
    # Base sutilmente escurecida
    for y in range(HEIGHT - 120, HEIGHT):
        p = (y - (HEIGHT - 120)) / 120.0
        alpha = int(130 * p)
        d_over.line([0, y, WIDTH, y], fill=(6, 8, 12, alpha))
        
    comp = enh_s.convert("RGBA")
    comp.alpha_composite(overlay)
    
    out_path = ATO5_IMG_DIR / "cena_01_mortes_sepulturas_opostas.jpg"
    comp.convert("RGB").save(out_path, quality=95)
    print(f"✓ Cena 01 salva em: {out_path.name}")

def compose_cena_04_end_screen():
    print("Compondo Cena 04: A Lição Moral & End Screen...")
    # Base cinematográfica do cemitério em fade crepuscular
    raw_path = ATO5_IMG_DIR / "capa_ato5_arte_pura.jpg"
    raw = Image.open(raw_path).convert("RGB")
    canvas = fit_to_canvas(raw)
    
    # Escurecimento substancial para receber a UI de End Screen
    dimmed = ImageEnhance.Brightness(canvas).enhance(0.40)
    blurred = dimmed.filter(ImageFilter.GaussianBlur(radius=4))
    comp = blurred.convert("RGBA")
    
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_over = ImageDraw.Draw(overlay)
    
    # Gradiente profundo nas bordas e centro
    for y in range(HEIGHT):
        d_over.line([0, y, WIDTH, y], fill=(8, 11, 16, 175))
        
    comp.alpha_composite(overlay)
    draw = ImageDraw.Draw(comp)
    
    margin = 50
    draw.rectangle([margin, margin, WIDTH - margin, HEIGHT - margin], outline=(*COLOR_RED, 80), width=1)
    draw_corner_brackets(draw, margin, margin, WIDTH - margin, HEIGHT - margin, arm_len=36, thickness=3, color=(*COLOR_RED, 230))
    
    # 1. Header Superior Centralizado
    f_badge = get_font(13, bold=True)
    f_title = get_font(34, bold=True, serif=True)
    f_sub = get_font(16, bold=False)
    
    # Tag vermelha central
    tag_w = 260
    draw.rectangle([WIDTH//2 - tag_w//2, margin + 25, WIDTH//2 + tag_w//2, margin + 55], fill=(22, 10, 10, 230), outline=(*COLOR_RED, 200), width=1)
    draw.text((WIDTH//2, margin + 40), "DOSSIÊ CONFIDENCIAL CONCLUÍDO", fill=(*COLOR_SCARLET, 255), font=f_badge, anchor="mm")
    
    draw.text((WIDTH//2, margin + 90), "CÓDICE CORPORATIVO", fill=(*COLOR_WHITE, 255), font=f_title, anchor="mm")
    draw.text((WIDTH//2, margin + 125), "A Anatomia do Poder, da Ganância e dos Grandes Negócios", fill=(*COLOR_GRAY, 230), font=f_sub, anchor="mm")
    
    # Linha divisória horizontal central
    draw.line([WIDTH//2 - 280, margin + 148, WIDTH//2 + 280, margin + 148], fill=(*COLOR_RED, 180), width=2)
    
    # Frase de impacto moral
    f_moral = get_font(17, bold=True)
    draw.text((WIDTH//2, margin + 175), "“O sucesso material é incapaz de comprar a paz de espírito.”", fill=(*COLOR_SCARLET, 240), font=f_moral, anchor="mm")
    
    # 2. Inserir Avatar Oficial Circular no Centro (entre os cards)
    avatar_path = ASSETS_DIR / "foto_perfil_800x800.jpg"
    if avatar_path.exists():
        av_img = Image.open(avatar_path).convert("RGBA")
        av_size = 140
        av_res = av_img.resize((av_size, av_size), Image.Resampling.LANCZOS)
        
        # Máscara circular
        mask = Image.new("L", (av_size, av_size), 0)
        d_mask = ImageDraw.Draw(mask)
        d_mask.ellipse([0, 0, av_size, av_size], fill=255)
        
        av_x = WIDTH//2 - av_size//2
        av_y = 480
        
        # Borda brilhante ao redor do avatar
        draw.ellipse([av_x - 6, av_y - 6, av_x + av_size + 6, av_y + av_size + 6], outline=(*COLOR_RED, 240), width=3)
        draw.ellipse([av_x - 12, av_y - 12, av_x + av_size + 12, av_y + av_size + 12], outline=(*COLOR_RED, 90), width=1)
        
        comp.paste(av_res, (av_x, av_y), mask)
        
        f_sub_cta = get_font(14, bold=True)
        f_sub_hint = get_font(11, bold=False)
        draw.text((WIDTH//2, av_y + av_size + 24), "INSCREVA-SE NO CANAL", fill=(*COLOR_WHITE, 255), font=f_sub_cta, anchor="mm")
        draw.text((WIDTH//2, av_y + av_size + 44), "Novos dossiês todas as semanas", fill=(*COLOR_GRAY, 220), font=f_sub_hint, anchor="mm")
        
    # 3. Dois Boxes de Recomendação (Slots de Vídeo End Screen 16:9)
    # Box Esquerdo (Vídeo Recomendado)
    card_w = 480
    card_h = 270
    card_y = 400
    
    card1_x = 130
    draw.rectangle([card1_x, card_y, card1_x + card_w, card_y + card_h], fill=(14, 19, 26, 210), outline=(*COLOR_RED, 160), width=2)
    draw_corner_brackets(draw, card1_x, card_y, card1_x + card_w, card_y + card_h, arm_len=20, thickness=2, color=(*COLOR_RED, 240))
    
    f_card_tag = get_font(12, bold=True)
    f_card_desc = get_font(15, bold=True)
    f_card_sub = get_font(12, bold=False)
    
    # Tag no card 1
    draw.rectangle([card1_x + 18, card_y + 18, card1_x + 200, card_y + 44], fill=(22, 10, 10, 240), outline=(*COLOR_RED, 180), width=1)
    draw.text((card1_x + 26, card_y + 31), "DOSSIÊ RECOMENDADO", fill=(*COLOR_SCARLET, 255), font=f_card_tag, anchor="lm")
    
    draw.text((card1_x + card_w//2, card_y + card_h//2), "VÍDEO MAIS RECENTE", fill=(*COLOR_WHITE, 240), font=f_card_desc, anchor="mm")
    draw.text((card1_x + card_w//2, card_y + card_h//2 + 28), "Clique para assistir", fill=(*COLOR_GRAY, 200), font=f_card_sub, anchor="mm")
    
    # Box Direito (Playlist ou Dossiê em Alta)
    card2_x = WIDTH - 130 - card_w
    draw.rectangle([card2_x, card_y, card2_x + card_w, card_y + card_h], fill=(14, 19, 26, 210), outline=(*COLOR_RED, 160), width=2)
    draw_corner_brackets(draw, card2_x, card_y, card2_x + card_w, card_y + card_h, arm_len=20, thickness=2, color=(*COLOR_RED, 240))
    
    # Tag no card 2
    draw.rectangle([card2_x + 18, card_y + 18, card2_x + 180, card_y + 44], fill=(22, 10, 10, 240), outline=(*COLOR_RED, 180), width=1)
    draw.text((card2_x + 26, card_y + 31), "SÉRIES & PLAYLISTS", fill=(*COLOR_SCARLET, 255), font=f_card_tag, anchor="lm")
    
    draw.text((card2_x + card_w//2, card_y + card_h//2), "A GUERRA DOS IRMÃOS DASSLER", fill=(*COLOR_WHITE, 240), font=f_card_desc, anchor="mm")
    draw.text((card2_x + card_w//2, card_y + card_h//2 + 28), "Episódio Completo em 5 Atos", fill=(*COLOR_GRAY, 200), font=f_card_sub, anchor="mm")
    
    # 4. Rodapé Inferior
    f_foot = get_font(12, bold=False)
    draw.text((WIDTH//2, HEIGHT - margin - 25), "CÓDICE CORPORATIVO · TODOS OS DIREITOS RESERVADOS · INVESTIGAÇÕES HISTÓRICAS DE MERCADO", fill=(*COLOR_GRAY, 190), font=f_foot, anchor="mm")
    
    out_path = ATO5_IMG_DIR / "cena_04_licao_moral_encerramento.jpg"
    comp.convert("RGB").save(out_path, quality=95)
    print(f"✓ Cena 04 (End Screen) salva em: {out_path.name}")

def main():
    print("=== PROCESSANDO TODAS AS IMAGENS DO ATO 5 ===")
    compose_cena_01()
    compose_cena_04_end_screen()
    print("✓ Composição de imagens concluída com sucesso.")

if __name__ == "__main__":
    main()
