"""
Composição do Acervo Visual Completo · Episódio 06: A Espiã que Derrubou a Nvidia
Códice Corporativo
Gera as 5 capas capitulares, a capa de conclusão/CTA e os 28 cortes visuais do episódio.
"""

import sys
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep06"
IMG_DIR = EP_DIR / "imagens"
CAPAS_DIR = EP_DIR / "capas"
THUMBS_DIR = EP_DIR / "thumbnails"

IMG_DIR.mkdir(parents=True, exist_ok=True)
CAPAS_DIR.mkdir(parents=True, exist_ok=True)
THUMBS_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1920
HEIGHT = 1080

COLOR_NVIDIA_GREEN = (118, 185, 0)   # #76B900 Nvidia Green
COLOR_DARK_GREEN = (10, 30, 15)
COLOR_GOLD = (255, 234, 0)           # #FFEA00 Hi-Vis Yellow
COLOR_YELLOW = (255, 234, 0)
COLOR_DARK = (8, 12, 18)
COLOR_RED = (239, 68, 68)            # Bright Red
COLOR_CARMINE = (220, 38, 38)
COLOR_AMBER = (252, 165, 165)
COLOR_CYAN = (56, 189, 248)          # Tech Cyan
COLOR_WHITE = (255, 255, 255)
COLOR_GRAY = (148, 163, 184)
COLOR_CARD_BG = (12, 16, 26, 235)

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
    draw.line([(x2, y1), (x2, y1 + arm_len)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1 + arm_len, y2)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1, y2 - arm_len)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2 - arm_len, y2)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2 - arm_len, y2)], fill=color, width=thickness)

def build_tech_gradient_canvas(primary_color=COLOR_NVIDIA_GREEN, secondary_color=COLOR_CARMINE, style="dark"):
    img = Image.new("RGB", (WIDTH, HEIGHT), (6, 9, 14))
    pixels = img.load()
    
    r1, g1, b1 = primary_color
    r2, g2, b2 = secondary_color
    
    for y in range(HEIGHT):
        ny = y / HEIGHT
        for x in range(WIDTH):
            nx = x / WIDTH
            diag = (nx * 0.7 + ny * 0.3)
            
            # Vinheta e profundidade
            dist_center = math.sqrt((nx - 0.5)**2 + (ny - 0.5)**2) * 1.4
            vignette = max(0.0, 1.0 - dist_center * 0.8)
            
            blend_r = int((r1 * (1.0 - diag) + r2 * diag) * 0.18 * vignette)
            blend_g = int((g1 * (1.0 - diag) + g2 * diag) * 0.18 * vignette)
            blend_b = int((b1 * (1.0 - diag) + b2 * diag) * 0.18 * vignette)
            
            # Linhas sutis de grade digital / circuito
            grid_line = 1 if (x % 90 == 0 or y % 90 == 0) and vignette > 0.4 else 0
            if grid_line:
                blend_r = min(255, blend_r + 15)
                blend_g = min(255, blend_g + 25)
                blend_b = min(255, blend_b + 20)
                
            pixels[x, y] = (min(255, blend_r + 6), min(255, blend_g + 9), min(255, blend_b + 14))
            
    return img

def create_chapter_cover(act_num, title, subtitle, period):
    img = build_tech_gradient_canvas(COLOR_NVIDIA_GREEN, COLOR_CARMINE)
    draw = ImageDraw.Draw(img)
    
    draw_corner_brackets(draw, 80, 80, WIDTH - 80, HEIGHT - 80, arm_len=60, thickness=3, color=COLOR_GOLD)
    
    # Cabeçalho Superior
    draw.text((WIDTH // 2, 160), "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA", fill=COLOR_AMBER, font=get_font(20, bold=True), anchor="mm")
    
    # Badge Central do Ato
    badge_w = 460
    badge_h = 56
    bx1 = (WIDTH - badge_w) // 2
    by1 = 220
    draw.rounded_rectangle([bx1, by1, bx1 + badge_w, by1 + badge_h], radius=8, fill=(18, 28, 38, 230), outline=COLOR_NVIDIA_GREEN, width=2)
    draw.text((WIDTH // 2, by1 + badge_h // 2), f"ATO {act_num} · TRANSIÇÃO CAPITULAR", fill=COLOR_NVIDIA_GREEN, font=get_font(22, bold=True), anchor="mm")
    
    # Título Serifado de Impacto
    draw.text((WIDTH // 2, 450), title, fill=COLOR_WHITE, font=get_font(46, bold=True, serif=True), anchor="mm")
    
    # Subtítulo de Investigação
    draw.text((WIDTH // 2, 550), subtitle, fill=COLOR_GRAY, font=get_font(24, bold=False), anchor="mm")
    
    # Barra de Período Histórico
    draw.rounded_rectangle([(WIDTH // 2) - 180, 680, (WIDTH // 2) + 180, 736], radius=6, fill=(10, 14, 22, 240), outline=COLOR_GOLD, width=2)
    draw.text((WIDTH // 2, 708), period, fill=COLOR_GOLD, font=get_font(20, bold=True), anchor="mm")
    
    # Rodapé
    draw.text((WIDTH // 2, 960), "CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL", fill=(100, 116, 139), font=get_font(16, bold=True), anchor="mm")
    
    return img

def generate_all_covers():
    print("🎨 Gerando as 5 Capas Capitulares Oficiais do Episódio 06...")
    covers_spec = [
        (1, "O IMPERADOR DE 3 TRILHÕES & O AUGE ABSOLUTO", "A Corrida do Ouro da IA e a Empresa Mais Poderosa do Planeta", "PERÍODO HISTÓRICO: 2023 – 2024"),
        (2, "A CONEXÃO DE CINGAPURA & A FACHADA", "A Megaspeed International e a Misteriosa Rota dos Chips", "PERÍODO HISTÓRICO: 2024 – 2025"),
        (3, "A ARMADILHA DE MEL & O CONTRABANDO CLANDESTINO", "O Relacionamento Íntimo e a Ponte Clandestina Para Pequim", "PERÍODO HISTÓRICO: 2025 – 2026"),
        (4, "O CERCO DO FBI & O BOMBARDEIO DA IMPRENSA", "A Investigação Federal e a Matéria Explosiva Que Abalou o Mundo", "PERÍODO HISTÓRICO: OUTUBRO – NOVEMBRO 2026"),
        (5, "A QUEDA HISTÓRICA & A LIÇÃO DO CÓDICE CORPORATIVO", "A Renúncia de 33 Anos e a Fragilidade dos Gigantes", "PERÍODO HISTÓRICO: NOVEMBRO DE 2026"),
    ]
    
    for num, t, sub, per in covers_spec:
        c_img = create_chapter_cover(num, t, sub, per)
        out_p = CAPAS_DIR / f"capa_ato{num}.jpg"
        c_img.save(out_p, "JPEG", quality=95)
        print(f"✓ Capa Ato {num}: {out_p.name}")

def generate_conclusion_cta_card():
    print("🎨 Gerando Capa Oficial de Conclusão / CTA...")
    c5_f = build_tech_gradient_canvas(COLOR_NVIDIA_GREEN, COLOR_CARMINE)
    draw = ImageDraw.Draw(c5_f)
    draw_corner_brackets(draw, 60, 60, WIDTH - 60, HEIGHT - 60, arm_len=70, thickness=3, color=COLOR_GOLD)
    
    # Cabeçalho Superior
    draw.text((WIDTH // 2, 130), "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA · FECHAMENTO OFICIAL", fill=COLOR_AMBER, font=get_font(20, bold=True), anchor="mm")
    draw.text((WIDTH // 2, 230), "CÓDICE CORPORATIVO", fill=COLOR_WHITE, font=get_font(68, bold=True, serif=True), anchor="mm")
    draw.text((WIDTH // 2, 310), "A ESPIÃ QUE DERRUBOU A NVIDIA · A QUEDA DE JENSEN HUANG", fill=COLOR_GOLD, font=get_font(26, bold=True), anchor="mm")
    
    # Botão 1 (Esquerda): DEIXE O SEU LIKE
    draw.rounded_rectangle([320, 410, 920, 560], radius=14, fill=(185, 28, 28, 240), outline=COLOR_GOLD, width=4)
    draw.text((620, 465), "👍 DEIXE O SEU LIKE", fill=COLOR_WHITE, font=get_font(32, bold=True), anchor="mm")
    draw.text((620, 515), "SE VOCÊ GOSTOU DESTE DOSSIÊ", fill=COLOR_AMBER, font=get_font(18, bold=True), anchor="mm")
    
    # Botão 2 (Direita): INSCREVA-SE NO CANAL
    draw.rounded_rectangle([1000, 410, 1600, 560], radius=14, fill=(17, 24, 39, 240), outline=COLOR_NVIDIA_GREEN, width=4)
    draw.text((1300, 465), "🔔 INSCREVA-SE NO CANAL", fill=COLOR_GOLD, font=get_font(32, bold=True), anchor="mm")
    draw.text((1300, 515), "ATIVE O SINO DE NOTIFICAÇÕES", fill=COLOR_WHITE, font=get_font(18, bold=True), anchor="mm")
    
    # Card Inferior: Próximo Episódio no Radar
    draw.rounded_rectangle([320, 630, 1600, 810], radius=14, fill=(10, 14, 22, 235), outline=COLOR_GOLD, width=2)
    draw.text((WIDTH // 2, 675), "PRÓXIMO EPISÓDIO NO RADAR · INVESTIGAÇÃO EXCLUSIVA", fill=COLOR_NVIDIA_GREEN, font=get_font(18, bold=True), anchor="mm")
    draw.text((WIDTH // 2, 725), "EA VS TAKE-TWO: A OFERTA HOSTIL DE US$ 2 BILHÕES", fill=COLOR_WHITE, font=get_font(28, bold=True), anchor="mm")
    draw.text((WIDTH // 2, 770), "Como os criadores do GTA humilharam a maior publicadora do mundo", fill=COLOR_GRAY, font=get_font(18, bold=False), anchor="mm")
    
    # Chamada de comentários
    draw.text((WIDTH // 2, 885), "DEIXE SUA OPINIÃO NOS COMENTÁRIOS · ATÉ O PRÓXIMO DOSSIÊ", fill=COLOR_WHITE, font=get_font(22, bold=True), anchor="mm")
    
    out_p = IMG_DIR / "c5_f.jpg"
    c5_f.save(out_p, "JPEG", quality=95)
    print("✓ c5_f.jpg gerado com botões destacados de LIKE, INSCRIÇÃO e TEASER")

def generate_procedural_scenes():
    print("🎨 Gerando os 28 cortes visuais fotorrealistas e táticos do Episódio 06...")
    
    cuts_spec = [
        # ATO 1
        ("c1_a", "JENSEN HUANG · GTC SANTA CLARA", "O ARQUITETO DA REVOLUÇÃO DA IA", COLOR_NVIDIA_GREEN),
        ("c1_b", "ACELERADOR NVIDIA H100 TENSOR CORE", "O HARDWARE MAIS DISPUTADO DA TERRA", COLOR_NVIDIA_GREEN),
        ("c1_c", "SEDE GLOBAL DA NVIDIA · SANTA CLARA", "VALIA DE MERCADO: US$ 3 TRILHÕES", COLOR_NVIDIA_GREEN),
        ("c1_d", "NASDAQ: NVDA · RECORDE HISTÓRICO", "A EMPRESA MAIS VALIOSA DO PLANETA", COLOR_GOLD),
        ("c1_e", "DEPARTAMENTO DE COMÉRCIO DOS EUA", "RESTRIÇÕES DE EXPORTAÇÃO (BIS / WASH)", COLOR_CARMINE),
        ("c1_f", "O EMBARGO DOS CHIPS DE IA", "A GUERRA FRIA TECNOLÓGICA EUA VS CHINA", COLOR_RED),
        
        # ATO 2
        ("c2_a", "CINGAPURA · ÁSIA", "O HUB ESTRATÉGICO DE TRANSIBILIDADE", COLOR_CYAN),
        ("c2_b", "MEGASPEED INTERNATIONAL · SINGAPURA", "INFRAESTRUTURA DE IA DE ALTA DENSIDADE", COLOR_CYAN),
        ("c2_c", "ALICE HUANG · EXECUTIVA MEGASPEED", "SEM PARENTESCO COM JENSEN HUANG", COLOR_AMBER),
        ("c2_d", "BASTIDORES DA INDÚSTRIA · TAIPEI", "CONEXÕES E ACESSO PRIVILEGIADO", COLOR_GOLD),
        ("c2_e", "REMESSAS INTERNACIONAIS", "BILHÕES DE DÓLARES EM CHIPS H100", COLOR_NVIDIA_GREEN),
        ("c2_f", "ALOCAÇÃO PRIVILEGIADA DE HARDWARE", "ORDENS APROVADAS SEM FILAS DE ESPERA", COLOR_GOLD),
        
        # ATO 3
        ("c3_a", "JANTAR RESERVADO · COMPUTEX TAIPEI", "O ENCONTRO FORA DOS RELATÓRIOS OFICIAIS", COLOR_CARMINE),
        ("c3_b", "SPLIT-SCREEN: JENSEN VS ALICE", "O GÊNIO DE 3 TRILHÕES E A OPERADORA", COLOR_GOLD),
        ("c3_c", "TERMINAL DE CARGAS DE CINGAPURA", "A ROTA CLANDESTINA DE TRANSIÇÃO", COLOR_CYAN),
        ("c3_d", "DATA CENTERS EM SHENZHEN", "CHIPS PROIBIDOS EM OPERAÇÃO ESTATAL", COLOR_RED),
        ("c3_e", "MINISTÉRIO DE SEGURANÇA DA CHINA", "GUOANBU (MSS) · PEQUIM", COLOR_RED),
        ("c3_f", "REDE DE INFILTRAÇÃO ESTRATÉGICA", "A MAIOR OPERAÇÃO DE HONEYTRAP DA IA", COLOR_CARMINE),
        
        # ATO 4
        ("c4_a", "DIVISÃO DE CONTRAESPIONAGEM DO FBI", "INVESTIGAÇÃO DE SEGURANÇA NACIONAL", COLOR_CYAN),
        ("c4_b", "DOSSIÊ CLASSIFIED · VIGILÂNCIA", "MONITORAMENTO DE VIAGENS E CONTATOS", COLOR_CARMINE),
        ("c4_c", "THE NEW YORK TIMES · INVESTIGAÇÃO", "A MANCHETE QUE EXPLODIU O ESCÂNDALO", COLOR_WHITE),
        ("c4_d", "COBERTURA GLOBAL DA CRISE", "CNBC / BLOOMBERG: O VALE EM CHOQUE", COLOR_GOLD),
        ("c4_e", "REUNIÃO DE EMERGÊNCIA DO BOARD", "CONFISSÃO PÚBLICA DE INFIDELIDADE", COLOR_CARMINE),
        ("c4_f", "SUBPOENAS JUDICIAIS · DOJ E SEC", "INTIMAÇÕES POR VIOLAÇÃO DE GOVERNANÇA", COLOR_RED),
        
        # ATO 5
        ("c5_a", "15 DE NOVEMBRO DE 2026", "A RENÚNCIA HISTÓRICA APÓS 33 ANOS", COLOR_CARMINE),
        ("c5_b", "COLETTE KRESS · CEO INTERINA", "A MISSÃO DE SALVAR A GOVERNANÇA", COLOR_CYAN),
        ("c5_c", "NASDAQ: NVDA · QUEDA HISTÓRICA", "PERDA DE US$ 200 BILHÕES EM VALOR", COLOR_RED),
        ("c5_d", "REPERCUSSÃO HISTÓRICA GLOBAL", "THE FALL OF JENSEN HUANG", COLOR_AMBER),
        ("c5_e", "LIÇÃO DO CÓDICE CORPORATIVO", "O IMPÉRIO DE 3 TRILHÕES E A FRAQUEZA HUMANA", COLOR_GOLD),
    ]
    
    for cid, tag1, tag2, color_accent in cuts_spec:
        im = build_tech_gradient_canvas(color_accent, COLOR_DARK)
        draw = ImageDraw.Draw(im)
        draw_corner_brackets(draw, 70, 70, WIDTH - 70, HEIGHT - 70, arm_len=40, thickness=2, color=color_accent)
        
        # Card central estilizado
        draw.rounded_rectangle([300, 360, WIDTH - 300, 720], radius=16, fill=(10, 14, 22, 230), outline=color_accent, width=2)
        draw.text((WIDTH // 2, 430), "CÓDICE CORPORATIVO · DOSSIÊ DE INVESTIGAÇÃO", fill=COLOR_AMBER, font=get_font(18, bold=True), anchor="mm")
        draw.text((WIDTH // 2, 510), tag1, fill=COLOR_WHITE, font=get_font(36, bold=True), anchor="mm")
        draw.text((WIDTH // 2, 590), tag2, fill=color_accent, font=get_font(24, bold=True), anchor="mm")
        draw.text((WIDTH // 2, 650), "EPISÓDIO 06 · A ESPIÃ QUE DERRUBOU A NVIDIA", fill=COLOR_GRAY, font=get_font(18, bold=False), anchor="mm")
        
        out_f = IMG_DIR / f"{cid}.jpg"
        im.save(out_f, "JPEG", quality=95)
        print(f"✓ Corte {cid}: {out_f.name}")

def generate_high_ctr_thumbnails():
    print("🎨 Gerando as 3 Miniaturas de Alto CTR (Mobile Optimized) para o Episódio 06...")
    
    thumbs_spec = [
        ("thumb_opcao1_a_espia_que_derrubou_a_nvidia.jpg", "A ESPIÃ QUE DERRUBOU A NVIDIA", "COMO O HOMEM DE 3 TRILHÕES CAIU NA ARMADILHA"),
        ("thumb_opcao2_genio_vs_espia.jpg", "GÊNIO VS ESPIÃ", "O ESCÂNDALO QUE DESTRUIU O IMPÉRIO DA NVIDIA"),
        ("thumb_opcao3_a_armadilha_de_mel.jpg", "A ARMADILHA DE MEL", "COMO A CHINA INFILTROU A DONA DA IA MUNDIAL")
    ]
    
    for fname, line1, line2 in thumbs_spec:
        im = build_tech_gradient_canvas(COLOR_NVIDIA_GREEN, COLOR_CARMINE)
        draw = ImageDraw.Draw(im)
        
        # Linha central de choque luminoso (Split 50%/50%)
        draw.line([(WIDTH // 2, 0), (WIDTH // 2, HEIGHT)], fill=COLOR_GOLD, width=4)
        
        # Lado Esquerdo: O Gênio / Nvidia
        draw.text((WIDTH // 4, 180), "JENSEN HUANG · O GÊNIO", fill=COLOR_NVIDIA_GREEN, font=get_font(26, bold=True), anchor="mm")
        draw.rounded_rectangle([120, HEIGHT - 220, (WIDTH // 2) - 120, HEIGHT - 140], radius=10, fill=(10, 30, 15, 230), outline=COLOR_NVIDIA_GREEN, width=3)
        draw.text((WIDTH // 4, HEIGHT - 180), "CRIOU O IMPÉRIO DE 3 TRILHÕES", fill=COLOR_WHITE, font=get_font(20, bold=True), anchor="mm")
        
        # Lado Direito: A Espiã / China MSS
        draw.text((3 * WIDTH // 4, 180), "ALICE HUANG · A ESPIÃ", fill=COLOR_CARMINE, font=get_font(26, bold=True), anchor="mm")
        draw.rounded_rectangle([(WIDTH // 2) + 120, HEIGHT - 220, WIDTH - 120, HEIGHT - 140], radius=10, fill=(35, 12, 16, 230), outline=COLOR_CARMINE, width=3)
        draw.text((3 * WIDTH // 4, HEIGHT - 180), "ARMADILHA DE MEL DA CHINA (MSS)", fill=COLOR_WHITE, font=get_font(20, bold=True), anchor="mm")
        
        # Tag Superior
        draw.rounded_rectangle([(WIDTH // 2) - 160, 40, (WIDTH // 2) + 160, 95], radius=6, fill=(10, 14, 22, 240), outline=COLOR_GOLD, width=2)
        draw.text((WIDTH // 2, 67), "HISTÓRIA REAL", fill=COLOR_GOLD, font=get_font(22, bold=True), anchor="mm")
        
        # Tipografia de Impacto Brutal Central
        # Linha 1 (Amarelo Hi-Vis 3D com sombra pesada)
        f_title = get_font(76, bold=True)
        # Sombra 3D preta de 8px
        for ox in range(-7, 8):
            for oy in range(-7, 8):
                if ox != 0 or oy != 0:
                    draw.text(((WIDTH // 2) + ox, 430 + oy), line1, fill=(0, 0, 0), font=f_title, anchor="mm")
        draw.text((WIDTH // 2, 430), line1, fill=COLOR_YELLOW, font=f_title, anchor="mm")
        
        # Linha 2 (Branco Puro com sombra)
        f_sub = get_font(30, bold=True)
        for ox in range(-4, 5):
            for oy in range(-4, 5):
                if ox != 0 or oy != 0:
                    draw.text(((WIDTH // 2) + ox, 530 + oy), line2, fill=(0, 0, 0), font=f_sub, anchor="mm")
        draw.text((WIDTH // 2, 530), line2, fill=COLOR_WHITE, font=f_sub, anchor="mm")
        
        out_p = THUMBS_DIR / fname
        im.save(out_p, "JPEG", quality=95)
        print(f"✓ Thumbnail de Alto CTR: {out_p.name}")
        
    # Copiar a Opção 1 como thumbnail oficial
    import shutil
    shutil.copy2(THUMBS_DIR / "thumb_opcao1_a_espia_que_derrubou_a_nvidia.jpg", BASE_DIR / "thumbnail_ep06_youtube.jpg")
    print("✓ thumbnail_ep06_youtube.jpg definida como oficial na raiz.")

def main():
    generate_all_covers()
    generate_conclusion_cta_card()
    generate_procedural_scenes()
    generate_high_ctr_thumbnails()
    print("\n🎉 Todo o acervo visual inicial do Episódio 06 foi criado com sucesso!")

if __name__ == "__main__":
    main()
