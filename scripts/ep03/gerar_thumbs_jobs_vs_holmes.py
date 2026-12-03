"""
Gerador de Miniaturas Especiais: Steve Jobs vs. Elizabeth Holmes · Códice Corporativo
Cria 4 variações de thumbnails explorando o contraste entre Steve Jobs e Elizabeth Holmes:
1. Opção 1: 'O CLONE DE STEVE JOBS' (Duelo com Colisão de Luz Térmica Azul vs Vermelho)
2. Opção 2: 'ELA TENTOU SER ELE' (Estilo Investigativo: A Mesma Gola Alta, Mas Condenada)
3. Opção 3: 'GÊNIO VS GOLPISTA' (Confronto Direto: iPhone vs 11 Anos de Prisão)
4. Opção 4: 'A FALSA HERDEIRA' (Jobs como Mito ao Fundo e Holmes na Fraude)
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep03"
ACERVO_DIR = EP_DIR / "acervo_bruto"
BRAIN_DIR = Path(r"C:\Users\ramon\.gemini\antigravity-cli\brain\49eadb30-05f3-4f2d-8c1c-f666b869a302")

WIDTH = 1920
HEIGHT = 1080

COLOR_YELLOW = (255, 234, 0)   # #FFEA00 Hi-Vis Yellow
COLOR_WHITE = (255, 255, 255)
COLOR_RED = (220, 38, 38)       # #DC2626 Carmine
COLOR_CYAN = (56, 189, 248)     # #38BDF8 Apple Cool Blue
COLOR_GOLD = (234, 179, 8)      # #EAB308 Amber Gold
COLOR_DARK = (8, 10, 16)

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
    for ox in range(-shadow_offset, shadow_offset + 1):
        for oy in range(-shadow_offset, shadow_offset + 1):
            if ox != 0 or oy != 0:
                draw.text((x + ox, y + oy), text, fill=shadow_color, font=font, anchor=anchor)
    draw.text((x, y), text, fill=fill_color, font=font, anchor=anchor)

def crop_and_fit(im, target_w, target_h, top_focus=0.2):
    ratio = max(target_w / im.width, target_h / im.height)
    new_w, new_h = int(im.width * ratio), int(im.height * ratio)
    resized = im.resize((new_w, new_h), Image.Resampling.LANCZOS)
    left = (new_w - target_w) // 2
    top = int((new_h - target_h) * top_focus)
    top = max(0, min(top, new_h - target_h))
    return resized.crop((left, top, left + target_w, top + target_h))

# ─── OPÇÃO 1: "O CLONE DE STEVE JOBS" (DUELO DE LUZ TÉRMICA AZUL VS VERMELHO) ───
def make_jobs_v1():
    half_w = WIDTH // 2
    
    # 1. Carregar Jobs
    jobs_raw = Image.open(ACERVO_DIR / "steve_jobs.jpg").convert("RGB")
    jobs_fit = crop_and_fit(jobs_raw, half_w, HEIGHT, top_focus=0.10)
    jobs_enh = ImageEnhance.Contrast(jobs_fit).enhance(1.25)
    jobs_enh = ImageEnhance.Sharpness(jobs_enh).enhance(1.35)
    
    # 2. Carregar Holmes
    holmes_raw = Image.open(BRAIN_DIR / "c1_b_ajustado.jpg").convert("RGB")
    holmes_fit = crop_and_fit(holmes_raw, half_w, HEIGHT, top_focus=0.08)
    holmes_enh = ImageEnhance.Contrast(holmes_fit).enhance(1.30)
    holmes_enh = ImageEnhance.Sharpness(holmes_enh).enhance(1.40)
    
    canvas = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 255))
    canvas.paste(jobs_enh, (0, 0))
    canvas.paste(holmes_enh, (half_w, 0))
    
    # Overlay de iluminação e vinhetas
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_over = ImageDraw.Draw(overlay)
    
    # Lado esquerdo (Jobs): Tint azul frio sutil
    overlay_blue = Image.new("RGBA", (half_w, HEIGHT), (14, 165, 233, 40))
    overlay.paste(overlay_blue, (0, 0), overlay_blue)
    
    # Lado direito (Holmes): Tint vermelho carmim sutil
    overlay_red = Image.new("RGBA", (half_w, HEIGHT), (220, 38, 38, 45))
    overlay.paste(overlay_red, (half_w, 0), overlay_red)
    
    # Linha divisória de choque central (half_w = 960)
    cx = half_w
    for offset in range(-30, 31):
        a = int(190 * (1.0 - abs(offset) / 30.0))
        col = COLOR_CYAN if offset < 0 else COLOR_RED
        d_over.line([(cx + offset, 0), (cx + offset, HEIGHT)], fill=(*col, a))
    d_over.line([(cx, 0), (cx, HEIGHT)], fill=(255, 255, 255, 245), width=4)
    
    # Vinheta inferior profunda para garantir leitura de texto
    for y in range(HEIGHT - 350, HEIGHT):
        a = int(245 * ((y - (HEIGHT - 350)) / 350.0)**1.3)
        d_over.line([(0, y), (WIDTH, y)], fill=(6, 8, 12, a))
        
    # Vinheta superior leve
    for y in range(130):
        a = int(180 * (1.0 - y / 130.0))
        d_over.line([(0, y), (WIDTH, y)], fill=(6, 8, 12, a))
        
    canvas.alpha_composite(overlay)
    draw = ImageDraw.Draw(canvas)
    
    # Badges do Topo
    f_badge = get_font(32, bold=True)
    # Esquerda: STEVE JOBS (Azul)
    draw.rounded_rectangle([70, 50, 70 + 320, 50 + 64], radius=8, fill=(10, 20, 35, 235), outline=COLOR_CYAN, width=3)
    draw.text((70 + 160, 50 + 32), "O ORIGINAL", fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    # Direita: ELIZABETH HOLMES (Vermelho)
    draw.rounded_rectangle([WIDTH - 70 - 320, 50, WIDTH - 70, 50 + 64], radius=8, fill=(35, 10, 15, 235), outline=COLOR_RED, width=3)
    draw.text((WIDTH - 70 - 160, 50 + 32), "A CÓPIA FALSA", fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    # Tag Central: "HISTÓRIA REAL"
    f_tag = get_font(24, bold=True)
    draw.rounded_rectangle([cx - 120, 44, cx + 120, 44 + 50], radius=6, fill=(185, 28, 28, 245), outline=COLOR_WHITE, width=2)
    draw.text((cx, 44 + 25), "HISTÓRIA REAL", fill=COLOR_WHITE, font=f_tag, anchor="mm")
    
    # Tipografia Gigante na Base
    f_h1 = get_font(145, bold=True)
    f_h2 = get_font(110, bold=True)
    f_sub = get_font(42, bold=True)
    
    draw_3d_text(draw, cx, HEIGHT - 240, "O CLONE DE JOBS", f_h1, COLOR_YELLOW, shadow_offset=10)
    draw_3d_text(draw, cx, HEIGHT - 110, "A FARSA DE 9 BILHÕES", f_h2, COLOR_WHITE, shadow_offset=9)
    draw_3d_text(draw, cx, HEIGHT - 32, "A MAIOR FRAUDE DO VALE DO SILÍCIO", f_sub, COLOR_GOLD, shadow_offset=4)
    
    # Moldura
    draw.rectangle([0, 0, WIDTH - 1, HEIGHT - 1], outline=COLOR_RED, width=5)
    
    out = canvas.convert("RGB")
    out.save(EP_DIR / "thumb_jobs_v1_o_clone.jpg", "JPEG", quality=95)
    out.save(BRAIN_DIR / "thumb_jobs_v1_o_clone.jpg", "JPEG", quality=95)
    print("✓ Opção 1 gerada: thumb_jobs_v1_o_clone.jpg")
    return out

# ─── OPÇÃO 2: "ELA TENTOU SER ELE" (A MESMA GOLA ALTA ... E FOI PRESA) ───
def make_jobs_v2():
    half_w = WIDTH // 2
    
    # Jobs em Preto e Branco Dramático
    jobs_raw = Image.open(ACERVO_DIR / "steve_jobs.jpg").convert("L").convert("RGB")
    jobs_fit = crop_and_fit(jobs_raw, half_w, HEIGHT, top_focus=0.10)
    jobs_enh = ImageEnhance.Contrast(jobs_fit).enhance(1.40)
    
    # Holmes em Cores Vibrantes (olhos azuis e nanotainer vermelho)
    holmes_raw = Image.open(BRAIN_DIR / "c1_b_ajustado.jpg").convert("RGB")
    holmes_fit = crop_and_fit(holmes_raw, half_w, HEIGHT, top_focus=0.08)
    holmes_enh = ImageEnhance.Contrast(holmes_fit).enhance(1.35)
    holmes_enh = ImageEnhance.Sharpness(holmes_enh).enhance(1.40)
    
    canvas = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 255))
    canvas.paste(jobs_enh, (0, 0))
    canvas.paste(holmes_enh, (half_w, 0))
    
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_over = ImageDraw.Draw(overlay)
    
    # Linha divisória de choque central
    cx = half_w
    for offset in range(-20, 21):
        a = int(160 * (1.0 - abs(offset) / 20.0))
        d_over.line([(cx + offset, 0), (cx + offset, HEIGHT)], fill=(220, 38, 38, a))
    d_over.line([(cx, 0), (cx, HEIGHT)], fill=(255, 255, 255, 220), width=3)
    
    # Escurecimento na base
    for y in range(HEIGHT - 360, HEIGHT):
        a = int(245 * ((y - (HEIGHT - 360)) / 360.0)**1.2)
        d_over.line([(0, y), (WIDTH, y)], fill=(5, 6, 9, a))
        
    canvas.alpha_composite(overlay)
    draw = ImageDraw.Draw(canvas)
    
    # Badges do Topo
    f_badge = get_font(30, bold=True)
    draw.rounded_rectangle([60, 50, 60 + 260, 50 + 60], radius=8, fill=(10, 12, 16, 235), outline=(148, 163, 184), width=2)
    draw.text((60 + 130, 50 + 30), "STEVE JOBS", fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    draw.rounded_rectangle([WIDTH - 60 - 360, 50, WIDTH - 60, 50 + 60], radius=8, fill=(35, 10, 15, 235), outline=COLOR_RED, width=2)
    draw.text((WIDTH - 60 - 180, 50 + 30), "ELIZABETH HOLMES", fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    # Callout Central: "A MESMA GOLA ALTA"
    f_callout = get_font(26, bold=True)
    draw.rounded_rectangle([cx - 160, 220, cx + 160, 220 + 48], radius=6, fill=(220, 38, 38, 235), outline=COLOR_WHITE, width=2)
    draw.text((cx, 220 + 24), "A MESMA GOLA ALTA", fill=COLOR_WHITE, font=f_callout, anchor="mm")
    
    # Tipografia de Impacto
    f_h1 = get_font(140, bold=True)
    f_h2 = get_font(115, bold=True)
    f_sub = get_font(42, bold=True)
    
    draw_3d_text(draw, cx, HEIGHT - 230, "ELA TENTOU SER ELE", f_h1, COLOR_YELLOW, shadow_offset=10)
    draw_3d_text(draw, cx, HEIGHT - 105, "...E FOI PRESA", f_h2, (239, 68, 68), shadow_offset=9)
    draw_3d_text(draw, cx, HEIGHT - 30, "11 ANOS EM PENITENCIÁRIA FEDERAL", f_sub, COLOR_WHITE, shadow_offset=4)
    
    draw.rectangle([0, 0, WIDTH - 1, HEIGHT - 1], outline=COLOR_RED, width=5)
    
    out = canvas.convert("RGB")
    out.save(EP_DIR / "thumb_jobs_v2_tentou_ser_ele.jpg", "JPEG", quality=95)
    out.save(BRAIN_DIR / "thumb_jobs_v2_tentou_ser_ele.jpg", "JPEG", quality=95)
    print("✓ Opção 2 gerada: thumb_jobs_v2_tentou_ser_ele.jpg")
    return out

# ─── OPÇÃO 3: "GÊNIO VS GOLPISTA" (MINIMALISMO E IMPACTO VISUAL PURO) ───
def make_jobs_v3():
    half_w = WIDTH // 2
    
    jobs_raw = Image.open(ACERVO_DIR / "steve_jobs.jpg").convert("RGB")
    jobs_fit = crop_and_fit(jobs_raw, half_w, HEIGHT, top_focus=0.08)
    jobs_enh = ImageEnhance.Contrast(jobs_fit).enhance(1.30)
    jobs_enh = ImageEnhance.Sharpness(jobs_enh).enhance(1.35)
    
    holmes_raw = Image.open(BRAIN_DIR / "c1_b_ajustado.jpg").convert("RGB")
    holmes_fit = crop_and_fit(holmes_raw, half_w, HEIGHT, top_focus=0.08)
    holmes_enh = ImageEnhance.Contrast(holmes_fit).enhance(1.35)
    holmes_enh = ImageEnhance.Sharpness(holmes_enh).enhance(1.40)
    
    canvas = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 255))
    canvas.paste(jobs_enh, (0, 0))
    canvas.paste(holmes_enh, (half_w, 0))
    
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_over = ImageDraw.Draw(overlay)
    
    cx = half_w
    # Faixa divisória luminosa
    for offset in range(-25, 26):
        a = int(170 * (1.0 - abs(offset) / 25.0))
        d_over.line([(cx + offset, 0), (cx + offset, HEIGHT)], fill=(255, 255, 255, a))
    d_over.line([(cx, 0), (cx, HEIGHT)], fill=(255, 255, 255, 230), width=3)
    
    # Vinheta escura na base
    for y in range(HEIGHT - 320, HEIGHT):
        a = int(245 * ((y - (HEIGHT - 320)) / 320.0)**1.2)
        d_over.line([(0, y), (WIDTH, y)], fill=(6, 8, 12, a))
        
    canvas.alpha_composite(overlay)
    draw = ImageDraw.Draw(canvas)
    
    # Badges Inferiores dos Personagens
    f_role = get_font(26, bold=True)
    draw.rounded_rectangle([50, HEIGHT - 90, 50 + 360, HEIGHT - 35], radius=6, fill=(10, 20, 35, 230), outline=COLOR_CYAN, width=2)
    draw.text((50 + 180, HEIGHT - 62), "CRIOU O IPHONE", fill=COLOR_CYAN, font=f_role, anchor="mm")
    
    draw.rounded_rectangle([WIDTH - 50 - 380, HEIGHT - 90, WIDTH - 50, HEIGHT - 35], radius=6, fill=(35, 10, 15, 230), outline=COLOR_RED, width=2)
    draw.text((WIDTH - 50 - 190, HEIGHT - 62), "CRIOU UMA FARSA", fill=(248, 113, 113), font=f_role, anchor="mm")
    
    # TEXTO CENTRAL GIGANTESCO: GÊNIO VS GOLPISTA
    f_word = get_font(132, bold=True)
    f_vs = get_font(90, bold=True)
    f_sub = get_font(38, bold=True)
    
    # Lado Jobs: GÊNIO
    draw_3d_text(draw, cx - 290, HEIGHT - 210, "GÊNIO", f_word, COLOR_WHITE, shadow_offset=9)
    # Centro: VS
    draw_3d_text(draw, cx, HEIGHT - 210, "VS", f_vs, COLOR_YELLOW, shadow_offset=8)
    # Lado Holmes: GOLPISTA
    draw_3d_text(draw, cx + 320, HEIGHT - 210, "GOLPISTA", f_word, (239, 68, 68), shadow_offset=9)
    
    # Linha inferior
    draw_3d_text(draw, cx, HEIGHT - 130, "A FARSA DE 9 BILHÕES DO VALE DO SILÍCIO", f_sub, COLOR_GOLD, shadow_offset=5)
    
    draw.rectangle([0, 0, WIDTH - 1, HEIGHT - 1], outline=COLOR_GOLD, width=5)
    
    out = canvas.convert("RGB")
    out.save(EP_DIR / "thumb_jobs_v3_genio_vs_golpista.jpg", "JPEG", quality=95)
    out.save(BRAIN_DIR / "thumb_jobs_v3_genio_vs_golpista.jpg", "JPEG", quality=95)
    print("✓ Opção 3 gerada: thumb_jobs_v3_genio_vs_golpista.jpg")
    return out

# ─── OPÇÃO 4: "A FALSA HERDEIRA" (JOBS COMO MITO AO FUNDO E HOLMES EM DESTAQUE) ───
def make_jobs_v4():
    # Base: Holmes no centro/direita em destaque
    holmes_raw = Image.open(BRAIN_DIR / "c1_b_ajustado.jpg").convert("RGB")
    holmes_fit = crop_and_fit(holmes_raw, WIDTH, HEIGHT, top_focus=0.08)
    
    # Steve Jobs como sombra/mito translúcido no lado esquerdo
    jobs_raw = Image.open(ACERVO_DIR / "steve_jobs.jpg").convert("RGB")
    jobs_fit = crop_and_fit(jobs_raw, 900, HEIGHT, top_focus=0.10)
    jobs_bw = ImageOps.grayscale(jobs_fit).convert("RGBA")
    
    # Criar gradiente de fade para Jobs
    jobs_mask = Image.new("L", (900, HEIGHT), 0)
    d_mask = ImageDraw.Draw(jobs_mask)
    for x in range(900):
        a = int(180 * (1.0 - (x / 900.0)**1.2))
        d_mask.line([(x, 0), (x, HEIGHT)], fill=a)
    jobs_bw.putalpha(jobs_mask)
    
    canvas = holmes_fit.convert("RGBA")
    # Paste de Jobs no lado esquerdo com fade
    canvas.alpha_composite(jobs_bw, (0, 0))
    
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_over = ImageDraw.Draw(overlay)
    
    # Vinheta escura na base e no canto esquerdo
    for y in range(HEIGHT - 360, HEIGHT):
        a = int(245 * ((y - (HEIGHT - 360)) / 360.0)**1.2)
        d_over.line([(0, y), (WIDTH, y)], fill=(6, 8, 12, a))
        
    canvas.alpha_composite(overlay)
    draw = ImageDraw.Draw(canvas)
    
    # Badges do Topo
    f_badge = get_font(30, bold=True)
    draw.rounded_rectangle([70, 50, 70 + 260, 50 + 60], radius=8, fill=(10, 12, 16, 235), outline=COLOR_CYAN, width=2)
    draw.text((70 + 130, 50 + 30), "O MITO DE JOBS", fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    draw.rounded_rectangle([360, 50, 360 + 280, 50 + 60], radius=8, fill=(220, 38, 38, 235), outline=COLOR_WHITE, width=2)
    draw.text((360 + 140, 50 + 30), "US$ 9 BILHÕES", fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    # Carimbo "100% FRAUDE"
    stamp = Image.new("RGBA", (450, 110), (0, 0, 0, 0))
    d_s = ImageDraw.Draw(stamp)
    d_s.rounded_rectangle([10, 10, 440, 100], radius=10, fill=(220, 38, 38, 220), outline=COLOR_WHITE, width=3)
    d_s.text((225, 55), "100% FRAUDE", fill=COLOR_WHITE, font=get_font(44, bold=True), anchor="mm")
    stamp_rot = stamp.rotate(14, resample=Image.Resampling.BICUBIC, expand=True)
    canvas.alpha_composite(stamp_rot, (1320, 500))
    
    draw = ImageDraw.Draw(canvas)
    
    # Tipografia de Alto CTR
    f_h1 = get_font(148, bold=True)
    f_h2 = get_font(118, bold=True)
    f_sub = get_font(42, bold=True)
    
    cx = WIDTH // 2
    draw_3d_text(draw, cx, HEIGHT - 230, "A FALSA HERDEIRA", f_h1, COLOR_YELLOW, shadow_offset=10)
    draw_3d_text(draw, cx, HEIGHT - 105, "DE STEVE JOBS", f_h2, COLOR_WHITE, shadow_offset=9)
    draw_3d_text(draw, cx, HEIGHT - 30, "O MAIOR GOLPE DA HISTÓRIA DO VALE DO SILÍCIO", f_sub, COLOR_GOLD, shadow_offset=4)
    
    draw.rectangle([0, 0, WIDTH - 1, HEIGHT - 1], outline=COLOR_RED, width=5)
    
    out = canvas.convert("RGB")
    out.save(EP_DIR / "thumb_jobs_v4_falsa_herdeira.jpg", "JPEG", quality=95)
    out.save(BRAIN_DIR / "thumb_jobs_v4_falsa_herdeira.jpg", "JPEG", quality=95)
    print("✓ Opção 4 gerada: thumb_jobs_v4_falsa_herdeira.jpg")
    return out

def main():
    print("Iniciando composição das 4 variações exclusivas Steve Jobs vs. Elizabeth Holmes...")
    make_jobs_v1()
    make_jobs_v2()
    make_jobs_v3()
    make_jobs_v4()
    print("\n🎉 Todas as 4 variações temáticas Jobs vs. Holmes foram geradas com sucesso!")

if __name__ == "__main__":
    main()
