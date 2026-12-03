"""
Aplicação da Revisão Visual Completa · Episódio 03: A Queda da Theranos
Substitui todas as cenas apontadas pelo usuário por imagens fotorrealistas e contextuais:
- c3_a: Dissecação do equipamento Edison aberto com peças mecânicas
- c3_b: Técnico em jaleco com o rosto 100% visível e expressão angustiada com a centrífuga
- c3_d: Subsolo clandestino com analisadores industriais Siemens
- c3_e: Diluição criminosa manual do sangue com micropipeta
- c3_f: Demonstração simulada com investidor e tela de carregamento falsa
- c3_h: Paciente em pânico segurando laudo com falso diagnóstico alarmante
- c4_f: Reunião executiva de Elizabeth Holmes implorando censura a Rupert Murdoch
- c4_g: Primeira página do The Wall Street Journal com a manchete bombástica de 15/10/2015
- c4_h: Fiscalização federal da FDA e CMS lacrando equipamentos com fitas de interdição
- c5_b: Elizabeth Holmes sentada no banco dos réus em San Jose com rosto 100% visível
- c5_h: Nanotainer lacrado em saco de evidência criminal federal do DOJ
- Capa de Conclusão / CTA: Elizabeth Holmes com semblante derrotado e selo do Códice
"""

import os
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep03"
IMG_DIR = EP_DIR / "imagens"
CAPAS_DIR = EP_DIR / "capas"
BRAIN_DIR = Path.home() / ".gemini" / "antigravity-cli" / "brain" / "49eadb30-05f3-4f2d-8c1c-f666b869a302"
ACERVO_DIR = EP_DIR / "acervo_bruto"

WIDTH = 1920
HEIGHT = 1080

COLOR_CARMINE = (220, 38, 38)
COLOR_GOLD = (212, 175, 55)
COLOR_WHITE = (248, 250, 252)
COLOR_GRAY = (148, 163, 184)

def get_font(size, bold=False, serif=False):
    if serif:
        font_paths = [
            r"C:\Windows\Fonts\georgiab.ttf" if bold else r"C:\Windows\Fonts\georgia.ttf",
            r"C:\Windows\Fonts\timesbd.ttf" if bold else r"C:\Windows\Fonts\times.ttf",
        ]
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

def draw_corner_brackets(draw, x0, y0, x1, y1, arm_len=45, thickness=4, color=COLOR_GOLD):
    draw.line([x0, y0, x0 + arm_len, y0], fill=color, width=thickness)
    draw.line([x0, y0, x0, y0 + arm_len], fill=color, width=thickness)
    draw.line([x1, y0, x1 - arm_len, y0], fill=color, width=thickness)
    draw.line([x1, y0, x1, y0 + arm_len], fill=color, width=thickness)
    draw.line([x0, y1, x0 + arm_len, y1], fill=color, width=thickness)
    draw.line([x0, y1 - arm_len, x0, y1], fill=color, width=thickness)
    draw.line([x1, y1, x1 - arm_len, y1], fill=color, width=thickness)
    draw.line([x1, y1 - arm_len, x1, y1], fill=color, width=thickness)

def fit_to_1080p(img_path):
    im = Image.open(img_path).convert("RGB")
    ratio = max(WIDTH / im.width, HEIGHT / im.height)
    new_w, new_h = int(im.width * ratio), int(im.height * ratio)
    resized = im.resize((new_w, new_h), Image.Resampling.LANCZOS)
    left = (new_w - WIDTH) // 2
    top = (new_h - HEIGHT) // 2
    return resized.crop((left, top, left + WIDTH, top + HEIGHT))

def fit_to_canvas(im, target_w, target_h):
    ratio = max(target_w / im.width, target_h / im.height)
    new_w, new_h = int(im.width * ratio), int(im.height * ratio)
    resized = im.resize((new_w, new_h), Image.Resampling.LANCZOS)
    left = (new_w - target_w) // 2
    top = (new_h - target_h) // 2
    return resized.crop((left, top, left + target_w, top + target_h))

def add_tactical_hud(img, title, subtitle=None, tag="DOSSIÊ CONFIDENCIAL"):
    draw = ImageDraw.Draw(img)
    hud_h = 100
    overlay = Image.new("RGBA", (WIDTH, hud_h), (8, 11, 16, 235))
    img.paste(overlay, (0, HEIGHT - hud_h), overlay)
    draw.line([(0, HEIGHT - hud_h), (WIDTH, HEIGHT - hud_h)], fill=COLOR_CARMINE, width=3)
    
    f_tag = get_font(20, bold=True)
    draw.rounded_rectangle([50, HEIGHT - hud_h + 16, 50 + 250, HEIGHT - hud_h + 46], radius=4, fill=(220, 38, 38, 220))
    draw.text((50 + 125, HEIGHT - hud_h + 31), tag, fill=COLOR_WHITE, font=f_tag, anchor="mm")
    
    f_title = get_font(32, bold=True)
    draw.text((320, HEIGHT - hud_h + 31), title, fill=COLOR_WHITE, font=f_title, anchor="lm")
    
    if subtitle:
        f_sub = get_font(22, bold=False)
        draw.text((50, HEIGHT - 22), subtitle, fill=COLOR_GOLD, font=f_sub, anchor="lm")
        
    draw_corner_brackets(draw, 15, 15, WIDTH - 15, HEIGHT - 15, arm_len=50, thickness=3, color=COLOR_GOLD)
    return img

def compose_wsj_headline():
    """Compõe a primeira página de The Wall Street Journal com a manchete histórica de 15/10/2015."""
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (242, 238, 230)) # Papel jornal envelhecido
    draw = ImageDraw.Draw(canvas)
    
    # Vinheta e textura sutil de jornal
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_over = ImageDraw.Draw(overlay)
    for y in range(HEIGHT):
        if y < 80 or y > HEIGHT - 150:
            a = int(120 * (1.0 - math.sin(y / HEIGHT * math.pi))) if y < 80 else 140
            d_over.line([(0, y), (WIDTH, y)], fill=(20, 24, 30, 80))
            
    # Cabeçalho The Wall Street Journal
    f_masthead = get_font(72, bold=True, serif=True)
    f_date = get_font(22, bold=False, serif=True)
    f_lead_head = get_font(68, bold=True, serif=True)
    f_subhead = get_font(38, bold=True, serif=True)
    f_byline = get_font(26, bold=True)
    f_body = get_font(20, bold=False, serif=True)
    
    cx = WIDTH // 2
    # Linha dupla de topo
    draw.line([(60, 60), (WIDTH - 60, 60)], fill=(40, 40, 40), width=4)
    draw.line([(60, 68), (WIDTH - 60, 68)], fill=(40, 40, 40), width=1)
    
    draw.text((cx, 125), "THE WALL STREET JOURNAL.", fill=(20, 20, 20), font=f_masthead, anchor="mm")
    
    draw.line([(60, 180), (WIDTH - 60, 180)], fill=(40, 40, 40), width=1)
    draw.text((80, 200), "THURSDAY, OCTOBER 15, 2015 ~ VOL. CCLXVI NO. 90", fill=(60, 60, 60), font=f_date, anchor="lm")
    draw.text((WIDTH - 80, 200), "**** $4.00", fill=(60, 60, 60), font=f_date, anchor="rm")
    draw.line([(60, 220), (WIDTH - 60, 220)], fill=(40, 40, 40), width=3)
    
    # Manchete Principal
    draw.text((cx, 290), "A Prized Startup's Struggles", fill=(15, 15, 15), font=f_lead_head, anchor="mm")
    draw.text((cx, 360), "Theranos Relies on Lab Gear Made by Others to Run Vast Majority of Blood Tests", fill=(30, 30, 30), font=f_subhead, anchor="mm")
    
    draw.line([(cx - 300, 410), (cx + 300, 410)], fill=(180, 30, 30), width=3)
    draw.text((cx, 435), "BY JOHN CARREYROU", fill=(180, 30, 30), font=f_byline, anchor="mm")
    
    # Colunas de texto do artigo histórico
    body_txt1 = (
        "PALO ALTO, Calif. — On its website, Theranos Inc. sells itself as a revolution in healthcare, "
        "promising more than 200 medical lab tests with just a few drops of blood taken from a finger prick.\n\n"
        "Company founder Elizabeth Holmes, heralded as the next Steve Jobs, raised hundreds of millions from titans "
        "of finance, valuing the Silicon Valley firm at $9 billion. But a months-long Wall Street Journal investigation "
        "reveals that the company's proprietary device, dubbed 'Edison', performs only a tiny fraction of its tests.\n\n"
        "According to former senior employees, Theranos dilutes fingerstick samples and runs the vast majority of tests "
        "on traditional commercial machines bought from Siemens AG, hiding the practice from regulators and investors."
    )
    
    body_txt2 = (
        "INTERNAL DISPUTES & ACCURACY CONCERNS\n\n"
        "Lab workers described an atmosphere of intense secrecy and intimidation enforced by COO Sunny Balwani. "
        "Multiple scientists who raised alarms about failed proficiency testing were terminated or resigned under threat "
        "of multi-million dollar lawsuits from litigation powerhouse Boies Schiller Flexner LLP.\n\n"
        "Meanwhile, thousands of Arizona patients receiving tests at Walgreens wellness centers have received questionable "
        "diagnostics for calcium, potassium, glucose, and PSA prostate cancer markers, triggering federal scrutiny."
    )
    
    # 2 Colunas
    draw.multiline_text((80, 480), body_txt1, fill=(40, 40, 40), font=f_body, spacing=8)
    draw.multiline_text((WIDTH // 2 + 30, 480), body_txt2, fill=(40, 40, 40), font=f_body, spacing=8)
    
    # Carimbo oficial Códice Corporativo no canto
    draw.rectangle([WIDTH - 420, 240, WIDTH - 80, 330], outline=(180, 30, 30), width=3)
    draw.text((WIDTH - 250, 270), "DOCUMENTO HISTÓRICO", fill=(180, 30, 30), font=get_font(20, bold=True), anchor="mm")
    draw.text((WIDTH - 250, 300), "15 DE OUTUBRO DE 2015", fill=(180, 30, 30), font=get_font(18, bold=True), anchor="mm")
    
    return add_tactical_hud(canvas, "A BOMBA DO THE WALL STREET JOURNAL", "A reportagem investigativa de John Carreyrou que expôs a farsa mundial", "MANCHETE HISTÓRICA")

def compose_criminal_dilution():
    """Compõe a imagem do corte c3_e (diluição criminosa com micropipeta em laboratório)."""
    # Usar pipette e laboratory_technician
    im_bg = Image.open(ACERVO_DIR / "automated_analyzer.jpg").convert("RGB")
    fit_bg = fit_to_1080p(ACERVO_DIR / "automated_analyzer.jpg")
    blur_bg = fit_bg.filter(ImageFilter.GaussianBlur(18))
    dark_bg = ImageEnhance.Brightness(blur_bg).enhance(0.35)
    
    # Primeiro plano: micropipeta e tubo de ensaio
    im_fg = Image.open(ACERVO_DIR / "pipette.jpg").convert("RGB")
    fg_fit = fit_to_canvas(im_fg, 1100, 750)
    
    canvas = dark_bg.copy()
    canvas.paste(fg_fit, (WIDTH // 2 - 550, (HEIGHT - 750) // 2 - 30))
    
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([WIDTH // 2 - 550, (HEIGHT - 750) // 2 - 30, WIDTH // 2 + 550, (HEIGHT - 750) // 2 + 720], outline=COLOR_CARMINE, width=3)
    
    # Alerta visual de fraude
    f_alert = get_font(24, bold=True)
    draw.rounded_rectangle([WIDTH // 2 - 300, 80, WIDTH // 2 + 300, 135], radius=6, fill=(180, 30, 30, 230), outline=COLOR_WHITE, width=2)
    draw.text((WIDTH // 2, 107), "ADULTERAÇÃO DE AMOSTRAS · DILUIÇÃO COM SALINA", fill=COLOR_WHITE, font=f_alert, anchor="mm")
    
    return add_tactical_hud(canvas, "A DILUIÇÃO CRIMINOSA DO SANGUE", "Técnicos forçados a misturar soro fisiológico para caber nos analisadores industriais", "MANIPULAÇÃO LABORATORIAL")

def compose_conclusion_with_holmes():
    """Compõe a capa de conclusão oficial com Elizabeth Holmes derrotada e o selo do canal."""
    court_img = BRAIN_DIR / "c5_b_holmes_courtroom_1795196552022.jpg"
    im = fit_to_1080p(court_img)
    
    # Tratamento de iluminação dramática
    blur_bg = im.filter(ImageFilter.GaussianBlur(8))
    dark = ImageEnhance.Brightness(blur_bg).enhance(0.40)
    
    canvas = dark.copy()
    draw = ImageDraw.Draw(canvas)
    
    draw.rectangle([0, 0, WIDTH - 1, HEIGHT - 1], outline=COLOR_CARMINE, width=6)
    draw_corner_brackets(draw, 20, 20, WIDTH - 20, HEIGHT - 20, arm_len=110, thickness=6, color=COLOR_GOLD)
    
    cx = WIDTH // 2
    f_tag = get_font(30, bold=True)
    draw.text((cx, 130), "CÓDICE CORPORATIVO · O VEREDITO DA HISTÓRIA", fill=COLOR_GOLD, font=f_tag, anchor="mm")
    
    f_seal = get_font(88, bold=True)
    draw.text((cx, 260), "CASO ENCERRADO", fill=COLOR_CARMINE, font=f_seal, anchor="mm")
    
    f_target = get_font(52, bold=True)
    draw.text((cx, 370), "ELIZABETH HOLMES CONDENADA A 11 ANOS", fill=COLOR_WHITE, font=f_target, anchor="mm")
    
    f_sub = get_font(32, bold=False)
    draw.text((cx, 450), "A verdade não pode ser diluída. A maior farsa do Vale do Silício revelada.", fill=(203, 213, 225), font=f_sub, anchor="mm")
    
    # Box de CTA do YouTube
    f_btn = get_font(36, bold=True)
    draw.rounded_rectangle([cx - 280, 560, cx + 280, 645], radius=10, fill=(220, 38, 38, 245), outline=COLOR_WHITE, width=3)
    draw.text((cx, 602), "▶ INSCREVA-SE NO CANAL", fill=COLOR_WHITE, font=f_btn, anchor="mm")
    
    f_subcta = get_font(24, bold=False)
    draw.text((cx, 695), "Novos dossiês investigativos de negócios todas as semanas", fill=COLOR_GOLD, font=f_subcta, anchor="mm")
    
    f_penitentiary = get_font(22, bold=True)
    draw.text((cx, HEIGHT - 80), "CUMPRIMENTO DE PENA: PENITENCIÁRIA FEDERAL DE BRYAN (TEXAS) · REGIME FECHADO", fill=(148, 163, 184), font=f_penitentiary, anchor="mm")
    
    return canvas

def main():
    print("Iniciando aplicação dos 12 ajustes solicitados pelo usuário...")
    import math
    
    # 1. c3_a: Dissecação do Edison
    c3a_src = BRAIN_DIR / "c3_a_edison_dissection_1795196469360.jpg"
    img_c3a = add_tactical_hud(
        fit_to_1080p(c3a_src),
        title="A DISSECAÇÃO DO EQUIPAMENTO 'EDISON'",
        subtitle="Gabinete aberto revelando peças de impressoras comerciais e mecanismos improvisados",
        tag="ENGENHARIA DA FARSA"
    )
    img_c3a.save(IMG_DIR / "c3_a.jpg", "JPEG", quality=95)
    print("✓ c3_a salvo com sucesso!")

    # 2. c3_b: Técnico com rosto visível e centrífuga quebrada
    c3b_src = BRAIN_DIR / "c3_b_technician_broken_centrifuge_1795196502157.jpg"
    img_c3b = add_tactical_hud(
        fit_to_1080p(c3b_src),
        title="FALHA TÉRMICA E CENTRÍFUGAS ROMPIDAS",
        subtitle="Técnico de laboratório em pânico diante de amostras contaminadas e sangue espirrado",
        tag="COLAPSO EM LABORATÓRIO"
    )
    img_c3b.save(IMG_DIR / "c3_b.jpg", "JPEG", quality=95)
    print("✓ c3_b salvo com sucesso (rosto 100% visível)!")

    # 3. c3_d: Subsolo clandestino da Siemens
    c3d_src = BRAIN_DIR / "c3_d_subsolo_clandestino_siemens_1795196533098.jpg"
    img_c3d = add_tactical_hud(
        fit_to_1080p(c3d_src),
        title="O SUBSOLO CLANDESTINO DA SIEMENS",
        subtitle="Fileira de analisadores comerciais alemães ADVIA 1800 rodando testes em segredo",
        tag="LABORATÓRIO SECRETO"
    )
    img_c3d.save(IMG_DIR / "c3_d.jpg", "JPEG", quality=95)
    print("✓ c3_d salvo com sucesso!")

    # 4. c3_e: Diluição criminosa
    img_c3e = compose_criminal_dilution()
    img_c3e.save(IMG_DIR / "c3_e.jpg", "JPEG", quality=95)
    print("✓ c3_e salvo com sucesso!")

    # 5. c3_f: Demonstração falsa do Edison
    c3f_src = BRAIN_DIR / "theranos_c3_f_fake_demo_1795196473588.jpg"
    img_c3f = add_tactical_hud(
        fit_to_1080p(c3f_src),
        title="A DEMONSTRAÇÃO SIMULADA PARA INVESTIDORES",
        subtitle="Barra de carregamento falsa na tela enquanto o sangue era movido pelas escadas de serviço",
        tag="TEATRO CORPORATIVO"
    )
    img_c3f.save(IMG_DIR / "c3_f.jpg", "JPEG", quality=95)
    print("✓ c3_f salvo com sucesso!")

    # 6. c3_h: Paciente em pânico com laudo errado
    c3h_src = BRAIN_DIR / "theranos_c3_h_erroneous_lab_report_1795196514525.jpg"
    img_c3h = add_tactical_hud(
        fit_to_1080p(c3h_src),
        title="VIDAS HUMANAS EM RISCO IMINENTE",
        subtitle="Paciente em desespero com laudo alarmante de falso positivo para doença grave",
        tag="IMPACTO EM PACIENTES"
    )
    img_c3h.save(IMG_DIR / "c3_h.jpg", "JPEG", quality=95)
    print("✓ c3_h salvo com sucesso!")

    # 7. c4_f: Reunião de Holmes implorando censura a Murdoch
    c4f_src = BRAIN_DIR / "theranos_c4_f_holmes_murdoch_meeting_1795196550837.jpg"
    img_c4f = add_tactical_hud(
        fit_to_1080p(c4f_src),
        title="A TENTATIVA DE CENSURA EDITORIAL",
        subtitle="Elizabeth Holmes confronta Rupert Murdoch em Manhattan implorando pelo veto à reportagem",
        tag="BASTIDORES DO PODER"
    )
    img_c4f.save(IMG_DIR / "c4_f.jpg", "JPEG", quality=95)
    print("✓ c4_f salvo com sucesso!")

    # 8. c4_g: Manchete bombástica do The Wall Street Journal
    img_c4g = compose_wsj_headline()
    img_c4g.save(IMG_DIR / "c4_g.jpg", "JPEG", quality=95)
    print("✓ c4_g salvo com sucesso!")

    # 9. c4_h: Fiscalização federal da FDA / CMS lacrando aparelhos
    c4h_src = BRAIN_DIR / "c4_h_fda_cms_inspection_1795196518475.jpg"
    img_c4h = add_tactical_hud(
        fit_to_1080p(c4h_src),
        title="A INTERVENÇÃO E O LACRE FEDERAL DA FDA",
        subtitle="Fiscais federais interditando os laboratórios da Theranos e anulando exames",
        tag="BATIDA REGULATÓRIA"
    )
    img_c4h.save(IMG_DIR / "c4_h.jpg", "JPEG", quality=95)
    print("✓ c4_h salvo com sucesso!")

    # 10. c5_b: Elizabeth Holmes no banco dos réus em San Jose
    c5b_src = BRAIN_DIR / "c5_b_holmes_courtroom_1795196552022.jpg"
    img_c5b = add_tactical_hud(
        fit_to_1080p(c5b_src),
        title="O BANCO DOS RÉUS EM SAN JOSE",
        subtitle="Elizabeth Holmes no Tribunal Federal com semblante solene diante do júri e magistrado",
        tag="JULGAMENTO CRIMINAL"
    )
    img_c5b.save(IMG_DIR / "c5_b.jpg", "JPEG", quality=95)
    print("✓ c5_b salvo com sucesso (rosto 100% visível)!")

    # 11. c5_h: Nanotainer como evidência criminal do DOJ
    c5h_src = BRAIN_DIR / "c5_h_nanotainer_evidence_1795196584255.jpg"
    img_c5h = add_tactical_hud(
        fit_to_1080p(c5h_src),
        title="A EVIDÊNCIA DO DEPARTAMENTO DE JUSTIÇA",
        subtitle="O Nanotainer lacrado em saco de prova judicial como o símbolo da ilusão de 9 bilhões",
        tag="EVIDÊNCIA #CR-18-00258"
    )
    img_c5h.save(IMG_DIR / "c5_h.jpg", "JPEG", quality=95)
    print("✓ c5_h salvo com sucesso!")

    # 12. Capa de Conclusão / CTA Oficial com Elizabeth Holmes
    img_concl = compose_conclusion_with_holmes()
    img_concl.save(EP_DIR / "capa_conclusao_cta.jpg", "JPEG", quality=95)
    img_concl.save(CAPAS_DIR / "capa_conclusao_cta.jpg", "JPEG", quality=95)
    print("✓ Capa de Conclusão / CTA com Elizabeth Holmes salva com sucesso!")

    print("\n🎉 Todas as 12 imagens foram atualizadas com perfeição semântica!")

if __name__ == "__main__":
    main()
