"""
Formatação do Acervo Visual Completo · Episódio 09: A Morte da Kodak
Códice Corporativo
Gera as 5 capas capitulares oficiais, o split-screen e todos os cortes visuais limpos
em 1080p (Documentary Ambient Canvas, Face-First e Kinetic Typewriter Quotes).
"""

import sys
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep09"
IMG_DIR = EP_DIR / "imagens"
CAPAS_DIR = EP_DIR / "capas"
ASSETS_CAPAS_DIR = BASE_DIR / "assets" / "capas" / "ep09"
BRUTO_DIR = EP_DIR / "acervo_bruto"

IMG_DIR.mkdir(parents=True, exist_ok=True)
CAPAS_DIR.mkdir(parents=True, exist_ok=True)
ASSETS_CAPAS_DIR.mkdir(parents=True, exist_ok=True)
BRUTO_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1920
HEIGHT = 1080

COLOR_KODAK_YELLOW = (255, 199, 44)   # #FFC72C
COLOR_KODAK_RED = (227, 24, 55)       # #E31837
COLOR_GOLD = (255, 234, 0)           # #FFEA00 Hi-Vis Yellow
COLOR_CARMINE = (220, 38, 38)        # #DC2626 Carmine Red
COLOR_AMBER = (252, 165, 165)
COLOR_WHITE = (255, 255, 255)
COLOR_GRAY = (148, 163, 184)
COLOR_DARK_BG = (10, 14, 20)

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

def draw_corner_brackets(draw, x1, y1, x2, y2, arm_len=45, thickness=3, color=COLOR_GOLD, inner_color=COLOR_CARMINE, double=True):
    """
    Desenha cantoneiras táticas 100% simétricas em ângulo reto (90 graus) nos 4 cantos.
    Corrige qualquer distorção diagonal no lado direito e suporta cantoneira dupla (amarelo externo e carmim interno).
    """
    # Cantoneira Externa (Amarelo Kodak / Ouro)
    # Top-Left
    draw.line([(x1, y1), (x1 + arm_len, y1)], fill=color, width=thickness)
    draw.line([(x1, y1), (x1, y1 + arm_len)], fill=color, width=thickness)
    # Top-Right (CORRIGIDO: Linha vertical 100% reta, simétrica ao lado esquerdo)
    draw.line([(x2, y1), (x2 - arm_len, y1)], fill=color, width=thickness)
    draw.line([(x2, y1), (x2, y1 + arm_len)], fill=color, width=thickness)
    # Bottom-Left
    draw.line([(x1, y2), (x1 + arm_len, y2)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1, y2 - arm_len)], fill=color, width=thickness)
    # Bottom-Right (CORRIGIDO: Linha vertical 100% reta, simétrica ao lado esquerdo)
    draw.line([(x2, y2), (x2 - arm_len, y2)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2, y2 - arm_len)], fill=color, width=thickness)
    
    if double:
        # Cantoneira Interna com offset de 6px (Vermelho Carmim / Sangue)
        off = 6
        i_arm = max(15, arm_len - 12)
        i_thick = max(1, thickness - 1)
        # Top-Left Interno
        draw.line([(x1 + off, y1 + off), (x1 + off + i_arm, y1 + off)], fill=inner_color, width=i_thick)
        draw.line([(x1 + off, y1 + off), (x1 + off, y1 + off + i_arm)], fill=inner_color, width=i_thick)
        # Top-Right Interno
        draw.line([(x2 - off, y1 + off), (x2 - off - i_arm, y1 + off)], fill=inner_color, width=i_thick)
        draw.line([(x2 - off, y1 + off), (x2 - off, y1 + off + i_arm)], fill=inner_color, width=i_thick)
        # Bottom-Left Interno
        draw.line([(x1 + off, y2 - off), (x1 + off + i_arm, y2 - off)], fill=inner_color, width=i_thick)
        draw.line([(x1 + off, y2 - off), (x1 + off, y2 - off - i_arm)], fill=inner_color, width=i_thick)
        # Bottom-Right Interno
        draw.line([(x2 - off, y2 - off), (x2 - off - i_arm, y2 - off)], fill=inner_color, width=i_thick)
        draw.line([(x2 - off, y2 - off), (x2 - off, y2 - off - i_arm)], fill=inner_color, width=i_thick)

def make_documentary_canvas(foreground_path, is_vertical=False, bg_tint="yellow"):
    """
    Cria o Documentary Ambient Canvas oficial:
    Fundo expandido e desfocado com vinheta e elemento principal nítido centralizado.
    """
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (8, 10, 15))
    
    if not foreground_path or not Path(foreground_path).exists():
        draw = ImageDraw.Draw(canvas)
        draw.rectangle([0, 0, WIDTH, HEIGHT], fill=(12, 16, 22))
        return canvas
        
    try:
        raw_img = Image.open(foreground_path).convert("RGB")
        
        # 1. Fundo expandido e desfocado
        bg_blur = raw_img.copy()
        bg_blur = ImageOps.fit(bg_blur, (WIDTH, HEIGHT), centering=(0.5, 0.35))
        bg_blur = bg_blur.filter(ImageFilter.GaussianBlur(radius=28))
        
        # Dimmer para contraste cinemático
        dim_color = (25, 20, 5, 170) if bg_tint == "yellow" else (30, 5, 10, 170)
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
            scale = min(max_w / fw, max_h / fh)
            target_w = int(fw * scale)
            target_h = int(fh * scale)
            fg = fg.resize((target_w, target_h), Image.Resampling.LANCZOS)
            pos_x = (WIDTH - target_w) // 2
            pos_y = (HEIGHT - target_h) // 2 - 15
            
        # Sombra sutil sob a imagem principal
        shadow = Image.new("RGBA", (target_w + 30, target_h + 30), (0, 0, 0, 0))
        s_draw = ImageDraw.Draw(shadow)
        s_draw.rectangle([15, 15, target_w + 15, target_h + 15], fill=(0, 0, 0, 180))
        shadow = shadow.filter(ImageFilter.GaussianBlur(12))
        canvas.paste(shadow, (pos_x - 15, pos_y - 15), shadow)
        
        # Borda sutil de moldura
        draw_fg = ImageDraw.Draw(fg)
        draw_fg.rectangle([0, 0, target_w - 1, target_h - 1], outline=(180, 160, 100), width=1)
        canvas.paste(fg, (pos_x, pos_y))
        
        # Cantoneiras táticas douradas nas bordas da tela
        draw = ImageDraw.Draw(canvas)
        draw_corner_brackets(draw, 35, 35, WIDTH - 35, HEIGHT - 35, arm_len=45, color=COLOR_GOLD)
        
    except Exception as e:
        print(f"Erro processando canvas para {foreground_path}: {e}")
        
    return canvas

def make_split_screen_image(img_left_path, img_right_path, label_left, label_right, badge_text):
    """Gera tela dividida 50% / 50% oficial (Regra 2)."""
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (10, 14, 20))
    draw = ImageDraw.Draw(canvas)
    
    half_w = WIDTH // 2
    
    # Processa lado esquerdo
    if img_left_path and Path(img_left_path).exists():
        im_l = Image.open(img_left_path).convert("RGB")
        im_l = ImageOps.fit(im_l, (half_w, HEIGHT), centering=(0.5, 0.4))
        # Dimmer carmim
        dim_l = Image.new("RGBA", (half_w, HEIGHT), (20, 15, 5, 80))
        im_l.paste(dim_l, (0, 0), dim_l)
        canvas.paste(im_l, (0, 0))
        
    # Processa lado direito
    if img_right_path and Path(img_right_path).exists():
        im_r = Image.open(img_right_path).convert("RGB")
        im_r = ImageOps.fit(im_r, (half_w, HEIGHT), centering=(0.5, 0.3))
        # Dimmer azul tech
        dim_r = Image.new("RGBA", (half_w, HEIGHT), (5, 15, 25, 80))
        im_r.paste(dim_r, (0, 0), dim_r)
        canvas.paste(im_r, (half_w, 0))
        
    # Linha divisória de choque central
    draw.line([(half_w - 2, 0), (half_w - 2, HEIGHT)], fill=COLOR_CARMINE, width=3)
    draw.line([(half_w + 2, 0), (half_w + 2, HEIGHT)], fill=COLOR_GOLD, width=3)
    
    # Cantoneiras táticas
    draw_corner_brackets(draw, 30, 30, WIDTH - 30, HEIGHT - 30, arm_len=40, color=COLOR_GOLD)
    
    # Badge central superior
    badge_w = 480
    badge_h = 44
    bx = (WIDTH - badge_w) // 2
    by = 45
    draw.rectangle([bx, by, bx + badge_w, by + badge_h], fill=(10, 14, 22, 235), outline=COLOR_GOLD, width=2)
    draw.text((WIDTH // 2, by + badge_h // 2), badge_text, fill=COLOR_GOLD, font=get_font(18, bold=True), anchor="mm")
    
    # Identificação Lado A (Esquerda)
    pad_h = 55
    draw.rectangle([60, HEIGHT - 110, half_w - 40, HEIGHT - 110 + pad_h], fill=(20, 15, 10, 235), outline=COLOR_KODAK_RED, width=2)
    draw.text((half_w // 2 + 10, HEIGHT - 110 + pad_h // 2), label_left, fill=COLOR_WHITE, font=get_font(20, bold=True), anchor="mm")
    
    # Identificação Lado B (Direita)
    draw.rectangle([half_w + 40, HEIGHT - 110, WIDTH - 60, HEIGHT - 110 + pad_h], fill=(10, 20, 32, 235), outline=COLOR_GOLD, width=2)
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
    box_w = 1420
    box_h = 210
    bx = (WIDTH - box_w) // 2
    by = HEIGHT - 300
    
    # Fundo escuro com borda dourada/carmim
    draw.rectangle([bx, by, bx + box_w, by + box_h], fill=(8, 12, 20, 240), outline=COLOR_GOLD, width=2)
    draw_corner_brackets(draw, bx + 10, by + 10, bx + box_w - 10, by + box_h - 10, arm_len=25, thickness=2, color=COLOR_GOLD, inner_color=COLOR_CARMINE, double=True)
    
    # Identificação de quem está falando
    badge_text = f"FALA REGISTRADA · {speaker_name.upper()}"
    draw.rectangle([bx + 40, by - 18, bx + 40 + len(badge_text) * 12, by + 16], fill=COLOR_CARMINE)
    draw.text((bx + 50, by - 2), badge_text, fill=COLOR_WHITE, font=get_font(16, bold=True), anchor="lm")
    
    font_quote = get_font(30, bold=True, serif=True)
    
    # Quebra de linhas segura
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
        display_line = f'"{line}"' if len(lines) == 1 else (f'"{line}' if i == 0 else (f'{line}"' if i == len(lines)-1 else line))
        draw.text((WIDTH // 2, start_qy + i * 45), display_line, fill=COLOR_GOLD, font=font_quote, anchor="mt")
        
    cursor_x = bx + box_w - 60
    cursor_y = by + box_h - 45
    draw.rectangle([cursor_x, cursor_y, cursor_x + 16, cursor_y + 26], fill=COLOR_WHITE)
    draw.text((bx + 50, by + box_h - 35), "⌨️ REGISTRO HISTÓRICO ORIGINAL · ARQUIVO CONFIDENCIAL", fill=COLOR_GRAY, font=get_font(14, bold=False), anchor="lm")
    
    return canvas

def compor_capa_ato(ato_num, titulo_ato, subtitulo, periodo, img_bg_path):
    """Gera a Capa Oficial Capitular (Regra 3: Zero Text Collision)."""
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (8, 12, 18))
    
    if img_bg_path and Path(img_bg_path).exists():
        bg = Image.open(img_bg_path).convert("RGB")
        bg = ImageOps.fit(bg, (WIDTH, HEIGHT), centering=(0.5, 0.4))
        bg = bg.filter(ImageFilter.GaussianBlur(14))
        dimmer = Image.new("RGBA", (WIDTH, HEIGHT), (6, 10, 18, 190))
        bg.paste(dimmer, (0, 0), dimmer)
        canvas.paste(bg, (0, 0))
    else:
        draw = ImageDraw.Draw(canvas)
        draw.rectangle([0, 0, WIDTH, HEIGHT], fill=(10, 15, 25))
        
    draw = ImageDraw.Draw(canvas)
    draw_corner_brackets(draw, 45, 45, WIDTH - 45, HEIGHT - 45, arm_len=55, thickness=4, color=COLOR_GOLD)
    
    # Zona 1: Logo Oficial (y = 65..165)
    logo_path = BASE_DIR / "assets" / "logo" / "logo_capa_100.png"
    if not logo_path.exists():
        logo_path = BASE_DIR / "assets" / "logo" / "logo_oficial.png"
    if logo_path.exists():
        logo = Image.open(logo_path).convert("RGBA").resize((100, 100), Image.Resampling.LANCZOS)
        canvas.paste(logo, ((WIDTH - 100) // 2, 65), logo)
        
    # Zona 2: Cabeçalho (y = 195)
    draw.text((WIDTH // 2, 195), "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA", fill=COLOR_AMBER, font=get_font(18, bold=True), anchor="mm")
    
    # Zona 3: Badge do Ato (y = 245..295)
    badge_w = 440
    badge_h = 50
    bx = (WIDTH - badge_w) // 2
    by = 245
    draw.rectangle([bx, by, bx + badge_w, by + badge_h], fill=(14, 18, 28, 230), outline=COLOR_GOLD, width=2)
    draw.text((WIDTH // 2, by + badge_h // 2), f"ATO {ato_num} · TRANSIÇÃO CAPITULAR", fill=COLOR_GOLD, font=get_font(20, bold=True), anchor="mm")
    
    # Zona 4: Título Serifado do Ato (y = 430)
    font_title = get_font(42, bold=True, serif=True)
    # Sombra do título
    draw.text((WIDTH // 2 + 2, 432), titulo_ato, fill=(0, 0, 0), font=font_title, anchor="mm")
    draw.text((WIDTH // 2, 430), titulo_ato, fill=COLOR_WHITE, font=font_title, anchor="mm")
    
    # Zona 5: Subtítulo Investigativo (y = 520)
    draw.text((WIDTH // 2, 520), subtitulo, fill=COLOR_GRAY, font=get_font(22, bold=False), anchor="mm")
    
    # Zona 6: Barra de Período Histórico (y = 640..695)
    bar_w = 400
    bar_h = 55
    bar_x = (WIDTH - bar_w) // 2
    bar_y = 640
    draw.rectangle([bar_x, bar_y, bar_x + bar_w, bar_y + bar_h], fill=(220, 38, 38, 230), outline=COLOR_GOLD, width=2)
    draw.text((WIDTH // 2, bar_y + bar_h // 2), f"PERÍODO: {periodo}", fill=COLOR_WHITE, font=get_font(20, bold=True), anchor="mm")
    
    # Zona 7: Rodapé Institucional (y = 950)
    draw.text((WIDTH // 2, 950), "CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL", fill=COLOR_AMBER, font=get_font(16, bold=True), anchor="mm")
    
    return canvas

def formatar_todo_acervo():
    print("=======================================================")
    print("🎨 FORMATANDO ACERVO VISUAL E CAPAS (EPISÓDIO 09)")
    print("=======================================================")
    
    # 1. Capas Capitulares Oficiais (Atos I a V)
    capas_info = [
        (1, "O IMPÉRIO DA PRATA & A MÁQUINA DE DINHEIRO", "O monopólio de 90% do mercado mundial de filmes fotográficos", "1970 — 1975", BRUTO_DIR / "kodak_tower_rochester.jpg"),
        (2, "A INVENÇÃO PROIBIDA NO LABORATÓRIO", "Steve Sasson cria a primeira câmera digital da Terra", "1975 — 1976", BRUTO_DIR / "steve_sasson_camera_proto_hd.png"),
        (3, "A SALA DO CONSELHO & A SENTENÇA DO COFRE", "A reação da cúpula: 'Isso é fofo, mas não conte a ninguém'", "1976 — 1981", BRUTO_DIR / "kodak_boardroom_vintage.jpg"),
        (4, "A ILUSÃO DOS LUCROS & A QUEDA INEVITÁVEL", "Sony, Canon e o golpe de misericórdia de Steve Jobs com o iPhone", "1990 — 2007", BRUTO_DIR / "steve_jobs_iphone_2007.jpg"),
        (5, "A FALÊNCIA DO CAPÍTULO 11 & A LIÇÃO SUPREMA", "A queda de um império de 124 anos e a audácia do medo", "2012 — PRESENTE", BRUTO_DIR / "peticao_falencia_chapter11_2012.jpg")
    ]
    
    for ato_num, titulo, sub, per, bg_path in capas_info:
        capa_img = compor_capa_ato(ato_num, titulo, sub, per, bg_path)
        out1 = CAPAS_DIR / f"capa_ato{ato_num}.jpg"
        out2 = ASSETS_CAPAS_DIR / f"capa_ato{ato_num}.jpg"
        capa_img.save(out1, quality=95)
        capa_img.save(out2, quality=95)
        print(f"✓ Capa Ato {ato_num} gerada: {out1.name}")
        
    # 2. Processamento das 35 Imagens de Cena (Cortes c1_a a c5_f)
    mapping = {
        # Ato I
        "c1_a": (BRUTO_DIR / "kodak_tower_rochester.jpg", False, "yellow"),
        "c1_b": (BRUTO_DIR / "kodacolor_film_box.jpg", False, "yellow"),
        "c1_c": (BRUTO_DIR / "kodak_instamatic_camera.jpg", False, "yellow"),
        "c1_d": (BRUTO_DIR / "kodak_park_aerial.jpg", False, "yellow"),
        
        # Ato II
        "c2_a": (BRUTO_DIR / "steve_sasson_portrait_hd.jpg", True, "yellow"),
        "c2_b": (BRUTO_DIR / "steve_sasson_camera_proto_hd.png", False, "yellow"),
        "c2_c": (BRUTO_DIR / "joy_marshall_primeira_foto_1975.jpg", False, "yellow"),
        "c2_d": (BRUTO_DIR / "patente_us_4131919.jpg", False, "yellow"),
        # c2_e é Typewriter Quote
        
        # Ato III
        "c3_a": (BRUTO_DIR / "kodak_boardroom_vintage.jpg", False, "yellow"),
        # c3_b é Typewriter Quote
        "c3_c": (BRUTO_DIR / "darkroom_film_chemicals.jpg", False, "carmine"),
        "c3_d": (BRUTO_DIR / "relatorio_larry_matteson_1981.jpg", False, "yellow"),
        "c3_e": (BRUTO_DIR / "dossie_encerrado_kodak.jpg", False, "carmine"),
        
        # Ato IV
        "c4_a": (BRUTO_DIR / "grafico_acoes_kodak_1997_2012.jpg", False, "yellow"),
        "c4_b": (BRUTO_DIR / "sony_cybershot_camera.jpg", False, "yellow"),
        "c4_c": (BRUTO_DIR / "kodak_advantix_camera.jpg", False, "yellow"),
        "c4_d": (BRUTO_DIR / "steve_jobs_iphone_2007.jpg", True, "yellow"),
        "c4_e": (BRUTO_DIR / "grafico_colapso_filme.jpg", False, "carmine"),
        
        # Ato V
        "c5_a": (BRUTO_DIR / "peticao_falencia_chapter11_2012.jpg", False, "carmine"),
        "c5_b": (BRUTO_DIR / "kodak_park_aerial.jpg", False, "carmine"),
        # c5_c é Split-Screen
        "c5_d": (BRUTO_DIR / "obama_medal_ceremony_2009.jpg", False, "yellow"),
        "c5_e": (BRUTO_DIR / "dossie_encerrado_kodak.jpg", False, "carmine"),
        "c5_f": (BRUTO_DIR / "tela_final_cta_kodak.jpg", False, "yellow")
    }
    
    for tag, (path, is_vert, tint) in mapping.items():
        if path.exists():
            canvas = make_documentary_canvas(path, is_vertical=is_vert, bg_tint=tint)
        else:
            print(f"⚠️ Imagem não encontrada para {tag}: {path}")
            canvas = Image.new("RGB", (WIDTH, HEIGHT), (12, 16, 24))
        out_f = IMG_DIR / f"{tag}.jpg"
        canvas.save(out_f, quality=95)
        print(f"✓ Corte {tag} formatado: {out_f.name}")
        
    # 3. Cortes Especiais: Typewriter Quotes
    # c2_e: Steve Sasson Quote
    c2_e_img = make_typewriter_quote_image(
        BRUTO_DIR / "steve_sasson_camera_proto_hd.png",
        "Steve Sasson (Inventor da Câmera Digital)",
        "Era uma câmera sem filme. Ninguém jamais havia visto nada parecido.",
        is_vertical=False
    )
    c2_e_img.save(IMG_DIR / "c2_e.jpg", quality=95)
    print("✓ Corte c2_e (Typewriter Steve Sasson) gerado.")
    
    # c3_b: Diretoria Kodak Rejection Quote
    c3_b_img = make_typewriter_quote_image(
        BRUTO_DIR / "kodak_boardroom_vintage.jpg",
        "Alta Cúpula da Eastman Kodak (1976)",
        "Isso é fofo, mas não conte a ninguém. Isso é fotografia sem filme.",
        is_vertical=False
    )
    c3_b_img.save(IMG_DIR / "c3_b.jpg", quality=95)
    print("✓ Corte c3_b (Typewriter Diretoria Kodak) gerado.")
    
    # 4. Corte Especial: Split-Screen c5_c (Kodak vs Instagram)
    c5_c_img = make_split_screen_image(
        BRUTO_DIR / "kodak_tower_rochester.jpg",
        BRUTO_DIR / "kevin_systrom_instagram.jpg",
        "KODAK · 145.000 FUNCIONÁRIOS (FALÊNCIA)",
        "INSTAGRAM · 13 PESSOAS (US$ 1 BILHÃO)",
        "A MAIOR IRONIA DO CAPITALISMO · 2012"
    )
    c5_c_img.save(IMG_DIR / "c5_c.jpg", quality=95)
    print("✓ Corte c5_c (Split-Screen Kodak vs Instagram) gerado.")
    
    print("\n✓ Formatação completa de todo o acervo do Episódio 09 concluída!")

if __name__ == "__main__":
    formatar_todo_acervo()
