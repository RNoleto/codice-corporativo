"""
Gerador Completo Definitivo de Capas Fotorealistas · Episódio 10 (A Dinastia Gucci · Códice Corporativo):
- Utiliza as 8 mesas de investigação fotorrealistas geradas por IA (bolsa Bamboo, mocassim Horsebit, lenço floral,
  terno, sobretudo, fitas cassete, gravador, algemas, cápsulas .32, diário Cartier, pérolas, contratos e mapas)
  combinadas com as fotos reais dos personagens em Polaroids, perspectiva real e acabamento editorial 1920x1080.
"""

import math
import shutil
import textwrap
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

STUDIO_ROOT = Path(__file__).resolve().parent.parent.parent
CODICE_DIR = STUDIO_ROOT / "codice-corporativo"
EP10_DIR = CODICE_DIR / "episodios" / "ep10_a_dinastia_gucci"
IMGS_DIR = EP10_DIR / "imagens"
CAPAS_DIR = EP10_DIR / "capas"
AI_DESKS_DIR = CAPAS_DIR / "_ai_desks"
THUMBS_DIR = EP10_DIR / "thumbnails"
PROD_CAPAS_DIR = CODICE_DIR / "producao" / "ep10" / "capas"

ARTIFACT_DIR = Path(r"C:\Users\95661913249\.gemini\antigravity-cli\brain\a96f7912-b15f-44aa-bf5e-921c271b12e5")

AI_SOURCES = {
    "master": ARTIFACT_DIR / "mesa_gucci_master_bg_v2_1795721000525.jpg",
    "thumb_a": ARTIFACT_DIR / "thumb_a_desk_bg_1795720978579.jpg",
    "thumb_c": ARTIFACT_DIR / "thumb_c_desk_bg_1795720979958.jpg",
    "ato1": ARTIFACT_DIR / "desk_ato1_1795720981268.jpg",
    "ato2": ARTIFACT_DIR / "desk_ato2_v2_1795721018906.jpg",
    "ato3": ARTIFACT_DIR / "desk_ato3_v2_1795721008146.jpg",
    "ato4": ARTIFACT_DIR / "desk_ato4_1795720985634.jpg",
    "ato5": ARTIFACT_DIR / "desk_ato5_1795721012628.jpg",
}

for d in [CAPAS_DIR, AI_DESKS_DIR, THUMBS_DIR, PROD_CAPAS_DIR]:
    d.mkdir(parents=True, exist_ok=True)

import sys  # noqa: E402
sys.path.insert(0, str(CODICE_DIR))
from tools.gerar_nova_mesa_investigativa_ep06 import (  # noqa: E402
    add_drop_shadow,
    create_polaroid_evidence,
    draw_curved_text,
    get_font,
    make_3d_pushpin,
)

W, H = 1920, 1080


def sync_ai_desks() -> dict[str, Path]:
    local_map = {}
    for key, src in AI_SOURCES.items():
        dst = AI_DESKS_DIR / f"desk_{key}.jpg"
        if src.exists() and not dst.exists():
            shutil.copy2(src, dst)
        assert dst.exists(), f"Mesa IA ausente: {dst}"
        local_map[key] = dst
    return local_map


def load_bg_1080p(path: Path) -> Image.Image:
    im = Image.open(path).convert("RGB")
    if im.size != (W, H):
        im = im.resize((W, H), Image.Resampling.LANCZOS)
    return im.convert("RGBA")


def find_perspective_coeffs(dst_pts: list[tuple[float, float]], src_pts: list[tuple[float, float]]) -> list[float]:
    """Calcula coeficientes de homografia PIL (mapeia dst_pts -> src_pts)."""
    matrix = []
    for p_dst, p_src in zip(dst_pts, src_pts):
        x, y = p_dst
        X, Y = p_src
        matrix.append([x, y, 1, 0, 0, 0, -X * x, -X * y])
        matrix.append([0, 0, 0, x, y, 1, -Y * x, -Y * y])
    A = np.array(matrix, dtype=np.float64)
    B = np.array([coord for pt in src_pts for coord in pt], dtype=np.float64)
    res = np.linalg.solve(A, B)
    return res.tolist()


def warp_photo_into_quad(base_rgba: Image.Image, photo_path: Path, quad_pts: list[tuple[int, int]], warm: bool = True) -> Image.Image:
    """Encaixa retrato P&B vintage com sombra suave exatamente dentro de um quadrilátero da mesa."""
    src = Image.open(photo_path).convert("RGB")
    src = ImageOps.exif_transpose(src)
    pw, ph = 360, 320
    fit = ImageOps.fit(src, (pw, ph), Image.Resampling.LANCZOS, centering=(0.5, 0.22))
    gray = ImageOps.grayscale(fit)
    gray = ImageEnhance.Contrast(gray).enhance(1.25)
    rgb = ImageChops.multiply(gray.convert("RGB"), Image.new("RGB", (pw, ph), (242, 234, 218) if warm else (238, 240, 244)))

    # Vinheta de foto revelada antiga
    rgba = rgb.convert("RGBA")
    src_pts = [(0, 0), (pw, 0), (pw, ph), (0, ph)]
    coeffs = find_perspective_coeffs(quad_pts, src_pts)
    warped = rgba.transform((W, H), Image.Transform.PERSPECTIVE, coeffs, resample=Image.Resampling.BICUBIC)

    # Máscara poligonal limpa com feather sutil nas bordas internas
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).polygon(quad_pts, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(0.8))

    out = base_rgba.copy()
    out.paste(warped, (0, 0), mask)
    return out


def create_manila_stamp(size: int = 230) -> Image.Image:
    stamp = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(stamp)
    cx = cy = size // 2
    r_out = size // 2 - 8
    r_in = r_out - 14
    c_red = (165, 22, 22, 215)
    d.ellipse([(cx - r_out, cy - r_out), (cx + r_out, cy + r_out)], outline=c_red, width=4)
    d.ellipse([(cx - r_in, cy - r_in), (cx + r_in, cy + r_in)], outline=c_red, width=2)
    draw_curved_text(stamp, cx, cy, r_in - 18, "• CÓDICE CORPORATIVO •", get_font("georgia_bold", 11), c_red, 0, True)
    by = cy - 16
    d.line([(cx - r_in + 10, by), (cx + r_in - 10, by)], fill=c_red, width=2)
    d.line([(cx - r_in + 10, by + 32), (cx + r_in - 10, by + 32)], fill=c_red, width=2)
    f_mid = get_font("georgia_bold", 18)
    mt = "CONFIDENCIAL"
    d.text((cx - f_mid.getlength(mt) // 2, by + 6), mt, font=f_mid, fill=c_red)
    draw_curved_text(stamp, cx, cy, r_in - 18, "ARQUIVO 010 · GUCCI", get_font("consolas_bold", 11), c_red, 180, False)
    return stamp.rotate(14, expand=True, resample=Image.Resampling.BICUBIC)


def draw_3d_text(draw: ImageDraw.ImageDraw, pos: tuple[int, int], text: str, font, fill, depth: int = 6):
    x, y = pos
    for dx in range(-depth, depth + 1):
        for dy in range(2, depth + 3):
            draw.text((x + dx, y + dy), text, font=font, fill=(0, 0, 0, 255))
    draw.text((x, y), text, font=font, fill=fill)


def create_maurizio_portrait(out_path: Path) -> Path:
    im = Image.open(IMGS_DIR / "c4_a.jpg").convert("RGB")
    iw, ih = im.size
    crop = im.crop((int(iw * 0.14), int(ih * 0.08), int(iw * 0.48), int(ih * 0.48)))
    crop.save(out_path, "JPEG", quality=95)
    return out_path


def create_patrizia_portrait(out_path: Path) -> Path:
    im = Image.open(IMGS_DIR / "c5_d.jpg").convert("RGB")
    iw, ih = im.size
    crop = im.crop((int(iw * 0.16), int(ih * 0.05), int(iw * 0.86), int(ih * 0.72)))
    crop.save(out_path, "JPEG", quality=95)
    return out_path


# =========================================================================
# 1. MESA PRINCIPAL EP 10 (CAPA OFICIAL / HERO / THUMBNAIL OPÇÃO B)
# =========================================================================
def build_master_desk_cover(desk_path: Path, maurizio_p: Path, patrizia_p: Path) -> Image.Image:
    base = load_bg_1080p(desk_path)

    # Preenche exatamente os 4 quadros Polaroid da imagem fotorrealista com retratos reais
    quads = [
        (IMGS_DIR / "c1_e.jpg", [(684, 581), (863, 558), (884, 685), (701, 708)]),   # Guccio (Esquerda)
        (IMGS_DIR / "c2_a.jpg", [(1045, 488), (1213, 509), (1195, 623), (1023, 601)]),  # Aldo (Topo)
        (maurizio_p, [(919, 743), (1106, 749), (1103, 885), (913, 877)]),               # Maurizio (Base)
        (patrizia_p, [(1258, 677), (1440, 708), (1414, 841), (1228, 809)]),             # Patrizia (Direita)
    ]
    for photo_p, qpts in quads:
        base = warp_photo_into_quad(base, photo_p, qpts)

    # Reaplica pequenos alfinetes vermelhos por cima das junções caso o warp tenha coberto a borda do pino
    pin = make_3d_pushpin(22)
    for px, py in [(773, 568), (1131, 488), (1018, 738), (1355, 688)]:
        base.paste(pin, (px - 11, py - 11), pin)

    # Carimbo autêntico CONFIDENCIAL · ARQUIVO 010 sobre a pasta manila em multiply realista
    st = create_manila_stamp(220)
    st_layer = Image.new("RGBA", (W, H), (255, 255, 255, 0))
    st_layer.paste(st, (525, 195), st)
    # Composita com blend suave preservando a textura do papel manila
    st_rgb = st.convert("RGB")
    bg_patch = base.crop((525, 195, 525 + st.width, 195 + st.height)).convert("RGB")
    blended_patch = Image.blend(bg_patch, ImageChops.multiply(bg_patch, st_rgb), 0.78).convert("RGBA")
    blended_patch.putalpha(st.split()[-1])
    base.paste(blended_patch, (525, 195), blended_patch)

    # HUD sutil superior & inferior (sem esconder a bolsa Bamboo, lenço ou polaroids)
    ui = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    du = ImageDraw.Draw(ui)
    for y in range(0, 84):
        du.line([(0, y), (W, y)], fill=(8, 10, 14, int(220 * (1 - y / 95))))
    for y in range(H - 108, H):
        du.line([(0, y), (W, y)], fill=(8, 10, 14, int(242 * ((y - (H - 108)) / 108))))

    du.line([(48, 68), (W - 48, 68)], fill=(225, 29, 72, 200), width=2)
    du.rounded_rectangle([(54, 18), (255, 52)], radius=4, fill=(185, 28, 28, 235), outline=(250, 204, 21, 220), width=1)
    du.text((154, 35), "● ARQUIVO 010 · GUCCI", font=get_font("consolas_bold", 13), fill=(255, 255, 255), anchor="mm")
    du.text((274, 35), "DOSSIÊ INVESTIGATIVO // LUXO, PARANOIA E SANGUE", font=get_font("consolas_bold", 16), fill=(250, 204, 21), anchor="lm")
    du.text((W - 54, 35), "CÓDICE CORPORATIVO", font=get_font("consolas_bold", 16), fill=(203, 213, 225), anchor="rm")

    du.line([(48, H - 96), (W - 48, H - 96)], fill=(250, 204, 21, 210), width=2)
    du.text((W // 2, H - 58), "A DINASTIA GUCCI", font=get_font("georgia_bold", 42), fill=(248, 250, 252), anchor="mm")
    du.text((W // 2, H - 20), "EPISÓDIO 10 · QUATRO TIROS NA VIA PALESTRO (1897–1998)", font=get_font("consolas_bold", 16), fill=(250, 204, 21), anchor="mm")

    out = Image.alpha_composite(base, ui).convert("RGB")
    return out


# =========================================================================
# 2. 3 THUMBNAILS A / B / C BASEADAS NAS MESAS DE INVESTIGAÇÃO
# =========================================================================
def build_thumbnails_ep10(desk_paths: dict[str, Path], master_img: Image.Image, maurizio_p: Path, patrizia_p: Path):
    print("=== 2. COMPONDO 3 THUMBNAILS A/B/C EM MESAS DE INVESTIGAÇÃO ===")
    saved = []

    # OPÇÃO A (RECOMENDADA): Mesa dividida (terno/documentos vs bolsa/pérolas/lenço/cápsulas) + Polaroids Reais Maurizio vs Patrizia
    th_a = load_bg_1080p(desk_paths["thumb_a"])
    p_m = create_polaroid_evidence(maurizio_p, 265, 290, "MAURIZIO GUCCI", "ÚLTIMO HERDEIRO · US$ 10 BI")
    p_p = create_polaroid_evidence(patrizia_p, 265, 290, "PATRIZIA REGGIANI", 'A "VIÚVA NEGRA" · 29 ANOS')
    rot_m = p_m.rotate(-5, expand=True, resample=Image.Resampling.BICUBIC)
    rot_p = p_p.rotate(5, expand=True, resample=Image.Resampling.BICUBIC)
    sh_m, _ = add_drop_shadow(rot_m, (14, 18), 18, 190)
    sh_p, _ = add_drop_shadow(rot_p, (14, 18), 18, 190)
    th_a.paste(sh_m, (80, 48), sh_m)
    th_a.paste(sh_p, (W - 80 - sh_p.width, 48), sh_p)

    # Fio vermelho conectando as duas polaroids reais ao pino da mesa
    pm_pin = (80 + sh_m.width // 2, 72)
    pp_pin = (W - 80 - sh_p.width // 2, 72)
    lo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dlo = ImageDraw.Draw(lo)
    dlo.line([pm_pin, pp_pin], fill=(220, 28, 38, 225), width=4)
    dlo.line([pm_pin, (815, 465)], fill=(220, 28, 38, 200), width=3)
    dlo.line([pp_pin, (1560, 610)], fill=(220, 28, 38, 200), width=3)
    th_a = Image.alpha_composite(th_a, lo)

    pin_big = make_3d_pushpin(28)
    for pt in [pm_pin, pp_pin]:
        th_a.paste(pin_big, (pt[0] - 14, pt[1] - 14), pin_big)

    # Scrim escuro suave só no terço inferior para leitura absurda
    scrim = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ds = ImageDraw.Draw(scrim)
    for y in range(620, H):
        ds.line([(0, y), (W, y)], fill=(6, 8, 12, int(238 * ((y - 620) / (H - 620)) ** 0.85)))
    th_a = Image.alpha_composite(th_a, scrim)

    da = ImageDraw.Draw(th_a)
    da.rounded_rectangle([(W // 2 - 140, 28), (W // 2 + 140, 72)], radius=6, fill=(215, 25, 38, 240), outline=(255, 234, 0, 245), width=2)
    da.text((W // 2, 50), "HISTÓRIA REAL", font=get_font("arial_black", 22), fill=(255, 255, 255), anchor="mm")

    f_big = get_font("arial_black", 82)
    pa, pvs, pb = "O HERDEIRO ", "VS ", "A VIÚVA NEGRA"
    wa, wvs, wb = f_big.getlength(pa), f_big.getlength(pvs), f_big.getlength(pb)
    sx = int((W - (wa + wvs + wb)) // 2)
    draw_3d_text(da, (sx, 770), pa, f_big, (255, 255, 255), depth=7)
    draw_3d_text(da, (int(sx + wa), 770), pvs, f_big, (255, 234, 0), depth=7)
    draw_3d_text(da, (int(sx + wa + wvs), 770), pb, f_big, (239, 68, 68), depth=7)

    f_sub = get_font("arial_black", 50)
    sub_t = "4 TIROS PELO IMPÉRIO DE US$ 10 BILHÕES"
    sx2 = int((W - f_sub.getlength(sub_t)) // 2)
    draw_3d_text(da, (sx2, 900), sub_t, f_sub, (248, 250, 252), depth=6)

    out_a = THUMBS_DIR / "02_Thumbnail_OpcaoA_Confronto_Ep10.jpg"
    th_a.convert("RGB").save(out_a, "JPEG", quality=96)
    shutil.copy2(out_a, THUMBS_DIR / "thumbnail_ep10_youtube.jpg")
    saved.append(out_a)

    # OPÇÃO B: Mesa Forense Completa EP 10 (bolsa Bamboo, lenço, mocassim, gravador, polaroids)
    out_b = THUMBS_DIR / "01_Thumbnail_OpcaoB_Dossie_Ep10.jpg"
    master_img.save(out_b, "JPEG", quality=96)
    saved.append(out_b)

    # OPÇÃO C: Diário Cartier aberto + Fita Cassete + Cápsulas .32 + Lupa + Polaroid Real
    th_c = load_bg_1080p(desk_paths["thumb_c"])
    # Escreve "PARADEISOS" na página aberta do diário (perspectiva natural em multiply)
    txt_can = Image.new("RGBA", (320, 90), (255, 255, 255, 0))
    dt = ImageDraw.Draw(txt_can)
    dt.text((160, 45), "PARADEISOS", font=get_font("times_bold", 34), fill=(95, 18, 22, 230), anchor="mm")
    rot_txt = txt_can.rotate(-14, expand=True, resample=Image.Resampling.BICUBIC)
    th_c.paste(rot_txt, (1120, 325), rot_txt)

    # Polaroid real do casal presa acima à esquerda do diário sem cobrir o diário/lupa/cápsulas
    p_casal = create_polaroid_evidence(IMGS_DIR / "c4_a.jpg", 240, 270, "27 MARÇO 1995 · MILÃO", "DIÁRIO: PARADEISOS")
    rot_c = p_casal.rotate(-8, expand=True, resample=Image.Resampling.BICUBIC)
    sh_c, _ = add_drop_shadow(rot_c, (14, 18), 18, 195)
    th_c.paste(sh_c, (705, 58), sh_c)

    # Carimbo vermelho "PARADEISOS" no canto direito do casal
    st_p = Image.new("RGBA", (280, 76), (0, 0, 0, 0))
    dsp = ImageDraw.Draw(st_p)
    dsp.rectangle([(4, 4), (276, 72)], fill=(15, 8, 8, 175), outline=(225, 29, 72, 245), width=5)
    dsp.text((140, 38), "PARADEISOS", font=get_font("arial_black", 30), fill=(225, 29, 72, 255), anchor="mm")
    rot_stp = st_p.rotate(12, expand=True, resample=Image.Resampling.BICUBIC)
    th_c.paste(rot_stp, (725, 345), rot_stp)

    # Letras grandes na área escura da esquerda
    dc = ImageDraw.Draw(th_c)
    dc.rectangle([(76, 130), (495, 178)], fill=(195, 25, 36, 240), outline=(255, 234, 0, 240), width=2)
    dc.text((285, 154), "ARQUIVO CONFIDENCIAL · 1995", font=get_font("consolas_bold", 20), fill=(255, 255, 255), anchor="mm")

    draw_3d_text(dc, (76, 250), "A DINASTIA", get_font("arial_black", 92), (255, 255, 255), depth=8)
    draw_3d_text(dc, (76, 360), "DE SANGUE", get_font("arial_black", 98), (255, 234, 0), depth=8)
    draw_3d_text(dc, (76, 515), "O DIÁRIO QUE", get_font("arial_black", 62), (239, 68, 68), depth=6)
    draw_3d_text(dc, (76, 595), "CONDENOU A GUCCI", get_font("arial_black", 62), (248, 250, 252), depth=6)
    dc.text((80, 720), "4 TIROS NA VIA PALESTRO · IMPÉRIO DE US$ 10 BI", font=get_font("consolas_bold", 22), fill=(226, 232, 240))

    out_c = THUMBS_DIR / "03_Thumbnail_OpcaoC_Crime_Milao_Ep10.jpg"
    th_c.convert("RGB").save(out_c, "JPEG", quality=96)
    saved.append(out_c)

    # Prancha comparativa
    tw, th = 640, 360
    sheet = Image.new("RGB", (tw * 3, th + 48), (12, 14, 18))
    ds = ImageDraw.Draw(sheet)
    labels = [
        "OPÇÃO A (RECOMENDADA): MESA DE CONFRONTO 50/50",
        "OPÇÃO B: MESA FORENSE COMPLETA (ARQUIVO 010)",
        "OPÇÃO C: CURIOSIDADE · DIÁRIO PARADEISOS & PISTAS",
    ]
    for i, (pth, lbl) in enumerate(zip(saved, labels)):
        im = Image.open(pth).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
        sheet.paste(im, (i * tw, 0))
        ds.text((i * tw + 16, th + 14), lbl, font=get_font("consolas_bold", 15), fill=(250, 204, 21))
    sheet.save(THUMBS_DIR / "sheet_thumbnails_ep10.jpg", "JPEG", quality=92)
    print(f"  [OK] {len(saved)} thumbnails + sheet salvas em {THUMBS_DIR}")


# =========================================================================
# 3. 5 CAPAS CAPITULARES DOS ATOS (CADA ATO COM SUA MESA TEMÁTICA IA + POLAROIDS)
# =========================================================================
ACTS_SPEC = [
    {
        "num": 1,
        "desk_key": "ato1",
        "badge": "ATO 01 · TRANSIÇÃO CAPITULAR",
        "header_right": "ARQUIVO: CASO-010 // ATO-01-GÊNESE",
        "title": "O COURO E A FORJA",
        "desc": "Do The Savoy Hotel em Londres à primeira bottega toscana, o nascimento da Bolsa Bamboo e a discórdia entre irmãos.",
        "chrono": "CRONOLOGIA: 1897 – 1953  |  00:00 – 03:09",
        "geo": "FLORENÇA · VIA DELLA VIGNA NUOVA (1921)",
        "polaroids": [
            ("c1_a.jpg", "SAVOY HOTEL · 1897", "GUCCIO MENSAGEIRO", (855, 108, -6)),
            ("c1_e.jpg", "GUCCIO GUCCI", "PATRIARCA · FLORENÇA", (1605, 760, 5)),
        ],
    },
    {
        "num": 2,
        "desk_key": "ato2",
        "badge": "ATO 02 · TRANSIÇÃO CAPITULAR",
        "header_right": "ARQUIVO: CASO-010 // ATO-02-EXPANSÃO",
        "title": "O IMPÉRIO DA 5ª AVENIDA",
        "desc": "A conquista de Manhattan por Aldo Gucci, o mocassim Horsebit, o lenço Flora e o racha de 50/50 com Rodolfo.",
        "chrono": "CRONOLOGIA: 1953 – 1980  |  03:09 – 06:18",
        "geo": "NOVA YORK · 5ª AVENIDA & WALL STREET",
        "polaroids": [
            ("c2_a.jpg", "ALDO GUCCI", "O REI DA 5ª AVENIDA", (770, 130, -5)),
            ("c2_e.jpg", "RODOLFO GUCCI", "50% DAS AÇÕES · MILÃO", (1120, 115, 4)),
        ],
    },
    {
        "num": 3,
        "desk_key": "ato3",
        "badge": "ATO 03 · TRANSIÇÃO CAPITULAR",
        "header_right": "ARQUIVO: CASO-010 // ATO-03-TRAIÇÃO",
        "title": "O FILHO QUE TRAIU O PAI",
        "desc": "A rebelião de Paolo Gucci, o cinzeiro partido em Florença, as escutas entregues ao IRS e Aldo preso aos 81 anos.",
        "chrono": "CRONOLOGIA: 1980 – 1986  |  06:18 – 09:27",
        "geo": "MANHATTAN · RECEITA FEDERAL (IRS) & FLÓRIDA",
        "polaroids": [
            ("c3_a.jpg", "PAOLO GUCCI", "DELATOR · FITAS IRS", (760, 135, -6)),
            ("c2_a.jpg", "ALDO GUCCI (81)", "CONDENADO À PRISÃO", (1040, 120, 4)),
        ],
    },
    {
        "num": 4,
        "desk_key": "ato4",
        "badge": "ATO 04 · TRANSIÇÃO CAPITULAR",
        "header_right": "ARQUIVO: CASO-010 // ATO-04-COLAPSO",
        "title": "O ÚLTIMO GOLPE DE MAURIZIO",
        "desc": "A assinatura forjada, a fuga alpina de moto, o iate Créole e a venda de US$ 120 milhões para a Investcorp.",
        "chrono": "CRONOLOGIA: 1986 – 1993  |  09:27 – 12:36",
        "geo": "ST. MORITZ · ALPES SUÍÇOS & MILÃO",
        "polaroids": [
            ("c4_a.jpg", "MAURIZIO & PATRIZIA", "PODER E AMBIÇÃO", (770, 125, -5)),
            ("c2_d.jpg", "IATE CRÉOLE", "DÍVIDAS DE US$ 40 MI", (1055, 135, 5)),
        ],
    },
    {
        "num": 5,
        "desk_key": "ato5",
        "badge": "ATO 05 · TRANSIÇÃO CAPITULAR",
        "header_right": "ARQUIVO: CASO-010 // ATO-05-CRIME",
        "title": "QUATRO TIROS NA VIA PALESTRO",
        "desc": "27 de março de 1995: os disparos na portaria, o diário 'PARADEISOS', a condenação da Viúva Negra e Tom Ford.",
        "chrono": "CRONOLOGIA: 1994 – 1998  |  12:36 – 15:45",
        "geo": "MILÃO · VIA PALESTRO, 20 (CENA DO CRIME)",
        "polaroids": [
            ("c5_a.jpg", "VIA PALESTRO 20", "LOCAL DA EMBOSCADA", (930, 198, -4)),  # cobre exatamente o marcador duplicado atrás
            ("c5_d.jpg", "PATRIZIA REGGIANI", "VIÚVA NEGRA · 29 ANOS", (745, 555, 6)),
        ],
    },
]


def render_act_cover(desk_paths: dict[str, Path], spec: dict, img_overrides: dict[str, Path]) -> Path:
    bg = load_bg_1080p(desk_paths[spec["desk_key"]])

    # Scrim editorial sutil só no lado esquerdo (x=0..760) preservando toda a riqueza da mesa na direita
    scrim = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dsc = ImageDraw.Draw(scrim)
    for x in range(0, 820):
        a = int(210 * (1.0 - (x / 820.0) ** 1.4))
        dsc.line([(x, 0), (x, H)], fill=(6, 8, 12, a))
    canvas = Image.alpha_composite(bg, scrim)

    # Para o Ato 5, escreve "PARADEISOS" no diário aberto da mesa também!
    if spec["num"] == 5:
        dtxt = Image.new("RGBA", (220, 60), (0, 0, 0, 0))
        ImageDraw.Draw(dtxt).text((110, 30), "PARADEISOS", font=get_font("times_bold", 22), fill=(95, 18, 22, 220), anchor="mm")
        canvas.paste(dtxt.rotate(-6, expand=True), (1260, 415), dtxt.rotate(-6, expand=True))

    # Polaroids reais pequenas/médias presas à mesa com fio vermelho
    pins = []
    for src_name, lbl, sub, (px, py, ang) in spec["polaroids"]:
        img_p = img_overrides.get(src_name, IMGS_DIR / src_name)
        pol = create_polaroid_evidence(img_p, target_w=195, target_h=205, label=lbl, sublabel=sub)
        rot = pol.rotate(ang, expand=True, resample=Image.Resampling.BICUBIC)
        sh, _ = add_drop_shadow(rot, (12, 16), 16, 190)
        canvas.paste(sh, (px, py), sh)
        pins.append((px + sh.width // 2, py + 24))

    if len(pins) >= 2:
        lov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(lov).line(pins, fill=(215, 28, 35, 215), width=3)
        canvas = Image.alpha_composite(canvas, lov)
        pin_im = make_3d_pushpin(22)
        for px, py in pins:
            canvas.paste(pin_im, (px - 11, py - 11), pin_im)

    # Moldura tática simétrica oficial do Códice Corporativo
    ui = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    du = ImageDraw.Draw(ui)
    du.rectangle([(48, 38), (W - 48, 92)], fill=(12, 15, 22, 232), outline=(250, 204, 21, 180), width=1)
    du.rectangle([(48, H - 92), (W - 48, H - 40)], fill=(12, 15, 22, 232), outline=(250, 204, 21, 180), width=1)
    du.rectangle([(58, 96), (W - 58, H - 96)], outline=(225, 29, 72, 140), width=1)

    c_gold = (250, 204, 21, 255)
    for (cx, cy, sx, sy) in [(48, 38, 1, 1), (W - 48, 38, -1, 1), (48, H - 40, 1, -1), (W - 48, H - 40, -1, -1)]:
        du.line([(cx, cy), (cx + sx * 60, cy)], fill=c_gold, width=4)
        du.line([(cx, cy), (cx, cy + sy * 36)], fill=c_gold, width=4)

    du.text((74, 65), "• DOSSIÊ FORENSE DE INVESTIGAÇÃO // CÓDICE CORPORATIVO", font=get_font("consolas_bold", 16), fill=c_gold, anchor="lm")
    du.text((W - 74, 65), f"{spec['header_right']} // CONFIDENCIAL", font=get_font("consolas_bold", 16), fill=(248, 113, 113), anchor="rm")
    du.text((74, H - 66), "AUDITORIA FORENSE // PEÇAS PROBATÓRIAS INTEGRAS // CASO 010: A DINASTIA GUCCI", font=get_font("consolas", 15), fill=(203, 213, 225), anchor="lm")
    du.text((W - 74, H - 66), "STATUS: PROVAS INTEGRADAS", font=get_font("consolas_bold", 15), fill=(52, 211, 153), anchor="rm")

    # Tipografia editorial esquerda (compacta e ultra legível em x=78..720)
    du.rounded_rectangle([(78, 165), (378, 204)], radius=6, fill=(195, 28, 38, 245), outline=(252, 165, 165, 210), width=1)
    du.text((228, 184), spec["badge"], font=get_font("consolas_bold", 15), fill=(255, 255, 255), anchor="mm")

    f_title = get_font("georgia_bold", 50)
    ty = 232
    for tline in textwrap.wrap(spec["title"], width=20):
        du.text((80, ty + 2), tline, font=f_title, fill=(0, 0, 0, 210))
        du.text((78, ty), tline, font=f_title, fill=(248, 250, 252))
        ty += 60

    f_desc = get_font("georgia", 23)
    dy = ty + 16
    for dline in textwrap.wrap(spec["desc"], width=42):
        du.text((78, dy), dline, font=f_desc, fill=(226, 232, 240))
        dy += 33

    box_y = dy + 22
    du.rectangle([(78, box_y), (585, box_y + 42)], fill=(12, 20, 34, 235), outline=(56, 189, 248, 220), width=2)
    du.text((96, box_y + 21), spec["chrono"], font=get_font("consolas_bold", 16), fill=(125, 211, 252), anchor="lm")

    du.text((78, box_y + 62), spec["geo"], font=get_font("consolas_bold", 15), fill=c_gold)

    stamp_y = box_y + 102
    du.rectangle([(78, stamp_y), (398, stamp_y + 68)], fill=(65, 10, 16, 195), outline=(225, 29, 72, 240), width=3)
    du.text((238, stamp_y + 34), "AUTENTICADO PELA PERÍCIA", font=get_font("consolas_bold", 17), fill=(252, 165, 165), anchor="mm")

    final = Image.alpha_composite(canvas, ui).convert("RGB")
    out_p = CAPAS_DIR / f"capa_ato{spec['num']}.jpg"
    final.save(out_p, "JPEG", quality=95)
    shutil.copy2(out_p, PROD_CAPAS_DIR / out_p.name)
    return out_p


def build_acts_contact_sheet(act_paths: list[Path]):
    tw, th = 640, 360
    sheet = Image.new("RGB", (tw * 3, (th + 36) * 2), (10, 12, 16))
    ds = ImageDraw.Draw(sheet)
    for idx, p in enumerate(act_paths):
        r, c = divmod(idx, 3)
        im = Image.open(p).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
        sheet.paste(im, (c * tw, r * (th + 36)))
        ds.text((c * tw + 16, r * (th + 36) + th + 10), f"CAPA ATO 0{idx + 1} · {p.name}", font=get_font("consolas_bold", 15), fill=(250, 204, 21))
    sheet.save(CAPAS_DIR / "sheet_capas_atos_ep10.jpg", "JPEG", quality=92)


def main():
    desk_paths = sync_ai_desks()
    tmp_dir = CAPAS_DIR / "_crops"
    tmp_dir.mkdir(parents=True, exist_ok=True)
    maurizio_p = create_maurizio_portrait(tmp_dir / "maurizio_crop.jpg")
    patrizia_p = create_patrizia_portrait(tmp_dir / "patrizia_crop.jpg")

    print("=== 1. COMPONDO MESA FORENSE MASTER EP 10 (BOLSA BAMBOO + LENÇO + SAPATO + FITA + POLAROIDS) ===")
    master_img = build_master_desk_cover(desk_paths["master"], maurizio_p, patrizia_p)
    for dest in [CAPAS_DIR / "capa_oficial.jpg", CAPAS_DIR / "hero_gucci.jpg", PROD_CAPAS_DIR / "capa_oficial.jpg", PROD_CAPAS_DIR / "hero_gucci.jpg"]:
        master_img.save(dest, "JPEG", quality=96)

    build_thumbnails_ep10(desk_paths, master_img, maurizio_p, patrizia_p)

    print("=== 3. COMPONDO AS 5 CAPAS DOS ATOS SOBRE MESAS FOTORREALISTAS DEDICADAS ===")
    img_overrides = {"c5_d.jpg": patrizia_p}
    act_paths = []
    for spec in ACTS_SPEC:
        p = render_act_cover(desk_paths, spec, img_overrides)
        act_paths.append(p)
        print(f"  [OK] {p.name}")
    build_acts_contact_sheet(act_paths)

    shutil.rmtree(tmp_dir, ignore_errors=True)
    print("\n[CONCLUIDO] Todas as capas e thumbnails em mesas de investigacao fotorrealistas foram geradas!")


if __name__ == "__main__":
    main()
