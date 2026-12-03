"""
Formatação do Acervo Visual Completo · Episódio 08: Sony vs. Nintendo
Códice Corporativo
Gera as 5 capas capitulares oficiais, os split-screens e todos os 35 cortes visuais limpos
em 1080p (Documentary Ambient Canvas, Face-First e Kinetic Typewriter Quotes).
"""

import sys
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep08"
IMG_DIR = EP_DIR / "imagens"
CAPAS_DIR = EP_DIR / "capas"
BRUTO_DIR = EP_DIR / "acervo_bruto"

IMG_DIR.mkdir(parents=True, exist_ok=True)
CAPAS_DIR.mkdir(parents=True, exist_ok=True)
BRUTO_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1920
HEIGHT = 1080

COLOR_GOLD = (255, 234, 0)           # #FFEA00 Hi-Vis Yellow
COLOR_CARMINE = (220, 38, 38)        # #DC2626 Carmine Red
COLOR_AMBER = (252, 165, 165)
COLOR_WHITE = (255, 255, 255)
COLOR_GRAY = (148, 163, 184)
COLOR_PS_BLUE = (0, 55, 145)         # #003791 Royal Blue
COLOR_NINTENDO_RED = (230, 0, 18)    # #E60012

def get_font(size, bold=True, serif=False):
    if serif:
        font_paths = [r"C:\Windows\Fonts\georgiab.ttf" if bold else r"C:\Windows\Fonts\georgia.ttf",
                      r"C:\Windows\Fonts\timesbd.ttf" if bold else r"C:\Windows\Fonts\times.ttf"]
    else:
        font_paths = [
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

def draw_corner_brackets(draw, x1, y1, x2, y2, arm_len=45, thickness=3, color=COLOR_GOLD):
    draw.line([(x1, y1), (x1 + arm_len, y1)], fill=color, width=thickness)
    draw.line([(x1, y1), (x1, y1 + arm_len)], fill=color, width=thickness)
    draw.line([(x2, y1), (x2 - arm_len, y1)], fill=color, width=thickness)
    draw.line([(x2, y1), (x2 - arm_len, y1 + arm_len)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1 + arm_len, y2)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1, y2 - arm_len)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2 - arm_len, y2)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2 - arm_len, y2 - arm_len)], fill=color, width=thickness)

def make_documentary_canvas(foreground_path, is_vertical=False, bg_tint="blue"):
    """
    Cria o Documentary Ambient Canvas oficial:
    Fundo expandido e desfocado com vinheta e elemento principal nítido centralizado.
    """
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (8, 12, 18))
    
    if not foreground_path or not Path(foreground_path).exists():
        draw = ImageDraw.Draw(canvas)
        draw.rectangle([0, 0, WIDTH, HEIGHT], fill=(12, 18, 28))
        return canvas
        
    try:
        raw_img = Image.open(foreground_path).convert("RGB")
        
        # 1. Fundo expandido e desfocado
        bg_blur = raw_img.copy()
        bg_blur = ImageOps.fit(bg_blur, (WIDTH, HEIGHT), centering=(0.5, 0.35))
        bg_blur = bg_blur.filter(ImageFilter.GaussianBlur(radius=28))
        
        # Dimmer para contraste
        dim_color = (0, 20, 50, 160) if bg_tint == "blue" else (50, 0, 10, 160)
        dimmer = Image.new("RGBA", (WIDTH, HEIGHT), dim_color)
        bg_blur.paste(dimmer, (0, 0), dimmer)
        canvas.paste(bg_blur, (0, 0))
        
        # 2. Primeiro plano nítido
        fg = raw_img.copy()
        fw, fh = fg.size
        
        if is_vertical:
            target_h = HEIGHT - 180  # 900px (Face-first com headroom)
            scale = target_h / fh
            target_w = int(fw * scale)
            fg = fg.resize((target_w, target_h), Image.Resampling.LANCZOS)
            pos_x = (WIDTH - target_w) // 2
            pos_y = 40
        else:
            max_w = WIDTH - 240
            max_h = HEIGHT - 180
            scale = min(max_w / fw, max_h / fh, 1.0)
            target_w = int(fw * scale)
            target_h = int(fh * scale)
            fg = fg.resize((target_w, target_h), Image.Resampling.LANCZOS)
            pos_x = (WIDTH - target_w) // 2
            pos_y = (HEIGHT - target_h) // 2
            
        # Sombra sob o elemento principal
        shadow = Image.new("RGBA", (target_w + 30, target_h + 30), (0, 0, 0, 0))
        s_draw = ImageDraw.Draw(shadow)
        s_draw.rectangle([15, 15, target_w + 15, target_h + 15], fill=(0, 0, 0, 180))
        shadow = shadow.filter(ImageFilter.GaussianBlur(14))
        canvas.paste(shadow, (pos_x - 15, pos_y - 15), shadow)
        
        # Cola o elemento nítido
        canvas.paste(fg, (pos_x, pos_y))
        
        # Borda sutil tática
        draw = ImageDraw.Draw(canvas)
        draw.rectangle([pos_x, pos_y, pos_x + target_w, pos_y + target_h], outline=(255, 234, 0, 90), width=1)
        
    except Exception as e:
        print(f"Erro em make_documentary_canvas para {foreground_path}: {e}")
        
    return canvas

def make_split_screen(img_left_path, img_right_path, label_left, label_right, badge_text="CONFRONTO ARQUETÍPICO 50/50"):
    """Split-screen 50%/50% com linha divisória carmim/ouro e badges de identificação."""
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (6, 9, 14))
    half_w = WIDTH // 2
    
    # Lado Esquerdo (Sony / Azul)
    if img_left_path and Path(img_left_path).exists():
        im_l = Image.open(img_left_path).convert("RGB")
        im_l = ImageOps.fit(im_l, (half_w, HEIGHT), centering=(0.5, 0.3))
        canvas.paste(im_l, (0, 0))
        tint_l = Image.new("RGBA", (half_w, HEIGHT), (0, 30, 80, 50))
        canvas.paste(tint_l, (0, 0), tint_l)
        
    # Lado Direito (Nintendo / Carmim)
    if img_right_path and Path(img_right_path).exists():
        im_r = Image.open(img_right_path).convert("RGB")
        im_r = ImageOps.fit(im_r, (half_w, HEIGHT), centering=(0.5, 0.3))
        canvas.paste(im_r, (half_w, 0))
        tint_r = Image.new("RGBA", (half_w, HEIGHT), (80, 10, 15, 50))
        canvas.paste(tint_r, (half_w, 0), tint_r)
        
    draw = ImageDraw.Draw(canvas)
    
    # Linha divisória de choque central
    draw.line([(half_w - 2, 0), (half_w - 2, HEIGHT)], fill=COLOR_CARMINE, width=3)
    draw.line([(half_w + 2, 0), (half_w + 2, HEIGHT)], fill=COLOR_GOLD, width=3)
    
    # Cantoneiras táticas
    draw_corner_brackets(draw, 30, 30, WIDTH - 30, HEIGHT - 30, arm_len=40, color=COLOR_GOLD)
    
    # Badge central superior
    badge_w = 460
    badge_h = 44
    bx = (WIDTH - badge_w) // 2
    by = 45
    draw.rectangle([bx, by, bx + badge_w, by + badge_h], fill=(10, 14, 22, 230), outline=COLOR_GOLD, width=2)
    draw.text((WIDTH // 2, by + badge_h // 2), badge_text, fill=COLOR_GOLD, font=get_font(18, bold=True), anchor="mm")
    
    # Identificação Lado A (Esquerda)
    pad_h = 55
    draw.rectangle([60, HEIGHT - 110, half_w - 40, HEIGHT - 110 + pad_h], fill=(10, 18, 32, 230), outline=COLOR_PS_BLUE, width=2)
    draw.text((half_w // 2 + 10, HEIGHT - 110 + pad_h // 2), label_left, fill=COLOR_WHITE, font=get_font(20, bold=True), anchor="mm")
    
    # Identificação Lado B (Direita)
    draw.rectangle([half_w + 40, HEIGHT - 110, WIDTH - 60, HEIGHT - 110 + pad_h], fill=(32, 10, 15, 230), outline=COLOR_NINTENDO_RED, width=2)
    draw.text((half_w + (half_w // 2) - 10, HEIGHT - 110 + pad_h // 2), label_right, fill=COLOR_WHITE, font=get_font(20, bold=True), anchor="mm")
    
    return canvas

def make_typewriter_quote_image(base_img_path, speaker_name, quote_text, is_vertical=True):
    """
    Mantém a imagem de fundo do personagem e adiciona uma caixa cinemática
    com a fala digitada estilo máquina de escrever (Typewriter Kinetic Caption).
    """
    canvas = make_documentary_canvas(base_img_path, is_vertical=is_vertical)
    draw = ImageDraw.Draw(canvas)
    
    # Caixa cinemática translúcida para a fala na parte central-inferior
    box_w = 1400
    box_h = 210
    bx = (WIDTH - box_w) // 2
    by = HEIGHT - 300
    
    # Fundo escuro com borda dourada/carmim
    draw.rectangle([bx, by, bx + box_w, by + box_h], fill=(8, 12, 20, 235), outline=COLOR_GOLD, width=2)
    draw_corner_brackets(draw, bx + 10, by + 10, bx + box_w - 10, by + box_h - 10, arm_len=25, thickness=2, color=COLOR_CARMINE)
    
    # Identificação de quem está falando
    badge_text = f"FALA REGISTRADA · {speaker_name.upper()}"
    draw.rectangle([bx + 40, by - 18, bx + 40 + len(badge_text) * 12, by + 16], fill=COLOR_CARMINE)
    draw.text((bx + 50, by - 2), badge_text, fill=COLOR_WHITE, font=get_font(16, bold=True), anchor="lm")
    
    # Texto da citação em destaque serifado ou typewriter
    font_quote = get_font(30, bold=True, serif=True)
    
    # Quebra de linhas se necessário
    words = quote_text.split(" ")
    lines = []
    curr_line = ""
    for w in words:
        test_line = f"{curr_line} {w}".strip()
        if len(test_line) > 65:
            lines.append(curr_line)
            curr_line = w
        else:
            curr_line = test_line
    if curr_line:
        lines.append(curr_line)
        
    start_qy = by + 50 if len(lines) > 1 else by + 75
    for i, line in enumerate(lines):
        # Aspas no início e fim
        display_line = f'"{line}"' if len(lines) == 1 else (f'"{line}' if i == 0 else (f'{line}"' if i == len(lines)-1 else line))
        draw.text((WIDTH // 2, start_qy + i * 45), display_line, fill=COLOR_GOLD, font=font_quote, anchor="mt")
        
    # Indicador de digitação / cursor piscante
    cursor_x = bx + box_w - 60
    cursor_y = by + box_h - 45
    draw.rectangle([cursor_x, cursor_y, cursor_x + 16, cursor_y + 26], fill=COLOR_WHITE)
    draw.text((bx + 50, by + box_h - 35), "⌨️ REGISTRO HISTÓRICO ORIGINAL", fill=COLOR_GRAY, font=get_font(14, bold=False), anchor="lm")
    
    return canvas

def compor_capa_ato(ato_num, titulo_ato, subtitulo, periodo, img_bg_path):
    """Gera a Capa Oficial Capitular (Regra 3: Zero Text Collision)."""
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (8, 12, 18))
    
    if img_bg_path and Path(img_bg_path).exists():
        bg = Image.open(img_bg_path).convert("RGB")
        bg = ImageOps.fit(bg, (WIDTH, HEIGHT), centering=(0.5, 0.4))
        bg = bg.filter(ImageFilter.GaussianBlur(14))
        dimmer = Image.new("RGBA", (WIDTH, HEIGHT), (6, 10, 18, 185))
        bg.paste(dimmer, (0, 0), dimmer)
        canvas.paste(bg, (0, 0))
    else:
        draw = ImageDraw.Draw(canvas)
        draw.rectangle([0, 0, WIDTH, HEIGHT], fill=(10, 15, 25))
        
    draw = ImageDraw.Draw(canvas)
    draw_corner_brackets(draw, 45, 45, WIDTH - 45, HEIGHT - 45, arm_len=55, thickness=4, color=COLOR_GOLD)
    
    # Zona 1: Logo Oficial (y = 65..165)
    logo_path = BASE_DIR / "assets" / "logo" / "logo_capa_100.png"
    if logo_path.exists():
        logo_img = Image.open(logo_path).convert("RGBA")
        canvas.paste(logo_img, ((WIDTH - 100) // 2, 65), logo_img)
        
    # Zona 2: Cabeçalho (y = 195)
    draw.text((WIDTH // 2, 195), "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA", fill=COLOR_AMBER, font=get_font(18, bold=True), anchor="mm")
    
    # Zona 3: Badge do Ato (y = 245..295)
    badge_w = 440
    badge_h = 50
    bx = (WIDTH - badge_w) // 2
    draw.rectangle([bx, 245, bx + badge_w, 295], fill=(12, 16, 26, 230), outline=COLOR_GOLD, width=2)
    draw.text((WIDTH // 2, 270), f"ATO {ato_num} · TRANSIÇÃO CAPITULAR", fill=COLOR_GOLD, font=get_font(20, bold=True), anchor="mm")
    
    # Zona 4: Título Serifado (y = 430)
    draw.text((WIDTH // 2, 430), titulo_ato, fill=COLOR_WHITE, font=get_font(42, bold=True, serif=True), anchor="mm")
    
    # Zona 5: Subtítulo Investigativo (y = 520)
    draw.text((WIDTH // 2, 520), subtitulo, fill=COLOR_GRAY, font=get_font(22, bold=False), anchor="mm")
    
    # Zona 6: Barra de Período (y = 640..695)
    px = (WIDTH - 420) // 2
    draw.rectangle([px, 640, px + 420, 695], fill=(14, 20, 32, 230), outline=COLOR_CARMINE, width=2)
    draw.text((WIDTH // 2, 667), periodo, fill=COLOR_WHITE, font=get_font(20, bold=True), anchor="mm")
    
    # Zona 7: Rodapé Institucional (y = 950)
    draw.text((WIDTH // 2, 950), "CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL", fill=(100, 116, 139), font=get_font(16, bold=True), anchor="mm")
    
    return canvas

def main():
    print("=======================================================")
    print("🎨 FORMATANDO ACERVO VISUAL COMPLETO DO EPISÓDIO 08")
    print("=======================================================")
    
    # 1. Capas Capitulares Oficiais (Atos I a V)
    print("\n📁 1. Gerando 5 Capas Capitulares Oficiais...")
    capas_data = [
        (1, "O PACTO SECRETO: A ALIANÇA IMPROVÁVEL", "O chip SPC700 e os bastidores da união entre Tóquio e Quioto", "PERÍODO HISTÓRICO: 1988 — 1990", BRUTO_DIR / "snes_motherboard_spc700.jpg"),
        (2, "A HUMILHAÇÃO PÚBLICA DE CHICAGO", "A CES de 1991 e o maior golpe de traição da indústria de games", "PERÍODO HISTÓRICO: JUNHO DE 1991", BRUTO_DIR / "jornal_traicao_chicago_1991.jpg"),
        (3, "A SALA DE GUERRA EM TÓQUIO", "A fúria de Kutaragi, o desafio ao conselho e a ordem de guerra de Ohga", "PERÍODO HISTÓRICO: 1992 — 1993", BRUTO_DIR / "sony_headquarters_gotenyama.jpg"),
        (4, "A GUERRA DOS CARTUCHOS VS. O PODER DO CD", "A soberba de Yamauchi e a deserção histórica de Final Fantasy VII", "PERÍODO HISTÓRICO: 1994 — 1996", BRUTO_DIR / "nintendo_64_console.jpg"),
        (5, "O IMPÉRIO DE 100 MILHÕES & A LIÇÃO DO CÓDICE", "O lançamento avassalador, a queda da dinastia e a lição suprema", "PERÍODO HISTÓRICO: 1994 — PRESENTE", BRUTO_DIR / "playstation_original_console.jpg")
    ]
    
    for num, tit, sub, per, bg_p in capas_data:
        capa_img = compor_capa_ato(num, tit, sub, per, bg_p)
        c_path1 = CAPAS_DIR / f"capa_ato{num}.jpg"
        c_path2 = IMG_DIR / f"capa_ato{num}.jpg"
        capa_img.save(c_path1, quality=95)
        capa_img.save(c_path2, quality=95)
        print(f"✓ Capa Ato {num} salva: {c_path1.name}")
        
    # 2. Mapeamento de todos os 35 Cortes Visuais do Episódio
    print("\n🎬 2. Compondo os 35 Cortes Visuais em 1080p...")
    
    # ATO I (6 cortes · c1_a a c1_f)
    print("   [Ato I] Processando 6 cortes...")
    make_documentary_canvas(BRUTO_DIR / "ken_kutaragi_portrait.jpg", is_vertical=True).save(IMG_DIR / "c1_a.jpg", quality=95)
    make_documentary_canvas(BRUTO_DIR / "snes_motherboard_spc700.jpg", is_vertical=False).save(IMG_DIR / "c1_b.jpg", quality=95)
    make_documentary_canvas(BRUTO_DIR / "snes_super_famicom_set.jpg", is_vertical=False).save(IMG_DIR / "c1_c.jpg", quality=95)
    # Split-Screen Ohga vs Yamauchi
    make_split_screen(BRUTO_DIR / "norio_ohga_portrait.jpg", BRUTO_DIR / "hiroshi_yamauchi.png",
                      "NORIO OHGA · CEO SONY", "HIROSHI YAMAUCHI · PRESIDENTE NINTENDO",
                      "DUELO ARQUETÍPICO 50/50 · TÓQUIO VS QUIOTO").save(IMG_DIR / "c1_d.jpg", quality=95)
    make_documentary_canvas(BRUTO_DIR / "nintendo_playstation_prototype.jpg", is_vertical=False).save(IMG_DIR / "c1_e.jpg", quality=95)
    make_documentary_canvas(BRUTO_DIR / "nintendo_playstation_closeup.jpg", is_vertical=False).save(IMG_DIR / "c1_f.jpg", quality=95)
    
    # ATO II (8 cortes · c2_a a c2_h)
    print("   [Ato II] Processando 8 cortes...")
    make_documentary_canvas(BRUTO_DIR / "contrato_secreto_1988.jpg", is_vertical=False).save(IMG_DIR / "c2_a.jpg", quality=95)
    make_documentary_canvas(BRUTO_DIR / "howard_lincoln_portrait.jpg", is_vertical=True).save(IMG_DIR / "c2_b.jpg", quality=95)
    make_documentary_canvas(BRUTO_DIR / "philips_cdi_console.jpg", is_vertical=False).save(IMG_DIR / "c2_c.jpg", quality=95)
    make_documentary_canvas(BRUTO_DIR / "snes_console.jpg", is_vertical=False).save(IMG_DIR / "c2_d.jpg", quality=95)
    make_documentary_canvas(BRUTO_DIR / "nintendo_playstation_prototype.jpg", is_vertical=False).save(IMG_DIR / "c2_e.jpg", quality=95)
    # c2_f: Typewriter Fala Howard Lincoln
    make_typewriter_quote_image(BRUTO_DIR / "howard_lincoln_portrait.jpg", "Howard Lincoln (Nintendo)",
                                "A Nintendo escolheu a Philips como sua parceira para tecnologia de CD-ROM.", is_vertical=True).save(IMG_DIR / "c2_f.jpg", quality=95)
    make_documentary_canvas(BRUTO_DIR / "jornal_traicao_chicago_1991.jpg", is_vertical=False).save(IMG_DIR / "c2_g.jpg", quality=95)
    make_documentary_canvas(BRUTO_DIR / "sony_headquarters_gotenyama.jpg", is_vertical=False).save(IMG_DIR / "c2_h.jpg", quality=95)
    
    # ATO III (7 cortes · c3_a a c3_g)
    print("   [Ato III] Processando 7 cortes...")
    make_documentary_canvas(BRUTO_DIR / "sony_headquarters_gotenyama.jpg", is_vertical=False).save(IMG_DIR / "c3_a.jpg", quality=95)
    make_documentary_canvas(BRUTO_DIR / "ken_kutaragi_gdc.jpg", is_vertical=True).save(IMG_DIR / "c3_b.jpg", quality=95)
    make_documentary_canvas(BRUTO_DIR / "sgi_onyx_workstation.jpg", is_vertical=False).save(IMG_DIR / "c3_c.jpg", quality=95)
    # c3_d: Typewriter Fala Kutaragi
    make_typewriter_quote_image(BRUTO_DIR / "ken_kutaragi_portrait.jpg", "Ken Kutaragi",
                                "Vocês vão engolir o que a Nintendo fez conosco?", is_vertical=True).save(IMG_DIR / "c3_d.jpg", quality=95)
    # c3_e: Typewriter Fala Norio Ohga
    make_typewriter_quote_image(BRUTO_DIR / "norio_ohga_portrait.jpg", "Norio Ohga (CEO Sony)",
                                "Faça, Kutaragi. Derrote-os.", is_vertical=True).save(IMG_DIR / "c3_e.jpg", quality=95)
    make_documentary_canvas(BRUTO_DIR / "sgi_onyx_workstation.jpg", is_vertical=False).save(IMG_DIR / "c3_f.jpg", quality=95)
    make_documentary_canvas(BRUTO_DIR / "playstation_original_console.jpg", is_vertical=False).save(IMG_DIR / "c3_g.jpg", quality=95)
    
    # ATO IV (7 cortes · c4_a a c4_g)
    print("   [Ato IV] Processando 7 cortes...")
    make_documentary_canvas(BRUTO_DIR / "hiroshi_yamauchi.png", is_vertical=True).save(IMG_DIR / "c4_a.jpg", quality=95)
    # c4_b: Typewriter Fala Yamauchi
    make_typewriter_quote_image(BRUTO_DIR / "hiroshi_yamauchi.png", "Hiroshi Yamauchi (Nintendo)",
                                "Os CDs são lentos demais. O futuro continuará nos cartuchos de silício.", is_vertical=True).save(IMG_DIR / "c4_b.jpg", quality=95)
    # Split-Screen Cartucho N64 vs CD PlayStation
    make_split_screen(BRUTO_DIR / "nintendo_64_console.jpg", BRUTO_DIR / "playstation_original_console.jpg",
                      "CARTUCHO N64 · US$ 30 / 3 MESES", "CD PLAYSTATION · US$ 1,50 / 7 DIAS",
                      "O ABISMO DE CUSTOS INDUSTRIAIS").save(IMG_DIR / "c4_c.jpg", quality=95)
    make_documentary_canvas(BRUTO_DIR / "hironobu_sakaguchi.jpg", is_vertical=True).save(IMG_DIR / "c4_d.jpg", quality=95)
    make_documentary_canvas(BRUTO_DIR / "mario_64_n64.jpg", is_vertical=False).save(IMG_DIR / "c4_e.jpg", quality=95)
    make_documentary_canvas(BRUTO_DIR / "sega_saturn_console.jpg", is_vertical=False).save(IMG_DIR / "c4_f.jpg", quality=95)
    # c4_g: Typewriter Fala Steve Race $299
    make_typewriter_quote_image(BRUTO_DIR / "e3_1995_steve_race.jpg", "Steve Race (Sony E3 1995)",
                                "Two hundred and ninety-nine dollars ($299).", is_vertical=False).save(IMG_DIR / "c4_g.jpg", quality=95)
    
    # ATO V (8 cortes · c5_a a c5_h)
    print("   [Ato V] Processando 8 cortes...")
    make_documentary_canvas(BRUTO_DIR / "ridge_racer_arcade.jpg", is_vertical=False).save(IMG_DIR / "c5_a.jpg", quality=95)
    make_documentary_canvas(BRUTO_DIR / "playstation_original_console.jpg", is_vertical=False).save(IMG_DIR / "c5_b.jpg", quality=95)
    make_documentary_canvas(BRUTO_DIR / "grafico_mercado_100m.jpg", is_vertical=False).save(IMG_DIR / "c5_c.jpg", quality=95)
    make_documentary_canvas(BRUTO_DIR / "ken_kutaragi_gdc.jpg", is_vertical=True).save(IMG_DIR / "c5_d.jpg", quality=95)
    make_documentary_canvas(BRUTO_DIR / "satoru_iwata.jpg", is_vertical=True).save(IMG_DIR / "c5_e.jpg", quality=95)
    make_documentary_canvas(BRUTO_DIR / "pasta_confidencial_encerrada.jpg", is_vertical=False).save(IMG_DIR / "c5_f.jpg", quality=95)
    # c5_g: Typewriter Veredito Códice
    make_typewriter_quote_image(BRUTO_DIR / "pasta_confidencial_encerrada.jpg", "Códice Corporativo",
                                "Nunca humilhe publicamente um rival com honra ferida.", is_vertical=False).save(IMG_DIR / "c5_g.jpg", quality=95)
    # c5_h: Capa Conclusão / CTA Oficial
    make_documentary_canvas(BRUTO_DIR / "capa_conclusao_cta.jpg", is_vertical=False).save(IMG_DIR / "c5_h.jpg", quality=95)
    
    print("\n🎉 TODOS OS 35 CORTES VISUAIS E AS 5 CAPAS FORAM GERADOS COM SUCESSO!")
    print(f"📁 Pasta de destino: {IMG_DIR}")

if __name__ == "__main__":
    main()
