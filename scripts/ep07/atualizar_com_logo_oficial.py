"""
Integração do Logo Oficial do Códice Corporativo em Todos os Assets e Vídeo do Episódio 07.
- Redimensiona e otimiza o logo oficial (800x800 RGBA).
- Regenera as 5 Capas Capitulares Oficiais a partir dos fundos originais com HIERARQUIA VERTICAL RÍGIDA (ZERO TEXT COLLISION).
- Atualiza c5_e.jpg (Dossiê Encerrado) e c5_f.jpg (Card de Conclusão / CTA) com o logo oficial e respiro perfeito.
- Atualiza o Showcase HTML e o PDF diagramado com o logo oficial.
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
import subprocess

BASE_DIR = Path(__file__).resolve().parent.parent.parent
LOGO_PATH = BASE_DIR / "assets" / "logo" / "logo_oficial.png"
EP_DIR = BASE_DIR / "producao" / "ep07"
IMG_DIR = EP_DIR / "imagens"
CAPAS_DIR = EP_DIR / "capas"
BRUTO_DIR = EP_DIR / "acervo_bruto"

WIDTH = 1920
HEIGHT = 1080

COLOR_GOLD = (255, 234, 0)
COLOR_CARMINE = (220, 38, 38)
COLOR_AMBER = (252, 165, 165)
COLOR_WHITE = (255, 255, 255)
COLOR_GRAY = (148, 163, 184)

def get_font(size, bold=True, serif=False):
    if serif:
        font_paths = [r"C:\Windows\Fonts\georgiab.ttf" if bold else r"C:\Windows\Fonts\georgia.ttf"]
    else:
        font_paths = [
            r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
            r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
            r"C:\Windows\Fonts\impact.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        ]
    for p in font_paths:
        if Path(p).exists():
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()

def draw_corner_brackets(draw, x1, y1, x2, y2, arm_len=55, thickness=3, color=COLOR_GOLD):
    draw.line([(x1, y1), (x1 + arm_len, y1)], fill=color, width=thickness)
    draw.line([(x1, y1), (x1, y1 + arm_len)], fill=color, width=thickness)
    draw.line([(x2, y1), (x2 - arm_len, y1)], fill=color, width=thickness)
    draw.line([(x2, y1), (x2 - arm_len, y1 + arm_len)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1 + arm_len, y2)], fill=color, width=thickness)
    draw.line([(x1, y2), (x1, y2 - arm_len)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2 - arm_len, y2)], fill=color, width=thickness)
    draw.line([(x2, y2), (x2 - arm_len, y2 - arm_len)], fill=color, width=thickness)

def prepare_logo_variants():
    print("🎨 Gerando variantes otimizadas do Logo Oficial...")
    if not LOGO_PATH.exists():
        print(f"❌ Logo não encontrado em {LOGO_PATH}")
        return
        
    raw_logo = Image.open(LOGO_PATH).convert("RGBA")
    
    # 1. Logo para Watermark (48x48 e 64x64)
    logo_48 = raw_logo.resize((48, 48), Image.Resampling.LANCZOS)
    logo_48.save(BASE_DIR / "assets" / "logo" / "logo_wm_48.png")
    
    logo_wm = raw_logo.resize((64, 64), Image.Resampling.LANCZOS)
    logo_wm.save(BASE_DIR / "assets" / "logo" / "logo_wm_64.png")
    
    # 2. Logo para Capas Capitulares (100x100) - Rigorosamente dimensionado para evitar sobreposição
    logo_100 = raw_logo.resize((100, 100), Image.Resampling.LANCZOS)
    logo_100.save(BASE_DIR / "assets" / "logo" / "logo_capa_100.png")
    
    # 3. Logo para Cabeçalho/Cards (140x140)
    logo_140 = raw_logo.resize((140, 140), Image.Resampling.LANCZOS)
    logo_140.save(BASE_DIR / "assets" / "logo" / "logo_140.png")
    
    # 4. Logo para Dossiê Encerrado (120x120) e Card Final
    logo_120 = raw_logo.resize((120, 120), Image.Resampling.LANCZOS)
    logo_120.save(BASE_DIR / "assets" / "logo" / "logo_120.png")
    
    logo_180 = raw_logo.resize((180, 180), Image.Resampling.LANCZOS)
    logo_180.save(BASE_DIR / "assets" / "logo" / "logo_180.png")
    
    print("✓ Variantes do logo salvas com sucesso!")

def build_chapter_cover(act_num, title, subtitle, period, bg_image_path):
    """
    Constrói a Capa Oficial Capitular com Hierarquia Vertical Rígida (Zero Text Collision).
    Vertical Budget (1080p):
      - y = 65..165: Logo Oficial (100x100) centralizado
      - y = 165..195: Respiro de 30px
      - y = 195: Cabeçalho 'DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA'
      - y = 205..245: Respiro de 40px
      - y = 245..295: Badge do Ato 'ATO X · TRANSIÇÃO CAPITULAR'
      - y = 295..430: Respiro de 135px
      - y = 430: Título Principal Serifado (Georgia Bold)
      - y = 455..515: Respiro de 60px
      - y = 515: Subtítulo Investigativo
      - y = 530..640: Respiro de 110px
      - y = 640..695: Barra de Período Histórico
      - y = 695..950: Respiro de 255px
      - y = 950: Rodapé Institucional
    """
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
    if logo_path.exists():
        logo_im = Image.open(logo_path).convert("RGBA")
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
    
    # 4. Título Principal Serifado em y = 430 (com sombra elegante)
    font_title = get_font(42, bold=True, serif=True)
    for dx, dy in [(-2, -2), (2, -2), (-2, 2), (2, 2), (0, 3)]:
        draw.text((WIDTH // 2 + dx, 430 + dy), title, fill=(0, 0, 0, 220), font=font_title, anchor="mm")
    draw.text((WIDTH // 2, 430), title, fill=COLOR_WHITE, font=font_title, anchor="mm")
    
    # 5. Subtítulo Investigativo em y = 515
    font_sub = get_font(22, bold=False)
    draw.text((WIDTH // 2 + 1, 516), subtitle, fill=(0, 0, 0), font=font_sub, anchor="mm")
    draw.text((WIDTH // 2, 515), subtitle, fill=COLOR_GRAY, font=font_sub, anchor="mm")
    
    # 6. Barra de Período Histórico em y = 640..695 (height 55)
    bar_w, bar_h = 420, 55
    bar_x = (WIDTH - bar_w) // 2
    bar_y = 640
    draw.rounded_rectangle([bar_x, bar_y, bar_x + bar_w, bar_y + bar_h], radius=6, fill=(8, 12, 18, 240), outline=COLOR_CARMINE, width=2)
    draw.text((WIDTH // 2, bar_y + bar_h // 2), period, fill=COLOR_AMBER, font=get_font(18, bold=True), anchor="mm")
    
    # 7. Rodapé Institucional em y = 950
    draw.text((WIDTH // 2, 950), "CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL", fill=(100, 116, 139), font=get_font(15, bold=True), anchor="mm")
    
    return img

def regenerate_all_chapter_covers():
    print("\n🏛️ Regenerando as 5 Capas Capitulares com Hierarquia Rígida (Zero Collision)...")
    covers_data = [
        (1, "O CERCO PREDATÓRIO & A OFERTA HOSTIL", "A Investida Secreta de US$ 2 Bilhões nas Vésperas de GTA IV", "PERÍODO HISTÓRICO: FEVEREIRO DE 2008", BRUTO_DIR / "ea_redwood_city.jpg"),
        (2, "A MÁQUINA DE CAOS & A CULTURA REBELDE", "A Criação da Rockstar Games e o Valor dos Irmãos Houser", "PERÍODO HISTÓRICO: 1998 – 2008", BRUTO_DIR / "sam_and_dan_houser.png"),
        (3, "A GUERRA DOS 180 DIAS & O BLEFE DE WALL STREET", "OPA Hostil, Ultimatos Públicos e o Recorde de GTA IV", "PERÍODO HISTÓRICO: MARÇO – ABRIL DE 2008", BRUTO_DIR / "nyse_wall_street.jpg"),
        (4, "A RETIRADA HUMILHANTE & A INVESTIGAÇÃO ANTITRUSTE", "A Ameça de Demissão em Massa e o Recuo Desmoralizante da EA", "PERÍODO HISTÓRICO: MAIO – SETEMBRO DE 2008", BRUTO_DIR / "ftc_building.jpg"),
        (5, "O IMPÉRIO DE 30 BILHÕES & O VEREDITO HISTÓRICO", "Grand Theft Auto V e a Maior Vitória Estratégica dos Games", "PERÍODO HISTÓRICO: 2013 – PRESENTE", BRUTO_DIR / "gta5_cover.png"),
    ]
    
    CAPAS_DIR.mkdir(parents=True, exist_ok=True)
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    
    for act, title, sub, per, bg in covers_data:
        capa = build_chapter_cover(act, title, sub, per, bg)
        capa_path = CAPAS_DIR / f"capa_ato{act}.jpg"
        capa.save(capa_path, "JPEG", quality=95)
        capa.save(IMG_DIR / f"capa_ato{act}.jpg", "JPEG", quality=95)
        print(f"✓ Capa Ato {act} regenerada com sucesso: {capa_path.name}")

def update_c5_e_dossie_encerrado():
    print("\n📑 Atualizando c5_e.jpg (Dossiê Encerrado) com layout sem colisões...")
    c5_e_path = IMG_DIR / "c5_e.jpg"
    
    img = Image.new("RGB", (WIDTH, HEIGHT), (10, 14, 22))
    draw = ImageDraw.Draw(img)
    draw_corner_brackets(draw, 50, 50, WIDTH - 50, HEIGHT - 50, arm_len=60, thickness=3, color=COLOR_GOLD)
    
    # Logo Oficial de 120px centralizado em y = 65..185
    logo_120 = Image.open(BASE_DIR / "assets" / "logo" / "logo_120.png").convert("RGBA")
    img_rgba = img.convert("RGBA")
    img_rgba.paste(logo_120, ((WIDTH - 120) // 2, 65), logo_120)
    img = img_rgba.convert("RGB")
    draw = ImageDraw.Draw(img)
    
    # Textos do Dossiê Encerrado (y = 230, 295, 355)
    draw.text((WIDTH // 2, 230), "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA · CASO #07", fill=COLOR_AMBER, font=get_font(20, bold=True), anchor="mm")
    draw.text((WIDTH // 2, 295), "A RECUSA DE 2 BILHÕES", fill=COLOR_WHITE, font=get_font(50, bold=True, serif=True), anchor="mm")
    draw.text((WIDTH // 2, 355), "COMO A DONA DO GTA HUMILHOU A ELECTRONIC ARTS", fill=COLOR_GOLD, font=get_font(22, bold=True), anchor="mm")
    
    # Card Central de Resumo do Caso (y = 430..750)
    draw.rounded_rectangle([320, 430, 1600, 750], radius=12, fill=(16, 22, 32), outline=COLOR_CARMINE, width=2)
    draw.text((WIDTH // 2, 480), "VEREDITO DO CONSELHO EDITORIAL", fill=COLOR_CARMINE, font=get_font(18, bold=True), anchor="mm")
    draw.text((WIDTH // 2, 540), "A coragem de Strauss Zelnick e dos irmãos Houser preservou a integridade da Rockstar Games", fill=COLOR_WHITE, font=get_font(21, bold=True), anchor="mm")
    draw.text((WIDTH // 2, 600), "A Take-Two transformou uma oferta de US$ 2 bilhões em um império de mais de US$ 30 bilhões", fill=COLOR_GRAY, font=get_font(18, bold=False), anchor="mm")
    draw.text((WIDTH // 2, 670), "STATUS: CASO ENCERRADO · DOCUMENTAÇÃO ARQUIVADA", fill=COLOR_GOLD, font=get_font(16, bold=True), anchor="mm")
    
    # Rodapé em y = 940
    draw.text((WIDTH // 2, 940), "CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL DESCLASSIFICADO", fill=(100, 116, 139), font=get_font(15, bold=True), anchor="mm")
    
    img.save(c5_e_path, "JPEG", quality=95)
    print("✓ c5_e.jpg atualizado com o Logo Oficial!")

def update_c5_f_final_cta():
    print("\n🎬 Atualizando c5_f.jpg (Card de Conclusão / CTA) com layout sem colisões...")
    c5_f_path = IMG_DIR / "c5_f.jpg"
    
    img = Image.new("RGB", (WIDTH, HEIGHT), (8, 12, 18))
    draw = ImageDraw.Draw(img)
    draw_corner_brackets(draw, 50, 50, WIDTH - 50, HEIGHT - 50, arm_len=70, thickness=3, color=COLOR_GOLD)
    
    # Logo Oficial no Topo (100px em y = 55..155)
    logo_100 = Image.open(BASE_DIR / "assets" / "logo" / "logo_capa_100.png").convert("RGBA")
    img_rgba = img.convert("RGBA")
    img_rgba.paste(logo_100, ((WIDTH - 100) // 2, 55), logo_100)
    img = img_rgba.convert("RGB")
    draw = ImageDraw.Draw(img)
    
    # Cabeçalho Superior (y = 205, 260)
    draw.text((WIDTH // 2, 205), "CÓDICE CORPORATIVO", fill=COLOR_WHITE, font=get_font(46, bold=True, serif=True), anchor="mm")
    draw.text((WIDTH // 2, 260), "A RECUSA DE 2 BILHÕES · COMO A DONA DO GTA HUMILHOU A EA", fill=COLOR_GOLD, font=get_font(20, bold=True), anchor="mm")
    
    # Tríade de Botões Interativos (y = 320..410)
    # Botão 1: DEIXE O SEU LIKE
    draw.rounded_rectangle([220, 320, 680, 410], radius=12, fill=(185, 28, 28, 240), outline=COLOR_GOLD, width=3)
    draw.text((450, 355), "👍 DEIXE O SEU LIKE", fill=COLOR_WHITE, font=get_font(24, bold=True), anchor="mm")
    draw.text((450, 388), "SE GOSTOU DA INVESTIGAÇÃO", fill=COLOR_AMBER, font=get_font(13, bold=True), anchor="mm")
    
    # Botão 2: COMENTE O QUE ACHOU
    draw.rounded_rectangle([730, 320, 1190, 410], radius=12, fill=(16, 24, 38, 240), outline=COLOR_CARMINE, width=3)
    draw.text((960, 355), "💬 COMENTE O QUE ACHOU", fill=COLOR_WHITE, font=get_font(24, bold=True), anchor="mm")
    draw.text((960, 388), "SUA OPINIÃO IMPORTA", fill=COLOR_AMBER, font=get_font(13, bold=True), anchor="mm")
    
    # Botão 3: INSCREVA-SE NO CANAL
    draw.rounded_rectangle([1240, 320, 1700, 410], radius=12, fill=(17, 24, 39, 240), outline=COLOR_GOLD, width=3)
    draw.text((1470, 355), "🔔 INSCREVA-SE NO CANAL", fill=COLOR_GOLD, font=get_font(24, bold=True), anchor="mm")
    draw.text((1470, 388), "ATIVE O SINO DE NOTIFICAÇÕES", fill=COLOR_WHITE, font=get_font(13, bold=True), anchor="mm")
    
    # Card Teaser do Próximo Episódio (y = 470..720)
    draw.rounded_rectangle([220, 470, 1700, 720], radius=12, fill=(12, 16, 26, 240), outline=(56, 189, 248), width=2)
    draw.text((WIDTH // 2, 515), "PRÓXIMO EPISÓDIO NO RADAR · GUERRA DOS VIDEOGAMES", fill=(56, 189, 248), font=get_font(17, bold=True), anchor="mm")
    draw.text((WIDTH // 2, 565), "SONY VS NINTENDO: A TRAIÇÃO QUE CRIOU O PLAYSTATION", fill=COLOR_WHITE, font=get_font(28, bold=True), anchor="mm")
    draw.text((WIDTH // 2, 615), "Como a humilhação pública na CES de 1991 deu origem ao maior console do planeta", fill=COLOR_GRAY, font=get_font(18, bold=False), anchor="mm")
    draw.text((WIDTH // 2, 675), "ESTREIA EM BREVE · NÃO PERCA OS PRÓXIMOS BASTIDORES", fill=COLOR_GOLD, font=get_font(16, bold=True), anchor="mm")
    
    # Chamada de comentários (y = 810)
    draw.text((WIDTH // 2, 810), "COMENTE ABAIXO O QUE VOCÊ ACHOU DESTE EMBATE HISTÓRICO", fill=COLOR_WHITE, font=get_font(22, bold=True), anchor="mm")
    
    # Rodapé em y = 940
    draw.text((WIDTH // 2, 940), "CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL DESCLASSIFICADO", fill=(100, 116, 139), font=get_font(15, bold=True), anchor="mm")
    
    img.save(c5_f_path, "JPEG", quality=95)
    print("✓ c5_f.jpg atualizado com o Logo Oficial!")

def recompile_showcase_and_pdf():
    print("\n📄 Recompilando Showcase HTML e PDF com o Logo Oficial e capas corrigidas...")
    subprocess.run(["python", str(BASE_DIR / "scripts" / "ep07" / "gerar_html_para_pdf_ep07.py")], check=True)
    print("✓ Showcase HTML e PDF recompilados com sucesso!")

def main():
    prepare_logo_variants()
    regenerate_all_chapter_covers()
    update_c5_e_dossie_encerrado()
    update_c5_f_final_cta()
    recompile_showcase_and_pdf()
    print("\n🎉 Todas as capas e cards foram gerados com hierarquia vertical perfeita e zero colisão!")

if __name__ == "__main__":
    main()
