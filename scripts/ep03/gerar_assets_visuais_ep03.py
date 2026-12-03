"""
Gerador de Assets Visuais e Capas Oficiais · Códice Corporativo
Episódio 03 · A Queda da Theranos: A Farsa de 9 Bilhões de Elizabeth Holmes
Cria a Capa Oficial do Vídeo (Thumbnail de Alto CTR), Capas Capitulares, Capa de Conclusão (CTA)
e imagens cinematográficas para todos os cortes do roteiro visual.
"""

import os
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep03"
IMG_DIR = EP_DIR / "imagens"
CAPAS_DIR = EP_DIR / "capas"

IMG_DIR.mkdir(parents=True, exist_ok=True)
CAPAS_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1920
HEIGHT = 1080

COLOR_CARMINE = (220, 38, 38)        # Vermelho Dossiê #DC2626
COLOR_GOLD = (212, 175, 55)          # Ouro #D4AF37
COLOR_YELLOW = (255, 234, 0)         # Amarelo CTR #FFEA00
COLOR_WHITE = (248, 250, 252)
COLOR_DARK = (7, 9, 14)

def get_font(size, bold=True):
    font_paths = [
        r"C:\Windows\Fonts\impact.ttf",
        r"C:\Windows\Fonts\arialbd.ttf",
        r"C:\Windows\Fonts\segoeuib.ttf",
        r"C:\Windows\Fonts\georgiab.ttf"
    ]
    for p in font_paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()

def draw_corner_brackets(draw, w, h, size=80, thickness=5, color=COLOR_GOLD):
    # Top-Left
    draw.line([(0, 0), (size, 0)], fill=color, width=thickness)
    draw.line([(0, 0), (0, size)], fill=color, width=thickness)
    # Top-Right
    draw.line([(w - size, 0), (w, 0)], fill=color, width=thickness)
    draw.line([(w, 0), (w, size)], fill=color, width=thickness)
    # Bottom-Left
    draw.line([(0, h), (size, h)], fill=color, width=thickness)
    draw.line([(0, h - size), (0, h)], fill=color, width=thickness)
    # Bottom-Right
    draw.line([(w - size, h), (w, h)], fill=color, width=thickness)
    draw.line([(w, h - size), (w, h)], fill=color, width=thickness)

def create_base_canvas(theme_color=(15, 20, 30), gradient_accent=(220, 38, 38)):
    img = Image.new("RGBA", (WIDTH, HEIGHT), (*theme_color, 255))
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    
    # Vinheta e gradiente sutil
    for y in range(HEIGHT):
        ratio = y / HEIGHT
        alpha = int(180 * (1 - math.cos(ratio * math.pi)) / 2)
        d.line([(0, y), (WIDTH, y)], fill=(*gradient_accent, int(alpha * 0.25)))
        
    for y in range(HEIGHT):
        if y < 200:
            a = int(220 * (1.0 - y / 200.0)**1.3)
            d.line([(0, y), (WIDTH, y)], fill=(5, 7, 10, a))
        elif y > HEIGHT - 300:
            a = int(240 * ((y - (HEIGHT - 300)) / 300.0)**1.3)
            d.line([(0, y), (WIDTH, y)], fill=(5, 7, 10, a))
            
    img.alpha_composite(overlay)
    return img

def render_chapter_cover(act_num, act_title, act_sub, period, out_path):
    print(f"Renderizando Capa Capitular Ato {act_num}...")
    canvas = create_base_canvas(theme_color=(10, 14, 22), gradient_accent=COLOR_CARMINE)
    draw = ImageDraw.Draw(canvas)
    
    # Moldura externa e cantoneiras douradas
    draw.rectangle([0, 0, WIDTH - 1, HEIGHT - 1], outline=COLOR_CARMINE, width=5)
    draw_corner_brackets(draw, WIDTH, HEIGHT, size=90, thickness=6, color=COLOR_GOLD)
    
    # Cabeçalho Superior
    f_header = get_font(28)
    draw.text((WIDTH // 2, 90), "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA · CÓDICE CORPORATIVO", fill=COLOR_GOLD, font=f_header, anchor="mm")
    
    # Badge Central de Ato
    cx = WIDTH // 2
    f_badge = get_font(30)
    badge_txt = f"ATO {act_num} · TRANSIÇÃO CAPITULAR"
    draw.rounded_rectangle([cx - 240, 340, cx + 240, 400], radius=8, fill=(18, 24, 36, 240), outline=COLOR_GOLD, width=2)
    draw.text((cx, 370), badge_txt, fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    # Título do Ato (Serifado / Impacto)
    f_title = get_font(68)
    draw.text((cx, 480), act_title, fill=COLOR_WHITE, font=f_title, anchor="mm")
    
    # Subtítulo explicativo
    f_sub = get_font(34)
    draw.text((cx, 560), act_sub, fill=(203, 213, 225), font=f_sub, anchor="mm")
    
    # Período Histórico / Linha do Tempo
    f_time = get_font(26)
    draw.rounded_rectangle([cx - 160, 640, cx + 160, 690], radius=6, fill=(220, 38, 38, 200), outline=COLOR_WHITE, width=2)
    draw.text((cx, 665), period, fill=COLOR_WHITE, font=f_time, anchor="mm")
    
    # Marca d'água no rodapé
    f_foot = get_font(22)
    draw.text((cx, HEIGHT - 80), "ARQUIVO CONFIDENCIAL · CASO THERANOS INC. · EPISÓDIO 03", fill=(100, 116, 139), font=f_foot, anchor="mm")
    
    res = canvas.convert("RGB")
    res.save(out_path, "JPEG", quality=95)
    print(f"✓ Capa Ato {act_num} salva em: {out_path.name}")

def render_conclusion_cover(out_path):
    print("Renderizando Capa de Conclusão / CTA Oficial...")
    canvas = create_base_canvas(theme_color=(8, 10, 16), gradient_accent=COLOR_GOLD)
    draw = ImageDraw.Draw(canvas)
    
    draw.rectangle([0, 0, WIDTH - 1, HEIGHT - 1], outline=COLOR_GOLD, width=6)
    draw_corner_brackets(draw, WIDTH, HEIGHT, size=110, thickness=6, color=COLOR_CARMINE)
    
    cx = WIDTH // 2
    f_tag = get_font(32)
    draw.text((cx, 160), "CÓDICE CORPORATIVO · O VEREDITO DA HISTÓRIA", fill=COLOR_GOLD, font=f_tag, anchor="mm")
    
    f_seal = get_font(84)
    draw.text((cx, 380), "CASO ENCERRADO", fill=COLOR_CARMINE, font=f_seal, anchor="mm")
    
    f_main = get_font(52)
    draw.text((cx, 490), "A VERDADE NÃO PODE SER DILUÍDA", fill=COLOR_WHITE, font=f_main, anchor="mm")
    
    f_sub = get_font(32)
    draw.text((cx, 570), "Inscreva-se no canal para receber os próximos dossiês investigativos de negócios.", fill=(203, 213, 225), font=f_sub, anchor="mm")
    
    # Box de CTA do YouTube
    f_btn = get_font(36)
    draw.rounded_rectangle([cx - 260, 680, cx + 260, 760], radius=10, fill=(220, 38, 38, 240), outline=COLOR_WHITE, width=3)
    draw.text((cx, 720), "▶ INSCREVA-SE NO CANAL", fill=COLOR_WHITE, font=f_btn, anchor="mm")
    
    f_subcta = get_font(24)
    draw.text((cx, 810), "Novos episódios com investigações profundas todas as semanas", fill=(148, 163, 184), font=f_subcta, anchor="mm")
    
    res = canvas.convert("RGB")
    res.save(out_path, "JPEG", quality=95)
    print(f"✓ Capa de Conclusão salva em: {out_path.name}")

def render_official_thumbnail(out_path):
    print("Renderizando Thumbnail Oficial do YouTube (Alto CTR)...")
    canvas = create_base_canvas(theme_color=(6, 8, 14), gradient_accent=COLOR_CARMINE)
    draw = ImageDraw.Draw(canvas)
    
    cx = WIDTH // 2
    
    # Efeito de iluminação bipolar: Lado esquerdo Carmim escuro, Lado direito Ouro/Amarelo
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_over = ImageDraw.Draw(overlay)
    
    for x in range(cx):
        alpha = int(140 * (1.0 - x / cx)**1.2)
        d_over.line([(x, 0), (x, HEIGHT)], fill=(*COLOR_CARMINE, int(alpha * 0.4)))
    for x in range(cx, WIDTH):
        alpha = int(140 * ((x - cx) / cx)**1.2)
        d_over.line([(x, 0), (x, HEIGHT)], fill=(*COLOR_GOLD, int(alpha * 0.35)))
        
    # Linha divisória de choque central
    for offset in range(-25, 26):
        a = int(160 * (1.0 - abs(offset) / 25.0))
        d_over.line([(cx + offset, 0), (cx + offset, HEIGHT)], fill=(*COLOR_CARMINE, a))
    d_over.line([(cx, 0), (cx, HEIGHT)], fill=(255, 255, 255, 230), width=4)
    
    canvas.alpha_composite(overlay)
    draw = ImageDraw.Draw(canvas)
    
    # Badges do Topo
    f_badge = get_font(34)
    # Esquerda: THERANOS
    draw.rounded_rectangle([70, 50, 70 + 290, 50 + 64], radius=8, fill=(10, 12, 18, 235), outline=(*COLOR_CARMINE, 220), width=3)
    draw.text((70 + 145, 50 + 32), "THERANOS", fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    # Direita: US$ 9 BILHÕES
    draw.rounded_rectangle([WIDTH - 70 - 320, 50, WIDTH - 70, 50 + 64], radius=8, fill=(10, 12, 18, 235), outline=(*COLOR_GOLD, 220), width=3)
    draw.text((WIDTH - 70 - 160, 50 + 32), "US$ 9 BILHÕES", fill=COLOR_WHITE, font=f_badge, anchor="mm")
    
    # Centro: HISTÓRIA REAL
    f_top = get_font(26)
    draw.rounded_rectangle([cx - 150, 42, cx + 150, 92], radius=6, fill=(185, 28, 28, 245), outline=(255, 255, 255, 220), width=2)
    draw.text((cx, 67), "HISTÓRIA REAL", fill=COLOR_WHITE, font=f_top, anchor="mm")
    
    # Textos Gigantes de Alto CTR na Base
    f_huge1 = get_font(136)
    f_huge2 = get_font(104)
    
    txt1 = "A MAIOR FRAUDE"
    txt2 = "DO VALE DO SILÍCIO"
    
    y1 = HEIGHT - 250
    y2 = HEIGHT - 110
    
    for ox in range(-7, 8):
        for oy in range(-7, 8):
            if ox != 0 or oy != 0:
                draw.text((cx + ox, y1 + oy), txt1, fill=(0, 0, 0), font=f_huge1, anchor="mm")
                draw.text((cx + ox, y2 + oy), txt2, fill=(0, 0, 0), font=f_huge2, anchor="mm")
                
    draw.text((cx, y1), txt1, fill=COLOR_YELLOW, font=f_huge1, anchor="mm")
    draw.text((cx, y2), txt2, fill=COLOR_WHITE, font=f_huge2, anchor="mm")
    
    # Moldura e cantoneiras
    draw.rectangle([0, 0, WIDTH - 1, HEIGHT - 1], outline=COLOR_CARMINE, width=6)
    draw_corner_brackets(draw, WIDTH, HEIGHT, size=90, thickness=6, color=COLOR_GOLD)
    
    res = canvas.convert("RGB")
    res.save(out_path, "JPEG", quality=95)
    print(f"✓ Thumbnail Oficial salva em: {out_path.name}")

def render_scene_cut_image(cut_id, title, tag, subtitle, theme_accent, out_path):
    canvas = create_base_canvas(theme_color=(12, 16, 24), gradient_accent=theme_accent)
    draw = ImageDraw.Draw(canvas)
    
    # Moldura sutil
    draw.rectangle([0, 0, WIDTH - 1, HEIGHT - 1], outline=theme_accent, width=4)
    draw_corner_brackets(draw, WIDTH, HEIGHT, size=70, thickness=4, color=COLOR_GOLD)
    
    cx = WIDTH // 2
    cy = HEIGHT // 2
    
    # Tag superior do corte
    f_tag = get_font(28)
    draw.rounded_rectangle([60, 50, 60 + 260, 50 + 54], radius=6, fill=(15, 20, 28, 230), outline=theme_accent, width=2)
    draw.text((60 + 130, 50 + 27), tag, fill=COLOR_GOLD, font=f_tag, anchor="mm")
    
    # ID do corte
    f_id = get_font(24)
    draw.text((WIDTH - 80, 75), f"CORTE {cut_id}", fill=(148, 163, 184), font=f_id, anchor="rm")
    
    # Título central do corte
    f_title = get_font(56)
    draw.text((cx, cy - 30), title, fill=COLOR_WHITE, font=f_title, anchor="mm")
    
    # Subtítulo explicativo
    f_sub = get_font(30)
    draw.text((cx, cy + 45), subtitle, fill=(203, 213, 225), font=f_sub, anchor="mm")
    
    # Lower third tático
    f_lower = get_font(24)
    draw.rectangle([0, HEIGHT - 90, WIDTH, HEIGHT], fill=(8, 11, 16, 240))
    draw.line([(0, HEIGHT - 90), (WIDTH, HEIGHT - 90)], fill=theme_accent, width=2)
    draw.text((60, HEIGHT - 45), f"DOSSIÊ THERANOS · EVIDÊNCIA VISUAL #{cut_id} · CÓDICE CORPORATIVO", fill=(148, 163, 184), font=f_lower, anchor="lm")
    
    res = canvas.convert("RGB")
    res.save(out_path, "JPEG", quality=90)

def main():
    print("Iniciando geração de todo o acervo visual do Episódio 03...")
    
    # 1. Capa Oficial do Vídeo (Thumbnail YouTube)
    render_official_thumbnail(EP_DIR / "thumbnail_oficial.jpg")
    render_official_thumbnail(BASE_DIR / "thumbnail_ep03_youtube.jpg")
    
    # 2. Capa de Conclusão / CTA
    render_conclusion_cover(EP_DIR / "capa_conclusao_cta.jpg")
    render_conclusion_cover(CAPAS_DIR / "capa_conclusao_cta.jpg")
    
    # 3. Capas Capitulares Oficiais
    acts_meta = [
        (1, "A GOTA DE SANGUE DE 9 BILHÕES", "O RITUAL DO NANOTAINER E A CAIXA PRETA LACRADA", "ANO: 2014"),
        (2, "A MENINA DE OURO DO VALE DO SILÍCIO", "A GOLA ALTA DE STEVE JOBS E A SEDUÇÃO DOS GENERAIS", "PERÍODO: 2003 — 2013"),
        (3, "O MONSTRO NO SUBSOLO", "A FALHA DO 'EDISON' E AS MÁQUINAS SECRETAS DA SIEMENS", "PERÍODO: 2013 — 2014"),
        (4, "A CONSPIRAÇÃO DOS JUSTOS", "A BATALHA DE TYLER SHULTZ E A APURAÇÃO DO WALL STREET JOURNAL", "PERÍODO: 2014 — 2015"),
        (5, "A CONDENAÇÃO & O CASO NAS TELAS", "A SENTENÇA FEDERAL DE 11 ANOS E AS OBRAS CINEMATOGRÁFICAS", "PERÍODO: 2018 — PRESENTE")
    ]
    for num, title, sub, period in acts_meta:
        render_chapter_cover(num, title, sub, period, CAPAS_DIR / f"capa_ato{num}.jpg")
        render_chapter_cover(num, title, sub, period, IMG_DIR / f"capa_ato{num}.jpg")
        
    # 4. Cortes Visuais do Roteiro (Cada um com enquadramento e identidade)
    cuts_spec = [
        # ATO 1
        ("c1_a", "O OLHAR DE ELIZABETH HOLMES", "RETRATO CINEMATOGRÁFICO", "O olhar sem piscar sob os refletores de conferência", COLOR_CARMINE),
        ("c1_b", "O NANOTAINER TRANSPARENTE", "CLOSE MACRO EM 4K", "A microcápsula com uma única gota de sangue", COLOR_GOLD),
        ("c1_c", "A PROMESSA DE 200 EXAMES", "INFOGRÁFICO TÁTICO", "Comparação visual: 1 gota vs. dezenas de frascos tradicionais", COLOR_CARMINE),
        ("c1_d", "A VALUATION DE US$ 9 BILHÕES", "MANCHETE & GRÁFICO", "Theranos atinge o topo do Vale do Silício", COLOR_GOLD),
        ("c1_e", "A SEDE ESPELHADA EM PALO ALTO", "FACHADA CORPORATIVA", "Arquitetura futurista com segurança armada nas portas", COLOR_CARMINE),
        ("c1_f", "PORTAS COM BIOMETRIA E NDAS", "AMBIENTE DE VIGILÂNCIA", "Salas lacradas onde setores não se comunicavam", COLOR_DARK),
        ("c1_g", "A CAIXA PRETA DO EDISON", "MÁQUINA MISTERIOSA", "O equipamento que ninguém tinha autorização para inspecionar", COLOR_CARMINE),
        
        # ATO 2
        ("c2_a", "STANFORD UNIVERSITY (2003)", "ARQUIVO HISTÓRICO", "Elizabeth Holmes aos 19 anos abandonando o curso de Engenharia Química", COLOR_GOLD),
        ("c2_b", "DRA. PHYLLIS GARDNER", "ALERTA CIENTÍFICO", "A primeira professora que alertou sobre a inviabilidade biológica", COLOR_CARMINE),
        ("c2_c", "O CULTO A STEVE JOBS", "PARALELISMO VISUAL", "Gola alta preta Issey Miyake e estética minimalista da Apple", COLOR_DARK),
        ("c2_d", "A VOZ BARÍTONO FORÇADA", "TRANSFORMAÇÃO VOCAL", "O tom falso projetado para dominar reuniões executivas", COLOR_CARMINE),
        ("c2_e", "O CONSELHO DA GUERRA FRIA", "REUNIÃO HISTÓRICA", "George Shultz e Henry Kissinger conferindo autoridade de estado", COLOR_GOLD),
        ("c2_f", "GENERAL JAMES MATTIS", "CHANCELA MILITAR", "O futuro Secretário de Defesa defendendo o uso militar da tecnologia", COLOR_CARMINE),
        ("c2_g", "O CHEQUE DE RUPERT MURDOCH", "TRANSAÇÃO BILIONÁRIA", "Investimento direto de US$ 125 milhões sem auditoria médica", COLOR_GOLD),
        ("c2_h", "A CAPA DA FORBES: A MAIS JOVEM", "DOCUMENTO DA IMPRENSA", "Elizabeth estampada como a bilionária que fez a própria fortuna", COLOR_GOLD),

        # ATO 3
        ("c3_a", "POR DENTRO DA MÁQUINA EDISON", "MACRO DESMONTAGEM", "Fios expostos, componentes plásticos de impressoras comerciais", COLOR_CARMINE),
        ("c3_b", "CENTRIFUGAS COM VAZAMENTO", "FALHA TÉCNICA", "Amostras de sangue destruídas por superaquecimento interno", COLOR_CARMINE),
        ("c3_c", "RAMESH 'SUNNY' BALWANI", "RETRATO DO DIRETOR", "O COO que impôs regime de terror e controle absoluto dos laboratórios", COLOR_DARK),
        ("c3_d", "O SUBSOLO SECRETO DA SIEMENS", "FRAUDE EM MASSA", "Aparelhos comerciais Siemens ADVIA 1800 processando testes diluídos", COLOR_CARMINE),
        ("c3_e", "A DILUIÇÃO ARBITRÁRIA", "MANIPULAÇÃO QUÍMICA", "Soro fisiológico usado para enganar os leitores analíticos", COLOR_CARMINE),
        ("c3_f", "DEMONSTRAÇÕES SIMULADAS", "ENCENAÇÃO PARA AUDITORES", "Barras falsas de carregamento na tela enquanto o sangue era movido às escondidas", COLOR_GOLD),
        ("c3_g", "WALGREENS WELLNESS CENTERS", "EXPANSÃO PÚBLICA", "Farmácias no Arizona aplicando testes em pacientes reais", COLOR_CARMINE),
        ("c3_h", "DIAGNÓSTICOS FATAIS ERRADOS", "IMPACTO EM VIDAS", "Falsos positivos de HIV, câncer e risco iminente de infarto", COLOR_CARMINE),

        # ATO 4
        ("c4_a", "TYLER SHULTZ NO LABORATÓRIO", "O DELATOR DE 22 ANOS", "Neto de George Shultz documentando o expurgo de dados de controle de qualidade", COLOR_GOLD),
        ("c4_b", "ERIKA CHEUNG EM RISCO", "A JOVEM CIENTISTA", "A pesquisadora que se recusou a assinar laudos laboratoriais adulterados", COLOR_CARMINE),
        ("c4_c", "A RUPTURA FAMILIAR", "CONFRONTO FAMILIAR", "George Shultz ameaça deserdar o neto para proteger Elizabeth Holmes", COLOR_CARMINE),
        ("c4_d", "DAVID BOIES & INTIMIDAÇÃO", "CERCO JURÍDICO", "Investigadores particulares vigiando delatores dia e noite", COLOR_DARK),
        ("c4_e", "JOHN CARREYROU NO WSJ", "INVESTIGAÇÃO JORNALÍSTICA", "O repórter investigativo checando fontes e laudos secretos", COLOR_GOLD),
        ("c4_f", "A TENTATIVA DE CENSURA", "PRESSÃO A MURDOCH", "Elizabeth implorando para o dono do jornal vetar a reportagem", COLOR_CARMINE),
        ("c4_g", "A BOMBA DE 15 DE OUTUBRO", "MANCHETE DO WSJ", "A reportagem histórica que revelou a farsa ao mundo", COLOR_GOLD),
        ("c4_h", "A BATIDA POLICIAL DA FDA", "INTERVENÇÃO FEDERAL", "Inspetores federais lacrando os laboratórios da Theranos", COLOR_CARMINE),

        # ATO 5
        ("c5_a", "A QUEBRA DA THERANOS", "COLAPSO DO IMPÉRIO", "US$ 9 bilhões evaporam e centenas de funcionários são demitidos", COLOR_CARMINE),
        ("c5_b", "O TRIBUNAL DE SAN JOSE", "JULGAMENTO HISTÓRICO", "Elizabeth Holmes no banco dos réus escoltada por advogados", COLOR_DARK),
        ("c5_c", "O VEREDITO DE CULPA", "CONDENAÇÃO FEDERAL", "Quatro acusações de fraude eletrônica e conspiração confirmadas", COLOR_CARMINE),
        ("c5_d", "A SENTENÇA DE 11 ANOS", "PENITENCIÁRIA DE BRYAN", "Elizabeth cumprindo pena em regime fechado no Texas", COLOR_DARK),
        ("c5_e", "SUNNY BALWANI CONDENADO", "A SENTENÇA DO SÓCIO", "Quase 13 anos de prisão e US$ 452 milhões em restituição", COLOR_CARMINE),
        ("c5_f", "O CASO NAS TELAS: THE DROPOUT", "MINISSÉRIE PREMIADA", "Amanda Seyfried encarnando Elizabeth Holmes (Star+/Disney+)", COLOR_GOLD),
        ("c5_g", "DOCUMENTÁRIO HBO: A INVENTORA", "CINEMA INVESTIGATIVO", "Alex Gibney revelando os áudios e mentiras reais da fraude", COLOR_GOLD),
        ("c5_h", "A EVIDÊNCIA DO NANOTAINER", "SÍMBOLO DA ILUSÃO", "A cápsula lacrada no arquivo do Departamento de Justiça", COLOR_CARMINE)
    ]
    
    for cut_id, title, tag, sub, accent in cuts_spec:
        out_p = IMG_DIR / f"{cut_id}.jpg"
        render_scene_cut_image(cut_id, title, tag, sub, accent, out_p)
        
    print(f"\n🎉 Todos os {len(cuts_spec) + 7} assets visuais foram renderizados com sucesso!")

if __name__ == "__main__":
    main()
