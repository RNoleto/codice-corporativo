from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

img_dir = Path(__file__).resolve().parent.parent.parent / "episodios" / "ep11_a_dinastia_gucci" / "imagens"

def get_font(size, bold=True, mono=False, serif=False):
    fonts_dir = Path("C:/Windows/Fonts")
    if mono:
        p = fonts_dir / "consola.ttf"
    elif serif:
        p = fonts_dir / ("georgiab.ttf" if bold else "georgia.ttf")
    else:
        p = fonts_dir / ("arialbd.ttf" if bold else "arial.ttf")
    if p.exists():
        return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()

def draw_corner_brackets(draw, x0, y0, x1, y1, length=65, color=(212, 175, 55), width=4):
    # Top-Left
    draw.line([(x0, y0), (x0 + length, y0)], fill=color, width=width)
    draw.line([(x0, y0), (x0, y0 + length)], fill=color, width=width)
    # Top-Right (CORRECT 90 DEGREE: x1 to x1 - length, y0; x1, y0 to y0 + length)
    draw.line([(x1, y0), (x1 - length, y0)], fill=color, width=width)
    draw.line([(x1, y0), (x1, y0 + length)], fill=color, width=width)
    # Bottom-Left (CORRECT 90 DEGREE: x0 to x0 + length, y1; x0, y1 to y1 - length)
    draw.line([(x0, y1), (x0 + length, y1)], fill=color, width=width)
    draw.line([(x0, y1), (x0, y1 - length)], fill=color, width=width)
    # Bottom-Right (CORRECT 90 DEGREE: x1 to x1 - length, y1; x1, y1 to y1 - length)
    draw.line([(x1, y1), (x1 - length, y1)], fill=color, width=width)
    draw.line([(x1, y1), (x1, y1 - length)], fill=color, width=width)

assets_data = {
    'c1_c': ('SCANDICCI · FLORENÇA (1935)', 'REGISTRO DE MANUFATURA & PATENTE DIAMANTE', 'JUTA, LINHO E COURO TOSCANO TRABALHADO À MÃO // EMBARGO FASCISTA', 'EVID-01-C'),
    'c2_b': ('MOCASSIM HORSEBIT · 1953', 'O FREIO DE CAVALO DOURADO & O DUPLO GG', 'PATENTE INDUSTRIAL Nº 1953-GG · ACERVO HISTÓRICO DO MOMA DE NY', 'EVID-02-B'),
    'c2_c': ('CAPRI · JET SET DOURADO (1961)', 'THE JACKIE BAG · O SÍMBOLO DA DINASTIA', 'ACERVO FOTOGRÁFICO DE ALTA SOCIEDADE // CERCO DE PAPARAZZI', 'EVID-02-C'),
    'c3_b': ('FLORENÇA · MAIO DE 1982', 'BOLETIM DE OCORRÊNCIA: CONFRONTO NA DIRETORIA', 'SANGUE E VIOLÊNCIA FAMILIAR NA VIA CONDOTTI // GRAVADOR DESTRUIDO', 'EVID-03-B'),
    'c3_c': ('DEPARTAMENTO DO TESOURO · IRS (1984)', 'DOSSIÊ CRIMINAL DE SONEGAÇÃO FISCAL: ALDO GUCCI', 'MICROFILMES & CONTAS OFFSHORE EM HONG KONG E PANAMÁ // DELAÇÃO PREMIADA', 'EVID-03-C'),
    'c3_d': ('TRIBUNAL FEDERAL DE MANHATTAN (1986)', 'ALDO GUCCI CONDENADO: 1 ANO E 1 DIA DE PRISÃO', 'AUDIÊNCIA PERICIAL · JULGAMENTO AOS 81 ANOS DE IDADE', 'EVID-03-D'),
    'c4_b': ('ST. MORITZ · SUÍÇA (1987)', 'A ASSINATURA FORJADA DE RODOLFO GUCCI', 'LAUDO GRAFOTÉCNICO & MANDADO DE PRISÃO INTERNACIONAL // FUGA EM MOTO', 'EVID-04-B'),
    'c4_c': ('MAR MEDITERRÂNEO (1989)', 'O MEGA-IATE CRÉOLE: O MAIOR VELEIRO PRIVADO DO MUNDO', 'DILAPIDAÇÃO FINANCEIRA DE MAURIZIO GUCCI // GASTOS DESCONTROLADOS', 'EVID-04-C'),
    'c4_d': ('BAHREIN / MILÃO (1991–1993)', 'FUNDO INVESTCORP: LIQUIDAÇÃO COMPULSÓRIA', 'DÍVIDAS DE US$ 40 MILHÕES E EXPULSÃO DEFINITIVA DA FAMÍLIA', 'EVID-04-D'),
    'c4_e': ('SEDE EXECUTIVA DE MILÃO (SET/1993)', 'FIM DE UMA ERA: ZERO AÇÕES EM NOME DOS GUCCI', 'CONTRATO DE VENDA DE US$ 120 MILHÕES DE MAURIZIO // EXTINÇÃO ACIONÁRIA', 'EVID-04-E'),
    'c5_b': ('MILÃO · VIA PALESTRO 20 (27/03/1995)', 'LAUDO PERICIAL BALÍSTICO: 4 DISPAROS DE PISTOLA', 'HOMICÍDIO DE MAURIZIO GUCCI & DEPOIMENTO DO PORTEIRO ONORATO', 'EVID-05-B'),
    'c5_c': ('MILÃO · 27 DE MARÇO DE 1995', 'O DIÁRIO CARTIER DE PATRIZIA REGGIANI', 'A INSCRIÇÃO GREGA SOLITÁRIA: "PARADEISOS" (PARAÍSO) NO DIA DO CRIME', 'EVID-05-C'),
}

for key, (tag_top, title, subtitle, evid_code) in assets_data.items():
    img = Image.new('RGB', (1920, 1080), (8, 10, 15))
    draw = ImageDraw.Draw(img)
    
    # Grid sutil de fundo
    for x in range(0, 1920, 120):
        draw.line([(x, 0), (x, 1080)], fill=(16, 22, 32), width=1)
    for y in range(0, 1080, 120):
        draw.line([(0, y), (1920, y)], fill=(16, 22, 32), width=1)
        
    # Moldura interna
    draw.rectangle([(60, 60), (1860, 1020)], outline=(35, 45, 60), width=1)
    
    # Cantoneiras táticas douradas perfeitamente alinhadas a 90 graus (sem diagonais)
    draw_corner_brackets(draw, 50, 50, 1870, 1030, length=65, color=(212, 175, 55), width=4)
    
    # Retículas de mira cruzada nos cantos
    for cx, cy in [(200, 200), (1720, 200), (200, 880), (1720, 880)]:
        draw.line([(cx - 15, cy), (cx + 15, cy)], fill=(212, 175, 55, 120), width=1)
        draw.line([(cx, cy - 15), (cx, cy + 15)], fill=(212, 175, 55, 120), width=1)
    
    # Barra de Telemetria Superior
    draw.rectangle([(60, 60), (1860, 120)], fill=(12, 16, 24), outline=(153, 27, 27), width=1)
    draw.text((85, 75), "• PROTOCOLO DE EVIDÊNCIA FORENSE // ARQUIVO 011 · CASO GUCCI", font=get_font(20, bold=True, mono=True), fill=(254, 202, 202))
    draw.text((1480, 75), f"COD: {evid_code} · TOP SECRET", font=get_font(20, bold=True, mono=True), fill=(212, 175, 55))
    
    # Carimbo vermelho
    draw.rectangle([(1380, 160), (1840, 220)], fill=(35, 10, 10), outline=(220, 38, 38), width=3)
    draw.text((1410, 178), "EVIDÊNCIA JUDICIAL // PERÍCIA", font=get_font(22, bold=True, mono=True), fill=(248, 113, 113))
    
    # Textos Centrais
    draw.text((120, 400), f"CATEGORIA: {tag_top}", font=get_font(24, bold=True, mono=True), fill=(212, 175, 55))
    draw.text((120, 480), title, font=get_font(48, bold=True, serif=True), fill=(255, 255, 255))
    draw.text((120, 570), subtitle, font=get_font(26, bold=False), fill=(180, 195, 215))
    
    # Barra Inferior Forense
    draw.rectangle([(60, 960), (1860, 1020)], fill=(12, 16, 24))
    draw.line([(60, 960), (1860, 960)], fill=(212, 175, 55), width=2)
    draw.text((85, 978), "BANCO DE DADOS OFICIAL // CÓDICE CORPORATIVO // AUTENTICADO POR PERÍCIA HISTÓRICA", font=get_font(18, bold=False, mono=True), fill=(148, 163, 184))
    draw.text((1600, 978), "STATUS: VERIFICADO", font=get_font(18, bold=True, mono=True), fill=(16, 185, 129))
    
    dest = img_dir / f"{key}.jpg"
    img.save(dest, quality=95)
    print(f"✓ Regenerado {key}.jpg com cantoneiras 90° perfeitas")
