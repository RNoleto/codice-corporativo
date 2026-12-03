import os
import shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_ART_PATH = Path.home() / ".gemini" / "antigravity-cli" / "brain" / "a96f7912-b15f-44aa-bf5e-921c271b12e5" / "ato_2_poster_dassler_berlim_1936_1795012390808.jpg"

PROD_IMG_DIR = BASE_DIR / "producao" / "ato2" / "imagens"
ASSETS_DIR = BASE_DIR / "assets" / "capas"

PROD_IMG_DIR.mkdir(parents=True, exist_ok=True)
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1920
HEIGHT = 1080

COLOR_GOLD = (220, 38, 38)          # Vermelho Carimbo Confidencial #DC2626
COLOR_AMBER = (252, 165, 165)        # Escarlate Alerta Suave #FCA5A5
COLOR_WHITE = (248, 250, 252)        # Branco Platina #F8FAFC
COLOR_GRAY = (148, 163, 184)         # Cinza Dossiê #94A3B8
COLOR_DARK = (6, 9, 14)

def get_font(size, bold=False, serif=False):
    if serif:
        font_paths = [
            r"C:\Windows\Fonts\georgiab.ttf" if bold else r"C:\Windows\Fonts\georgia.ttf",
            r"C:\Windows\Fonts\timesbd.ttf" if bold else r"C:\Windows\Fonts\times.ttf",
        ]
    else:
        font_paths = [
            r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
            r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
        ]
    for p in font_paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except:
                pass
    return ImageFont.load_default()

def draw_corner_brackets(draw, x0, y0, x1, y1, arm_len=36, thickness=3, color=COLOR_GOLD):
    # Top-Left
    draw.line([x0, y0, x0 + arm_len, y0], fill=color, width=thickness)
    draw.line([x0, y0, x0, y0 + arm_len], fill=color, width=thickness)
    # Top-Right
    draw.line([x1, y0, x1 - arm_len, y0], fill=color, width=thickness)
    draw.line([x1, y0, x1, y0 + arm_len], fill=color, width=thickness)
    # Bottom-Left
    draw.line([x0, y1, x0 + arm_len, y1], fill=color, width=thickness)
    draw.line([x0, y1, x0, y1 - arm_len], fill=color, width=thickness)
    # Bottom-Right
    draw.line([x1, y1, x1 - arm_len, y1], fill=color, width=thickness)
    draw.line([x1, y1, x1, y1 - arm_len], fill=color, width=thickness)

def compose_cover():
    print("Carregando artwork cinematográfica do Ato 2...")
    raw_img = Image.open(RAW_ART_PATH).convert("RGB")
    
    # 1. Salvar cópia da arte pura
    art_pure_path = PROD_IMG_DIR / "capa_ato2_arte_pura.jpg"
    raw_img.resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS).save(art_pure_path, quality=95)
    print(f"✓ Arte pura salva em: {art_pure_path.name}")
    
    # 2. Redimensionar para 1920x1080
    bg = raw_img.resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS)
    bg_rgba = bg.convert("RGBA")
    
    # 3. Criar camada de gradiente cinematográfico (escurecer topo e base para contraste perfeito)
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_overlay = ImageDraw.Draw(overlay)
    
    # Gradiente no Topo (y: 0 a 140)
    for y in range(140):
        alpha = int(190 * (1.0 - y / 140.0) ** 1.5)
        d_overlay.line([0, y, WIDTH, y], fill=(6, 8, 12, alpha))
        
    # Gradiente na Base (y: 620 a 1080)
    for y in range(620, HEIGHT):
        p = (y - 620) / (HEIGHT - 620)
        alpha = int(220 * (p ** 1.3))
        d_overlay.line([0, y, WIDTH, y], fill=(5, 7, 10, alpha))
        
    bg_rgba.alpha_composite(overlay)
    
    # 4. Desenhar moldura tática e cantoneiras douradas
    draw = ImageDraw.Draw(bg_rgba)
    margin = 40
    draw.rectangle([margin, margin, WIDTH - margin, HEIGHT - margin], outline=(*COLOR_GOLD, 75), width=1)
    draw_corner_brackets(draw, margin, margin, WIDTH - margin, HEIGHT - margin, arm_len=36, thickness=3, color=(*COLOR_GOLD, 230))
    
    # 5. Header Superior
    f_meta = get_font(12, bold=True)
    f_brand = get_font(15, bold=True)
    f_sub = get_font(12, bold=False)
    
    # Sombra e texto no topo esquerdo
    for dx, dy in [(-1, 0), (1, 0), (0, 1), (1, 1)]:
        draw.text((margin + 25 + dx, margin + 22 + dy), "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA", fill=(0, 0, 0, 240), font=f_meta)
    draw.text((margin + 25, margin + 22), "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA", fill=(*COLOR_GRAY, 230), font=f_meta)
    
    # Topo direito: Marca do Canal
    wm_x = WIDTH - margin - 25
    for dx, dy in [(-1, 0), (1, 0), (0, 1), (1, 1)]:
        draw.text((wm_x + dx, margin + 18 + dy), "CÓDICE CORPORATIVO", fill=(0, 0, 0, 240), font=f_brand, anchor="ra")
        draw.text((wm_x + dx, margin + 37 + dy), "DOSSIÊ HISTÓRICO · EPISÓDIO 01", fill=(0, 0, 0, 220), font=f_sub, anchor="ra")
        
    draw.text((wm_x, margin + 18), "CÓDICE CORPORATIVO", fill=(*COLOR_WHITE, 255), font=f_brand, anchor="ra")
    draw.text((wm_x, margin + 37), "DOSSIÊ HISTÓRICO · EPISÓDIO 01", fill=(*COLOR_GRAY, 220), font=f_sub, anchor="ra")
    draw.ellipse([wm_x + 12 - 5, margin + 22, wm_x + 12 + 3, margin + 30], fill=(*COLOR_GOLD, 255))
    
    # 6. Bloco Inferior de Tipografia do Ato (Cinematográfico, alinhado ao centro)
    # Badge do Ato
    badge_w = 320
    badge_h = 36
    badge_x = (WIDTH - badge_w) // 2
    badge_y = HEIGHT - 330
    
    draw.rectangle([badge_x, badge_y, badge_x + badge_w, badge_y + badge_h], fill=(12, 16, 24, 235), outline=(*COLOR_GOLD, 220), width=1)
    draw.rectangle([badge_x, badge_y, badge_x + 5, badge_y + badge_h], fill=(*COLOR_GOLD, 255))
    draw.rectangle([badge_x + badge_w - 5, badge_y, badge_x + badge_w, badge_y + badge_h], fill=(*COLOR_GOLD, 255))
    
    f_badge = get_font(13, bold=True)
    draw.text((WIDTH // 2, badge_y + badge_h // 2), "ATO II · TRANSIÇÃO CAPITULAR", fill=(*COLOR_GOLD, 255), font=f_badge, anchor="mm")
    
    # Título Principal do Ato
    f_title = get_font(52, bold=True, serif=True)
    f_title_sub = get_font(24, bold=True)
    f_desc = get_font(16, bold=False)
    
    title_text = "A GÊNESE & A AUDÁCIA DE BERLIM"
    sub_text = "Da Lavanderia Materna ao Triunfo Olímpico de Jesse Owens"
    desc_text = "1920 — 1936 · O Início da Dinastia Dassler e as 4 Medalhas de Ouro que Humilharam o Regime"
    
    # Sombra reforçada
    for dx, dy in [(-2, 0), (2, 0), (0, -2), (0, 2), (2, 2), (-2, -2), (3, 3)]:
        draw.text((WIDTH // 2 + dx, HEIGHT - 235 + dy), title_text, fill=(0, 0, 0, 255), font=f_title, anchor="mm")
        draw.text((WIDTH // 2 + dx, HEIGHT - 165 + dy), sub_text, fill=(0, 0, 0, 255), font=f_title_sub, anchor="mm")
        draw.text((WIDTH // 2 + dx, HEIGHT - 120 + dy), desc_text, fill=(0, 0, 0, 255), font=f_desc, anchor="mm")
        
    draw.text((WIDTH // 2, HEIGHT - 235), title_text, fill=(*COLOR_WHITE, 255), font=f_title, anchor="mm")
    
    # Linha divisória fina dourada
    draw.line([WIDTH // 2 - 320, HEIGHT - 198, WIDTH // 2 + 320, HEIGHT - 198], fill=(*COLOR_GOLD, 200), width=2)
    # Losango central
    draw.polygon([(WIDTH // 2, HEIGHT - 203), (WIDTH // 2 + 5, HEIGHT - 198),
                  (WIDTH // 2, HEIGHT - 193), (WIDTH // 2 - 5, HEIGHT - 198)], fill=(*COLOR_GOLD, 255))
                  
    draw.text((WIDTH // 2, HEIGHT - 165), sub_text, fill=(*COLOR_AMBER, 255), font=f_title_sub, anchor="mm")
    draw.text((WIDTH // 2, HEIGHT - 120), desc_text, fill=(*COLOR_GRAY, 240), font=f_desc, anchor="mm")
    
    # Barra de segurança e carimbo
    f_stamp = get_font(11, bold=True)
    draw.text((WIDTH // 2, HEIGHT - margin - 18), "• SISTEMA EDITORIAL CÓDICE CORPORATIVO · ARQUIVO N° 02 •", fill=(*COLOR_GRAY, 190), font=f_stamp, anchor="mm")
    
    # 7. Salvar imagem final
    final_img = bg_rgba.convert("RGB")
    
    out_prod = PROD_IMG_DIR / "capa_ato2.jpg"
    final_img.save(out_prod, quality=95)
    print(f"✓ Capa oficial com arte composta salva em: {out_prod}")
    
    out_assets = ASSETS_DIR / "capa_ato2.jpg"
    final_img.save(out_assets, quality=95)
    print(f"✓ Cópia em assets salva em: {out_assets}")

if __name__ == "__main__":
    compose_cover()
