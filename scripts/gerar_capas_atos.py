import os
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = BASE_DIR / "assets" / "capas"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1920
HEIGHT = 1080

COLOR_BG = (7, 10, 15)              # Ônix Profundo
COLOR_GOLD = (220, 38, 38)          # Vermelho Carimbo Confidencial #DC2626
COLOR_AMBER = (252, 165, 165)        # Escarlate Alerta Suave #FCA5A5
COLOR_WHITE = (248, 250, 252)        # Branco Platina #F8FAFC
COLOR_GRAY = (148, 163, 184)         # Cinza Dossiê #94A3B8
COLOR_DARK_CARD = (12, 16, 23, 230)  # Glassmorphism
COLOR_LINE = (65, 30, 30)            # Linha sutil avermelhada

def get_font(size, bold=False, serif=False):
    if serif:
        font_paths = [
            r"C:\Windows\Fonts\georgiab.ttf" if bold else r"C:\Windows\Fonts\georgia.ttf",
            r"C:\Windows\Fonts\timesbd.ttf" if bold else r"C:\Windows\Fonts\times.ttf",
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

def draw_corner_brackets(draw, x0, y0, x1, y1, arm_len=36, thickness=3, color=COLOR_GOLD):
    # Top-Left
    draw.line([x0, y0, x0 + arm_len, y0], fill=color, width=thickness)
    draw.line([x0, y0, x0, y0 + arm_len], fill=color, width=thickness)
    # Top-Right
    draw.line([x1, y0, x1 - arm_len, y0], fill=color, width=thickness)
    draw.line([x1, y0, x1, y0 + arm_len], fill=color, width=thickness)
    # Bottom-Left
    draw.line([x0, y1, x0 + arm_len, y1], fill=color, width=thickness)
    draw.line([x0, y1, x0, y1 - arm_len], fill=color, width=thickness)
    # Bottom-Right
    draw.line([x1, y1, x1 - arm_len, y1], fill=color, width=thickness)
    draw.line([x1, y1, x1, y1 - arm_len], fill=color, width=thickness)

def draw_diamond(draw, cx, cy, radius, fill_color=COLOR_GOLD):
    points = [
        (cx, cy - radius),
        (cx + radius, cy),
        (cx, cy + radius),
        (cx - radius, cy),
    ]
    draw.polygon(points, fill=fill_color)

def generate_act_cover(act_data, output_path):
    # 1. Base canvas com gradiente radial sutil (foco de iluminação central)
    canvas = Image.new("RGBA", (WIDTH, HEIGHT), COLOR_BG)
    draw = ImageDraw.Draw(canvas)
    
    # Criar camada de gradiente e micro-grade tática
    center_x, center_y = WIDTH // 2, HEIGHT // 2 - 50
    for radius in range(900, 100, -100):
        alpha = int(14 * (1.0 - radius / 900.0))
        draw.ellipse([center_x - radius, center_y - int(radius * 0.6),
                      center_x + radius, center_y + int(radius * 0.6)],
                     fill=(24, 34, 48, alpha))
                     
    # Micro-grade de coordenadas (pontos técnicos sutis)
    for x in range(120, WIDTH - 100, 120):
        for y in range(120, HEIGHT - 100, 120):
            draw.point((x, y), fill=(80, 100, 125, 45))
            
    # Linhas de enquadramento geral (Moldura com recuo de 45px)
    margin = 45
    draw.rectangle([margin, margin, WIDTH - margin, HEIGHT - margin], outline=(80, 20, 20, 80), width=1)
    draw.rectangle([margin + 10, margin + 10, WIDTH - margin - 10, HEIGHT - margin - 10], outline=(60, 20, 20, 50), width=1)
    
    # Cantoneiras táticas douradas reforçadas
    draw_corner_brackets(draw, margin, margin, WIDTH - margin, HEIGHT - margin, arm_len=38, thickness=3, color=COLOR_GOLD)
    
    # Cruzetas de alinhamento (+) nos quatro cantos
    for cx, cy in [(margin + 45, margin + 45), (WIDTH - margin - 45, margin + 45),
                   (margin + 45, HEIGHT - margin - 45), (WIDTH - margin - 45, HEIGHT - margin - 45)]:
        draw.line([cx - 7, cy, cx + 7, cy], fill=(*COLOR_GOLD, 160), width=1)
        draw.line([cx, cy - 7, cx, cy + 7], fill=(*COLOR_GOLD, 160), width=1)

    # 2. Header Superior (Faixa de Classificação e Metadados do Canal)
    f_header_tech = get_font(12, bold=True)
    f_header_brand = get_font(14, bold=True)
    
    draw.text((margin + 30, margin + 28), "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA", fill=COLOR_GRAY, font=f_header_tech)
    draw.text((WIDTH - margin - 30, margin + 28), "REGISTRO DE TRANSIÇÃO CAPITULAR", fill=COLOR_GRAY, font=f_header_tech, anchor="ra")
    
    # Marca do Canal Centralizada no topo
    brand_title = "CÓDICE CORPORATIVO • EPISÓDIO 01"
    draw.text((WIDTH // 2, margin + 28), brand_title, fill=COLOR_GOLD, font=f_header_brand, anchor="mm")
    
    # Filete dourado sob o cabeçalho
    draw.line([margin + 30, margin + 50, WIDTH - margin - 30, margin + 50], fill=(*COLOR_GOLD, 70), width=1)
    
    # 3. Badge do Ato (Ex: [ ATO II · CAPÍTULO 02 ])
    act_badge_text = act_data.get("badge", "ATO II").upper()
    f_badge = get_font(14, bold=True)
    
    badge_w = 260
    badge_h = 36
    badge_x = (WIDTH - badge_w) // 2
    badge_y = 195
    
    # Fundo do badge
    draw.rectangle([badge_x, badge_y, badge_x + badge_w, badge_y + badge_h], fill=COLOR_DARK_CARD, outline=COLOR_GOLD, width=1)
    draw.rectangle([badge_x, badge_y, badge_x + 5, badge_y + badge_h], fill=COLOR_GOLD)
    draw.rectangle([badge_x + badge_w - 5, badge_y, badge_x + badge_w, badge_y + badge_h], fill=COLOR_GOLD)
    draw.text((WIDTH // 2, badge_y + badge_h // 2), act_badge_text, fill=COLOR_GOLD, font=f_badge, anchor="mm")
    
    # Losangos laterais ao badge
    draw_diamond(draw, badge_x - 30, badge_y + badge_h // 2, 4, COLOR_GOLD)
    draw.line([badge_x - 120, badge_y + badge_h // 2, badge_x - 40, badge_y + badge_h // 2], fill=(*COLOR_GOLD, 100), width=1)
    draw_diamond(draw, badge_x + badge_w + 30, badge_y + badge_h // 2, 4, COLOR_GOLD)
    draw.line([badge_x + badge_w + 40, badge_y + badge_h // 2, badge_x + badge_w + 120, badge_y + badge_h // 2], fill=(*COLOR_GOLD, 100), width=1)

    # 4. Título Principal do Ato (Tipografia Imponente em Serif Cinzel/Georgia)
    f_title = get_font(56, bold=True, serif=True)
    f_title_sub = get_font(26, bold=True)
    f_desc = get_font(18, bold=False)
    
    title_text = act_data.get("title", "A GÊNESE & A AUDÁCIA DE BERLIM")
    sub_text = act_data.get("subtitle", "Da Lavanderia Materna ao Triunfo Olímpico de Jesse Owens")
    desc_text = act_data.get("desc", "1920 — 1936 · O Surgimento da Gebrüder Dassler e o Primeiro Golpe de Mestre Internacional")
    
    # Sombra do título
    draw.text((WIDTH // 2 + 2, 300 + 2), title_text, fill=(0, 0, 0, 240), font=f_title, anchor="mm")
    draw.text((WIDTH // 2, 300), title_text, fill=COLOR_WHITE, font=f_title, anchor="mm")
    
    # Linha divisória dourada estilizada
    div_y = 365
    draw.line([WIDTH // 2 - 380, div_y, WIDTH // 2 + 380, div_y], fill=COLOR_GOLD, width=2)
    draw_diamond(draw, WIDTH // 2, div_y, 6, COLOR_GOLD)
    draw.line([WIDTH // 2 - 250, div_y + 6, WIDTH // 2 + 250, div_y + 6], fill=(*COLOR_AMBER, 130), width=1)
    
    # Subtítulo em Âmbar
    draw.text((WIDTH // 2, 420), sub_text, fill=COLOR_AMBER, font=f_title_sub, anchor="mm")
    # Resumo / Âncora Histórica
    draw.text((WIDTH // 2, 475), desc_text, fill=COLOR_GRAY, font=f_desc, anchor="mm")
    
    # 5. Painel Inferior de Inteligência & Metadados do Ato (Telemetry Box)
    panel_w = WIDTH - 2 * (margin + 60)
    panel_h = 160
    panel_x = margin + 60
    panel_y = 660
    
    # Fundo Glassmorphism com borda dourada suave
    draw.rectangle([panel_x, panel_y, panel_x + panel_w, panel_y + panel_h], fill=COLOR_DARK_CARD, outline=(*COLOR_GOLD, 90), width=1)
    draw.rectangle([panel_x, panel_y, panel_x + panel_w, panel_y + 4], fill=COLOR_GOLD)
    
    # 4 Colunas de Metadados Históricos
    meta_cols = act_data.get("metadata", [
        {"label": "CRONOLOGIA", "main": "1920 — 1936", "sub": "Pós-Guerra & Berlim 1936"},
        {"label": "LOCAL DE AÇÃO", "main": "Herzogenaurach & Berlim", "sub": "Baviera / Olympiastadion"},
        {"label": "PROTAGONISTAS", "main": "Adi Dassler · Rudi Dassler", "sub": "Jesse Owens (Atleta Símbolo)"},
        {"label": "CONFLITO CENTRAL", "main": "Engenharia vs. Ambição", "sub": "Início da Paranoia Competitiva"}
    ])
    
    f_meta_lbl = get_font(11, bold=True)
    f_meta_main = get_font(17, bold=True)
    f_meta_sub = get_font(12, bold=False)
    
    col_w = panel_w // len(meta_cols)
    for i, col in enumerate(meta_cols):
        cx = panel_x + i * col_w + 30
        cy = panel_y + 24
        
        # Etiqueta / Label
        draw.text((cx, cy), col["label"], fill=COLOR_GOLD, font=f_meta_lbl)
        # Valor Principal
        draw.text((cx, cy + 24), col["main"], fill=COLOR_WHITE, font=f_meta_main)
        # Sub-valor
        draw.text((cx, cy + 54), col["sub"], fill=COLOR_GRAY, font=f_meta_sub)
        
        # Divisor vertical entre colunas
        if i < len(meta_cols) - 1:
            div_x = panel_x + (i + 1) * col_w
            draw.line([div_x, panel_y + 18, div_x, panel_y + panel_h - 18], fill=(*COLOR_GOLD, 40), width=1)
            
    # 6. Rodapé do Painel (Carimbo de Autenticação)
    stamp_y = 865
    f_stamp = get_font(12, bold=True)
    stamp_text = "AUTENTICAÇÃO: DOSSIÊ HISTÓRICO ORIGINAL · CANAL CÓDICE CORPORATIVO"
    draw.text((WIDTH // 2, stamp_y), stamp_text, fill=(*COLOR_GRAY, 190), font=f_stamp, anchor="mm")
    
    # Barra de segurança inferior com pequenos tracinhos técnicos
    for x in range(margin + 90, WIDTH - margin - 90, 16):
        draw.line([x, stamp_y + 20, x + 8, stamp_y + 20], fill=(*COLOR_GOLD, 100), width=1)
        
    # Converter para RGB e salvar
    final_img = canvas.convert("RGB")
    final_img.save(output_path, quality=95)
    print(f"✓ Capa de Ato salva: {output_path.name}")
    return output_path

# DADOS DOS 5 ATOS OFICIAIS DO EPISÓDIO
ACTS_DATA = {
    1: {
        "badge": "ATO I · CAPÍTULO 01",
        "title": "O RANCOR ETERNO",
        "subtitle": "A Cidade dos Pescoços Dobrados e a Cisão Fraternal",
        "desc": "Herzogenaurach · A Anomalia Sociológica que Separou Famílias e Traçou Fronteiras",
        "metadata": [
            {"label": "CRONOLOGIA", "main": "1948 — 1978", "sub": "Pós-Guerra & Divisão Perpétua"},
            {"label": "LOCAL DE AÇÃO", "main": "Herzogenaurach (Baviera)", "sub": "Rio Aurach · Margem Norte e Sul"},
            {"label": "PROTAGONISTAS", "main": "Adolf Dassler · Rudolf Dassler", "sub": "A População Herzogenaurachense"},
            {"label": "CONFLITO CENTRAL", "main": "Ódio de Sangue", "sub": "Túmulos Opostos no Cemitério"}
        ]
    },
    2: {
        "badge": "ATO II · CAPÍTULO 02",
        "title": "A GÊNESE & A AUDÁCIA DE BERLIM",
        "subtitle": "Da Lavanderia Materna ao Triunfo Olímpico de Jesse Owens",
        "desc": "1920 — 1936 · O Surgimento da Gebrüder Dassler e o Primeiro Golpe de Mestre Internacional",
        "metadata": [
            {"label": "CRONOLOGIA", "main": "1920 — 1936", "sub": "Pós-1ª Guerra & Jogos Olímpicos"},
            {"label": "LOCAL DE AÇÃO", "main": "Herzogenaurach & Berlim", "sub": "Hindenburgstraße / Olympiastadion"},
            {"label": "PROTAGONISTAS", "main": "Adi Dassler · Rudi Dassler", "sub": "Jesse Owens (4 Medalhas de Ouro)"},
            {"label": "CONFLITO CENTRAL", "main": "Engenharia vs. Ambição", "sub": "Da Lavanderia ao Topo do Mundo"}
        ]
    },
    3: {
        "badge": "ATO III · CAPÍTULO 03",
        "title": "A FALHA OCULTA & O INCÊNDIO DA GUERRA",
        "subtitle": "O Abrigo Antiaéreo, a Denúncia à Gestapo e a Ruptura Irreversível",
        "desc": "1939 — 1948 · O Caldeirão de Intrigas Domésticas que Destruiu a Gebrüder Dassler",
        "metadata": [
            {"label": "CRONOLOGIA", "main": "1939 — 1948", "sub": "Segunda Guerra Mundial"},
            {"label": "LOCAL DE AÇÃO", "main": "Herzogenaurach & Fronte Leste", "sub": "Abrigo Antiaéreo e Campo de Prisão"},
            {"label": "PROTAGONISTAS", "main": "Adolf, Rudolf, Käthe & Friedl", "sub": "As Esposas e a Guerra Doméstica"},
            {"label": "CONFLITO CENTRAL", "main": "Traição & Prisão", "sub": "A Acusação e a Cisão de 1948"}
        ]
    },
    4: {
        "badge": "ATO IV · CAPÍTULO 04",
        "title": "A GUERRA TOTAL DAS MARCAS",
        "subtitle": "A Fundação de Adidas e Puma e o Nascimento do Marketing Moderno",
        "desc": "1948 — 1970 · O Milagre de Berna de 1954 e o Escândalo do Pacto Pelé no México",
        "metadata": [
            {"label": "CRONOLOGIA", "main": "1948 — 1970", "sub": "A Era de Ouro do Futebol"},
            {"label": "LOCAL DE AÇÃO", "main": "Berna (Suíça) & México 1970", "sub": "Copas do Mundo FIFA"},
            {"label": "PROTAGONISTAS", "main": "Horst Dassler · Armin Dassler", "sub": "Fritz Walter & Pelé"},
            {"label": "CONFLITO CENTRAL", "main": "Marketing Predatório", "sub": "Travas de Rosca vs. Formstrip"}
        ]
    },
    5: {
        "badge": "ATO V · CAPÍTULO 05",
        "title": "O VEREDITO DA HISTÓRIA",
        "subtitle": "Sepultados nos Extremos Opostos e o Império Bilionário do Ódio",
        "desc": "1974 — Presente · O Rancor que Sobreviveu à Carne e Moldou a Indústria do Esporte",
        "metadata": [
            {"label": "CRONOLOGIA", "main": "1974 — Presente", "sub": "A Posteridade e o Mercado Global"},
            {"label": "LOCAL DE AÇÃO", "main": "Cemitério Municipal & Bolsas Globais", "sub": "Herzogenaurach, Frankfurt & Wall St"},
            {"label": "PROTAGONISTAS", "main": "Adolf Dassler · Rudolf Dassler", "sub": "O Veredito dos Clãs"},
            {"label": "CONFLITO CENTRAL", "main": "O Ódio Perpétuo", "sub": "€ 50+ Bilhões em Valor Combinado"}
        ]
    }
}

def main():
    print("=== GERANDO MODELOS DE CAPA DE ATO (CÓDICE CORPORATIVO) ===")
    
    # 1. Gerar capa do Ato 2 para a pasta de produção
    prod_ato2_capa = BASE_DIR / "producao" / "ato2" / "imagens" / "capa_ato2.jpg"
    generate_act_cover(ACTS_DATA[2], prod_ato2_capa)
    
    # 2. Gerar capas de todos os 5 atos para a galeria geral
    for act_num, data in ACTS_DATA.items():
        out_p = ASSETS_DIR / f"capa_ato{act_num}.jpg"
        generate_act_cover(data, out_p)
        
    print("✓ Todos os modelos de capa dos Atos 1 a 5 foram gerados com sucesso!")

if __name__ == "__main__":
    main()
