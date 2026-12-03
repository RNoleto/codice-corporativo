"""
Composição das Capas Oficiais dos Atos geradas por IA · Episódio 02
Códice Corporativo
"""

import shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

BASE_DIR = Path(__file__).resolve().parent.parent.parent
BRAIN_DIR = Path.home() / ".gemini" / "antigravity-cli" / "brain" / "53da6a4b-cc3e-412d-aeae-bfa9a561e4d9"
CAPAS_DIR = BASE_DIR / "assets" / "capas" / "ep02"
CAPAS_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1920
HEIGHT = 1080

COLOR_CARMINE = (220, 38, 38)     # #DC2626 Vermelho Carimbo
COLOR_AMBER = (252, 165, 165)     # #FCA5A5 Alerta Suave
COLOR_GOLD = (212, 175, 55)       # #D4AF37 Dourado Metálico
COLOR_WHITE = (248, 250, 252)     # #F8FAFC Branco Platina
COLOR_GRAY = (148, 163, 184)      # #94A3B8 Cinza Dossiê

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
        try:
            return ImageFont.truetype(p, size)
        except:
            pass
    return ImageFont.load_default()

def draw_corner_brackets(draw, x0, y0, x1, y1, arm_len=40, thickness=3, color=COLOR_GOLD):
    draw.line([x0, y0, x0 + arm_len, y0], fill=color, width=thickness)
    draw.line([x0, y0, x0, y0 + arm_len], fill=color, width=thickness)
    draw.line([x1, y0, x1 - arm_len, y0], fill=color, width=thickness)
    draw.line([x1, y0, x1, y0 + arm_len], fill=color, width=thickness)
    draw.line([x0, y1, x0 + arm_len, y1], fill=color, width=thickness)
    draw.line([x0, y1, x0, y1 - arm_len], fill=color, width=thickness)
    draw.line([x1, y1, x1 - arm_len, y1], fill=color, width=thickness)
    draw.line([x1, y1, x1, y1 - arm_len], fill=color, width=thickness)

def fit_to_canvas(img, target_w=WIDTH, target_h=HEIGHT):
    orig_w, orig_h = img.size
    ratio = max(target_w / orig_w, target_h / orig_h)
    new_w, new_h = int(orig_w * ratio), int(orig_h * ratio)
    resized = img.resize((new_w, new_h), Image.Resampling.LANCZOS)
    left = (new_w - target_w) // 2
    top = (new_h - target_h) // 2
    return resized.crop((left, top, left + target_w, top + target_h))

def create_act_cover(act_roman, act_title, act_sub, period, bg_image_path):
    raw_bg = Image.open(bg_image_path).convert("RGB")
    canvas = fit_to_canvas(raw_bg)
    # Escurece suavemente para legibilidade perfeita dos textos do dossiê
    enhancer = ImageEnhance.Brightness(canvas)
    canvas = enhancer.enhance(0.50)
    
    draw = ImageDraw.Draw(canvas)
    margin = 45
    
    draw.rectangle([margin, margin, WIDTH - margin, HEIGHT - margin], outline=(*COLOR_GOLD, 90), width=1)
    draw_corner_brackets(draw, margin, margin, WIDTH - margin, HEIGHT - margin, arm_len=40, thickness=3, color=COLOR_GOLD)
    
    f_meta = get_font(13, bold=True)
    f_brand = get_font(16, bold=True)
    f_badge = get_font(15, bold=True)
    f_title = get_font(52, bold=True, serif=True)
    f_sub = get_font(23, bold=True)
    f_period = get_font(17, bold=False)
    
    # Header
    draw.text((margin + 25 + 2, margin + 22 + 2), "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA", fill=(0, 0, 0), font=f_meta)
    draw.text((margin + 25, margin + 22), "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA", fill=COLOR_GRAY, font=f_meta)
    
    wm_x = WIDTH - margin - 25
    draw.text((wm_x + 2, margin + 18 + 2), "CÓDICE CORPORATIVO", fill=(0, 0, 0), font=f_brand, anchor="ra")
    draw.text((wm_x + 2, margin + 38 + 2), "EPISÓDIO 02 · FERRARI VS. LAMBORGHINI", fill=(0, 0, 0), font=f_meta, anchor="ra")
    draw.text((wm_x, margin + 18), "CÓDICE CORPORATIVO", fill=COLOR_WHITE, font=f_brand, anchor="ra")
    draw.text((wm_x, margin + 38), "EPISÓDIO 02 · FERRARI VS. LAMBORGHINI", fill=COLOR_AMBER, font=f_meta, anchor="ra")
    draw.ellipse([wm_x + 10, margin + 22, wm_x + 18, margin + 30], fill=COLOR_CARMINE)
    
    # Badge
    badge_w = 340
    badge_h = 40
    badge_x = (WIDTH - badge_w) // 2
    badge_y = HEIGHT - 350
    
    draw.rectangle([badge_x, badge_y, badge_x + badge_w, badge_y + badge_h], fill=(12, 16, 24, 240), outline=COLOR_CARMINE, width=1)
    draw.rectangle([badge_x, badge_y, badge_x + 5, badge_y + badge_h], fill=COLOR_CARMINE)
    draw.rectangle([badge_x + badge_w - 5, badge_y, badge_x + badge_w, badge_y + badge_h], fill=COLOR_CARMINE)
    draw.text((WIDTH // 2, badge_y + badge_h // 2), f"ATO {act_roman} · TRANSIÇÃO CAPITULAR", fill=COLOR_GOLD, font=f_badge, anchor="mm")
    
    def draw_shadowed(text, y, font, color, radius=4):
        for dx in range(-radius, radius + 1):
            for dy in range(-radius, radius + 1):
                if abs(dx) + abs(dy) <= radius:
                    draw.text((WIDTH // 2 + dx, y + dy), text, fill=(0, 0, 0), font=font, anchor="mm")
        draw.text((WIDTH // 2, y), text, fill=color, font=font, anchor="mm")
        
    draw_shadowed(act_title.upper(), HEIGHT - 250, f_title, COLOR_WHITE, radius=4)
    draw_shadowed(act_sub, HEIGHT - 180, f_sub, COLOR_AMBER, radius=3)
    draw_shadowed(f"PERÍODO HISTÓRICO: {period}", HEIGHT - 130, f_period, COLOR_GRAY, radius=2)
    
    return canvas

def main():
    print("=======================================================")
    print("🎨 COMPONDO AS 5 CAPAS CAPITULARES OFICIAIS COM BASE EM IA")
    print("=======================================================\n")
    
    # Mapeamento dos arquivos gerados pelo subagent
    raw_ia_files = {
        1: BRAIN_DIR / "capa_ia_ato1_confronto_maranello_1795051947403.jpg",
        2: BRAIN_DIR / "capa_ia_ato2_genese_tratores_1795051970268.jpg",
        3: BRAIN_DIR / "capa_ia_ato3_fabrica_sant_agata_1795052000858.jpg",
        4: BRAIN_DIR / "capa_ia_ato4_milagre_miura_1795052039200.jpg",
        5: BRAIN_DIR / "capa_ia_ato5_vinhas_retiro_1795052076067.jpg",
    }
    
    capas_metadata = {
        1: ("I", "O Gancho Fatal & O Insulto de Maranello", "A Embreagem de 10 Liras e o Confronto com Enzo Ferrari", "1962 · MARANELLO"),
        2: ("II", "A Gênese do Mago dos Tratores", "Da Lama de Renazzo à Revolução dos Tratores Carioca", "1916 — 1962 · CENTO"),
        3: ("III", "A Vingança de Sant'Agata", "A Fábrica Erguida a 30 km e o Recrutamento da Equipe V12", "1963 — 1964 · BOLONHA"),
        4: ("IV", "O Milagre do Miura & O Terror de Enzo", "O Primeiro Supercarro da História e a Humilhação de Maranello", "1966 — 1971 · GENEBRA"),
        5: ("V", "O Retiro do Patriarca & A Lição Moral", "O Adeus Sem Dívidas, as Vinhas de La Fiorita e a Soberba Corporativa", "1973 — PRESENTE · ÚMBRIA"),
    }
    
    for a_num, raw_path in raw_ia_files.items():
        if not raw_path.exists():
            print(f"✗ Arquivo IA não encontrado: {raw_path}")
            continue
            
        # 1. Salva a versão pura gerada por IA
        raw_dest = CAPAS_DIR / f"capa_ato{a_num}_ia_raw.jpg"
        shutil.copy2(raw_path, raw_dest)
        print(f"✓ Capa IA Pura (Ato {a_num}): {raw_dest.name}")
        
        # 2. Gera a versão Oficial do Dossiê Códice Corporativo
        roman, title, sub, per = capas_metadata[a_num]
        cover_img = create_act_cover(roman, title, sub, per, raw_path)
        
        # Salva em assets/capas/ep02/
        asset_dest = CAPAS_DIR / f"capa_ato{a_num}_oficial.jpg"
        cover_img.save(asset_dest, quality=95)
        
        # Salva na pasta de produção do ato
        prod_dest = BASE_DIR / "producao" / "ep02" / f"ato{a_num}" / "imagens" / f"capa_ato{a_num}.jpg"
        prod_dest.parent.mkdir(parents=True, exist_ok=True)
        cover_img.save(prod_dest, quality=95)
        
        print(f"✓ Capa Oficial Códice (Ato {a_num}) salva em {asset_dest.name} e {prod_dest.name}")
        
    print("\n🎉 Todas as 5 Capas Capitulares Oficiais de IA foram compostas e salvas com sucesso!")

if __name__ == "__main__":
    main()
