"""
Curadoria, Download e Expansão do Acervo Visual 1080p · Episódio 10 (A Dinastia Gucci)
- Substitui todos os 12 cartões pretos vazios por fotografias reais históricas e detalhes forenses.
- Corrige c2_d (Grace Kelly / Lenço Flora) e move o Iate Créole para c4_c.
- Aplica Split-Screen 50/50 obrigatório em c2_e (Aldo Gucci vs Rodolfo Gucci).
- Adiciona +16 cortes complementares (_2) para pacing dinâmico (< 10s por imagem).
"""

import hashlib
import json
import shutil
import time
import urllib.request
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

STUDIO_ROOT = Path(__file__).resolve().parent.parent.parent
CODICE_DIR = STUDIO_ROOT / "codice-corporativo"
EP10_DIR = CODICE_DIR / "episodios" / "ep10_a_dinastia_gucci"
IMGS_DIR = EP10_DIR / "imagens"
AI_DESKS_DIR = EP10_DIR / "capas" / "_ai_desks"
PROD_IMGS_DIR = CODICE_DIR / "producao" / "ep10" / "imagens"
RAW_WIKI_DIR = EP10_DIR / "acervo_bruto_wiki"

CATALOG_JSON = Path(r"C:\Users\95661913249\.gemini\antigravity-cli\brain\a96f7912-b15f-44aa-bf5e-921c271b12e5\scratch\gucci_wikimedia_catalog.json")

W, H = 1920, 1080
HEADERS = {"User-Agent": "CodiceCorporativoBot/1.0 (https://youtube.com/@codicecorporativo)"}

for d in [IMGS_DIR, PROD_IMGS_DIR, RAW_WIKI_DIR]:
    d.mkdir(parents=True, exist_ok=True)


def get_font(size: int):
    for p in [r"C:\Windows\Fonts\consolab.ttf", r"C:\Windows\Fonts\arialbd.ttf"]:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def safe_fname(title: str) -> str:
    h = hashlib.md5(title.encode("utf-8")).hexdigest()[:8]
    stem = "".join(c if c.isalnum() or c in "-_." else "_" for c in title)[:60]
    ext = Path(title).suffix.lower() or ".jpg"
    if ext not in (".jpg", ".jpeg", ".png"):
        ext = ".jpg"
    return f"{stem}_{h}{ext}"


def download_wiki(catalog_by_title: dict, wiki_title: str) -> Path:
    assert wiki_title in catalog_by_title, f"Título ausente no catálogo: {wiki_title}"
    dest = RAW_WIKI_DIR / safe_fname(wiki_title)
    if dest.exists() and dest.stat().st_size > 8000:
        return dest
    url = catalog_by_title[wiki_title]["url"]
    for attempt in range(4):
        try:
            time.sleep(1.5 + attempt * 2.0)
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=30) as resp:
                dest.write_bytes(resp.read())
            return dest
        except Exception:
            if attempt == 3:
                raise
    return dest


def fit_16_9(img: Image.Image, cx: float = 0.5, cy: float = 0.35) -> Image.Image:
    im = ImageOps.exif_transpose(img).convert("RGB")
    iw, ih = im.size
    scale = max(W / iw, H / ih)
    nw, nh = int(round(iw * scale)), int(round(ih * scale))
    im = im.resize((nw, nh), Image.Resampling.LANCZOS)
    left = max(0, min(int((nw - W) * cx), nw - W))
    top = max(0, min(int((nh - H) * cy), nh - H))
    return im.crop((left, top, left + W, top + H))


def ambient_canvas(img: Image.Image, cy: float = 0.25) -> Image.Image:
    """Documentary Ambient Canvas (Face-First) — nunca corta rosto nem borda."""
    im = ImageOps.exif_transpose(img)
    if im.mode == "RGBA":
        bg_rgba = Image.new("RGBA", im.size, (16, 18, 22, 255))
        bg_rgba.paste(im, (0, 0), im)
        im = bg_rgba.convert("RGB")
    else:
        im = im.convert("RGB")

    bg = fit_16_9(im, 0.5, cy).filter(ImageFilter.GaussianBlur(28))
    bg = ImageEnhance.Brightness(ImageEnhance.Color(bg).enhance(0.55)).enhance(0.45)

    iw, ih = im.size
    max_w, max_h = int(W * 0.72), int(H * 0.90)
    sc = min(max_w / iw, max_h / ih)
    fw, fh = int(round(iw * sc)), int(round(ih * sc))
    fg = im.resize((fw, fh), Image.Resampling.LANCZOS)

    canvas = bg.copy()
    x0, y0 = (W - fw) // 2, (H - fh) // 2
    canvas.paste(fg, (x0, y0))
    d = ImageDraw.Draw(canvas)
    d.rectangle([x0 - 2, y0 - 2, x0 + fw + 1, y0 + fh + 1], outline=(250, 204, 21), width=2)
    return canvas


def split_50_50(left_p: Path, right_p: Path, l_tag: str, r_tag: str) -> Image.Image:
    l_im = ImageOps.fit(ImageOps.exif_transpose(Image.open(left_p)).convert("RGB"), (956, 1080), Image.Resampling.LANCZOS, centering=(0.5, 0.22))
    r_im = ImageOps.fit(ImageOps.exif_transpose(Image.open(right_p)).convert("RGB"), (956, 1080), Image.Resampling.LANCZOS, centering=(0.5, 0.22))
    out = Image.new("RGB", (W, H), (10, 12, 16))
    out.paste(l_im, (0, 0))
    out.paste(r_im, (964, 0))
    d = ImageDraw.Draw(out)
    d.line([(960, 0), (960, H)], fill=(225, 29, 72), width=6)
    d.line([(960, 0), (960, H)], fill=(250, 204, 21), width=2)
    f = get_font(22)
    for txt, x, outline_c in [(l_tag, 40, (56, 189, 248)), (r_tag, 1000, (225, 29, 72))]:
        tw = f.getlength(txt)
        d.rectangle([x, 960, x + tw + 32, 1010], fill=(10, 12, 18), outline=outline_c, width=2)
        d.text((x + 16, 972), txt, font=f, fill=(248, 250, 252))
    return out


def desk_crop_1080p(desk_name: str, box_norm: tuple[float, float, float, float], paradeisos: bool = False, clean_ato5_dup2: bool = False) -> Image.Image:
    im = Image.open(AI_DESKS_DIR / desk_name).convert("RGB")
    iw, ih = im.size
    if clean_ato5_dup2:
        # Remove o marcador duplicado "2" + estojo vertical ao fundo mantendo madeira da mesma iluminação
        import numpy as np
        px0, py0, px1, py1 = int(0.518 * iw), int(0.352 * ih), int(0.562 * iw), int(0.456 * ih)
        pw, ph = px1 - px0, py1 - py0
        src_x0, src_y0 = int(0.415 * iw), int(0.245 * ih)
        patch_arr = np.array(im.crop((src_x0, src_y0, src_x0 + pw, src_y0 + ph)), dtype=np.float32)
        im_arr = np.array(im, dtype=np.float32)
        border = np.concatenate([
            im_arr[py0 - 4:py0, px0:px1].reshape(-1, 3),
            im_arr[py0:py1, px0 - 4:px0].reshape(-1, 3),
            im_arr[py0:py1 - 12, px1:px1 + 4].reshape(-1, 3),
        ], axis=0)
        offset = border.mean(axis=0) - patch_arr.mean(axis=0)
        patch = Image.fromarray(np.clip(patch_arr + offset, 0, 255).astype(np.uint8))
        mask = Image.new("L", (pw, ph), 0)
        ImageDraw.Draw(mask).rounded_rectangle([3, 2, pw - 4, ph - 4], radius=10, fill=255)
        mask = mask.filter(ImageFilter.GaussianBlur(5))
        im.paste(patch, (px0, py0), mask)
    if paradeisos:
        txt = Image.new("RGBA", (280, 70), (0, 0, 0, 0))
        ImageDraw.Draw(txt).text((140, 35), "PARADEISOS", font=ImageFont.truetype(r"C:\Windows\Fonts\timesbd.ttf", 30), fill=(95, 18, 22, 235), anchor="mm")
        rot = txt.rotate(-14, expand=True, resample=Image.Resampling.BICUBIC)
        im_rgba = im.convert("RGBA")
        im_rgba.paste(rot, (785, 225), rot)
        im = im_rgba.convert("RGB")
    x0, y0, x1, y1 = int(box_norm[0] * iw), int(box_norm[1] * ih), int(box_norm[2] * iw), int(box_norm[3] * ih)
    crop = im.crop((x0, y0, x1, y1))
    return fit_16_9(crop, 0.5, 0.5)


def main():
    cat_list = json.loads(CATALOG_JSON.read_text(encoding="utf-8"))
    cat = {it["title"]: it for it in cat_list}

    # Salva referência original de c2_d.jpg (Iate Créole que estava no slot errado do Ato 2) antes de atualizar c2_d
    backup_dir = EP10_DIR / "acervo_bruto_originais"
    backup_dir.mkdir(parents=True, exist_ok=True)
    for fn in ["c1_a.jpg", "c1_b.jpg", "c1_d.jpg", "c1_e.jpg", "c2_a.jpg", "c2_d.jpg", "c2_e.jpg", "c3_a.jpg", "c3_e.jpg", "c4_a.jpg", "c5_a.jpg", "c5_d.jpg", "c5_e.jpg"]:
        if (IMGS_DIR / fn).exists() and not (backup_dir / fn).exists():
            shutil.copy2(IMGS_DIR / fn, backup_dir / fn)

    specs = [
        # ---- ATO 1 ----
        ("c1_a.jpg", "orig", "c1_a.jpg", "fit", 0.5, 0.35),
        ("c1_a2.jpg", "wiki", "File:Savoy Hotel Foyer - geograph.org.uk - 4781031.jpg", "fit", 0.5, 0.45),
        ("c1_b.jpg", "orig", "c1_b.jpg", "fit", 0.5, 0.45),
        ("c1_b2.jpg", "wiki", "File:Via della Vigna Nuova 24, palazzo, graffiti 01.jpg", "fit", 0.5, 0.45),
        ("c1_c.jpg", "desk", ("desk_ato1.jpg", (0.40, 0.08, 0.92, 0.72), False), "raw", 0.5, 0.5),
        ("c1_c2.jpg", "wiki", "File:Gucci Coat-of-Arms.png", "canvas", 0.5, 0.5),
        ("c1_d.jpg", "orig", "c1_d.jpg", "fit", 0.5, 0.45),
        ("c1_d2.jpg", "wiki", "File:Gucci, bamboo bag, 1960-65 ca. (firenze, archivio storico gucci).jpg", "canvas", 0.5, 0.45),
        ("c1_e.jpg", "orig", "c1_e.jpg", "canvas", 0.5, 0.25),

        # ---- ATO 2 ----
        ("c2_a.jpg", "orig", "c2_a.jpg", "canvas", 0.5, 0.25),
        ("c2_a2.jpg", "wiki", "File:Gucci Detroit, front.jpg", "fit", 0.5, 0.45),
        ("c2_b.jpg", "desk", ("desk_ato2.jpg", (0.45, 0.12, 0.88, 0.65), False), "raw", 0.5, 0.5),
        ("c2_b2.jpg", "wiki", "File:A brown Loafer Shoes from TODS.jpg", "fit", 0.5, 0.5),
        ("c2_c.jpg", "wiki", "File:Jackie Kennedy Color Portrait (3x4 cropped).jpg", "canvas", 0.5, 0.22),
        ("c2_c2.jpg", "wiki", "File:Jacqueline Kennedy at Vijay Chowk, New Delhi.jpg", "canvas", 0.5, 0.22),
        ("c2_d.jpg", "wiki", "File:Grace Kelly 1956 (cropped).jpg", "canvas", 0.5, 0.22),
        ("c2_d2.jpg", "wiki", "File:Traditional Floral Screen Printed Silk Scarf.jpg", "canvas", 0.5, 0.45),
        ("c2_e.jpg", "split", ("c2_a.jpg", "c2_e.jpg", "ALDO GUCCI · 50% (EXPANSÃO)", "RODOLFO GUCCI · 50% (TRADIÇÃO)"), "raw", 0.5, 0.5),
        ("c2_e2.jpg", "wiki", "File:Maurizio D'Ancora.jpg", "canvas", 0.5, 0.22),

        # ---- ATO 3 ----
        ("c3_a.jpg", "orig", "c3_a.jpg", "canvas", 0.5, 0.22),
        ("c3_a2.jpg", "wiki", "File:Paolo Gucci 2.jpg", "canvas", 0.5, 0.22),
        ("c3_b.jpg", "desk", ("desk_ato3.jpg", (0.68, 0.22, 1.00, 0.66), False), "raw", 0.5, 0.5),
        ("c3_c.jpg", "desk", ("desk_ato3.jpg", (0.42, 0.16, 0.85, 0.72), False), "raw", 0.5, 0.5),
        ("c3_c2.jpg", "wiki", "File:NYC IRS office by Matthew Bisanz.JPG", "fit", 0.5, 0.40),
        ("c3_d.jpg", "wiki", "File:Thurgood Marshall United States Courthouse 2018-06-14.jpg", "fit", 0.5, 0.40),
        ("c3_d2.jpg", "wiki", "File:Daniel Patrick Moynihan U.S. Courthouse, Manhattan, New York (7237347688).jpg", "fit", 0.5, 0.40),
        ("c3_e.jpg", "orig", "c3_e.jpg", "fit", 0.5, 0.45),
        ("c3_e2.jpg", "wiki", "File:Aldo Gucci, Bruna Palombo & Patricia Gucci.jpg", "canvas", 0.5, 0.22),

        # ---- ATO 4 ----
        ("c4_a.jpg", "orig", "c4_a.jpg", "canvas", 0.5, 0.22),
        ("c4_b.jpg", "wiki", "File:Exterior Winter 2016 17 Fotograf Romano Salis (21).jpg", "fit", 0.5, 0.45),
        ("c4_b2.jpg", "wiki", "File:648, St. Moritz, 2014 (07).JPG", "fit", 0.5, 0.45),
        ("c4_c.jpg", "orig", "c2_d.jpg", "fit", 0.5, 0.45),  # Iate real colocado corretamente no Ato 4!
        ("c4_c2.jpg", "desk", ("desk_ato4.jpg", (0.36, 0.36, 0.72, 0.84), False), "raw", 0.5, 0.5),
        ("c4_d.jpg", "wiki", "File:Palazzo mezzanotte Milan Stock Exchange.jpg", "fit", 0.5, 0.42),
        ("c4_d2.jpg", "wiki", "File:Lower Manhattan Skyline from New York Harbor, circa 1966-1969.jpg", "fit", 0.5, 0.50),
        ("c4_e.jpg", "desk", ("desk_ato4.jpg", (0.56, 0.42, 0.94, 0.88), False), "raw", 0.5, 0.5),

        # ---- ATO 5 ----
        ("c5_a.jpg", "orig", "c5_a.jpg", "fit", 0.5, 0.40),
        ("c5_a2.jpg", "wiki", "File:Milano - Fondazione Luigi Rovati - Museo d'arte - 2024-09-01 20-46-52 001.jpg", "fit", 0.5, 0.40),
        ("c5_b.jpg", "desk", ("desk_ato5.jpg", (0.37, 0.36, 0.66, 0.68), False, True), "raw", 0.5, 0.5),
        ("c5_c.jpg", "desk", ("desk_thumb_c.jpg", (0.40, 0.14, 0.94, 0.68), True, False), "raw", 0.5, 0.5),
        ("c5_c2.jpg", "desk", ("desk_ato5.jpg", (0.60, 0.28, 0.92, 0.60), False, False), "raw", 0.5, 0.5),
        ("c5_d.jpg", "orig", "c5_d.jpg", "canvas", 0.5, 0.22),
        ("c5_d2.jpg", "wiki", "File:Il Palazzo di Giustizia di Milano, sede del Tribunale, opera di Marcello Piacentini.jpg", "fit", 0.5, 0.42),
        ("c5_e.jpg", "orig", "c5_e.jpg", "canvas", 0.5, 0.22),
        ("c5_e2.jpg", "wiki", "File:ASingleManCastVenice66.jpg", "fit", 0.5, 0.25),
        ("c5_e3.jpg", "wiki", "File:Villa Necchi, Milan, Italy.jpg", "fit", 0.5, 0.45),
    ]

    print(f"Processando e curando {len(specs)} imagens 1080p unicas para EP 10 (A Dinastia Gucci)...")
    hashes = set()
    saved_paths = []
    manifest = {}

    for out_name, kind, ref, mode, cx, cy in specs:
        if kind == "orig":
            im = Image.open(backup_dir / ref)
            res = ambient_canvas(im, cy) if mode == "canvas" else fit_16_9(im, cx, cy)
            src_label = f"original:{ref}"
        elif kind == "wiki":
            fp = download_wiki(cat, ref)
            im = Image.open(fp)
            res = ambient_canvas(im, cy) if mode == "canvas" else fit_16_9(im, cx, cy)
            src_label = f"wikimedia:{ref}"
        elif kind == "desk":
            d_name, box, para = ref[:3]
            clean = ref[3] if len(ref) > 3 else False
            res = desk_crop_1080p(d_name, box, paradeisos=para, clean_ato5_dup2=clean)
            src_label = f"desk:{d_name}"
        elif kind == "split":
            l_fn, r_fn, l_tag, r_tag = ref
            res = split_50_50(backup_dir / l_fn, backup_dir / r_fn, l_tag, r_tag)
            src_label = f"split:{l_fn}+{r_fn}"
        else:
            raise ValueError(kind)

        assert res.size == (W, H), f"Tamanho inválido em {out_name}: {res.size}"
        out_ep = IMGS_DIR / out_name
        out_prod = PROD_IMGS_DIR / out_name
        res.save(out_ep, "JPEG", quality=93)
        shutil.copy2(out_ep, out_prod)
        md5 = hashlib.md5(out_ep.read_bytes()).hexdigest()
        assert md5 not in hashes, f"MD5 duplicado em {out_name}!"
        hashes.add(md5)
        saved_paths.append(out_ep)
        manifest[out_name] = {"source": src_label, "md5": md5, "size": f"{W}x{H}"}
        print(f"  [OK] {out_name:10} <- {src_label[:58]}")

    # Preserva c5_f.jpg se existir
    if (IMGS_DIR / "c5_f.jpg").exists():
        shutil.copy2(IMGS_DIR / "c5_f.jpg", PROD_IMGS_DIR / "c5_f.jpg")

    (EP10_DIR / "manifest_acervo_ep10.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")

    # Gera folha de contato visual completa
    cols = 6
    rows = (len(saved_paths) + cols - 1) // cols
    tw, th = 320, 180
    sheet = Image.new("RGB", (cols * tw, rows * (th + 24)), (12, 14, 18))
    ds = ImageDraw.Draw(sheet)
    f = get_font(14)
    for i, p in enumerate(saved_paths):
        r, c = divmod(i, cols)
        im = Image.open(p).convert("RGB").resize((tw, th), Image.Resampling.BILINEAR)
        sheet.paste(im, (c * tw, r * (th + 24)))
        ds.text((c * tw + 6, r * (th + 24) + th + 3), p.name, font=f, fill=(250, 204, 21))
    sheet_out = IMGS_DIR / "sheet_acervo_ep10.jpg"
    sheet.save(sheet_out, "JPEG", quality=88)
    print(f"\n[CONCLUIDO] {len(saved_paths)} imagens 1920x1080 unicas (MD5s unicos: {len(hashes)}) + {sheet_out.name}")


if __name__ == "__main__":
    main()
