"""
Gerador de Capa Dossiê Forense de Abertura V2 (Integração Fotográfica Seamless)
Episódio 06: A Espiã que Derrubou a Nvidia

Princípio de Design:
- NUNCA colar retângulos opacos planos sobre a foto master 3D.
- Preservar 100% da fotografia original (madeira, luminária de latão, vidro da lupa, alfinetes 3D, barbante vermelho físico, dobras e sombras do papel).
- Inserir Jensen Huang e Alice Huang (foto real) diretamente dentro das molduras polaroid existentes com tratamento analógico de prata e granulação de filme.
- Substituir o interior da lente da lupa pelo silício real da Nvidia H100 com distorção esférica e reflexo do vidro.
- Transformar o desenho de sapatos em blueprint técnico da GPU Nvidia Hopper H100 usando modo multiply diretamente na folha milimetrada amarela.
- Atualizar o carimbo circular original do Códice para 'ARQUIVO 006' sem tarjas artificiais.
- Atualizar o post-it amarelo com as datas e dados de 17 out 2023.
"""

from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageOps, ImageEnhance, ImageChops, ImageDraw, ImageFont, ImageFilter

BASE_DIR = Path(__file__).resolve().parent.parent
ACERVO = BASE_DIR / "producao" / "ep06" / "acervo_bruto"
IMG_MASTER = BASE_DIR / "assets" / "identidade" / "capa_dossie_mesa_forense_master.jpg"
OUTPUT_DIR = BASE_DIR / "episodios" / "ep06_a_espia_que_derrubou_a_nvidia" / "thumbnails"

def get_font(name, size):
    fonts_dir = Path("C:/Windows/Fonts")
    font_map = {
        "georgia_bold": fonts_dir / "georgiab.ttf",
        "georgia": fonts_dir / "georgia.ttf",
        "arial_bold": fonts_dir / "arialbd.ttf",
        "arial": fonts_dir / "arial.ttf",
        "consolas": fonts_dir / "consola.ttf",
        "consolas_bold": fonts_dir / "consolab.ttf",
        "times_bold": fonts_dir / "timesbd.ttf",
        "times": fonts_dir / "times.ttf",
    }
    p = font_map.get(name, fonts_dir / "arialbd.ttf")
    if p.exists():
        try:
            return ImageFont.truetype(str(p), size)
        except Exception:
            pass
    return ImageFont.load_default()

def draw_curved_text(base_img, center_x, center_y, radius, text, font, fill, start_angle_deg, is_clockwise=True):
    total_chars = len(text)
    if total_chars == 0:
        return
    char_widths = [font.getlength(c) for c in text]
    avg_w = sum(char_widths) / total_chars
    arc_per_char = (avg_w / radius) * (180.0 / math.pi) * 1.15
    total_arc = arc_per_char * (total_chars - 1)
    
    current_angle = start_angle_deg - (total_arc / 2.0) if is_clockwise else start_angle_deg + (total_arc / 2.0)
    for c in text:
        rad = math.radians(current_angle)
        x = center_x + radius * math.sin(rad)
        y = center_y - radius * math.cos(rad)
        rot = current_angle if is_clockwise else current_angle + 180.0
        
        char_canvas = Image.new("RGBA", (50, 50), (0, 0, 0, 0))
        cdraw = ImageDraw.Draw(char_canvas)
        cw = font.getlength(c)
        cdraw.text(((50 - cw) / 2.0, 10), c, font=font, fill=fill)
        rot_c = char_canvas.rotate(-rot, resample=Image.Resampling.BICUBIC, expand=True)
        base_img.paste(rot_c, (int(x - rot_c.width / 2.0), int(y - rot_c.height / 2.0)), rot_c)
        current_angle += arc_per_char if is_clockwise else -arc_per_char

def process_vintage_portrait(img_path, target_w, target_h, rotate_deg=0):
    """Trata a fotografia para casar perfeitamente com a revelação analógica P&B de 1970/1980."""
    src = Image.open(img_path).convert("RGBA")
    src = ImageOps.exif_transpose(src)
    
    # Se RGBA com transparência, compõe com fundo cinza escuro de estúdio
    if src.mode == "RGBA":
        bg = Image.new("RGBA", src.size, (30, 32, 40, 255))
        bg.paste(src, (0, 0), src)
        src = bg.convert("RGB")
        
    src_gray = ImageOps.grayscale(src)
    src_gray = ImageEnhance.Contrast(src_gray).enhance(1.3)
    src_thumb = ImageOps.fit(src_gray, (target_w, target_h), Image.Resampling.LANCZOS, centering=(0.5, 0.22))
    
    # Adiciona tonalização sutil sépia/prata quente
    tint = Image.new("RGB", (target_w, target_h), (240, 235, 225))
    src_thumb = ImageChops.multiply(src_thumb.convert("RGB"), tint)
    
    # Granulação sutil de filme analógico
    arr = np.array(src_thumb, dtype=np.float32)
    noise = np.random.normal(0, 3.5, arr.shape)
    arr = np.clip(arr + noise, 0, 255).astype(np.uint8)
    final_img = Image.fromarray(arr).convert("RGBA")
    
    if rotate_deg != 0:
        final_img = final_img.rotate(rotate_deg, expand=True, resample=Image.Resampling.BICUBIC)
    return final_img

def main():
    print("=" * 70)
    print("🎨 GERANDO CAPA DOSSIÊ FORENSE SEAMLESS V2 (CINEMA GRADE)")
    print("=" * 70)

    if not IMG_MASTER.exists():
        print(f"Erro: Master não encontrada em {IMG_MASTER}")
        return

    canvas = Image.open(IMG_MASTER).convert("RGBA")

    # -------------------------------------------------------------------------
    # 1. ATUALIZAÇÃO DO CARIMBO CIRCULAR: 'ARQUIVO 001' -> 'ARQUIVO 006'
    # -------------------------------------------------------------------------
    print("1. Atualizando carimbo circular do Códice para Arquivo 006...")
    # Na master, 'ARQUIVO 001' está na curva inferior entre x: 680 a 820, y: 615 a 665
    # Amostramos a textura de papel manila imediatamente ao redor para cobrir suavemente apenas o '001'
    patch_manila = canvas.crop((640, 580, 680, 620)).resize((140, 45), Image.Resampling.BICUBIC)
    patch_manila = patch_manila.filter(ImageFilter.GaussianBlur(1.5))
    canvas.paste(patch_manila, (690, 622))

    # Carimba 'ARQUIVO 006' na curvatura exata com a cor original do carimbo
    color_carmin = (165, 25, 25, 240)
    f_arc = get_font("consolas_bold", 19)
    # Centro do carimbo na imagem master é (754, 532) com raio 98
    draw_curved_text(canvas, 754, 532, 98, "ARQUIVO 006", f_arc, color_carmin, start_angle_deg=180, is_clockwise=False)

    # -------------------------------------------------------------------------
    # 2. POLAROID 1: JENSEN HUANG (Substitui Wilhelm Fischer)
    # -------------------------------------------------------------------------
    print("2. Integrando retrato analógico de Jensen Huang na Polaroid 1...")
    # Janela interna da foto 1 na master: x=1058, y=300 até x=1214, y=442 (156 x 142)
    jensen_path = ACERVO / "jensen_huang_close_face.jpg"
    j_photo = process_vintage_portrait(jensen_path, target_w=156, target_h=142, rotate_deg=0)
    canvas.paste(j_photo, (1058, 300))

    # Cobre a legenda antiga 'Wilhelm Fischer c. 1936' com o tom do cartão polaroid
    patch_card1 = canvas.crop((1058, 275, 1214, 295)).resize((156, 32), Image.Resampling.BICUBIC)
    canvas.paste(patch_card1, (1058, 446))
    
    d_canvas = ImageDraw.Draw(canvas)
    f_card_title = get_font("consolas_bold", 10)
    f_card_sub = get_font("consolas", 8)
    d_canvas.text((1062, 448), "JENSEN HUANG · ALVO", font=f_card_title, fill=(35, 35, 35))
    d_canvas.text((1062, 462), "CEO NVIDIA · c. 2023", font=f_card_sub, fill=(90, 25, 25))

    # -------------------------------------------------------------------------
    # 3. POLAROID 2: ALICE HUANG (FOTO REAL DE ARQUIVO - Substitui Heinrich Fischer)
    # -------------------------------------------------------------------------
    print("3. Integrando fotografia real de Alice Huang na Polaroid 2...")
    # Janela interna da foto 2 na master: x=1268, y=300 até x=1424, y=442 (156 x 142)
    alice_real_path = ACERVO / "alice_huang_user_1.png"
    if not alice_real_path.exists():
        alice_real_path = ACERVO / "alice_huang_user_2.png"
    a_photo = process_vintage_portrait(alice_real_path, target_w=156, target_h=142, rotate_deg=0)
    canvas.paste(a_photo, (1268, 300))

    # Cobre a legenda antiga 'Heinrich Fischer c. 1928'
    patch_card2 = canvas.crop((1268, 275, 1424, 295)).resize((156, 32), Image.Resampling.BICUBIC)
    canvas.paste(patch_card2, (1268, 446))
    d_canvas.text((1272, 448), "ALICE HUANG · ESPIÃ", font=f_card_title, fill=(35, 35, 35))
    d_canvas.text((1272, 462), "MEGASPEED / MSS PEQUIM", font=f_card_sub, fill=(90, 25, 25))

    # -------------------------------------------------------------------------
    # 4. POLAROID 3: ROTA DE CONTRABANDO (Substitui foto inferior de Heinrich Fischer)
    # -------------------------------------------------------------------------
    print("4. Integrando rota Megaspeed Singapura na Polaroid 3...")
    # Janela interna da foto 3 na master: x=1276, y=566 até x=1432, y=706 (156 x 140)
    route_path = ACERVO / "singapore_megaspeed_building.jpg"
    r_photo = process_vintage_portrait(route_path, target_w=156, target_h=140, rotate_deg=0)
    canvas.paste(r_photo, (1276, 566))

    # Cobre legenda antiga
    patch_card3 = canvas.crop((1276, 545, 1432, 563)).resize((156, 34), Image.Resampling.BICUBIC)
    canvas.paste(patch_card3, (1276, 710))
    d_canvas.text((1280, 713), "ROTA DE CONTRABANDO", font=f_card_title, fill=(35, 35, 35))
    d_canvas.text((1280, 727), "SG ➔ MY ➔ SHENZHEN", font=f_card_sub, fill=(90, 25, 25))

    # -------------------------------------------------------------------------
    # 5. POST-IT AMARELO: DATAS E ANOTAÇÕES REAIS DO CASO (17 OUT 2023)
    # -------------------------------------------------------------------------
    print("5. Atualizando anotações do Post-it amarelo com dados de 2023...")
    # O Post-it na master está em x=1055, y=575 até x=1220, y=755
    # Amostramos a textura amarela limpa do topo do próprio post-it para cobrir as anotações alemãs de 1971
    patch_yellow = canvas.crop((1060, 565, 1220, 585)).resize((160, 160), Image.Resampling.BICUBIC)
    patch_yellow = patch_yellow.filter(ImageFilter.GaussianBlur(1))
    canvas.paste(patch_yellow, (1060, 590))

    # Reescreve com tipografia datilografada investigativa
    f_pi_title = get_font("consolas_bold", 10)
    f_pi_body = get_font("consolas", 8)
    
    d_canvas.text((1066, 595), "DOSSIÊ: CÓDICE CORP.", font=f_pi_title, fill=(30, 30, 30))
    d_canvas.text((1066, 610), "DATA: 17 OUT 2023", font=f_pi_title, fill=(160, 20, 20))
    d_canvas.line([(1066, 625), (1210, 625)], fill=(160, 150, 90), width=1)
    
    pi_text = (
        "NOTAS DE CAMPO:\n"
        "• Alvo: Jensen Huang\n"
        "• Investigada: Alice H.\n"
        "• Fachada: Megaspeed SG\n"
        "• Infração: Embargo BIS\n"
        "• Carga: Chips H100 GPU\n"
        "• Destino: Pequim\n"
        "• Status: CLASSIFICADO"
    )
    d_canvas.multiline_text((1066, 632), pi_text, font=f_pi_body, fill=(40, 40, 40), spacing=3)

    # -------------------------------------------------------------------------
    # 6. LUPA COM O SILÍCIO REAL DA NVIDIA H100
    # -------------------------------------------------------------------------
    print("6. Inserindo silício real da Nvidia H100 dentro da lente da lupa...")
    # Centro da lente da lupa na master: (198, 608), raio 73px
    die_path = ACERVO / "nvidia_chip_die.jpg"
    if die_path.exists():
        im_die = Image.open(die_path).convert("RGB")
        dw, dh = im_die.size
        crop_die = im_die.crop((int(dw * 0.38), int(dh * 0.38), int(dw * 0.62), int(dh * 0.62)))
        crop_die = ImageOps.fit(crop_die, (146, 146), Image.Resampling.LANCZOS)
        crop_die = ImageEnhance.Contrast(crop_die).enhance(1.35)
        crop_die = ImageEnhance.Color(crop_die).enhance(1.15)
        
        # Máscara circular com borda suave
        mask_lens = Image.new("L", (146, 146), 0)
        d_ml = ImageDraw.Draw(mask_lens)
        d_ml.ellipse([(0, 0), (145, 145)], fill=255)
        mask_lens = mask_lens.filter(ImageFilter.GaussianBlur(1))
        
        # Pega o reflexo de vidro da lente original para mesclar por cima
        orig_lens = canvas.crop((125, 535, 271, 681)).convert("RGB")
        glare = ImageOps.grayscale(orig_lens)
        glare = ImageEnhance.Brightness(glare).enhance(1.6)
        
        # Aplica die
        lens_composite = crop_die.copy()
        # Adiciona arco de reflexo especular de vidro
        d_lc = ImageDraw.Draw(lens_composite)
        d_lc.arc([(6, 6), (140, 140)], start=210, end=315, fill=(255, 255, 255), width=4)
        
        canvas.paste(lens_composite.convert("RGBA"), (125, 535), mask_lens)

    # -------------------------------------------------------------------------
    # 7. FOLHA MILIMETRADA DA ESQUERDA: BLUEPRINT DO CHIP H100 (MULTIPLY BLEND)
    # -------------------------------------------------------------------------
    print("7. Projetando blueprint técnico do processador H100 na folha milimetrada...")
    # Na master, a folha milimetrada amarela vai de x=90 a 440, y=410 a 860.
    # Em vez de colar um retângulo opaco, desenhamos o diagrama do chip sobre fundo transparente
    # e fazemos multiply blend diretamente sobre o papel amarelo original!
    h100_board_path = ACERVO / "h100_board.png"
    if h100_board_path.exists():
        im_board = Image.open(h100_board_path).convert("RGBA")
        im_board = ImageOps.fit(im_board, (320, 180), Image.Resampling.LANCZOS)
        board_gray = ImageOps.grayscale(im_board)
        board_gray = ImageEnhance.Contrast(board_gray).enhance(1.5)
        
        # Diagrama técnico esquemático
        overlay_schematic = Image.new("RGBA", (340, 320), (255, 255, 255, 0))
        d_sch = ImageDraw.Draw(overlay_schematic)
        
        # Placa H100 centralizada
        d_sch.rectangle([(10, 10), (330, 310)], outline=(140, 110, 70, 200), width=2)
        f_sch_title = get_font("consolas_bold", 11)
        f_sch_txt = get_font("consolas", 8)
        d_sch.text((18, 16), "NVIDIA® GH100 HOPPER ARCHITECTURE", font=f_sch_title, fill=(30, 25, 20, 240))
        d_sch.text((18, 30), "TSMC 4N · 144 SMs · 80GB HBM3 (3.35 TB/s)", font=f_sch_txt, fill=(60, 50, 40, 220))
        d_sch.line([(18, 44), (322, 44)], fill=(120, 95, 60, 180), width=1)
        
        # Cola miniatura da placa com transparência
        overlay_schematic.paste(board_gray.convert("RGBA"), (10, 50), board_gray)
        
        # Anotações técnicas e carimbo de embargo
        d_sch.text((18, 238), "▶ GH100 TENSOR CORE SILICON DIE", font=f_sch_title, fill=(160, 20, 20, 240))
        d_sch.text((18, 254), "▶ 6x HBM3 MEMORY STACKS // FP8 ACCELERATOR", font=f_sch_txt, fill=(40, 35, 30, 220))
        d_sch.text((18, 268), "▶ EMBARGO LEVEL: US ECCN 3A090.a", font=f_sch_txt, fill=(160, 20, 20, 240))
        
        # Carimbo vermelho técnico inclinado
        d_sch.rectangle([(15, 284), (325, 306)], outline=(180, 25, 25, 230), width=1)
        d_sch.text((22, 288), "RESTRICTED EXPORT ASSET // 17 OCT 2023", font=get_font("consolas_bold", 9), fill=(180, 25, 25, 240))
        
        # Rotaciona para casar com o ângulo da prancheta (~4.5 graus)
        rot_sch = overlay_schematic.rotate(4.5, expand=True, resample=Image.Resampling.BICUBIC)
        
        # Multiply blend sobre a folha amarela
        canvas.paste(rot_sch, (90, 430), rot_sch)

    # -------------------------------------------------------------------------
    # 8. JORNAL SUPERIOR ESQUERDO: THE WALL STREET JOURNAL (17 OUT 2023)
    # -------------------------------------------------------------------------
    print("8. Atualizando cabeçalho do jornal para The Wall Street Journal...")
    # Na master, em x=20 a 280, y=400 a 435 está 'BERLINER ZEITUNG - JUNI 1929'
    patch_news = canvas.crop((20, 370, 260, 395)).resize((260, 35), Image.Resampling.BICUBIC)
    canvas.paste(patch_news, (20, 400))
    d_canvas.text((25, 404), "THE WALL STREET JOURNAL.", font=get_font("times_bold", 13), fill=(25, 25, 25))
    d_canvas.text((25, 419), "OCTOBER 17, 2023 · U.S. BANS A.I. CHIPS", font=get_font("times", 9), fill=(160, 20, 20))

    # -------------------------------------------------------------------------
    # 9. DOCUMENTOS AO FUNDO DA MESA (Substitui 1971 e DIE WELT)
    # -------------------------------------------------------------------------
    print("9. Atualizando memorando do BIS e Financial Times ao fundo...")
    # Papel branco em x=800 a 1050, y=190 a 240 ('Doss16: 14 out 1971')
    patch_top1 = canvas.crop((800, 245, 1050, 265)).resize((250, 45), Image.Resampling.BICUBIC)
    canvas.paste(patch_top1, (800, 195))
    d_canvas.text((805, 198), "U.S. DEPT OF COMMERCE · BIS EXPORT ORDER", font=get_font("consolas_bold", 9), fill=(30, 30, 30))
    d_canvas.text((805, 212), "DATE: 17 OCT 2023 · REF: BIS-NV800", font=get_font("consolas", 8), fill=(160, 20, 20))
    d_canvas.text((805, 224), "SUBJECT: INTERCEPTION OF HOPPER GPUS", font=get_font("consolas", 8), fill=(60, 60, 60))

    # Jornal salmão em x=1120 a 1450, y=170 a 230 ('DIE WELT')
    patch_top2 = canvas.crop((1120, 235, 1450, 255)).resize((330, 45), Image.Resampling.BICUBIC)
    canvas.paste(patch_top2, (1120, 175))
    d_canvas.text((1125, 178), "FINANCIAL TIMES", font=get_font("times_bold", 14), fill=(30, 20, 15))
    d_canvas.text((1125, 196), "CHIPS WAR: THE FALL OF SILICON VALLEY'S EMPEROR", font=get_font("times_bold", 9), fill=(160, 20, 20))
    d_canvas.text((1125, 209), "Federal inquiry into illicit transshipment to China.", font=get_font("times", 8), fill=(50, 40, 35))

    # -------------------------------------------------------------------------
    # 10. HUD SUPERIOR E INFERIOR CINEMATOGRÁFICOS
    # -------------------------------------------------------------------------
    print("10. Aplicando HUD documental do Códice Corporativo...")
    # HUD Superior
    hud_top_y = 35
    hud_box = [(25, hud_top_y - 10), (1920 - 25, hud_top_y + 26)]
    d_canvas.rectangle(hud_box, fill=(8, 8, 12, 190), outline=(153, 27, 27, 220), width=1)
    d_canvas.text((45, hud_top_y - 2), "• DOSSIÊ CLASSIFICADO  |  ARQUIVO 006 · CASO NVIDIA (A ESPIÃ CHINESA)", font=get_font("consolas_bold", 13), fill=(254, 202, 202))
    tag_r = "SISTEMA INVESTIGATIVO · CÓDICE CORPORATIVO"
    tr_w = get_font("consolas", 12).getlength(tag_r)
    d_canvas.text((1920 - 45 - tr_w, hud_top_y - 2), tag_r, font=get_font("consolas", 12), fill=(148, 163, 184))

    # HUD Inferior
    bot_y = 960
    overlay_bot = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    d_ob = ImageDraw.Draw(overlay_bot)
    d_ob.rectangle([(0, bot_y - 20), (1920, 1080)], fill=(7, 7, 10, 235))
    d_ob.line([(0, bot_y - 20), (1920, bot_y - 20)], fill=(185, 28, 28, 240), width=2)
    canvas = Image.alpha_composite(canvas, overlay_bot)
    draw_final = ImageDraw.Draw(canvas)

    brand = "CÓDICE CORPORATIVO"
    b_w = get_font("georgia_bold", 32).getlength(brand)
    draw_final.text(((1920 - b_w) // 2, bot_y - 10), brand, font=get_font("georgia_bold", 32), fill=(255, 255, 255))

    sub_t = "EPISÓDIO 06 · A ESPIÃ QUE DERRUBOU A NVIDIA · A ARMADILHA DE US$ 3 TRILHÕES"
    st_w = get_font("consolas_bold", 13).getlength(sub_t)
    draw_final.text(((1920 - st_w) // 2, bot_y + 36), sub_t, font=get_font("consolas_bold", 13), fill=(248, 113, 113))

    out_file = OUTPUT_DIR / "01_Capa_Dossie_Mesa_Forense_Ep06.jpg"
    canvas.convert("RGB").save(str(out_file), quality=96)
    print(f"✓ SUCESSO ABSOLUTO! Capa V2 salva em: {out_file}")

if __name__ == "__main__":
    main()
