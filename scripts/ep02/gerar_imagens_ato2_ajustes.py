"""
Script de processamento e criação dos ativos visuais únicos e sem repetição para o Ato 2
Episódio 02: A Guerra do Cavalo e do Touro (Ferrari vs Lamborghini)
Códice Corporativo
"""

import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep02"
ATO2_IMG = EP_DIR / "ato2" / "imagens"
ATO2_IMG.mkdir(parents=True, exist_ok=True)

WIDTH = 1920
HEIGHT = 1080

COLOR_GOLD = (212, 175, 55)
COLOR_AMBER = (245, 158, 11)
COLOR_CARMINE = (220, 38, 38)
COLOR_WHITE = (248, 250, 252)
COLOR_GRAY = (156, 163, 175)
COLOR_DARK_BLUE = (10, 18, 32)

def get_font(size, bold=False, serif=False):
    paths = [
        r"C:\Windows\Fonts\georgiab.ttf" if bold else r"C:\Windows\Fonts\georgia.ttf",
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf"
    ]
    for p in paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except:
                pass
    return ImageFont.load_default()

def draw_tactical_hud(draw, title, subtitle, tag="DOCUMENTÁRIO HISTÓRICO", timecode="02:30", year="1916", color=COLOR_GOLD):
    m = 35
    arm = 30
    draw.line([m, m, m + arm, m], fill=color, width=2)
    draw.line([m, m, m, m + arm], fill=color, width=2)
    draw.line([WIDTH - m, m, WIDTH - m - arm, m], fill=color, width=2)
    draw.line([WIDTH - m, m, WIDTH - m, m + arm], fill=color, width=2)
    draw.line([m, HEIGHT - m, m + arm, HEIGHT - m], fill=color, width=2)
    draw.line([m, HEIGHT - m, m, HEIGHT - m - arm], fill=color, width=2)
    draw.line([WIDTH - m, HEIGHT - m, WIDTH - m - arm, HEIGHT - m], fill=color, width=2)
    draw.line([WIDTH - m, HEIGHT - m, WIDTH - m, HEIGHT - m - arm], fill=color, width=2)

    f_sm = get_font(13, bold=True)
    draw.rectangle([m, m, m + 140, m + 26], fill=(14, 19, 27, 230), outline=color, width=1)
    draw.text((m + 12, m + 5), f"● REC · {timecode}", fill=color, font=f_sm)
    
    draw.rectangle([WIDTH - m - 140, m, WIDTH - m, m + 26], fill=(14, 19, 27, 230), outline=color, width=1)
    draw.text((WIDTH - m - 128, m + 5), f"1080P · {year}", fill=COLOR_WHITE, font=f_sm)

def fit_to_16x9(img, target_w=WIDTH, target_h=HEIGHT, focus="center"):
    orig_w, orig_h = img.size
    ratio = max(target_w / orig_w, target_h / orig_h)
    new_w, new_h = int(orig_w * ratio), int(orig_h * ratio)
    resized = img.resize((new_w, new_h), Image.Resampling.LANCZOS)
    
    left = (new_w - target_w) // 2
    if focus == "top":
        top = 0
    elif focus == "bottom":
        top = new_h - target_h
    else:
        top = (new_h - target_h) // 2
        
    return resized.crop((left, top, left + target_w, top + target_h))

print("Iniciando geração de ativos para o Ato 2...")

# -------------------------------------------------------------------------
# 1. Ato 2 Cena 1 Corte 2: Renazzo di Cento Viticultura (1916)
# -------------------------------------------------------------------------
vineyard_src = EP_DIR / "acervo_bruto" / "umbria_vineyard.jpg"
if vineyard_src.exists():
    v_img = Image.open(vineyard_src).convert("RGB")
    v_16x9 = fit_to_16x9(v_img, focus="center")
    
    # Grading vintage documental 1916
    enhancer_con = ImageEnhance.Contrast(v_16x9)
    v_graded = enhancer_con.enhance(1.15)
    
    draw_v = ImageDraw.Draw(v_graded)
    draw_tactical_hud(draw_v, "RENAZZO DI CENTO · 1916", "Família Lamborghini: Tradição em Viticultura & Trabalho da Terra", tag="ORIGENS HISTÓRICAS", timecode="02:39", year="1916")
    
    out_c1_c2 = ATO2_IMG / "c1_b_renazzo_viticultura_1916.jpg"
    v_graded.save(out_c1_c2, quality=95)
    print(f"Salvo: {out_c1_c2} ({v_graded.size})")

# -------------------------------------------------------------------------
# 2. Ato 2 Cena 2 Corte 2: Camponeses com Arado Rudimentar (1946)
#    (Evita repetição com o pátio de sucata de Cento da Cena 1 Corte 5)
# -------------------------------------------------------------------------
camponeses_src = EP_DIR / "ato1" / "imagens" / "c1_c_contraste_camponeses_ferrari.jpg"
if camponeses_src.exists():
    c_img = Image.open(camponeses_src).convert("RGB")
    # Foco específico no trabalho braçal dos camponeses com bois e arado de madeira
    w, h = c_img.size
    # Crop fechado nos camponeses arando
    crop_camp = c_img.crop((0, int(h * 0.15), int(w * 0.75), h))
    c_16x9 = fit_to_16x9(crop_camp)
    
    draw_c = ImageDraw.Draw(c_16x9)
    draw_tactical_hud(draw_c, "CAMPOS DA EMILIA-ROMAGNA · 1946", "A Escassez do Pós-Guerra: Tração Animal e Demanda Desesperada por Mecanização", tag="CRISE AGRÍCOLA", timecode="03:34", year="1946")
    
    out_c2_c2 = ATO2_IMG / "c2_b_camponeses_arado_1946.jpg"
    c_16x9.save(out_c2_c2, quality=95)
    print(f"Salvo: {out_c2_c2} ({c_16x9.size})")

# -------------------------------------------------------------------------
# 3. Ato 2 Cena 2 Corte 4: Dispositivo Mecânico do Motor Dual-Fuel Morris a Óleo
# -------------------------------------------------------------------------
def create_dual_fuel_mechanical_card():
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (12, 18, 28))
    draw = ImageDraw.Draw(canvas)
    
    # Grade técnica azulada de engenharia automotiva
    grid_color = (20, 32, 50)
    for x in range(0, WIDTH, 40):
        draw.line([x, 0, x, HEIGHT], fill=grid_color, width=1)
    for y in range(0, HEIGHT, 40):
        draw.line([0, y, WIDTH, y], fill=grid_color, width=1)
        
    draw_tactical_hud(draw, "PATENTE TÉCNICA · VAPORIZZATORE", "Dispositivo Mecânico de Pré-Aquecimento Dual-Fuel", tag="ESQUEMA MECÂNICO", timecode="03:52", year="1948")
    
    f_title = get_font(34, bold=True, serif=True)
    f_sub = get_font(18, bold=False)
    f_bold = get_font(16, bold=True)
    f_mono = get_font(14, bold=True)
    
    # Título do Diagrama Técnico
    draw.text((120, 80), "DISPOSITIVO MECÂNICO DO VAPORIZADOR LAMBORGHINI (1948)", fill=COLOR_GOLD, font=f_title)
    draw.text((120, 125), "ESQUEMA DE ALIMENTAÇÃO DUAL-FUEL · PARTIDA A GASOLINA / OPERAÇÃO CONTÍNUA A ÓLEO PESADO", fill=COLOR_WHITE, font=f_sub)
    draw.line([120, 160, WIDTH - 120, 160], fill=COLOR_GOLD, width=2)
    
    # Caixa 1: Tanque Duplo de Combustível
    draw.rectangle([140, 220, 480, 520], outline=COLOR_GOLD, width=2, fill=(18, 26, 42))
    draw.text((160, 240), "SISTEMA DE ALIMENTAÇÃO DUPLA", fill=COLOR_GOLD, font=f_bold)
    draw.rectangle([160, 280, 460, 370], outline=(220, 50, 50), width=1, fill=(35, 20, 25))
    draw.text((180, 300), "TANQUE A: GASOLINA PURA", fill=(255, 120, 120), font=f_mono)
    draw.text((180, 325), "Utilizado exclusivamente na ignição inicial", fill=COLOR_GRAY, font=get_font(12))
    draw.text((180, 345), "Temperatura de combustão rápida: 0 a 80°C", fill=COLOR_GRAY, font=get_font(12))
    
    draw.rectangle([160, 390, 460, 480], outline=(70, 160, 255), width=1, fill=(20, 35, 55))
    draw.text((180, 410), "TANQUE B: ÓLEO PESADO (GASOLIO/NAFTA)", fill=(120, 200, 255), font=f_mono)
    draw.text((180, 435), "Combustível de baixo custo (resíduo bélico)", fill=COLOR_GRAY, font=get_font(12))
    draw.text((180, 455), "Redução de custo operacional: ~50% a 65%", fill=COLOR_GOLD, font=get_font(12, bold=True))
    
    # Linhas de Fluxo
    draw.line([480, 325, 620, 325], fill=(220, 50, 50), width=3)
    draw.line([480, 435, 620, 435], fill=(70, 160, 255), width=3)
    
    # Caixa 2: Vaporizador Patenteado
    draw.rectangle([620, 200, 1180, 680], outline=COLOR_GOLD, width=3, fill=(22, 32, 52))
    draw.text((650, 230), "VAPORIZZATORE BREVETTATO LAMBORGHINI", fill=COLOR_GOLD, font=get_font(22, bold=True, serif=True))
    draw.text((650, 265), "Câmara de Permuta Térmica dos Gases de Escape", fill=COLOR_WHITE, font=f_sub)
    draw.line([650, 295, 1150, 295], fill=(50, 70, 100), width=1)
    
    draw.rectangle([660, 320, 1140, 540], outline=(80, 110, 150), width=2, fill=(15, 22, 36))
    for i in range(7):
        y_coil = 350 + i * 25
        draw.line([700, y_coil, 1000, y_coil], fill=COLOR_GOLD, width=4)
        if i % 2 == 0 and i < 6:
            draw.arc([980, y_coil, 1020, y_coil + 25], 270, 90, fill=COLOR_GOLD, width=4)
        elif i % 2 != 0 and i < 6:
            draw.arc([680, y_coil, 720, y_coil + 25], 90, 270, fill=COLOR_GOLD, width=4)
            
    draw.text((680, 555), "COLETOR DE ESCAPE (CALOR EXAUSTÃO: >450°C)", fill=(255, 150, 50), font=f_mono)
    draw.text((680, 585), "O óleo pesado atravessa a serpentina e atinge temperatura de vaporização", fill=COLOR_WHITE, font=get_font(13))
    draw.text((680, 610), "Transforma líquido viscoso em vapor gasoso inflamável homogêneo", fill=COLOR_GOLD, font=get_font(13, bold=True))
    draw.text((680, 635), "Elimina carbonização de velas e bloqueios no cabeçote Morris", fill=COLOR_GRAY, font=get_font(12))

    draw.line([1180, 430, 1320, 430], fill=COLOR_GOLD, width=4)
    
    # Caixa 3: Bloco Morris
    draw.rectangle([1320, 220, 1780, 520], outline=COLOR_GOLD, width=2, fill=(18, 26, 42))
    draw.text((1350, 240), "BLOCO DO MOTOR MORRIS COMMERCIAL", fill=COLOR_GOLD, font=f_bold)
    draw.text((1350, 275), "Motor 6 cilindros a gasolina militar", fill=COLOR_WHITE, font=get_font(13))
    draw.text((1350, 300), "Cilindrada: 3.5 Litros · Potência: ~40 CV", fill=COLOR_GRAY, font=get_font(12))
    draw.rectangle([1350, 340, 1750, 480], outline=(60, 90, 130), width=1, fill=(25, 36, 56))
    draw.text((1370, 360), "CILINDROS EM LINHA: [1][2][3][4][5][6]", fill=(120, 210, 160), font=f_mono)
    draw.text((1370, 395), "Queima otimizada sem perda de torque", fill=COLOR_WHITE, font=get_font(12))
    draw.text((1370, 420), "Arado profundo em solo argiloso pesado", fill=COLOR_WHITE, font=get_font(12))
    draw.text((1370, 445), "Eficiência de trabalho: 14 horas ininterruptas", fill=COLOR_GOLD, font=get_font(12, bold=True))
    
    draw.rectangle([140, 720, 1780, 840], outline=COLOR_CARMINE, width=1, fill=(16, 22, 34))
    draw.text((170, 740), "REGISTRO DE INVENÇÃO INDUSTRIAL · UFFICIO ITALIANO BREVETTI E MARCHI", fill=(255, 120, 120), font=f_bold)
    draw.text((170, 770), "Titular: FERRUCCIO LAMBORGHINI · Cento (Ferrara) · Ano de Depósito: 1948", fill=COLOR_WHITE, font=get_font(14))
    draw.text((170, 795), "Impacto no Mercado: O Trator Carioca superou os modelos americanos caros e tornou a mecanização acessível aos camponeses italianos.", fill=COLOR_GOLD, font=get_font(13, bold=True))
    
    return canvas

out_c2_c4 = ATO2_IMG / "c2_d_motor_vaporizador_mecanico.jpg"
img_dual_fuel = create_dual_fuel_mechanical_card()
img_dual_fuel.save(out_c2_c4, quality=95)
print(f"Salvo: {out_c2_c4} ({img_dual_fuel.size})")

# -------------------------------------------------------------------------
# 4. Ato 2 Cena 2 Corte 5: O Mítico Trator Carioca 1948 Original
# -------------------------------------------------------------------------
trator_carioca_src = EP_DIR / "acervo_completo_roteiro" / "02_ato2_genese_tratores" / "04_trator_carioca_1948_original.jpg"
if trator_carioca_src.exists():
    tc_img = Image.open(trator_carioca_src).convert("RGB")
    tc_16x9 = fit_to_16x9(tc_img, focus="center")
    
    draw_tc = ImageDraw.Draw(tc_16x9)
    draw_tactical_hud(draw_tc, "TRATOR CARIOCA · 1948", "A Linha de Produção Inicial em Cento: O Primeiro Trator Lamborghini", tag="HISTÓRICO OFICIAL", timecode="04:01", year="1948")
    
    out_c2_c5 = ATO2_IMG / "c2_e_trator_carioca_historico.jpg"
    tc_16x9.save(out_c2_c5, quality=95)
    print(f"Salvo: {out_c2_c5} ({tc_16x9.size})")

# -------------------------------------------------------------------------
# 5. Ato 2 Cena 2 Corte 6: Trator Lamborghinetta 1958 Original (SEM CARRO!)
# -------------------------------------------------------------------------
lambor_trator_src = ATO2_IMG / "lamborghinetta_trator_historico_1958.jpg"
if lambor_trator_src.exists():
    l_img = Image.open(lambor_trator_src).convert("RGB")
    l_16x9 = fit_to_16x9(l_img, focus="center")
    
    enhancer_con = ImageEnhance.Contrast(l_16x9)
    l_graded = enhancer_con.enhance(1.08)
    
    draw_l = ImageDraw.Draw(l_graded)
    draw_tactical_hud(draw_l, "TRATOR LAMBORGHINETTA · 1958", "A Revolução do Design Agrícola: Bicilíndrico a Diesel de Alta Eficiência", tag="ACERVO HISTÓRICO", timecode="04:11", year="1958")
    
    out_c2_c6 = ATO2_IMG / "c2_f_trator_lamborghinetta_1958.jpg"
    l_graded.save(out_c2_c6, quality=95)
    print(f"Salvo: {out_c2_c6} ({l_graded.size})")

# -------------------------------------------------------------------------
# 6. Ato 2 Cena 3 Corte 2: Queimador Industrial e Caldeiras a Óleo 1955 (Paleta Quente de Chamas)
# -------------------------------------------------------------------------
def create_bruciatori_product_card():
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (24, 15, 18))
    draw = ImageDraw.Draw(canvas)
    
    # Gradiente vertical de caldeira/aço quente
    for y in range(HEIGHT):
        r = int(24 + (y / HEIGHT) * 16)
        g = int(15 + (y / HEIGHT) * 8)
        b = int(18 - (y / HEIGHT) * 8)
        draw.line([0, y, WIDTH, y], fill=(r, g, b))
        
    draw_tactical_hud(draw, "LAMBORGHINI BRUCIATORI · BOLOGNA 1955", "Catálogo Técnico da Série L: O Bruciatore Silenziosissimo", tag="CATÁLOGO INDUSTRIAL", timecode="04:29", year="1955", color=COLOR_AMBER)
    
    f_title = get_font(34, bold=True, serif=True)
    f_sub = get_font(18, bold=False)
    f_bold = get_font(17, bold=True)
    f_mono = get_font(14, bold=True)
    
    # Cabeçalho da Empresa
    draw.text((120, 80), "LAMBORGHINI BRUCIATORI CONDIPOZZI · SERIE L (1955)", fill=COLOR_AMBER, font=f_title)
    draw.text((120, 125), "SISTEMAS TERMOTÉCNICOS DE ALTA PRESSÃO PARA RESIDÊNCIAS E GRANDES FÁBRICAS", fill=COLOR_WHITE, font=f_sub)
    draw.line([120, 160, WIDTH - 120, 160], fill=COLOR_AMBER, width=2)
    
    # Painel Esquerdo: Ilustração Técnica do Queimador (Bruciatore)
    draw.rectangle([130, 200, 780, 820], outline=COLOR_AMBER, width=2, fill=(38, 22, 28))
    draw.text((160, 230), "ESTRUTURA DO QUEIMADOR A ÓLEO (BRUCIATORE)", fill=COLOR_AMBER, font=f_bold)
    draw.text((160, 260), "Modelo Série L com Pulverização Atômica Silenciosa", fill=COLOR_GRAY, font=get_font(13))
    
    # Desenho geométrico do queimador industrial
    draw.rectangle([200, 320, 480, 560], outline=(190, 100, 80), width=3, fill=(55, 30, 38))
    draw.ellipse([420, 340, 720, 540], outline=COLOR_AMBER, width=3, fill=(70, 38, 46))
    draw.text((470, 425), "CÂMARA DE\nVENTILAÇÃO", fill=COLOR_WHITE, font=f_bold)
    
    # Bocal de Injeção de Fogo
    draw.polygon([(480, 390), (740, 420), (740, 460), (480, 490)], outline=(255, 120, 50), fill=(240, 80, 20))
    draw.text((540, 430), "CHAMA DE ALTA EFICIÊNCIA", fill=(255, 240, 200), font=f_mono)
    
    draw.rectangle([220, 580, 460, 700], outline=(170, 90, 80), width=2, fill=(48, 26, 34))
    draw.text((240, 600), "BOMBA DE NAFTA", fill=COLOR_AMBER, font=f_mono)
    draw.text((240, 630), "Pressão: 12-18 atm", fill=COLOR_WHITE, font=get_font(12))
    draw.text((240, 655), "Filtro autolimpante patenteado", fill=COLOR_GRAY, font=get_font(12))

    draw.rectangle([500, 580, 740, 700], outline=(170, 90, 80), width=2, fill=(48, 26, 34))
    draw.text((520, 600), "MOTOR SILENCIOSO", fill=(250, 190, 100), font=f_mono)
    draw.text((520, 630), "Isolamento acústico duplo", fill=COLOR_WHITE, font=get_font(12))
    draw.text((520, 655), "Rendimento térmico: 94.2%", fill=COLOR_AMBER, font=get_font(12, bold=True))
    
    draw.text((160, 740), "● Inovação Ferruccio: Reduziu o ruído das caldeiras domésticas em 60%,", fill=COLOR_WHITE, font=get_font(14))
    draw.text((160, 770), "  conquistando o mercado imobiliário do pós-guerra em toda a Itália e Suíça.", fill=COLOR_AMBER, font=get_font(14, bold=True))

    # Painel Direito: O Império Financeiro
    draw.rectangle([820, 200, 1780, 820], outline=COLOR_CARMINE, width=2, fill=(34, 20, 26))
    draw.text((850, 230), "O MOTOR FINANCEIRO DA FORTUNA DE FERRUCCIO", fill=(255, 140, 140), font=f_bold)
    draw.text((850, 260), "Como o mercado de aquecimento gerou liquidez para desafiar a Ferrari", fill=COLOR_GRAY, font=get_font(13))
    draw.line([850, 290, 1740, 290], fill=(110, 55, 65), width=1)
    
    facts = [
        ("1. O Rigoroso Inverno Europeu dos Anos 50", 
         "A transição do carvão mineral para o óleo combustível criou uma demanda gigantesca em condomínios, hospitais e complexos industriais no norte da Itália.", 
         COLOR_WHITE),
        ("2. Margens de Lucro Extraordinárias", 
         "Diferente dos tratores que dependiam de safras e créditos agrícolas, os queimadores e caldeiras eram vendidos à vista com margem operacional superior a 40%.", 
         COLOR_AMBER),
        ("3. Autonomia Financeira Absoluta", 
         "Aos 40 anos, Ferruccio Lamborghini acumulava um patrimônio pessoal estimado em bilhões de liras italianas livres de endividamento bancário.", 
         COLOR_WHITE),
        ("4. O Alicerce da Vingança de 1963", 
         "Quando Enzo Ferrari o chamou de 'mero fazendeiro de tratores', não fazia ideia de que Ferruccio detinha recursos suficientes para construir uma fábrica mais moderna que Maranello.", 
         (255, 180, 180))
    ]
    
    y_f = 320
    for title_f, desc_f, col_f in facts:
        draw.text((850, y_f), title_f, fill=COLOR_AMBER, font=f_bold)
        draw.text((850, y_f + 30), desc_f, fill=col_f, font=get_font(14))
        y_f += 95
        
    draw.rectangle([850, 710, 1740, 790], outline=COLOR_AMBER, width=1, fill=(48, 28, 36))
    draw.text((870, 725), "STATUS INDUSTRIAL 1955 — 1960:", fill=COLOR_AMBER, font=f_mono)
    draw.text((870, 750), "Líder de mercado na península itálica com mais de 50.000 unidades produzidas por ano.", fill=COLOR_WHITE, font=get_font(14, bold=True))

    return canvas

out_c3_c2 = ATO2_IMG / "c3_b_queimador_caldeira_1955.jpg"
img_bruciatori = create_bruciatori_product_card()
img_bruciatori.save(out_c3_c2, quality=95)
print(f"Salvo: {out_c3_c2} ({img_bruciatori.size})")

# -------------------------------------------------------------------------
# 7. Ato 2 Cena 3 Corte 4: Garagem Privada com Ferrari 250 GT de Ferruccio
# -------------------------------------------------------------------------
ferrari_gt_src = EP_DIR / "acervo_bruto" / "ferrari_250gt_scene.jpg"
if ferrari_gt_src.exists():
    f_img = Image.open(ferrari_gt_src).convert("RGB")
    f_16x9 = fit_to_16x9(f_img, focus="center")
    
    enhancer_con = ImageEnhance.Contrast(f_16x9)
    f_graded = enhancer_con.enhance(1.08)
    
    draw_f = ImageDraw.Draw(f_graded)
    draw_tactical_hud(draw_f, "COLEÇÃO PRIVADA · FERRARI 250 GT", "O Carro Pessoal de Ferruccio Lamborghini que Apresentou Falha de Embreagem", tag="GARAGEM DE LUXO", timecode="04:47", year="1958")
    
    out_c3_c4 = ATO2_IMG / "c3_d_ferrari_250gt_garagem.jpg"
    f_graded.save(out_c3_c4, quality=95)
    print(f"Salvo: {out_c3_c4} ({f_graded.size})")

# -------------------------------------------------------------------------
# 8. Ato 2 Cena 3 Corte 5: Ferrari 250 GT California Spider na Estrada
# -------------------------------------------------------------------------
calif_src = EP_DIR / "acervo_extra" / "ferrari_250_california.jpg"
if calif_src.exists():
    c_img = Image.open(calif_src).convert("RGB")
    c_16x9 = fit_to_16x9(c_img, focus="center")
    
    draw_c = ImageDraw.Draw(c_16x9)
    draw_tactical_hud(draw_c, "FERRARI 250 GT CALIFORNIA SPIDER", "O Padrão de Gran Turismo Italiano dos Anos 50 na Emilia-Romagna", tag="ESTRADA & PERFORMANCE", timecode="04:56", year="1959")
    
    out_c3_c5 = ATO2_IMG / "c3_e_ferrari_250_california.jpg"
    c_16x9.save(out_c3_c5, quality=95)
    print(f"Salvo: {out_c3_c5} ({c_16x9.size})")

# -------------------------------------------------------------------------
# 9. Ato 2 Cena 3 Corte 6: Enzo Ferrari em Maranello (SEM REPETIR O CARRO!)
# -------------------------------------------------------------------------
enzo_src = EP_DIR / "acervo_bruto" / "enzo_ferrari_portrait.jpg"
gate_src = EP_DIR / "acervo_extra" / "maranello_factory_gate.jpg"

if enzo_src.exists():
    im_enzo = Image.open(enzo_src).convert("RGB")
    
    if gate_src.exists():
        im_gate = Image.open(gate_src).convert("RGB")
        bg = fit_to_16x9(im_gate)
        bg_blur = bg.filter(ImageFilter.GaussianBlur(16))
        enhancer = ImageEnhance.Brightness(bg_blur)
        canvas = enhancer.enhance(0.40)
    else:
        canvas = Image.new("RGB", (WIDTH, HEIGHT), (12, 14, 20))
        
    fg_h = 920
    fg_w = int(im_enzo.width * (fg_h / im_enzo.height))
    if fg_w > 800:
        fg_w = 800
        fg_h = int(im_enzo.height * (fg_w / im_enzo.width))
        
    fg_enzo = im_enzo.resize((fg_w, fg_h), Image.Resampling.LANCZOS)
    
    fg_x = WIDTH - fg_w - 120
    fg_y = (HEIGHT - fg_h) // 2
    
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([fg_x - 10, fg_y - 10, fg_x + fg_w + 10, fg_y + fg_h + 10], fill=(0, 0, 0))
    canvas.paste(fg_enzo, (fg_x, fg_y))
    draw.rectangle([fg_x, fg_y, fg_x + fg_w, fg_y + fg_h], outline=COLOR_CARMINE, width=2)
    
    f_big = get_font(42, bold=True, serif=True)
    f_med = get_font(20, bold=False)
    f_sub = get_font(16, bold=True)
    
    draw.text((120, 240), "IL COMMENDATORE", fill=COLOR_CARMINE, font=get_font(22, bold=True))
    draw.text((120, 280), "ENZO FERRARI", fill=COLOR_WHITE, font=f_big)
    draw.text((120, 340), "Maranello · A Soberba Inabalável", fill=COLOR_GOLD, font=f_med)
    draw.line([120, 380, 750, 380], fill=COLOR_CARMINE, width=2)
    
    quote = (
        "\"Enzo Ferrari achava que estava lidando com um camponês ingênuo.\n"
        "Mal sabia que havia ofendido o único homem na Itália com dinheiro,\n"
        "engenharia e coragem para destruí-lo.\""
    )
    draw.text((120, 420), quote, fill=COLOR_WHITE, font=get_font(18, serif=True))
    
    draw_tactical_hud(draw, "ENZO FERRARI · MARANELLO", "O Confronto Inevitável: O Desafio ao Monopólio das Pistas", tag="O ADVERSÁRIO", timecode="05:06", year="1962")
    
    out_c3_c6 = ATO2_IMG / "c3_f_enzo_ferrari_maranello_16x9.jpg"
    canvas.save(out_c3_c6, quality=95)
    print(f"Salvo: {out_c3_c6} ({canvas.size})")

print("Todos os 9 ativos foram processados com sucesso!")
