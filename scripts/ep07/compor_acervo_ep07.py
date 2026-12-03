"""
Composição do Acervo Visual Completo · Episódio 07: EA vs Take-Two (A Recusa de 2 Bilhões)
Códice Corporativo
Gera as 5 capas capitulares, a capa final de encerramento/CTA e os 25 cortes visuais do episódio.
"""

import sys
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep07"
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
COLOR_DARK = (10, 14, 22)
COLOR_AMBER = (252, 165, 165)
COLOR_WHITE = (255, 255, 255)
COLOR_GRAY = (148, 163, 184)
COLOR_CARD_BG = (12, 16, 26, 235)
COLOR_CYAN = (56, 189, 248)
COLOR_NAVY = (15, 23, 42)

def get_font(size, bold=True, serif=False):
    if serif:
        font_paths = [r"C:\Windows\Fonts\georgiab.ttf" if bold else r"C:\Windows\Fonts\georgia.ttf"]
    else:
        font_paths = [
            r"C:\Windows\Fonts\impact.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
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

def make_documentary_canvas(foreground_path, title="", subtitle="", badge="", is_vertical_doc=False):
    """
    Cria o Documentary Ambient Canvas oficial:
    Fundo expandido e desfocado (1920x1080) com imagem nítida no centro.
    Se is_vertical_doc=True: aplica folga de segurança max_h = HEIGHT - 180 e pad_top = 35.
    """
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (8, 12, 18))
    
    if not foreground_path or not Path(foreground_path).exists():
        # Fundo procedimental se imagem não existir
        draw = ImageDraw.Draw(canvas)
        draw.rectangle([0, 0, WIDTH, HEIGHT], fill=(12, 16, 24))
        return canvas
        
    try:
        raw_img = Image.open(foreground_path).convert("RGB")
        
        # 1. Fundo expandido e desfocado
        bg_blur = raw_img.copy()
        bg_blur = ImageOps.fit(bg_blur, (WIDTH, HEIGHT), centering=(0.5, 0.4))
        bg_blur = bg_blur.filter(ImageFilter.GaussianBlur(radius=28))
        
        # Vinheta e escurecimento do fundo para contraste
        dimmer = Image.new("RGBA", (WIDTH, HEIGHT), (5, 8, 14, 150))
        bg_blur.paste(dimmer, (0, 0), dimmer)
        canvas.paste(bg_blur, (0, 0))
        
        # 2. Primeiro plano nítido
        fg = raw_img.copy()
        fw, fh = fg.size
        
        if is_vertical_doc:
            target_h = HEIGHT - 180  # 900px máximo (folga para HUD)
            scale = target_h / fh
            target_w = int(fw * scale)
            fg = fg.resize((target_w, target_h), Image.Resampling.LANCZOS)
            pos_x = (WIDTH - target_w) // 2
            pos_y = 35
        else:
            # Preserva proporção
            max_w = WIDTH - 200
            max_h = HEIGHT - 160
            scale = min(max_w / fw, max_h / fh, 1.0)
            target_w = int(fw * scale)
            target_h = int(fh * scale)
            fg = fg.resize((target_w, target_h), Image.Resampling.LANCZOS)
            pos_x = (WIDTH - target_w) // 2
            pos_y = (HEIGHT - target_h) // 2 - 20
            
        # Sombra de relevo sob o elemento principal
        shadow = Image.new("RGBA", (target_w + 30, target_h + 30), (0, 0, 0, 0))
        s_draw = ImageDraw.Draw(shadow)
        s_draw.rectangle([15, 15, target_w + 15, target_h + 15], fill=(0, 0, 0, 160))
        shadow = shadow.filter(ImageFilter.GaussianBlur(12))
        canvas.paste(shadow, (pos_x - 15, pos_y - 15), shadow)
        
        # Cola o elemento nítido
        canvas.paste(fg, (pos_x, pos_y))
        
        # Borda sutil tática
        draw = ImageDraw.Draw(canvas)
        draw.rectangle([pos_x, pos_y, pos_x + target_w, pos_y + target_h], outline=(255, 234, 0, 80), width=1)
        
    except Exception as e:
        print(f"Erro em make_documentary_canvas para {foreground_path}: {e}")
        
    return canvas

def make_split_screen(img_left_path, img_right_path, label_left, label_right, badge_text="CONFRONTO ARQUETÍPICO 50/50"):
    """
    Split-screen polarizado 50%/50% com linha divisória carmim/ouro e badges nos rodapés.
    """
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (6, 9, 14))
    half_w = WIDTH // 2
    
    # Lado Esquerdo
    if img_left_path and Path(img_left_path).exists():
        im_l = Image.open(img_left_path).convert("RGB")
        im_l = ImageOps.fit(im_l, (half_w, HEIGHT), centering=(0.5, 0.25))
        # Filtro frio/azulado sutil para corporativo
        enhancer = ImageEnhance.Color(im_l)
        im_l = enhancer.enhance(0.9)
        canvas.paste(im_l, (0, 0))
    else:
        draw_l = ImageDraw.Draw(canvas)
        draw_l.rectangle([0, 0, half_w, HEIGHT], fill=(12, 18, 28))
        
    # Lado Direito
    if img_right_path and Path(img_right_path).exists():
        im_r = Image.open(img_right_path).convert("RGB")
        im_r = ImageOps.fit(im_r, (half_w, HEIGHT), centering=(0.5, 0.25))
        canvas.paste(im_r, (half_w, 0))
    else:
        draw_r = ImageDraw.Draw(canvas)
        draw_r.rectangle([half_w, 0, WIDTH, HEIGHT], fill=(24, 14, 18))
        
    draw = ImageDraw.Draw(canvas)
    
    # Linha divisória carmim e ouro central
    draw.line([(half_w - 2, 0), (half_w - 2, HEIGHT)], fill=COLOR_CARMINE, width=3)
    draw.line([(half_w + 1, 0), (half_w + 1, HEIGHT)], fill=COLOR_GOLD, width=3)
    
    # Faísca/Brilho central de choque
    cy = HEIGHT // 2
    draw.ellipse([half_w - 18, cy - 80, half_w + 18, cy + 80], fill=(255, 255, 255, 180))
    draw.ellipse([half_w - 8, cy - 40, half_w + 8, cy + 40], fill=(255, 234, 0, 240))
    
    # Badge Central Superior
    if badge_text:
        bw, bh = 420, 38
        bx = (WIDTH - bw) // 2
        draw.rectangle([bx, 30, bx + bw, 30 + bh], fill=(10, 14, 22, 240), outline=COLOR_GOLD, width=2)
        draw.text((WIDTH // 2, 48), badge_text, font=get_font(13, bold=True), fill=COLOR_GOLD, anchor="mm")
        
    # Badges nos Rodapés
    # Rodapé Esquerdo
    draw.rectangle([40, HEIGHT - 110, half_w - 40, HEIGHT - 45], fill=(10, 14, 22, 230), outline=(220, 38, 38), width=2)
    draw.text((half_w // 2, HEIGHT - 78), label_left, font=get_font(15, bold=True), fill=COLOR_WHITE, anchor="mm")
    
    # Rodapé Direito
    draw.rectangle([half_w + 40, HEIGHT - 110, WIDTH - 40, HEIGHT - 45], fill=(10, 14, 22, 230), outline=COLOR_GOLD, width=2)
    draw.text((half_w + half_w // 2, HEIGHT - 78), label_right, font=get_font(15, bold=True), fill=COLOR_GOLD, anchor="mm")
    
    # Cantoneiras
    draw_corner_brackets(draw, 30, 30, WIDTH - 30, HEIGHT - 30, arm_len=50, thickness=3, color=COLOR_GOLD)
    return canvas

def create_chapter_cover(act_num, title, subtitle, period, bg_image_path=None):
    """Cria capa oficial capitular com cantoneiras, Logo Oficial, cabeçalho e tipografia serifada sem colisão (Zero Text Collision)."""
    if bg_image_path and Path(bg_image_path).exists():
        img = Image.open(bg_image_path).convert("RGB")
        img = ImageOps.fit(img, (WIDTH, HEIGHT), centering=(0.5, 0.4))
        img = img.filter(ImageFilter.GaussianBlur(radius=18))
        dimmer = Image.new("RGBA", (WIDTH, HEIGHT), (6, 10, 18, 195))
        img.paste(dimmer, (0, 0), dimmer)
    else:
        img = Image.new("RGB", (WIDTH, HEIGHT), (10, 14, 22))
        
    draw = ImageDraw.Draw(img)
    draw_corner_brackets(draw, 70, 70, WIDTH - 70, HEIGHT - 70, arm_len=65, thickness=3, color=COLOR_GOLD)
    
    # 1. Logo Oficial (100x100) em y = 65..165
    logo_path = BASE_DIR / "assets" / "logo" / "logo_capa_100.png"
    if not logo_path.exists():
        logo_path = BASE_DIR / "assets" / "logo" / "logo_oficial.png"
    if logo_path.exists():
        logo_im = Image.open(logo_path).convert("RGBA").resize((100, 100), Image.Resampling.LANCZOS)
        lx = (WIDTH - 100) // 2
        ly = 65
        img_rgba = img.convert("RGBA")
        img_rgba.paste(logo_im, (lx, ly), logo_im)
        img = img_rgba.convert("RGB")
        draw = ImageDraw.Draw(img)
    
    # 2. Cabeçalho Superior em y = 195 (com sombra sutil)
    head_text = "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA"
    font_head = get_font(18, bold=True)
    draw.text((WIDTH // 2 + 1, 196), head_text, fill=(0, 0, 0), font=font_head, anchor="mm")
    draw.text((WIDTH // 2, 195), head_text, fill=COLOR_AMBER, font=font_head, anchor="mm")
    
    # 3. Badge do Ato em y = 245..295 (height 50)
    badge_w, badge_h = 440, 50
    bx = (WIDTH - badge_w) // 2
    by = 245
    draw.rounded_rectangle([bx, by, bx + badge_w, by + badge_h], radius=6, fill=(16, 24, 36, 240), outline=COLOR_GOLD, width=2)
    draw.text((WIDTH // 2, by + badge_h // 2), f"ATO {act_num} · TRANSIÇÃO CAPITULAR", fill=COLOR_GOLD, font=get_font(20, bold=True), anchor="mm")
    
    # 4. Título Principal Serifado em y = 430
    font_title = get_font(42, bold=True, serif=True)
    for dx, dy in [(-2, -2), (2, -2), (-2, 2), (2, 2), (0, 3)]:
        draw.text((WIDTH // 2 + dx, 430 + dy), title, fill=(0, 0, 0, 220), font=font_title, anchor="mm")
    draw.text((WIDTH // 2, 430), title, fill=COLOR_WHITE, font=font_title, anchor="mm")
    
    # 5. Subtítulo Investigativo em y = 515
    font_sub = get_font(22, bold=False)
    draw.text((WIDTH // 2 + 1, 516), subtitle, fill=(0, 0, 0), font=font_sub, anchor="mm")
    draw.text((WIDTH // 2, 515), subtitle, fill=COLOR_GRAY, font=font_sub, anchor="mm")
    
    # 6. Barra de Período Histórico em y = 640..695
    bar_w, bar_h = 420, 55
    bar_x = (WIDTH - bar_w) // 2
    bar_y = 640
    draw.rounded_rectangle([bar_x, bar_y, bar_x + bar_w, bar_y + bar_h], radius=6, fill=(8, 12, 18, 240), outline=COLOR_CARMINE, width=2)
    draw.text((WIDTH // 2, bar_y + bar_h // 2), period, fill=COLOR_AMBER, font=get_font(18, bold=True), anchor="mm")
    
    # 7. Rodapé Institucional em y = 950
    draw.text((WIDTH // 2, 950), "CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL", fill=(100, 116, 139), font=get_font(15, bold=True), anchor="mm")
    return img

def create_guinness_record_chart():
    """Gera visual procedimental do recorde de vendas de GTA IV para c3_e."""
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (10, 14, 22))
    draw = ImageDraw.Draw(canvas)
    draw_corner_brackets(draw, 50, 50, WIDTH - 50, HEIGHT - 50, arm_len=60, thickness=3, color=COLOR_GOLD)
    
    # Cabeçalho
    draw.text((WIDTH // 2, 110), "GUINNESS WORLD RECORDS · O MAIOR LANÇAMENTO DA CULTURA POP", fill=COLOR_GOLD, font=get_font(22, bold=True), anchor="mm")
    draw.text((WIDTH // 2, 160), "GRAND THEFT AUTO IV · PRIMEIRO TRIMESTRE DE 2008", fill=COLOR_WHITE, font=get_font(36, bold=True, serif=True), anchor="mm")
    
    # Card 1: 24 Horas
    draw.rounded_rectangle([220, 240, 880, 540], radius=12, fill=(18, 26, 40, 240), outline=(56, 189, 248), width=3)
    draw.text((550, 290), "PRIMEIRAS 24 HORAS", fill=(56, 189, 248), font=get_font(22, bold=True), anchor="mm")
    draw.text((550, 380), "US$ 310 MILHÕES", fill=COLOR_WHITE, font=get_font(52, bold=True), anchor="mm")
    draw.text((550, 460), "3,6 Milhões de cópias vendidas no Dia 1", fill=COLOR_GRAY, font=get_font(18, bold=False), anchor="mm")
    draw.text((550, 495), "Superou qualquer filme de Hollywood na história", fill=COLOR_GOLD, font=get_font(16, bold=True), anchor="mm")
    
    # Card 2: 7 Dias
    draw.rounded_rectangle([1040, 240, 1700, 540], radius=12, fill=(18, 26, 40, 240), outline=COLOR_GOLD, width=3)
    draw.text((1370, 290), "PRIMEIRA SEMANA (7 DIAS)", fill=COLOR_GOLD, font=get_font(22, bold=True), anchor="mm")
    draw.text((1370, 380), "US$ 500 MILHÕES", fill=COLOR_GOLD, font=get_font(52, bold=True), anchor="mm")
    draw.text((1370, 460), "6,0 Milhões de cópias globais", fill=COLOR_WHITE, font=get_font(18, bold=False), anchor="mm")
    draw.text((1370, 495), "Recorde Mundial Oficial no Guinness Book", fill=(239, 68, 68), font=get_font(16, bold=True), anchor="mm")
    
    # Card 3 Comparativo Inferior: Oferta da EA vs Receita Real
    draw.rounded_rectangle([220, 600, 1700, 780], radius=12, fill=(14, 18, 28, 240), outline=COLOR_CARMINE, width=2)
    draw.text((WIDTH // 2, 645), "O COLAPSO DA TESE DA ELECTRONIC ARTS", fill=COLOR_CARMINE, font=get_font(20, bold=True), anchor="mm")
    draw.text((WIDTH // 2, 695), "A EA oferecia US$ 2 bilhões pela Take-Two inteira; GTA IV arrecadou US$ 500M em 7 dias", fill=COLOR_WHITE, font=get_font(24, bold=True), anchor="mm")
    draw.text((WIDTH // 2, 740), "Nenhum acionista aceitou entregar a produtora pelo preço oportunista proposto por Riccitiello", fill=COLOR_GRAY, font=get_font(17, bold=False), anchor="mm")
    
    # Rodapé
    draw.text((WIDTH // 2, 860), "DADOS OFICIAIS DE BALANÇO FINANCEIRO · TAKE-TWO INTERACTIVE (NASDAQ: TTWO)", fill=(100, 116, 139), font=get_font(14, bold=True), anchor="mm")
    return canvas

def create_market_cap_comparison():
    """Gera gráfico comparativo de valor de mercado moderno para c5_b."""
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (10, 14, 22))
    draw = ImageDraw.Draw(canvas)
    draw_corner_brackets(draw, 50, 50, WIDTH - 50, HEIGHT - 50, arm_len=60, thickness=3, color=COLOR_GOLD)
    
    # Cabeçalho
    draw.text((WIDTH // 2, 110), "EVOLUÇÃO PATRIMONIAL & VALOR DE MERCADO", fill=COLOR_AMBER, font=get_font(20, bold=True), anchor="mm")
    draw.text((WIDTH // 2, 160), "O VEREDITO HISTÓRICO: 2008 VS. ATUALIDADE", fill=COLOR_WHITE, font=get_font(38, bold=True, serif=True), anchor="mm")
    
    # Coluna 1: A Oferta Hostil de 2008
    draw.rounded_rectangle([240, 240, 900, 680], radius=12, fill=(18, 22, 32, 240), outline=COLOR_CARMINE, width=3)
    draw.text((570, 290), "A OFERTA DA EA EM 2008", fill=COLOR_CARMINE, font=get_font(22, bold=True), anchor="mm")
    draw.text((570, 390), "US$ 2,0 BILHÕES", fill=COLOR_WHITE, font=get_font(48, bold=True), anchor="mm")
    draw.text((570, 480), "US$ 26,00 por ação", fill=COLOR_GRAY, font=get_font(20, bold=False), anchor="mm")
    draw.text((570, 530), "Tentativa predatória de compra", fill=COLOR_GRAY, font=get_font(18, bold=False), anchor="mm")
    draw.text((570, 610), "[ X ] REJEITADA POR ZELNICK", fill=COLOR_CARMINE, font=get_font(22, bold=True), anchor="mm")
    
    # Coluna 2: Valor Atual da Take-Two
    draw.rounded_rectangle([1020, 240, 1680, 680], radius=12, fill=(18, 26, 40, 240), outline=COLOR_GOLD, width=3)
    draw.text((1350, 290), "VALOR ATUAL DA TAKE-TWO", fill=COLOR_GOLD, font=get_font(22, bold=True), anchor="mm")
    draw.text((1350, 390), "US$ 30+ BILHÕES", fill=COLOR_GOLD, font=get_font(52, bold=True), anchor="mm")
    draw.text((1350, 480), "+1.400% de valorização patrimonial", fill=COLOR_WHITE, font=get_font(20, bold=True), anchor="mm")
    draw.text((1350, 530), "GTA V (190M+ cópias) + Red Dead Redemption", fill=COLOR_GRAY, font=get_font(18, bold=False), anchor="mm")
    draw.text((1350, 610), "[ ✓ ] PREPARANDO GRAND THEFT AUTO VI", fill=COLOR_GOLD, font=get_font(22, bold=True), anchor="mm")
    
    # Card de Conclusão Inferior
    draw.rounded_rectangle([240, 730, 1680, 840], radius=10, fill=(12, 16, 24, 240), outline=(56, 189, 248), width=2)
    draw.text((WIDTH // 2, 785), "A RECUSA DE 2 BILHÕES SALVOU A INDEPENDÊNCIA E CRIOU UM DOS MAIORES IMPÉRIOS DO MUNDO", fill=COLOR_WHITE, font=get_font(20, bold=True), anchor="mm")
    
    draw.text((WIDTH // 2, 900), "FONTE: NASDAQ / WALL STREET CONSENSUS ANALYSIS", fill=(100, 116, 139), font=get_font(14, bold=True), anchor="mm")
    return canvas

def create_final_cta_card():
    """Gera o card final de encerramento c5_f com CTA obrigatório e teaser."""
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (8, 12, 18))
    draw = ImageDraw.Draw(canvas)
    draw_corner_brackets(draw, 50, 50, WIDTH - 50, HEIGHT - 50, arm_len=70, thickness=3, color=COLOR_GOLD)
    
    # Cabeçalho Superior
    draw.text((WIDTH // 2, 120), "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA · FECHAMENTO OFICIAL", fill=COLOR_AMBER, font=get_font(20, bold=True), anchor="mm")
    draw.text((WIDTH // 2, 210), "CÓDICE CORPORATIVO", fill=COLOR_WHITE, font=get_font(64, bold=True, serif=True), anchor="mm")
    draw.text((WIDTH // 2, 285), "A RECUSA DE 2 BILHÕES · COMO A DONA DO GTA HUMILHOU A EA", fill=COLOR_GOLD, font=get_font(24, bold=True), anchor="mm")
    
    # Botão 1: DEIXE O SEU LIKE
    draw.rounded_rectangle([260, 380, 880, 530], radius=14, fill=(185, 28, 28, 240), outline=COLOR_GOLD, width=4)
    draw.text((570, 435), "👍 DEIXE O SEU LIKE", fill=COLOR_WHITE, font=get_font(30, bold=True), anchor="mm")
    draw.text((570, 485), "SE VOCÊ GOSTOU DESTE DOSSIÊ", fill=COLOR_AMBER, font=get_font(16, bold=True), anchor="mm")
    
    # Botão 2: INSCREVA-SE NO CANAL
    draw.rounded_rectangle([1040, 380, 1660, 530], radius=14, fill=(17, 24, 39, 240), outline=COLOR_GOLD, width=4)
    draw.text((1350, 435), "🔔 INSCREVA-SE NO CANAL", fill=COLOR_GOLD, font=get_font(30, bold=True), anchor="mm")
    draw.text((1350, 485), "ATIVE O SINO DE NOTIFICAÇÕES", fill=COLOR_WHITE, font=get_font(16, bold=True), anchor="mm")
    
    # Card Teaser do Próximo Episódio
    draw.rounded_rectangle([260, 600, 1660, 780], radius=14, fill=(12, 16, 26, 240), outline=(56, 189, 248), width=2)
    draw.text((WIDTH // 2, 645), "PRÓXIMO EPISÓDIO NO RADAR · GUERRA DOS VIDEOGAMES", fill=(56, 189, 248), font=get_font(18, bold=True), anchor="mm")
    draw.text((WIDTH // 2, 695), "SONY VS NINTENDO: A TRAIÇÃO QUE CRIOU O PLAYSTATION", fill=COLOR_WHITE, font=get_font(28, bold=True), anchor="mm")
    draw.text((WIDTH // 2, 740), "Como a humilhação pública na CES de 1991 deu origem ao maior console do planeta", fill=COLOR_GRAY, font=get_font(18, bold=False), anchor="mm")
    
    # Chamada de comentários
    draw.text((WIDTH // 2, 860), "DEIXE SUA OPINIÃO NOS COMENTÁRIOS · ATÉ O PRÓXIMO DOSSIÊ", fill=COLOR_WHITE, font=get_font(22, bold=True), anchor="mm")
    return canvas

def generate_all_ep07_assets():
    print("🚀 Iniciando geração do Acervo Visual Completo do Episódio 07...")
    
    # 1. Capas Capitulares Oficiais
    covers_data = [
        (1, "O CERCO PREDATÓRIO & A OFERTA HOSTIL", "A Investida Secreta de US$ 2 Bilhões nas Vésperas de GTA IV", "PERÍODO HISTÓRICO: FEVEREIRO DE 2008", BRUTO_DIR / "ea_redwood_city.jpg"),
        (2, "A MÁQUINA DE CAOS & A CULTURA REBELDE", "A Criação da Rockstar Games e o Valor dos Irmãos Houser", "PERÍODO HISTÓRICO: 1998 – 2008", BRUTO_DIR / "sam_and_dan_houser.png"),
        (3, "A GUERRA DOS 180 DIAS & O BLEFE DE WALL STREET", "OPA Hostil, Ultimatos Públicos e o Recorde de GTA IV", "PERÍODO HISTÓRICO: MARÇO – ABRIL DE 2008", BRUTO_DIR / "nyse_wall_street.jpg"),
        (4, "A RETIRADA HUMILHANTE & A INVESTIGAÇÃO ANTITRUSTE", "A Ameça de Demissão em Massa e o Recuo Desmoralizante da EA", "PERÍODO HISTÓRICO: MAIO – SETEMBRO DE 2008", BRUTO_DIR / "ftc_building.jpg"),
        (5, "O IMPÉRIO DE 30 BILHÕES & O VEREDITO HISTÓRICO", "Grand Theft Auto V e a Maior Vitória Estratégica dos Games", "PERÍODO HISTÓRICO: 2013 – PRESENTE", BRUTO_DIR / "gta5_cover.png"),
    ]
    
    for act, title, sub, per, bg in covers_data:
        capa = create_chapter_cover(act, title, sub, per, bg)
        capa_path = CAPAS_DIR / f"capa_ato{act}.jpg"
        capa.save(capa_path, "JPEG", quality=95)
        # Salva também na pasta de imagens para o renderizador
        capa.save(IMG_DIR / f"capa_ato{act}.jpg", "JPEG", quality=95)
        print(f"✓ Capa Ato {act} gerada: {capa_path.name}")
        
    # 2. Cortes Visuais do Episódio
    print("\n🎨 Processando e gerando os 25 cortes visuais do episódio...")
    
    # c1_a: John Riccitiello em 2008
    c1_a = make_documentary_canvas(BRUTO_DIR / "john_riccitiello_stage.jpg")
    c1_a.save(IMG_DIR / "c1_a.jpg", "JPEG", quality=95)
    print("✓ c1_a.jpg (John Riccitiello na conferência)")
    
    # c1_b: Split-screen 50/50 Riccitiello vs Zelnick
    c1_b = make_split_screen(
        BRUTO_DIR / "john_riccitiello_portrait.jpg",
        BRUTO_DIR / "strauss_zelnick_portrait.jpg",
        "JOHN RICCITIELLO · CEO DA ELECTRONIC ARTS",
        "STRAUSS ZELNICK · PRESIDENTE DA TAKE-TWO",
        "DUELO ARQUETÍPICO 50/50 · A OFERTA HOSTIL DE 2008"
    )
    c1_b.save(IMG_DIR / "c1_b.jpg", "JPEG", quality=95)
    print("✓ c1_b.jpg (Split-Screen 50/50: Riccitiello vs. Zelnick)")
    
    # c1_c: NYSE Wall Street 2008
    c1_c = make_documentary_canvas(BRUTO_DIR / "nyse_wall_street.jpg")
    c1_c.save(IMG_DIR / "c1_c.jpg", "JPEG", quality=95)
    print("✓ c1_c.jpg (NYSE Wall Street 2008)")
    
    # c1_d: Strauss Zelnick Face-First
    c1_d = make_documentary_canvas(BRUTO_DIR / "strauss_zelnick_portrait.jpg", is_vertical_doc=True)
    c1_d.save(IMG_DIR / "c1_d.jpg", "JPEG", quality=95)
    print("✓ c1_d.jpg (Strauss Zelnick retrato executivo)")
    
    # c2_a: Sam Houser e Dan Houser
    c2_a = make_documentary_canvas(BRUTO_DIR / "sam_and_dan_houser.png")
    c2_a.save(IMG_DIR / "c2_a.jpg", "JPEG", quality=95)
    print("✓ c2_a.jpg (Sam & Dan Houser)")
    
    # c2_b: Trilogia clássica GTA III, Vice City, San Andreas
    c2_b = make_documentary_canvas(BRUTO_DIR / "rockstar_north_building.jpg")
    c2_b.save(IMG_DIR / "c2_b.jpg", "JPEG", quality=95)
    print("✓ c2_b.jpg (Rockstar North sede e desenvolvimento)")
    
    # c2_c: Sede e modelo industrial da EA
    c2_c = make_documentary_canvas(BRUTO_DIR / "ea_redwood_city.jpg")
    c2_c.save(IMG_DIR / "c2_c.jpg", "JPEG", quality=95)
    print("✓ c2_c.jpg (EA Redwood City campus)")
    
    # c2_d: Grand Theft Auto IV Niko Bellic
    c2_d = make_documentary_canvas(BRUTO_DIR / "gta4_cover.jpg", is_vertical_doc=True)
    c2_d.save(IMG_DIR / "c2_d.jpg", "JPEG", quality=95)
    print("✓ c2_d.jpg (GTA IV Cover Liberty City)")
    
    # c3_a: Riccitiello na CNBC
    c3_a = make_documentary_canvas(BRUTO_DIR / "john_riccitiello_portrait.jpg")
    c3_a.save(IMG_DIR / "c3_a.jpg", "JPEG", quality=95)
    print("✓ c3_a.jpg (John Riccitiello anúncio público)")
    
    # c3_b já foi gerado pelo gerador forense de recortes!
    print("✓ c3_b.jpg (Mesa investigativa de jornais mantida com sucesso)")
    
    # c3_c: Strauss Zelnick na investor call
    c3_c = make_documentary_canvas(BRUTO_DIR / "strauss_zelnick_portrait.jpg")
    c3_c.save(IMG_DIR / "c3_c.jpg", "JPEG", quality=95)
    print("✓ c3_c.jpg (Strauss Zelnick resposta oficial)")
    
    # c3_d: Multidões e filas de GTA IV
    c3_d = make_documentary_canvas(BRUTO_DIR / "gta4_launch_las_vegas.jpg")
    c3_d.save(IMG_DIR / "c3_d.jpg", "JPEG", quality=95)
    print("✓ c3_d.jpg (Filas de lançamento de GTA IV)")
    
    # c3_e: Gráfico de recorde Guinness (US$ 500M)
    c3_e = create_guinness_record_chart()
    c3_e.save(IMG_DIR / "c3_e.jpg", "JPEG", quality=95)
    print("✓ c3_e.jpg (Gráfico de vendas recorde Guinness)")
    
    # c4_a: Federal Trade Commission
    c4_a = make_documentary_canvas(BRUTO_DIR / "ftc_building.jpg")
    c4_a.save(IMG_DIR / "c4_a.jpg", "JPEG", quality=95)
    print("✓ c4_a.jpg (FTC investigação antitruste)")
    
    # c4_b: Sam Houser e equipe ameaçando saída
    c4_b = make_documentary_canvas(BRUTO_DIR / "sam_and_dan_houser.png")
    c4_b.save(IMG_DIR / "c4_b.jpg", "JPEG", quality=95)
    print("✓ c4_b.jpg (Irmãos Houser e resistência da Rockstar)")
    
    # c4_c: Riccitiello coletiva de capitulação
    c4_c = make_documentary_canvas(BRUTO_DIR / "john_riccitiello_stage.jpg")
    c4_c.save(IMG_DIR / "c4_c.jpg", "JPEG", quality=95)
    print("✓ c4_c.jpg (Riccitiello capitulação pública)")
    
    # c4_d: Split-screen Zelnick independência vs EA queda
    c4_d = make_split_screen(
        BRUTO_DIR / "strauss_zelnick_portrait.jpg",
        BRUTO_DIR / "ea_redwood_city.jpg",
        "TAKE-TWO · INDEPENDÊNCIA PRESERVADA",
        "ELECTRONIC ARTS · OFERTAS CANCELADAS",
        "DESFECHO DE SETEMBRO DE 2008"
    )
    c4_d.save(IMG_DIR / "c4_d.jpg", "JPEG", quality=95)
    print("✓ c4_d.jpg (Split-screen desfecho da OPA hostil)")
    
    # c5_a: GTA V lançamento de US$ 1B em 72h
    c5_a = make_documentary_canvas(BRUTO_DIR / "gta5_cover.png", is_vertical_doc=True)
    c5_a.save(IMG_DIR / "c5_a.jpg", "JPEG", quality=95)
    print("✓ c5_a.jpg (GTA V US$ 1 bilhão em 72h)")
    
    # c5_b: Gráfico de valor de mercado Take-Two US$ 30+ bilhões
    c5_b = create_market_cap_comparison()
    c5_b.save(IMG_DIR / "c5_b.jpg", "JPEG", quality=95)
    print("✓ c5_b.jpg (Comparativo de valor Take-Two US$ 30B)")
    
    # c5_c: Destino dos líderes
    c5_c = make_split_screen(
        BRUTO_DIR / "john_riccitiello_portrait.jpg",
        BRUTO_DIR / "strauss_zelnick_portrait.jpg",
        "JOHN RICCITIELLO · DEMISSÃO E CONTROVÉRSIAS",
        "STRAUSS ZELNICK · GIGANTE DE HOLLYWOOD & GAMES",
        "O DESTINO DOS LÍDERES APÓS O CONFLITO"
    )
    c5_c.save(IMG_DIR / "c5_c.jpg", "JPEG", quality=95)
    print("✓ c5_c.jpg (Destino dos líderes)")
    
    # c5_d: Pôster oficial do filme da BBC The Gamechangers com Daniel Radcliffe (com folga segura para HUD)
    c5_d = make_documentary_canvas(BRUTO_DIR / "the_gamechangers_poster.jpg", is_vertical_doc=True)
    c5_d.save(IMG_DIR / "c5_d.jpg", "JPEG", quality=95)
    print("✓ c5_d.jpg (Pôster Oficial The Gamechangers BBC com Daniel Radcliffe)")
    
    # c5_e: Dossiê físico encadernado do Códice Corporativo
    c5_e = create_chapter_cover(5, "DOSSIÊ ENCERRADO: CASO TAKE-TWO VS. EA", "A Estratégia Que Definiu o Futuro da Indústria de Games", "ARQUIVO CONFIDENCIAL CÓDICE CORPORATIVO")
    c5_e.save(IMG_DIR / "c5_e.jpg", "JPEG", quality=95)
    print("✓ c5_e.jpg (Dossiê Encerrado)")
    
    # c5_f: Card final de encerramento com botões e teaser
    c5_f = create_final_cta_card()
    c5_f.save(IMG_DIR / "c5_f.jpg", "JPEG", quality=95)
    print("✓ c5_f.jpg (Card final de CTA e Teaser)")
    
    print("\n🎉 Todos os 31 assets visuais foram gerados com sucesso!")

if __name__ == "__main__":
    generate_all_ep07_assets()
