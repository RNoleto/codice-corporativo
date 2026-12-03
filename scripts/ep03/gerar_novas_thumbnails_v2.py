"""
Gerador de Miniaturas de Alto Impacto (V2) · Códice Corporativo
Cria 4 variações de thumbnails de nível profissional com foco em CTR brutal:
1. Opção 1: 'ELA ENGANOU O MUNDO' (Estilo MagnatesMedia / Documentário de Crime)
2. Opção 2: '9 BILHÕES NO LIXO' (Estilo Escândalo Financeiro / Cifra Gigante)
3. Opção 3: 'O CLONE DE STEVE JOBS' (Duelo Heráldico Jobs vs Holmes)
4. Opção 4: 'A MAIOR FARSA' (Estilo Netflix / Selo de Evidência Federal)
"""

import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep03"
BRAIN_DIR = Path(r"C:\Users\ramon\.gemini\antigravity-cli\brain\49eadb30-05f3-4f2d-8c1c-f666b869a302")

WIDTH = 1920
HEIGHT = 1080

COLOR_YELLOW = (255, 234, 0)   # #FFEA00 Hi-Vis Yellow
COLOR_WHITE = (255, 255, 255)
COLOR_RED = (220, 38, 38)       # #DC2626
COLOR_GOLD = (234, 179, 8)
COLOR_CYAN = (56, 189, 248)

def get_font(size, bold=True):
    paths = [
        r"C:\Windows\Fonts\impact.ttf",
        r"C:\Windows\Fonts\arialbd.ttf",
        r"C:\Windows\Fonts\segoeuib.ttf",
    ]
    for p in paths:
        if Path(p).exists():
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()

def draw_3d_text(draw, x, y, text, font, fill_color, shadow_offset=8, shadow_color=(0, 0, 0), anchor="mm"):
    # Sombra profunda 3D em camadas
    for ox in range(-shadow_offset, shadow_offset + 1):
        for oy in range(-shadow_offset, shadow_offset + 1):
            if ox != 0 or oy != 0:
                draw.text((x + ox, y + oy), text, fill=shadow_color, font=font, anchor=anchor)
    draw.text((x, y), text, fill=fill_color, font=font, anchor=anchor)

def fit_to_canvas(im, target_w, target_h):
    ratio = max(target_w / im.width, target_h / im.height)
    new_w, new_h = int(im.width * ratio), int(im.height * ratio)
    resized = im.resize((new_w, new_h), Image.Resampling.LANCZOS)
    left = (new_w - target_w) // 2
    top = (new_h - target_h) // 2
    return resized.crop((left, top, left + target_w, top + target_h))

# ─── OPÇÃO 1: "ELA ENGANOU O MUNDO" (ESTILO MAGNATES MEDIA) ───
def make_thumb_v2_opcao1():
    base_p = BRAIN_DIR / "c1_b_ajustado.jpg"
    im = Image.open(base_p).convert("RGB")
    im = fit_to_canvas(im, WIDTH, HEIGHT)
    
    # Tratamento agressivo: contraste e nitidez nos olhos e cápsula
    im = ImageEnhance.Contrast(im).enhance(1.28)
    im = ImageEnhance.Sharpness(im).enhance(1.40)
    
    canvas = im.convert("RGBA")
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_over = ImageDraw.Draw(overlay)
    
    # Vinheta dramática na esquerda para o texto
    for x in range(WIDTH):
        if x < 1150:
            a = int(245 * (1.0 - (x / 1150.0)**1.6))
            d_over.line([(x, 0), (x, HEIGHT)], fill=(4, 6, 10, a))
            
    # Glow vermelho sutil na borda inferior
    for y in range(HEIGHT - 220, HEIGHT):
        a = int(120 * ((y - (HEIGHT - 220)) / 220.0))
        d_over.line([(0, y), (WIDTH, y)], fill=(180, 20, 20, a))
        
    canvas.alpha_composite(overlay)
    draw = ImageDraw.Draw(canvas)
    
    # Tag de Topo Esquerda: "HISTÓRIA REAL"
    f_tag = get_font(30, bold=True)
    draw.rounded_rectangle([70, 60, 70 + 260, 60 + 60], radius=8, fill=(220, 38, 38, 245), outline=COLOR_WHITE, width=2)
    draw.text((70 + 130, 60 + 30), "HISTÓRIA REAL", fill=COLOR_WHITE, font=f_tag, anchor="mm")
    
    # Badge ao lado: "ESCÂNDALO"
    draw.rounded_rectangle([350, 60, 350 + 260, 60 + 60], radius=8, fill=(12, 16, 24, 230), outline=COLOR_GOLD, width=2)
    draw.text((350 + 130, 60 + 30), "US$ 9 BILHÕES", fill=COLOR_GOLD, font=f_tag, anchor="mm")
    
    # Textos Gigantes
    f_huge1 = get_font(148, bold=True)
    f_huge2 = get_font(132, bold=True)
    
    draw_3d_text(draw, 560, HEIGHT - 290, "ELA ENGANOU", f_huge1, COLOR_YELLOW, shadow_offset=9)
    draw_3d_text(draw, 560, HEIGHT - 130, "O MUNDO", f_huge2, COLOR_WHITE, shadow_offset=9)
    
    # Seta ou Badge indicativo na cápsula de sangue
    # Desenhar círculo de destaque na mão segurando a cápsula
    # Posição aproximada da cápsula em c1_b_ajustado: em torno de (1380, 650)
    draw.ellipse([1280, 560, 1500, 780], outline=(255, 40, 40, 240), width=4)
    # Tag apontando para o Nanotainer
    f_nano = get_font(26, bold=True)
    draw.rounded_rectangle([1300, 510, 1300 + 240, 510 + 46], radius=6, fill=(220, 38, 38, 240), outline=COLOR_WHITE, width=2)
    draw.text((1300 + 120, 510 + 23), "1 GOTA = FARSA", fill=COLOR_WHITE, font=f_nano, anchor="mm")
    
    # Moldura fina dourada
    draw.rectangle([0, 0, WIDTH - 1, HEIGHT - 1], outline=COLOR_RED, width=5)
    
    out = canvas.convert("RGB")
    out.save(EP_DIR / "thumb_v2_opcao1_ela_enganou.jpg", "JPEG", quality=95)
    out.save(BRAIN_DIR / "thumb_v2_opcao1_ela_enganou.jpg", "JPEG", quality=95)
    print("✓ Opção 1 gerada: thumb_v2_opcao1_ela_enganou.jpg")
    return out

# ─── OPÇÃO 2: "9 BILHÕES NO LIXO" (ESTILO CIFRA GIGANTE) ───
def make_thumb_v2_opcao2():
    base_p = BRAIN_DIR / "elizabeth_holmes_nanotainer_1795193900892.jpg"
    im = Image.open(base_p).convert("RGB")
    im = fit_to_canvas(im, WIDTH, HEIGHT)
    
    im = ImageEnhance.Contrast(im).enhance(1.32)
    im = ImageEnhance.Sharpness(im).enhance(1.45)
    
    canvas = im.convert("RGBA")
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_over = ImageDraw.Draw(overlay)
    
    # Escurecimento dramático da metade esquerda
    for x in range(WIDTH):
        if x < 1200:
            a = int(250 * (1.0 - (x / 1200.0)**1.5))
            d_over.line([(x, 0), (x, HEIGHT)], fill=(5, 6, 10, a))
            
    canvas.alpha_composite(overlay)
    draw = ImageDraw.Draw(canvas)
    
    # Badge Superior
    f_badge = get_font(30, bold=True)
    draw.rounded_rectangle([70, 60, 70 + 380, 60 + 60], radius=8, fill=(220, 38, 38, 245), outline=COLOR_WHITE, width=2)
    draw.text((70 + 190, 60 + 30), "VALE DO SILÍCIO", fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    # Cifra Monstruosa
    f_num = get_font(180, bold=True)
    f_word = get_font(136, bold=True)
    f_sub = get_font(52, bold=True)
    
    draw_3d_text(draw, 540, 420, "US$ 9 BILHÕES", f_num, COLOR_YELLOW, shadow_offset=10)
    draw_3d_text(draw, 540, 600, "NO LIXO", f_word, COLOR_WHITE, shadow_offset=9)
    
    # Carimbo vermelho inclinado "GOLPE"
    stamp = Image.new("RGBA", (450, 120), (0, 0, 0, 0))
    d_s = ImageDraw.Draw(stamp)
    d_s.rounded_rectangle([10, 10, 440, 110], radius=12, fill=(220, 38, 38, 220), outline=COLOR_WHITE, width=4)
    d_s.text((225, 60), "100% FRAUDE", fill=COLOR_WHITE, font=get_font(46, bold=True), anchor="mm")
    stamp_rot = stamp.rotate(12, resample=Image.Resampling.BICUBIC, expand=True)
    canvas.alpha_composite(stamp_rot, (680, 720))
    
    draw = ImageDraw.Draw(canvas)
    draw_3d_text(draw, 450, HEIGHT - 120, "O CASO THERANOS", f_sub, COLOR_GOLD, shadow_offset=5)
    
    draw.rectangle([0, 0, WIDTH - 1, HEIGHT - 1], outline=COLOR_GOLD, width=5)
    
    out = canvas.convert("RGB")
    out.save(EP_DIR / "thumb_v2_opcao2_9_bilhoes_lixo.jpg", "JPEG", quality=95)
    out.save(BRAIN_DIR / "thumb_v2_opcao2_9_bilhoes_lixo.jpg", "JPEG", quality=95)
    print("✓ Opção 2 gerada: thumb_v2_opcao2_9_bilhoes_lixo.jpg")
    return out

# ─── OPÇÃO 3: "O CLONE DE JOBS" (ESTILO DUELO E RIVALIDADE) ───
def make_thumb_v2_opcao3():
    base_p = BRAIN_DIR / "split_jobs_vs_holmes.jpg"
    im = Image.open(base_p).convert("RGB")
    im = fit_to_canvas(im, WIDTH, HEIGHT)
    
    im = ImageEnhance.Contrast(im).enhance(1.25)
    im = ImageEnhance.Sharpness(im).enhance(1.35)
    
    canvas = im.convert("RGBA")
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_over = ImageDraw.Draw(overlay)
    
    # Rachadura de luz divisória no centro (cx = 960)
    cx = WIDTH // 2
    for offset in range(-35, 36):
        a = int(180 * (1.0 - abs(offset) / 35.0))
        col = (56, 189, 248) if offset < 0 else (220, 38, 38)
        d_over.line([(cx + offset, 0), (cx + offset, HEIGHT)], fill=(*col, a))
    d_over.line([(cx, 0), (cx, HEIGHT)], fill=(255, 255, 255, 240), width=4)
    
    # Vinheta escura na base para tipografia
    for y in range(HEIGHT - 340, HEIGHT):
        a = int(245 * ((y - (HEIGHT - 340)) / 340.0)**1.2)
        d_over.line([(0, y), (WIDTH, y)], fill=(6, 8, 12, a))
        
    canvas.alpha_composite(overlay)
    draw = ImageDraw.Draw(canvas)
    
    # Badges nos cantos superiores
    f_badge = get_font(34, bold=True)
    # Esquerda: STEVE JOBS (Azul/Gênio)
    draw.rounded_rectangle([70, 60, 70 + 320, 60 + 64], radius=8, fill=(10, 20, 35, 235), outline=COLOR_CYAN, width=3)
    draw.text((70 + 160, 60 + 32), "O ORIGINAL", fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    # Direita: ELIZABETH HOLMES (Vermelho/Fraude)
    draw.rounded_rectangle([WIDTH - 70 - 320, 60, WIDTH - 70, 60 + 64], radius=8, fill=(35, 10, 15, 235), outline=COLOR_RED, width=3)
    draw.text((WIDTH - 70 - 160, 60 + 32), "A CÓPIA FALSA", fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    # Textos Centrais na Base
    f_title1 = get_font(138, bold=True)
    f_title2 = get_font(98, bold=True)
    
    draw_3d_text(draw, cx, HEIGHT - 210, "O CLONE DE JOBS", f_title1, COLOR_YELLOW, shadow_offset=9)
    draw_3d_text(draw, cx, HEIGHT - 90, "A FARSA DE 9 BILHÕES", f_title2, COLOR_WHITE, shadow_offset=8)
    
    draw.rectangle([0, 0, WIDTH - 1, HEIGHT - 1], outline=COLOR_RED, width=5)
    
    out = canvas.convert("RGB")
    out.save(EP_DIR / "thumb_v2_opcao3_clone_jobs.jpg", "JPEG", quality=95)
    out.save(BRAIN_DIR / "thumb_v2_opcao3_clone_jobs.jpg", "JPEG", quality=95)
    print("✓ Opção 3 gerada: thumb_v2_opcao3_clone_jobs.jpg")
    return out

# ─── OPÇÃO 4: "A MAIOR FARSA" (ESTILO NETFLIX CRIME) ───
def make_thumb_v2_opcao4():
    base_p = BRAIN_DIR / "c5_b_holmes_courtroom_1795196552022.jpg"
    im = Image.open(base_p).convert("RGB")
    im = fit_to_canvas(im, WIDTH, HEIGHT)
    
    im = ImageEnhance.Contrast(im).enhance(1.28)
    im = ImageEnhance.Sharpness(im).enhance(1.40)
    
    canvas = im.convert("RGBA")
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_over = ImageDraw.Draw(overlay)
    
    # Vinheta dramática na esquerda
    for x in range(WIDTH):
        if x < 1250:
            a = int(245 * (1.0 - (x / 1250.0)**1.5))
            d_over.line([(x, 0), (x, HEIGHT)], fill=(4, 6, 8, a))
            
    canvas.alpha_composite(overlay)
    draw = ImageDraw.Draw(canvas)
    
    # Tarja superior
    f_top = get_font(28, bold=True)
    draw.rounded_rectangle([70, 60, 70 + 360, 60 + 58], radius=6, fill=(185, 28, 28, 240), outline=COLOR_WHITE, width=2)
    draw.text((70 + 180, 60 + 29), "JULGAMENTO HISTÓRICO", fill=COLOR_WHITE, font=f_top, anchor="mm")
    
    # Tipografia de Impacto
    f_h1 = get_font(160, bold=True)
    f_h2 = get_font(110, bold=True)
    f_sub = get_font(44, bold=True)
    
    draw_3d_text(draw, 540, HEIGHT - 310, "A MAIOR", f_h1, COLOR_WHITE, shadow_offset=9)
    draw_3d_text(draw, 540, HEIGHT - 170, "FARSA", f_h1, (239, 68, 68), shadow_offset=9)
    draw_3d_text(draw, 540, HEIGHT - 60, "CONDENADA A 11 ANOS DE PRISÃO", f_sub, COLOR_YELLOW, shadow_offset=5)
    
    draw.rectangle([0, 0, WIDTH - 1, HEIGHT - 1], outline=(220, 38, 38), width=5)
    
    out = canvas.convert("RGB")
    out.save(EP_DIR / "thumb_v2_opcao4_maior_farsa.jpg", "JPEG", quality=95)
    out.save(BRAIN_DIR / "thumb_v2_opcao4_maior_farsa.jpg", "JPEG", quality=95)
    print("✓ Opção 4 gerada: thumb_v2_opcao4_maior_farsa.jpg")
    return out

def main():
    print("Gerando as 4 novas variações de Thumbnail V2 de Alto CTR...")
    make_thumb_v2_opcao1()
    make_thumb_v2_opcao2()
    make_thumb_v2_opcao3()
    make_thumb_v2_opcao4()
    print("\n🎉 Todas as 4 variações foram geradas com sucesso!")

if __name__ == "__main__":
    main()
