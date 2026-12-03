"""
Gerador de Capa de Documentário e Miniatura (Thumbnail) de Alta Conversão
Episódio 02 · Ferrari vs. Lamborghini: A Vingança dos Tratores
Códice Corporativo
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep02"
ACERVO_DIR = EP_DIR / "acervo_bruto"
ASSETS_DIR = BASE_DIR / "assets"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1920
HEIGHT = 1080

COLOR_CARMINE = (220, 38, 38)     # #DC2626
COLOR_AMBER = (252, 165, 165)     # #FCA5A5
COLOR_GOLD = (212, 175, 55)       # #D4AF37
COLOR_YELLOW = (250, 204, 21)     # #FACC15
COLOR_WHITE = (248, 250, 252)     # #F8FAFC
COLOR_GRAY = (148, 163, 184)      # #94A3B8

def get_font(size, bold=False):
    font_paths = [
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\impact.ttf",
    ]
    for p in font_paths:
        if Path(p).exists():
            try:
                return ImageFont.truetype(p, size)
            except:
                pass
    return ImageFont.load_default()

def fit_to_canvas(img, target_w, target_h):
    orig_w, orig_h = img.size
    ratio = max(target_w / orig_w, target_h / orig_h)
    new_w, new_h = int(orig_w * ratio), int(orig_h * ratio)
    resized = img.resize((new_w, new_h), Image.Resampling.LANCZOS)
    left = (new_w - target_w) // 2
    top = (new_h - target_h) // 2
    return resized.crop((left, top, left + target_w, top + target_h))

def create_split_thumbnail():
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (10, 12, 16))
    draw = ImageDraw.Draw(canvas)
    
    # Lado Esquerdo: Ferrari 250 GT / Enzo Ferrari
    enzo_file = ACERVO_DIR / "enzo_ferrari_portrait.jpg"
    f250_file = ACERVO_DIR / "ferrari_250gt_scene.jpg"
    
    img_l = Image.open(f250_file if f250_file.exists() else enzo_file).convert("RGB")
    fit_l = fit_to_canvas(img_l, WIDTH // 2 + 60, HEIGHT)
    
    # Lado Direito: Miura / Ferruccio
    miura_file = ACERVO_DIR / "lamborghini_miura.jpg"
    ferr_file = ACERVO_DIR / "ferruccio_portrait.jpg"
    img_r = Image.open(miura_file if miura_file.exists() else ferr_file).convert("RGB")
    fit_r = fit_to_canvas(img_r, WIDTH // 2 + 60, HEIGHT)
    
    # Tons dramáticos: Lado esquerdo com filtro avermelhado (Ferrari), lado direito dourado/âmbar (Lamborghini)
    tint_red = Image.new("RGB", (WIDTH // 2 + 60, HEIGHT), (180, 20, 20))
    fit_l = Image.blend(fit_l, tint_red, 0.25)
    
    tint_gold = Image.new("RGB", (WIDTH // 2 + 60, HEIGHT), (140, 110, 20))
    fit_r = Image.blend(fit_r, tint_gold, 0.20)
    
    canvas.paste(fit_l, (0, 0))
    canvas.paste(fit_r, (WIDTH // 2 - 60, 0))
    
    # Linha divisória de confronto
    draw.polygon([
        (WIDTH // 2 - 15, 0),
        (WIDTH // 2 + 15, 0),
        (WIDTH // 2 - 35, HEIGHT),
        (WIDTH // 2 - 65, HEIGHT)
    ], fill=(0, 0, 0))
    draw.polygon([
        (WIDTH // 2 - 3, 0),
        (WIDTH // 2 + 3, 0),
        (WIDTH // 2 - 23, HEIGHT),
        (WIDTH // 2 - 17, HEIGHT)
    ], fill=COLOR_CARMINE)
    
    # Vinheta escura pesada inferior para legibilidade de texto
    vig = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_vig = ImageDraw.Draw(vig)
    for y in range(HEIGHT - 450, HEIGHT):
        p = (y - (HEIGHT - 450)) / 450.0
        alpha = int(p ** 1.8 * 235)
        d_vig.line([(0, y), (WIDTH, y)], fill=(0, 0, 0, alpha))
    for y in range(0, 180):
        p = 1.0 - (y / 180.0)
        alpha = int(p ** 1.5 * 190)
        d_vig.line([(0, y), (WIDTH, y)], fill=(0, 0, 0, alpha))
        
    canvas_rgba = canvas.convert("RGBA")
    canvas_rgba = Image.alpha_composite(canvas_rgba, vig)
    canvas = canvas_rgba.convert("RGB")
    draw = ImageDraw.Draw(canvas)
    
    # Tipografia de Alto Impacto
    f_badge = get_font(26, bold=True)
    f_huge = get_font(76, bold=True)
    f_sub = get_font(42, bold=True)
    
    # Tag Confidencial Top-Left
    tag_w = 440
    draw.rectangle([50, 45, 50 + tag_w, 45 + 50], fill=(16, 20, 28), outline=COLOR_CARMINE, width=2)
    draw.rectangle([50, 45, 58, 45 + 50], fill=COLOR_CARMINE)
    draw.text((75, 57), "DOSSIÊ CONFIDENCIAL · EP 02", fill=COLOR_WHITE, font=f_badge)
    
    # Versus Central Top
    vs_box_w = 110
    draw.rectangle([WIDTH // 2 - vs_box_w // 2, 45, WIDTH // 2 + vs_box_w // 2, 45 + 50], fill=(16, 20, 28), outline=COLOR_GOLD, width=2)
    draw.text((WIDTH // 2, 69), "VS", fill=COLOR_GOLD, font=f_badge, anchor="mm")
    
    # Marca Canal Top-Right
    draw.text((WIDTH - 60, 69), "CÓDICE CORPORATIVO", fill=COLOR_WHITE, font=f_badge, anchor="rm")
    
    # Textos de Fundo com Sombra Pesada
    t1 = "A HUMILHAÇÃO QUE"
    t2 = "CRIOU A LAMBORGHINI"
    
    def draw_text_shadow(pos, text, font, fill, shadow_fill=(0, 0, 0), radius=5):
        x, y = pos
        for dx in range(-radius, radius + 1):
            for dy in range(-radius, radius + 1):
                if abs(dx) + abs(dy) <= radius:
                    draw.text((x + dx, y + dy), text, fill=shadow_fill, font=font)
        draw.text((x, y), text, fill=fill, font=font)
        
    draw_text_shadow((60, HEIGHT - 330), t1, f_huge, COLOR_WHITE, radius=7)
    draw_text_shadow((60, HEIGHT - 230), t2, f_huge, COLOR_YELLOW, radius=7)
    
    # Faixa de subtítulo tático
    draw_text_shadow((65, HEIGHT - 120), "O DIA EM QUE ENZO FERRARI OFENDEU O HOMEM ERRADO", f_sub, COLOR_AMBER, radius=4)
    
    return canvas

def create_doc_cover():
    """Gera a capa oficial do Dossiê para o arquivo e páginas de documentário"""
    thumb = create_split_thumbnail()
    # Adiciona selo editorial de alta fidelidade
    draw = ImageDraw.Draw(thumb)
    f_seal = get_font(18, bold=True)
    draw.rectangle([60, HEIGHT - 65, 420, HEIGHT - 30], fill=(20, 26, 38), outline=COLOR_GOLD, width=1)
    draw.text((240, HEIGHT - 48), "ARQUIVO HISTÓRICO VERIFICADO", fill=COLOR_GOLD, font=f_seal, anchor="mm")
    return thumb

def main():
    print("=======================================================")
    print("🎨 GERANDO EMBALAGEM & MINIATURA YOUTUBE (EPISÓDIO 02)")
    print("=======================================================\n")
    
    thumb = create_split_thumbnail()
    thumb_path = BASE_DIR / "thumbnail_ep02_youtube.jpg"
    thumb.save(thumb_path, quality=95)
    print(f"✓ Miniatura YouTube salva em: {thumb_path}")
    
    cover = create_doc_cover()
    cover_path = ASSETS_DIR / "capa_documentario_ferrari_vs_lamborghini.jpg"
    cover.save(cover_path, quality=95)
    print(f"✓ Capa oficial de Dossiê salva em: {cover_path}")
    
    # Salvar cópia no acervo bruto para referência
    thumb.save(ACERVO_DIR / "thumbnail_oficial.jpg", quality=95)
    print("🎉 Embalagem do Episódio 02 finalizada com sucesso!")

if __name__ == "__main__":
    main()
