"""
Geração de Documentos Forenses, Recortes de Jornal e Gráficos de Mercado · Episódio 08
Sony vs. Nintendo · Códice Corporativo
Gera:
1. Contrato Secreto de 1988 com cláusula fatal e marcador amarelo animado.
2. Primeira página de jornal de época (Chicago Tribune / 1991) sobre a traição.
3. Gráfico 3D / analítico de vendas da 5ª Geração (102M vs 32M).
4. Pasta de arquivo confidencial selada do Códice Corporativo.
5. Capa oficial de conclusão com CTA tríade e teaser de Coca-Cola vs. Pepsi.
"""

import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep08"
BRUTO_DIR = EP_DIR / "acervo_bruto"
BRUTO_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1920
HEIGHT = 1080

COLOR_GOLD = (255, 234, 0)
COLOR_CARMINE = (220, 38, 38)
COLOR_AMBER = (252, 165, 165)
COLOR_WHITE = (255, 255, 255)
COLOR_GRAY = (148, 163, 184)
COLOR_PS_BLUE = (0, 55, 145)
COLOR_NINTENDO_RED = (230, 0, 18)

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
    draw.line([(x2, y2), (x2, y2 - arm_len)], fill=color, width=thickness)

def gerar_contrato_1988():
    """Gera o contrato secreto de 1988 com a cláusula de royalties e marca-texto amarelo."""
    img = Image.new("RGB", (WIDTH, HEIGHT), (14, 18, 26))
    draw = ImageDraw.Draw(img)
    
    # Prancheta de papel envelhecido no centro
    doc_w = 1100
    doc_h = 920
    doc_x = (WIDTH - doc_w) // 2
    doc_y = (HEIGHT - doc_h) // 2
    
    # Fundo papel pergaminho escurecido
    draw.rectangle([doc_x, doc_y, doc_x + doc_w, doc_y + doc_h], fill=(235, 230, 218), outline=(120, 100, 80), width=2)
    
    # Sombra do documento
    shadow = Image.new("RGBA", (doc_w + 40, doc_h + 40), (0, 0, 0, 0))
    s_draw = ImageDraw.Draw(shadow)
    s_draw.rectangle([20, 20, doc_w + 20, doc_h + 20], fill=(0, 0, 0, 180))
    shadow = shadow.filter(ImageFilter.GaussianBlur(15))
    img.paste(shadow, (doc_x - 20, doc_y - 20), shadow)
    
    # Redesenha documento sobre sombra
    draw.rectangle([doc_x, doc_y, doc_x + doc_w, doc_y + doc_h], fill=(242, 238, 226), outline=(90, 75, 60), width=3)
    
    font_mono = get_font(18, bold=False, serif=True)
    font_mono_b = get_font(22, bold=True, serif=True)
    font_head = get_font(26, bold=True, serif=True)
    
    # Cabeçalho do contrato
    draw.text((doc_x + 55, doc_y + 45), "CONFIDENTIAL JOINT DEVELOPMENT AGREEMENT", fill=(40, 30, 20), font=font_head)
    draw.text((doc_x + 55, doc_y + 85), "BETWEEN: SONY CORPORATION (TOKYO) & NINTENDO CO., LTD. (KYOTO)", fill=(80, 60, 40), font=font_mono_b)
    draw.text((doc_x + 55, doc_y + 115), "DATE OF EXECUTION: DECEMBER 23, 1988 · CLASSIFICATION: TOP SECRET", fill=(140, 50, 40), font=font_mono)
    draw.line([(doc_x + 55, doc_y + 145), (doc_x + doc_w - 55, doc_y + 145)], fill=(120, 100, 80), width=2)
    
    # Cláusulas do contrato
    text_clauses = [
        "WHEREAS, Sony has engineered the proprietary 8-channel SPC700 sound processing architecture for the Super Famicom system;",
        "WHEREAS, both parties agree to develop a co-branded CD-ROM peripheral device internally designated as 'Play Station';",
        "",
        "SECTION 4. HARDWARE SPECIFICATIONS & SOUND CHIP DELIVERABLES",
        "4.1. Sony shall deliver complete SPC700 chipsets manufactured at the Nagasaki fabrication facility at designated cost.",
        "4.2. Nintendo shall incorporate said digital acoustic processor into every primary motherboard unit manufactured globally.",
        "",
        "SECTION 8. SOFTWARE LICENSING & MEDIA RIGHTS [CRITICAL CLAUSE]",
        "8.1. Nintendo retains sole proprietary rights and royalties on all silicon-based ROM cartridge software format games.",
        "8.2. SONY CORPORATION SHALL RETAIN SOLE WORLDWIDE LICENSING, MANUFACTURING, AND PUBLISHING RIGHTS OVER ALL CD-ROM ('SUPER DISC') MEDIA AND SOFTWARE FORMATS COMPATIBLE WITH SAID HARDWARE SYSTEM.",
        "8.3. Any third-party software published on optical optical media shall pay direct fabrication and royalty tariffs exclusively to Sony Corporation."
    ]
    
    curr_y = doc_y + 170
    for line in text_clauses:
        if line.startswith("8.2."):
            # Cláusula 8.2 dividida em 4 linhas seguras para caber perfeitamente dentro do papel (doc_w = 1100)
            clause_lines = [
                "8.2. SONY CORPORATION SHALL RETAIN SOLE WORLDWIDE",
                "LICENSING, MANUFACTURING, AND PUBLISHING RIGHTS",
                "OVER ALL CD-ROM ('SUPER DISC') MEDIA AND SOFTWARE",
                "FORMATS COMPATIBLE WITH SAID HARDWARE SYSTEM."
            ]
            hl_h = len(clause_lines) * 26 + 10
            hl_box = [doc_x + 45, curr_y - 6, doc_x + doc_w - 55, curr_y + hl_h]
            hl_overlay = Image.new("RGBA", (hl_box[2] - hl_box[0], hl_box[3] - hl_box[1]), (255, 234, 0, 140))
            img.paste(hl_overlay, (hl_box[0], hl_box[1]), hl_overlay)
            for cl in clause_lines:
                draw.text((doc_x + 55, curr_y), cl, fill=(180, 0, 0), font=font_mono_b)
                curr_y += 26
            curr_y += 14
        elif line.startswith("SECTION"):
            draw.text((doc_x + 55, curr_y), line, fill=(30, 20, 10), font=font_mono_b)
            curr_y += 32
        else:
            draw.text((doc_x + 55, curr_y), line, fill=(60, 50, 40), font=font_mono)
            curr_y += 28
            
    # Carimbo CONFIDENTIAL vermelho diagonal
    stamp = Image.new("RGBA", (450, 120), (0, 0, 0, 0))
    st_draw = ImageDraw.Draw(stamp)
    st_draw.rectangle([5, 5, 440, 110], outline=(200, 30, 30, 200), width=5)
    st_draw.text((30, 30), "TOP SECRET · CONFIDENCIAL", fill=(200, 30, 30, 220), font=get_font(26, bold=True))
    stamp = stamp.rotate(14, expand=True)
    img.paste(stamp, (doc_x + doc_w - 480, doc_y + 55), stamp)
    
    # Assinaturas fictícias de Kutaragi e Yamauchi no rodapé
    draw.line([(doc_x + 90, doc_y + doc_h - 100), (doc_x + 400, doc_y + doc_h - 100)], fill=(80, 70, 60), width=1)
    draw.text((doc_x + 130, doc_y + doc_h - 90), "KEN KUTARAGI (SONY CORP.)", fill=(100, 80, 60), font=font_mono)
    draw.line([(doc_x + doc_w - 400, doc_y + doc_h - 100), (doc_x + doc_w - 90, doc_y + doc_h - 100)], fill=(80, 70, 60), width=1)
    draw.text((doc_x + doc_w - 370, doc_y + doc_h - 90), "HIROSHI YAMAUCHI (NINTENDO)", fill=(100, 80, 60), font=font_mono)
    
    out_path = BRUTO_DIR / "contrato_secreto_1988.jpg"
    img.save(out_path, quality=95)
    print(f"✓ Salvo: {out_path.name}")
    return out_path

def gerar_jornal_chicago_1991():
    """Gera a primeira página do Chicago Tribune cobrindo a traição de Chicago na CES."""
    img = Image.new("RGB", (WIDTH, HEIGHT), (10, 14, 20))
    draw = ImageDraw.Draw(img)
    
    p_w = 1140
    p_h = 940
    p_x = (WIDTH - p_w) // 2
    p_y = (HEIGHT - p_h) // 2
    
    # Sombra do jornal
    shadow = Image.new("RGBA", (p_w + 40, p_h + 40), (0, 0, 0, 0))
    s_draw = ImageDraw.Draw(shadow)
    s_draw.rectangle([20, 20, p_w + 20, p_h + 20], fill=(0, 0, 0, 190))
    shadow = shadow.filter(ImageFilter.GaussianBlur(16))
    img.paste(shadow, (p_x - 20, p_y - 20), shadow)
    
    # Papel do jornal envelhecido
    draw.rectangle([p_x, p_y, p_x + p_w, p_y + p_h], fill=(238, 234, 222), outline=(80, 70, 60), width=2)
    
    font_masthead = get_font(52, bold=True, serif=True)
    font_headline = get_font(38, bold=True, serif=True)
    font_subhead = get_font(21, bold=True, serif=False)
    font_body = get_font(15, bold=False, serif=True)
    font_meta = get_font(13, bold=False, serif=False)
    
    # Cabeçalho do jornal
    draw.text((p_x + p_w // 2, p_y + 40), "Chicago Tribune", fill=(20, 20, 20), font=font_masthead, anchor="mt")
    draw.text((p_x + 50, p_y + 105), "TUESDAY, JUNE 4, 1991 · VOL. CXLIV NO. 155", fill=(80, 70, 60), font=font_meta)
    draw.text((p_x + p_w - 50, p_y + 105), "BUSINESS & TECHNOLOGY SPECIAL · 50 CENTS", fill=(80, 70, 60), font=font_meta, anchor="ra")
    draw.line([(p_x + 40, p_y + 125), (p_x + p_w - 40, p_y + 125)], fill=(40, 40, 40), width=3)
    draw.line([(p_x + 40, p_y + 130), (p_x + p_w - 40, p_y + 130)], fill=(40, 40, 40), width=1)
    
    # Manchete bombástica
    headline_text = "NINTENDO SHOCKS CES: DUMPS SONY FOR PHILIPS"
    draw.text((p_x + p_w // 2, p_y + 160), headline_text, fill=(180, 20, 20), font=font_headline, anchor="mt")
    
    subhead_text = "Japanese Gaming Titan Repudiates Pact 24 Hours After Sony Unveiled 'Play Station' Console"
    draw.text((p_x + p_w // 2, p_y + 215), subhead_text, fill=(50, 45, 40), font=font_subhead, anchor="mt")
    draw.line([(p_x + 40, p_y + 250), (p_x + p_w - 40, p_y + 250)], fill=(120, 110, 100), width=1)
    
    # Três colunas de texto de jornal
    col_w = (p_w - 120) // 3
    col1_x = p_x + 45
    col2_x = col1_x + col_w + 15
    col3_x = col2_x + col_w + 15
    
    draw.text((col1_x, p_y + 265), "CHICAGO (AP) — In the most stunned", fill=(30, 25, 20), font=font_body)
    draw.text((col1_x, p_y + 288), "turnabout in Consumer Electronics Show", fill=(30, 25, 20), font=font_body)
    draw.text((col1_x, p_y + 311), "history, Nintendo of America chairman", fill=(30, 25, 20), font=font_body)
    draw.text((col1_x, p_y + 334), "Howard Lincoln took the podium this morning", fill=(30, 25, 20), font=font_body)
    draw.text((col1_x, p_y + 357), "to announce a global alliance with Philips,", fill=(30, 25, 20), font=font_body)
    draw.text((col1_x, p_y + 380), "repudiating their partnership with Sony.", fill=(30, 25, 20), font=font_body)
    draw.text((col1_x, p_y + 403), "", fill=(30, 25, 20), font=font_body)
    draw.text((col1_x, p_y + 426), "Only twenty-four hours earlier on the very", fill=(30, 25, 20), font=font_body)
    draw.text((col1_x, p_y + 449), "same stage at McCormick Place, Sony Corp.", fill=(30, 25, 20), font=font_body)
    draw.text((col1_x, p_y + 472), "had publicly unveiled the 'Play Station',", fill=(30, 25, 20), font=font_body)
    draw.text((col1_x, p_y + 495), "celebrating an exclusive joint technology.", fill=(30, 25, 20), font=font_body)
    
    # Coluna 2: Boxe analítico com borda
    draw.rectangle([col2_x, p_y + 265, col2_x + col_w, p_y + 540], fill=(225, 220, 208), outline=(100, 90, 80), width=1)
    draw.text((col2_x + 15, p_y + 280), "THE AMBUSH AT MCCORMICK", fill=(140, 20, 20), font=get_font(16, bold=True))
    draw.text((col2_x + 15, p_y + 310), "'We were never informed,' a visibly shaken", fill=(30, 30, 30), font=font_body)
    draw.text((col2_x + 15, p_y + 333), "Sony spokesperson stated off the record.", fill=(30, 30, 30), font=font_body)
    draw.text((col2_x + 15, p_y + 356), "'To repudiate an agreement in foreign soil", fill=(30, 30, 30), font=font_body)
    draw.text((col2_x + 15, p_y + 379), "is unprecedented in Japanese commerce.'", fill=(30, 30, 30), font=font_body)
    draw.text((col2_x + 15, p_y + 412), "Industry analysts confirm that Nintendo", fill=(30, 30, 30), font=font_body)
    draw.text((col2_x + 15, p_y + 435), "executives flew in total secrecy to", fill=(30, 30, 30), font=font_body)
    draw.text((col2_x + 15, p_y + 458), "Eindhoven, Netherlands, to negotiate", fill=(30, 30, 30), font=font_body)
    draw.text((col2_x + 15, p_y + 481), "with Philips behind Sony's back.", fill=(30, 30, 30), font=font_body)
    
    # Coluna 3: Consequências
    draw.text((col3_x, p_y + 265), "WALL STREET REACTION", fill=(30, 25, 20), font=get_font(18, bold=True, serif=True))
    draw.text((col3_x, p_y + 295), "Financial markets reacted with disbelief.", fill=(30, 25, 20), font=font_body)
    draw.text((col3_x, p_y + 318), "Sony stock witnessed immediate volatility,", fill=(30, 25, 20), font=font_body)
    draw.text((col3_x, p_y + 341), "while Nintendo consolidated its imperial", fill=(30, 25, 20), font=font_body)
    draw.text((col3_x, p_y + 364), "iron grip over video game publishing.", fill=(30, 25, 20), font=font_body)
    draw.text((col3_x, p_y + 387), "Whether Sony can salvage its hardware", fill=(30, 25, 20), font=font_body)
    draw.text((col3_x, p_y + 410), "ambitions remains highly doubtful,", fill=(30, 25, 20), font=font_body)
    draw.text((col3_x, p_y + 433), "according to tech analysts in Tokyo.", fill=(30, 25, 20), font=font_body)
    
    out_path = BRUTO_DIR / "jornal_traicao_chicago_1991.jpg"
    img.save(out_path, quality=95)
    print(f"✓ Salvo: {out_path.name}")
    return out_path

def gerar_grafico_mercado():
    """Gera gráfico analítico do massacre de mercado da 5ª geração."""
    img = Image.new("RGB", (WIDTH, HEIGHT), (8, 12, 18))
    draw = ImageDraw.Draw(img)
    
    # Painel central
    p_w = 1400
    p_h = 800
    p_x = (WIDTH - p_w) // 2
    p_y = (HEIGHT - p_h) // 2 - 10
    
    draw.rectangle([p_x, p_y, p_x + p_w, p_y + p_h], fill=(14, 20, 32), outline=(40, 60, 90), width=2)
    draw_corner_brackets(draw, p_x + 15, p_y + 15, p_x + p_w - 15, p_y + p_h - 15, arm_len=35, color=COLOR_GOLD)
    
    font_title = get_font(34, bold=True)
    font_sub = get_font(20, bold=False)
    font_bar = get_font(26, bold=True)
    font_label = get_font(22, bold=True)
    
    draw.text((WIDTH // 2, p_y + 40), "MERCADO GLOBAL DE CONSOLES · 5ª GERAÇÃO (1994 – 2002)", fill=COLOR_GOLD, font=font_title, anchor="mt")
    draw.text((WIDTH // 2, p_y + 85), "AUDITORIA DE VENDAS TOTAIS CUMULATIVAS (EM MILHÕES DE UNIDADES)", fill=COLOR_GRAY, font=font_sub, anchor="mt")
    
    # Linha base do gráfico
    base_y = p_y + p_h - 120
    draw.line([(p_x + 80, base_y), (p_x + p_w - 80, base_y)], fill=(70, 90, 120), width=2)
    
    # Barras: Sony PS1 (102.49M), Nintendo 64 (32.93M), Sega Saturn (9.26M)
    # Escala: 102.49M = 480px altura
    max_sales = 110.0
    max_h_bar = 440
    
    bars = [
        ("SONY PLAYSTATION", 102.49, COLOR_PS_BLUE, (0, 150, 255), "102,49 MILHÕES (69.8%)"),
        ("NINTENDO 64", 32.93, COLOR_NINTENDO_RED, (255, 100, 100), "32,93 MILHÕES (22.4%)"),
        ("SEGA SATURN", 9.26, (60, 70, 85), (140, 160, 180), "9,26 MILHÕES (6.3%)")
    ]
    
    spacing = (p_w - 200) // 3
    for i, (name, sales, col_main, col_light, tag_text) in enumerate(bars):
        bx = p_x + 120 + i * spacing
        bw = 240
        bh = int((sales / max_sales) * max_h_bar)
        by = base_y - bh
        
        # Barra com gradiente/borda luminosa
        draw.rectangle([bx, by, bx + bw, base_y], fill=col_main, outline=col_light, width=3)
        # Topo destacado
        draw.rectangle([bx, by, bx + bw, by + 12], fill=col_light)
        
        # Valor gigante acima da barra
        draw.text((bx + bw // 2, by - 45), tag_text, fill=COLOR_WHITE if i == 0 else COLOR_GRAY, font=font_bar, anchor="mt")
        
        # Nome abaixo da barra
        draw.text((bx + bw // 2, base_y + 25), name, fill=COLOR_WHITE if i == 0 else COLOR_GRAY, font=font_label, anchor="mt")
        
    out_path = BRUTO_DIR / "grafico_mercado_100m.jpg"
    img.save(out_path, quality=95)
    print(f"✓ Salvo: {out_path.name}")
    return out_path

def gerar_pasta_confidencial():
    """Gera a pasta de couro documental fechada do Códice Corporativo."""
    img = Image.new("RGB", (WIDTH, HEIGHT), (12, 16, 22))
    draw = ImageDraw.Draw(img)
    
    f_w = 980
    f_h = 750
    f_x = (WIDTH - f_w) // 2
    f_y = (HEIGHT - f_h) // 2
    
    # Sombra da pasta
    shadow = Image.new("RGBA", (f_w + 50, f_h + 50), (0, 0, 0, 0))
    s_draw = ImageDraw.Draw(shadow)
    s_draw.rectangle([25, 25, f_w + 25, f_h + 25], fill=(0, 0, 0, 210))
    shadow = shadow.filter(ImageFilter.GaussianBlur(18))
    img.paste(shadow, (f_x - 25, f_y - 25), shadow)
    
    # Pasta de couro marrom escuro / cinza militar
    draw.rectangle([f_x, f_y, f_x + f_w, f_y + f_h], fill=(42, 34, 28), outline=(75, 60, 50), width=4)
    draw.rectangle([f_x + 12, f_y + 12, f_x + f_w - 12, f_y + f_h - 12], outline=(90, 75, 65), width=2)
    
    # Etiqueta institucional de papel creme
    tag_w = 700
    tag_h = 320
    tag_x = f_x + (f_w - tag_w) // 2
    tag_y = f_y + 140
    draw.rectangle([tag_x, tag_y, tag_x + tag_w, tag_y + tag_h], fill=(238, 232, 218), outline=(100, 80, 60), width=2)
    
    font_corp = get_font(28, bold=True)
    font_sub = get_font(18, bold=True)
    font_stamp = get_font(32, bold=True)
    
    draw.text((tag_x + tag_w // 2, tag_y + 35), "CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL", fill=(40, 30, 20), font=font_corp, anchor="mt")
    draw.text((tag_x + tag_w // 2, tag_y + 80), "DOSSIÊ DE INVESTIGAÇÃO Nº 08 · SONY VS. NINTENDO", fill=(120, 50, 40), font=font_sub, anchor="mt")
    draw.text((tag_x + tag_w // 2, tag_y + 115), "INCIDENTE DA CES DE CHICAGO (1991) · A ORIGEM DO PLAYSTATION", fill=(70, 60, 50), font=get_font(15, bold=False), anchor="mt")
    draw.line([(tag_x + 40, tag_y + 155), (tag_x + tag_w - 40, tag_y + 155)], fill=(120, 100, 80), width=1)
    
    # Carimbo vermelho CASO ENCERRADO
    stamp = Image.new("RGBA", (580, 110), (0, 0, 0, 0))
    st_draw = ImageDraw.Draw(stamp)
    st_draw.rectangle([5, 5, 570, 100], outline=(200, 30, 30, 230), width=6)
    st_draw.text((25, 28), "CASO ENCERRADO · VEREDITO DEFINITIVO", fill=(200, 30, 30, 240), font=font_stamp)
    stamp = stamp.rotate(-8, expand=True)
    img.paste(stamp, (tag_x + 50, tag_y + 175), stamp)
    
    out_path = BRUTO_DIR / "pasta_confidencial_encerrada.jpg"
    img.save(out_path, quality=95)
    print(f"✓ Salvo: {out_path.name}")
    return out_path

def gerar_capa_conclusao_cta():
    """Gera a capa oficial de encerramento com CTA tríade e cards de vídeos recomendados no ar (YouTube End Screen)."""
    bg_banner_path = BASE_DIR / "assets" / "identidade" / "00 - Banner Oficial 2560x1440 - Paleta Vermelho Carimbo.jpg"
    if bg_banner_path.exists():
        bg_raw = Image.open(bg_banner_path).convert("RGB")
        # Ajusta para 1920x1080 com proporção perfeita
        bg_resized = ImageOps.fit(bg_raw, (WIDTH, HEIGHT), method=Image.Resampling.LANCZOS)
        # Camada escura de fusão (tint) para manter a textura e carimbos do banner visíveis, garantindo legibilidade 100%
        tint = Image.new("RGBA", (WIDTH, HEIGHT), (6, 10, 16, 160))
        img = bg_resized.convert("RGBA")
        img.alpha_composite(tint)
        img = img.convert("RGB")
    else:
        img = Image.new("RGB", (WIDTH, HEIGHT), (8, 12, 18))
    draw = ImageDraw.Draw(img)
    
    # Borda tática dourada
    draw_corner_brackets(draw, 50, 40, WIDTH - 50, HEIGHT - 40, arm_len=55, thickness=4, color=COLOR_GOLD)
    
    # Logo oficial no topo (se existir)
    logo_path = BASE_DIR / "assets" / "logo" / "logo_capa_100.png"
    if logo_path.exists():
        logo_img = Image.open(logo_path).convert("RGBA")
        img.paste(logo_img, ((WIDTH - 100) // 2, 45), logo_img)
        
    font_head = get_font(18, bold=True)
    font_title = get_font(34, bold=True, serif=True)
    font_cta = get_font(20, bold=True)
    font_card_head = get_font(16, bold=True)
    font_card_title = get_font(22, bold=True)
    font_card_sub = get_font(15, bold=False)
    
    draw.text((WIDTH // 2, 160), "CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL", fill=COLOR_AMBER, font=font_head, anchor="mt")
    draw.text((WIDTH // 2, 195), "CONTINUE ASSISTINDO AOS NOSSOS DOSSIÊS NO AR", fill=COLOR_WHITE, font=font_title, anchor="mt")
    
    # Tríade de Botões Interativos Oficiais (Regra 15)
    btn_w = 360
    btn_h = 60
    btn_gap = 35
    start_x = (WIDTH - (3 * btn_w + 2 * btn_gap)) // 2
    btn_y = 265
    
    botoes = [
        ("👍 DEIXE O SEU LIKE", COLOR_GOLD, (10, 14, 22)),
        ("💬 COMENTE O QUE ACHOU", COLOR_CARMINE, COLOR_WHITE),
        ("🔔 INSCREVA-SE NO CANAL", COLOR_PS_BLUE, COLOR_WHITE)
    ]
    
    for i, (text, col_bg, col_txt) in enumerate(botoes):
        bx = start_x + i * (btn_w + btn_gap)
        draw.rectangle([bx, btn_y, bx + btn_w, btn_y + btn_h], fill=col_bg, outline=COLOR_WHITE, width=2)
        draw.text((bx + btn_w // 2, btn_y + btn_h // 2), text, fill=col_txt, font=font_cta, anchor="mm")
        
    # Dois Cards de Vídeos Recomendados no Ar (YouTube End Screen Template 16:9)
    card_w = 640
    card_h = 360
    gap = 80
    c_start_x = (WIDTH - (2 * card_w + gap)) // 2
    c_y = 370
    
    recommended_videos = [
        {
            "tag": "🎬 ASSISTA A SEGUIR · EPISÓDIO 02",
            "title": "A VINGANÇA DA LAMBORGHINI",
            "subtitle": "Como o Insulto de Enzo Ferrari Criou uma Rival Implacável",
            "status": "VÍDEO COMPLETO DISPONÍVEL NO CANAL",
            "color_border": COLOR_CARMINE,
            "color_accent": COLOR_GOLD
        },
        {
            "tag": "🎮 INVESTIGAÇÃO RECOMENDADA · EPISÓDIO 05",
            "title": "O HACK DO SÉCULO: GTA 6",
            "subtitle": "Como um Garoto de 17 Anos Desafiou o Império da Rockstar",
            "status": "VÍDEO COMPLETO DISPONÍVEL NO CANAL",
            "color_border": (56, 189, 248), # Cyan
            "color_accent": COLOR_WHITE
        }
    ]
    
    for i, v in enumerate(recommended_videos):
        cx = c_start_x + i * (card_w + gap)
        # Fundo do card de vídeo
        draw.rectangle([cx, c_y, cx + card_w, c_y + card_h], fill=(14, 20, 32), outline=v["color_border"], width=3)
        draw_corner_brackets(draw, cx + 10, c_y + 10, cx + card_w - 10, c_y + card_h - 10, arm_len=25, thickness=2, color=v["color_accent"])
        
        # Barra de topo do card
        draw.rectangle([cx + 2, c_y + 2, cx + card_w - 2, c_y + 44], fill=(22, 30, 46))
        draw.text((cx + card_w // 2, c_y + 22), v["tag"], fill=v["color_accent"], font=font_card_head, anchor="mm")
        
        # Área de miniatura / preview visual
        draw.rectangle([cx + 25, c_y + 65, cx + card_w - 25, c_y + 235], fill=(8, 12, 18), outline=(50, 70, 100), width=1)
        # Ícone de Play central
        play_cx = cx + card_w // 2
        play_cy = c_y + 150
        draw.polygon([(play_cx - 20, play_cy - 25), (play_cx - 20, play_cy + 25), (play_cx + 25, play_cy)], fill=COLOR_GOLD)
        draw.text((play_cx, play_cy + 45), "[ CLIQUE PARA ASSISTIR ]", fill=COLOR_WHITE, font=get_font(14, bold=True), anchor="mm")
        
        # Título e subtítulo do vídeo no rodapé do card
        draw.text((cx + card_w // 2, c_y + 265), v["title"], fill=COLOR_WHITE, font=font_card_title, anchor="mm")
        draw.text((cx + card_w // 2, c_y + 300), v["subtitle"], fill=COLOR_GRAY, font=font_card_sub, anchor="mm")
        draw.text((cx + card_w // 2, c_y + 332), v["status"], fill=COLOR_GOLD, font=get_font(13, bold=True), anchor="mm")
        
    # Texto de rodapé orientando o clique
    draw.text((WIDTH // 2, HEIGHT - 85), "CLIQUE NOS VÍDEOS NA TELA OU NOS LINKS DA DESCRIÇÃO PARA CONTINUAR ASSISTINDO", fill=COLOR_GRAY, font=get_font(16, bold=False), anchor="mm")
    
    out_path = BRUTO_DIR / "capa_conclusao_cta.jpg"
    img.save(out_path, quality=95)
    print(f"✓ Salvo: {out_path.name}")
    return out_path

if __name__ == "__main__":
    print("=======================================================")
    print("🎨 GERANDO RECORTES, DOCUMENTOS E GRÁFICOS DO EPISÓDIO 08")
    print("=======================================================")
    gerar_contrato_1988()
    gerar_jornal_chicago_1991()
    gerar_grafico_mercado()
    gerar_pasta_confidencial()
    gerar_capa_conclusao_cta()
    print("✓ Todos os documentos e evidências gerados com sucesso!")
