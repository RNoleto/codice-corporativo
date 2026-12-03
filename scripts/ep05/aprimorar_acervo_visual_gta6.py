"""
Aprimorador Visual Cinematográfico · Episódio 05 (O Hack do GTA VI)
Códice Corporativo

Substitui todas as imagens que continham apenas texto por ilustrações ricas,
ambientadas com a identidade visual de Vice City / GTA VI (neon magenta, ciano,
terminais escuros, salas de servidores, viaturas policiais e documentação tática).
"""

import shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep05"
ACERVO_DIR = EP_DIR / "acervo_bruto"
IMG_DIR = EP_DIR / "imagens"
ARTIFACTS_DIR = Path.home() / ".gemini" / "antigravity-cli" / "brain" / "49eadb30-05f3-4f2d-8c1c-f666b869a302"

WIDTH = 1920
HEIGHT = 1080

COLOR_GOLD = (255, 234, 0)       # #FFEA00 Hi-Vis Yellow
COLOR_YELLOW = (255, 234, 0)
COLOR_DARK = (10, 14, 22)
COLOR_RED = (239, 68, 68)        # Bright Red
COLOR_CARMINE = (220, 38, 38)
COLOR_AMBER = (252, 165, 165)
COLOR_NEON_PINK = (244, 63, 154) # Vice City Pink
COLOR_CYAN = (56, 189, 248)      # Hacker Cyan
COLOR_WHITE = (255, 255, 255)
COLOR_GRAY = (148, 163, 184)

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

def draw_corner_brackets(draw, x1, y1, x2, y2, arm_len=40, thickness=2, color=COLOR_GOLD):
    draw.line([(x1, y1), (x1 + arm_len, y1)], fill=color, width=thickness)
    draw.line([(x1, y1), (x1, y1 + arm_len)], fill=color, width=thickness)
    draw.line([(x2, y1), (x2 - arm_len, y1)], fill=color, width=thickness)
    draw.line([(x2, y1), (x2, y1 + arm_len)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1 + arm_len, y2)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1, y2 - arm_len)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2 - arm_len, y2)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2 - arm_len, y2)], fill=color, width=thickness)

def build_gta_vice_background(tint="magenta"):
    """Cria um fundo atmosférico com gradientes e silhuetas tropicais estilo Vice City."""
    bg = Image.new("RGB", (WIDTH, HEIGHT), (10, 8, 18))
    draw = ImageDraw.Draw(bg)
    
    # Gradiente vertical de crepúsculo Vice City
    for y in range(HEIGHT):
        ratio = y / HEIGHT
        if tint == "magenta":
            r = int(24 * (1 - ratio) + 80 * ratio * 0.4)
            g = int(10 * (1 - ratio) + 15 * ratio)
            b = int(38 * (1 - ratio) + 50 * ratio * 0.7)
        elif tint == "cyan":
            r = int(8 * (1 - ratio) + 15 * ratio)
            g = int(22 * (1 - ratio) + 40 * ratio * 0.5)
            b = int(45 * (1 - ratio) + 70 * ratio * 0.6)
        else: # dark red / alarm
            r = int(50 * (1 - ratio) + 20 * ratio)
            g = int(8 * (1 - ratio) + 8 * ratio)
            b = int(12 * (1 - ratio) + 18 * ratio)
        draw.line([(0, y), (WIDTH, y)], fill=(r, g, b))
        
    # Grid tático sutil estilo anos 80 no horizonte
    for y in range(HEIGHT // 2, HEIGHT, 30):
        alpha_line = int(40 * ((y - HEIGHT // 2) / (HEIGHT // 2)))
        draw.line([(0, y), (WIDTH, y)], fill=(120, 40, 100, alpha_line) if tint == "magenta" else (30, 80, 120, alpha_line))
        
    draw_corner_brackets(draw, 40, 40, WIDTH - 40, HEIGHT - 40, arm_len=50, thickness=2, color=COLOR_GOLD)
    return bg

def main():
    print("🎨 Integrando artes geradas por IA e aprimorando todos os cortes visuais...")
    
    # 1. Copiar as 4 artes fotorrealistas geradas por subagente
    # c1_d: GTA VI Dev Debug Screen
    src_c1_d = ARTIFACTS_DIR / "ep05_c1_d_gta_vi_debug_screen_1795220314592.jpg"
    if src_c1_d.exists():
        im = Image.open(src_c1_d).resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS)
        im.save(IMG_DIR / "c1_d.jpg", "JPEG", quality=95)
        print("✓ c1_d.jpg atualizado com arte de alta fidelidade (GTA VI Debug Screen)")
        
    # c2_e: Quarto de hotel Travelodge com TV e Fire Stick
    src_c2_e = ARTIFACTS_DIR / "ep05_c2_e_hotel_firestick_setup_1795220333656.jpg"
    if src_c2_e.exists():
        im = Image.open(src_c2_e).resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS)
        im.save(IMG_DIR / "c2_e.jpg", "JPEG", quality=95)
        print("✓ c2_e.jpg atualizado com arte de alta fidelidade (Hotel Fire Stick Setup)")

    # c3_c: Rockstar North Slack Breach "I am an attacker"
    src_c3_c = ARTIFACTS_DIR / "ep05_c3_c_rockstar_slack_breach_1795220356285.jpg"
    if src_c3_c.exists():
        im = Image.open(src_c3_c).resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS)
        im.save(IMG_DIR / "c3_c.jpg", "JPEG", quality=95)
        print("✓ c3_c.jpg atualizado com arte de alta fidelidade (Rockstar Slack Breach)")

    # c4_e: Batida policial da Unidade de Cibercrime
    src_c4_e = ARTIFACTS_DIR / "ep05_c4_e_police_cybercrime_raid_1795220382794.jpg"
    if src_c4_e.exists():
        im = Image.open(src_c4_e).resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS)
        im.save(IMG_DIR / "c4_e.jpg", "JPEG", quality=95)
        print("✓ c4_e.jpg atualizado com arte de alta fidelidade (Police Cybercrime Raid)")

    # 2. Aprimorar cortes procedurais com identidade Vice City / GTA VI
    
    # c1_c: Post no GTAForums (Agora em um monitor iluminado com atmosfera Vice City)
    c1_c = build_gta_vice_background(tint="magenta")
    draw_c = ImageDraw.Draw(c1_c)
    # Monitor de alta tecnologia com efeito de vidro
    draw_c.rounded_rectangle([200, 160, WIDTH - 200, HEIGHT - 160], radius=12, fill=(14, 18, 28, 240), outline=COLOR_NEON_PINK, width=2)
    draw_c.rounded_rectangle([200, 160, WIDTH - 200, 240], radius=10, fill=(24, 30, 46))
    draw_c.text((240, 200), "GTAFORUMS.COM · 18 DE SETEMBRO DE 2022 · 07:14 UTC", fill=COLOR_WHITE, font=get_font(20, bold=True), anchor="lm")
    draw_c.rounded_rectangle([WIDTH - 480, 180, WIDTH - 230, 225], radius=4, fill=COLOR_CARMINE)
    draw_c.text((WIDTH - 355, 202), "VAZAMENTO HISTÓRICO", fill=COLOR_WHITE, font=get_font(14, bold=True), anchor="mm")
    
    draw_c.text((240, 280), "Autor: teapotuberhacker (Novo Membro) · Grupo Lapsus$", fill=COLOR_CYAN, font=get_font(22, bold=True), anchor="lm")
    draw_c.text((240, 340), "Tópico: 'GTA 6 (Americas) leak 90 .mp4 footage/videos'", fill=COLOR_GOLD, font=get_font(30, bold=True), anchor="lm")
    msg_f = (
        "Here are 90 source code clips and gameplay videos from Grand Theft Auto VI.\n"
        "Vice City map, Lucia animations, diner robbery, debug AI responses.\n"
        "Archive size: 3.14 GB · GTA 5 & 6 source code available."
    )
    draw_c.text((240, 420), msg_f, fill=COLOR_WHITE, font=get_font(22, bold=False), spacing=12)
    draw_c.text((WIDTH // 2, HEIGHT - 200), "ESTA POSTAGEM COLOCOU A INDÚSTRIA DE US$ 200 BILHÕES SOB ALERTA MÁXIMO", fill=COLOR_AMBER, font=get_font(20, bold=True), anchor="mm")
    c1_c.save(IMG_DIR / "c1_c.jpg", "JPEG", quality=95)
    print("✓ c1_c.jpg aprimorado com estética Vice City")

    # c1_e: Queda das ações na Nasdaq (TTWO -6%)
    c1_e = build_gta_vice_background(tint="red")
    draw_e = ImageDraw.Draw(c1_e)
    draw_e.text((WIDTH // 2, 180), "WALL STREET · NASDAQ: TTWO (TAKE-TWO INTERACTIVE)", fill=COLOR_WHITE, font=get_font(36, bold=True), anchor="mm")
    draw_e.text((WIDTH // 2, 230), "PRÉ-MERCADO DE NOVA YORK · SEGUNDA-FEIRA, 19 DE SETEMBRO", fill=COLOR_GRAY, font=get_font(18, bold=False), anchor="mm")
    
    # Caixa com gráfico e velas vermelhas
    draw_e.rounded_rectangle([280, 290, WIDTH - 280, 780], radius=10, fill=(14, 16, 26, 240), outline=COLOR_CARMINE, width=2)
    # Linha dramática de queda com brilho
    pts = [(340, 380), (520, 390), (700, 385), (900, 440), (1100, 640), (1300, 690), (1580, 710)]
    for i in range(len(pts)-1):
        draw_e.line([pts[i], pts[i+1]], fill=COLOR_CARMINE, width=8)
    draw_e.text((1200, 500), "▼ -6.2%", fill=COLOR_CARMINE, font=get_font(84, bold=True), anchor="mm")
    draw_e.text((1200, 580), "US$ 600 MILHÕES EM VALOR DE MERCADO ELIMINADOS", fill=COLOR_GOLD, font=get_font(22, bold=True), anchor="mm")
    draw_e.text((WIDTH // 2, 740), "MAIOR VOLATILIDADE DA HISTÓRIA DA CONTROLADORA DE GTA", fill=COLOR_AMBER, font=get_font(18, bold=True), anchor="mm")
    c1_e.save(IMG_DIR / "c1_e.jpg", "JPEG", quality=95)
    print("✓ c1_e.jpg aprimorado com estética de queda de mercado")

    # c2_f: Tethering 4G Clandestino no quarto de hotel
    c2_f = build_gta_vice_background(tint="cyan")
    draw_2f = ImageDraw.Draw(c2_f)
    draw_2f.text((WIDTH // 2, 240), "VETOR DE ACESSO: TETHERING 4G CLANDESTINO", fill=COLOR_WHITE, font=get_font(34, bold=True), anchor="mm")
    draw_2f.rounded_rectangle([340, 320, WIDTH - 340, 760], radius=10, fill=(12, 18, 30, 240), outline=COLOR_CYAN, width=2)
    draw_2f.text((WIDTH // 2, 410), "TRAVELODGE HOTEL · BICESTER, OXFORDSHIRE", fill=COLOR_GOLD, font=get_font(22, bold=True), anchor="mm")
    draw_2f.text((WIDTH // 2, 480), "SMARTPHONE PRÉ-PAGO ──▶ ROTEADOR 4G ──▶ AMAZON FIRE TV STICK", fill=COLOR_CYAN, font=get_font(24, bold=True), anchor="mm")
    draw_2f.text((WIDTH // 2, 560), "HARDWARE TOTAL UTILIZADO: US$ 90 DÓLARES", fill=COLOR_YELLOW, font=get_font(30, bold=True), anchor="mm")
    draw_2f.text((WIDTH // 2, 640), "A MAIOR FORTALEZA DOS GAMES DERRUBADA POR UM CONTROLE DE TV", fill=COLOR_AMBER, font=get_font(20, bold=False), anchor="mm")
    c2_f.save(IMG_DIR / "c2_f.jpg", "JPEG", quality=95)
    print("✓ c2_f.jpg aprimorado com estética tática")

    # c3_a: MFA Fatigue (Fadiga de autenticação de dois fatores)
    c3_a = build_gta_vice_background(tint="red")
    draw_3a = ImageDraw.Draw(c3_a)
    draw_3a.text((WIDTH // 2, 200), "VETOR DE ENGENHARIA SOCIAL: FADIGA DE MFA", fill=COLOR_WHITE, font=get_font(34, bold=True), anchor="mm")
    # Card estilizado de notificação de smartphone no meio da madrugada
    draw_3a.rounded_rectangle([520, 280, WIDTH - 520, 780], radius=16, fill=(18, 22, 36, 250), outline=COLOR_CARMINE, width=3)
    draw_3a.text((WIDTH // 2, 340), "DUO SECURITY · ALERTA DE AUTENTICAÇÃO PUSH", fill=COLOR_AMBER, font=get_font(20, bold=True), anchor="mm")
    draw_3a.text((WIDTH // 2, 400), "HORÁRIO: 03:14 AM · MADRUGADA DE SEXTA-FEIRA", fill=COLOR_WHITE, font=get_font(18, bold=False), anchor="mm")
    draw_3a.text((WIDTH // 2, 460), "SOLICITAÇÃO 47 DE 50 (DISPARO AUTOMATIZADO)", fill=COLOR_YELLOW, font=get_font(24, bold=True), anchor="mm")
    draw_3a.text((WIDTH // 2, 520), "CONTA: DESENVOLVEDOR THIRD-PARTY · ROCKSTAR NORTH", fill=COLOR_GRAY, font=get_font(18, bold=False), anchor="mm")
    # Botão de aprovação iluminado
    draw_3a.rounded_rectangle([WIDTH // 2 - 160, 600, WIDTH // 2 + 160, 680], radius=8, fill=(34, 197, 94))
    draw_3a.text((WIDTH // 2, 640), "APROVAR (CLICK ACIDENTAL)", fill=COLOR_WHITE, font=get_font(20, bold=True), anchor="mm")
    c3_a.save(IMG_DIR / "c3_a.jpg", "JPEG", quality=95)
    print("✓ c3_a.jpg aprimorado com estética de notificação mobile")

    # c3_e: Download dos 90 clipes com estética Vice City
    c3_e = build_gta_vice_background(tint="cyan")
    draw_3e = ImageDraw.Draw(c3_e)
    draw_3e.text((WIDTH // 2, 240), "EXTRAÇÃO EM MASSA: 90 CLIPES CONFIDENCIAIS", fill=COLOR_WHITE, font=get_font(34, bold=True), anchor="mm")
    draw_3e.rounded_rectangle([320, 340, WIDTH - 320, 760], radius=10, fill=(12, 18, 28, 240), outline=COLOR_CYAN, width=2)
    # Barra de progresso com gradiente
    draw_3e.rounded_rectangle([380, 440, WIDTH - 380, 520], radius=6, fill=(20, 26, 40))
    bar_fill = int((WIDTH - 760) * 0.94)
    draw_3e.rounded_rectangle([380, 440, 380 + bar_fill, 520], radius=6, fill=COLOR_YELLOW)
    draw_3e.text((WIDTH // 2, 480), "94% · 2.95 GB / 3.14 GB CONCLUÍDOS", fill=COLOR_DARK, font=get_font(24, bold=True), anchor="mm")
    draw_3e.text((WIDTH // 2, 580), "ARQUIVOS MP4: FÍSICA DE VEÍCULOS, DIÁLOGOS DE VICE CITY E TEST BUILDS", fill=COLOR_WHITE, font=get_font(20, bold=False), anchor="mm")
    draw_3e.text((WIDTH // 2, 640), "FONTE: SERVIDORES INTERNOS DA ROCKSTAR NORTH (EDIMBURGO)", fill=COLOR_AMBER, font=get_font(18, bold=True), anchor="mm")
    c3_e.save(IMG_DIR / "c3_e.jpg", "JPEG", quality=95)
    print("✓ c3_e.jpg aprimorado com estética de download hacker")

    # c4_a: Leilão de código-fonte no Telegram
    c4_a = build_gta_vice_background(tint="magenta")
    draw_4a = ImageDraw.Draw(c4_a)
    draw_4a.text((WIDTH // 2, 200), "EXTORSÃO INTERNACIONAL VIA TELEGRAM", fill=COLOR_WHITE, font=get_font(34, bold=True), anchor="mm")
    draw_4a.rounded_rectangle([300, 280, WIDTH - 300, 780], radius=10, fill=(18, 20, 32, 240), outline=COLOR_NEON_PINK, width=2)
    draw_4a.text((360, 350), "CANAL: teapotuberhacker (ANÚNCIO DE LEILÃO ILÍCITO)", fill=COLOR_GOLD, font=get_font(24, bold=True), anchor="lm")
    auction_text = (
        "OFFERING GTA 5 & GTA 6 SOURCE CODE AND ASSETS.\n\n"
        "• Minimum offer for GTA 5 source code: $10,000 USD (BTC / ETH)\n"
        "• GTA 6 source code not currently for sale... accepting offers above $100k.\n"
        "• Contact me immediately or full leak drops tonight."
    )
    draw_4a.text((360, 480), auction_text, fill=COLOR_WHITE, font=get_font(22, bold=False), spacing=12)
    draw_4a.text((WIDTH // 2, 720), "A CHANTAGEM QUE MOBILIZOU A CYBER DIVISION DO FBI EM WASHINGTON", fill=COLOR_AMBER, font=get_font(18, bold=True), anchor="mm")
    c4_a.save(IMG_DIR / "c4_a.jpg", "JPEG", quality=95)
    print("✓ c4_a.jpg aprimorado com estética de extorsão digital")

    # c5_d: Contador de views do YouTube explodindo (93M / Guinness)
    c5_d = build_gta_vice_background(tint="magenta")
    draw_5d = ImageDraw.Draw(c5_d)
    draw_5d.text((WIDTH // 2, 200), "RECORDE MUNDIAL DO GUINNESS NO YOUTUBE", fill=COLOR_WHITE, font=get_font(34, bold=True), anchor="mm")
    draw_5d.rounded_rectangle([320, 280, WIDTH - 320, 780], radius=12, fill=(16, 20, 34, 240), outline=COLOR_GOLD, width=3)
    draw_5d.text((WIDTH // 2, 360), "GRAND THEFT AUTO VI · TRAILER 1 OFICIAL", fill=COLOR_WHITE, font=get_font(28, bold=True), anchor="mm")
    draw_5d.text((WIDTH // 2, 470), "93.000.000+", fill=COLOR_GOLD, font=get_font(90, bold=True), anchor="mm")
    draw_5d.text((WIDTH // 2, 570), "VISUALIZAÇÕES EM APENAS 24 HORAS", fill=COLOR_WHITE, font=get_font(26, bold=True), anchor="mm")
    draw_5d.text((WIDTH // 2, 640), "O VÍDEO NÃO MUSICAL MAIS ASSISTIDO DA HISTÓRIA DA INTERNET", fill=COLOR_NEON_PINK, font=get_font(20, bold=True), anchor="mm")
    draw_5d.text((WIDTH // 2, 720), "A RESPOSTA TRIUNFANTE QUE RESTAUROU O VALOR DA TAKE-TWO", fill=COLOR_GRAY, font=get_font(18, bold=False), anchor="mm")
    c5_d.save(IMG_DIR / "c5_d.jpg", "JPEG", quality=95)
    print("✓ c5_d.jpg aprimorado com estética triunfante de recorde")

    # c5_f: Capa Oficial de Conclusão / CTA do Códice Corporativo (Curtir, Inscrever e Teaser)
    c5_f = build_gta_vice_background(tint="magenta")
    draw_5f = ImageDraw.Draw(c5_f)
    draw_corner_brackets(draw_5f, 60, 60, WIDTH - 60, HEIGHT - 60, arm_len=70, thickness=3, color=COLOR_GOLD)
    
    # Cabeçalho Superior
    draw_5f.text((WIDTH // 2, 130), "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA · FECHAMENTO OFICIAL", fill=COLOR_AMBER, font=get_font(20, bold=True), anchor="mm")
    draw_5f.text((WIDTH // 2, 230), "CÓDICE CORPORATIVO", fill=COLOR_WHITE, font=get_font(68, bold=True, serif=True), anchor="mm")
    draw_5f.text((WIDTH // 2, 310), "O HACK DO SÉCULO · GRAND THEFT AUTO VI", fill=COLOR_GOLD, font=get_font(26, bold=True), anchor="mm")
    
    # Botão 1 (Esquerda): DEIXE O SEU LIKE
    draw_5f.rounded_rectangle([320, 410, 920, 560], radius=14, fill=(185, 28, 28, 240), outline=COLOR_GOLD, width=4)
    draw_5f.text((620, 465), "👍 DEIXE O SEU LIKE", fill=COLOR_WHITE, font=get_font(32, bold=True), anchor="mm")
    draw_5f.text((620, 515), "SE VOCÊ GOSTOU DESTE DOSSIÊ", fill=COLOR_AMBER, font=get_font(18, bold=True), anchor="mm")
    
    # Botão 2 (Direita): INSCREVA-SE NO CANAL
    draw_5f.rounded_rectangle([1000, 410, 1600, 560], radius=14, fill=(17, 24, 39, 240), outline=COLOR_NEON_PINK, width=4)
    draw_5f.text((1300, 465), "🔔 INSCREVA-SE NO CANAL", fill=COLOR_GOLD, font=get_font(32, bold=True), anchor="mm")
    draw_5f.text((1300, 515), "ATIVE O SINO DE NOTIFICAÇÕES", fill=COLOR_WHITE, font=get_font(18, bold=True), anchor="mm")
    
    # Card Inferior: Próximo Episódio no Radar
    draw_5f.rounded_rectangle([320, 630, 1600, 810], radius=14, fill=(10, 14, 22, 235), outline=COLOR_GOLD, width=2)
    draw_5f.text((WIDTH // 2, 675), "PRÓXIMO EPISÓDIO NO RADAR · INVESTIGAÇÃO EXCLUSIVA", fill=COLOR_NEON_PINK, font=get_font(18, bold=True), anchor="mm")
    draw_5f.text((WIDTH // 2, 725), "EA VS TAKE-TWO: A OFERTA HOSTIL DE US$ 2 BILHÕES", fill=COLOR_WHITE, font=get_font(28, bold=True), anchor="mm")
    draw_5f.text((WIDTH // 2, 770), "Como os criadores do GTA humilharam a maior publicadora do mundo", fill=COLOR_GRAY, font=get_font(18, bold=False), anchor="mm")
    
    # Chamada de comentários
    draw_5f.text((WIDTH // 2, 885), "DEIXE SUA OPINIÃO NOS COMENTÁRIOS · ATÉ O PRÓXIMO DOSSIÊ", fill=COLOR_WHITE, font=get_font(22, bold=True), anchor="mm")
    
    c5_f.save(IMG_DIR / "c5_f.jpg", "JPEG", quality=95)
    print("✓ c5_f.jpg aprimorado com botões destacados de LIKE, INSCRIÇÃO e TEASER")

    print("\n🎉 Todas as imagens foram aprimoradas com riqueza visual e identidade autêntica de Vice City!")

if __name__ == "__main__":
    main()
