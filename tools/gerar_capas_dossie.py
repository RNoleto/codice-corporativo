"""
Gerador de Capa de Dossiê Forense & Abertura · Códice Corporativo
Permite criar e customizar capas no estilo 'Mesa de Investigação Forense' (Imagem 2)
com HUD tático, número de arquivo, caso investigado e tipografia oficial.
"""

import os
import shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = Path(__file__).resolve().parent.parent
IMG2_REF = Path.home() / ".gemini" / "antigravity-cli" / "brain" / "a96f7912-b15f-44aa-bf5e-921c271b12e5" / ".user_uploaded" / "uploaded_media_1_1795449569910.jpg"
OUTPUT_DIR = BASE_DIR / "assets" / "identidade"

def get_font(name, size):
    fonts_dir = Path("C:/Windows/Fonts")
    font_map = {
        "georgia_bold": fonts_dir / "georgiab.ttf",
        "georgia": fonts_dir / "georgia.ttf",
        "arial_bold": fonts_dir / "arialbd.ttf",
        "arial": fonts_dir / "arial.ttf",
        "consolas": fonts_dir / "consola.ttf",
    }
    p = font_map.get(name, fonts_dir / "arialbd.ttf")
    if p.exists():
        return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()

def copy_master_assets():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    # 1. Copia referências oficiais
    ref1_src = Path.home() / ".gemini" / "antigravity-cli" / "brain" / "a96f7912-b15f-44aa-bf5e-921c271b12e5" / ".user_uploaded" / "uploaded_media_0_1795449569910.jpg"
    ref2_src = IMG2_REF

    if ref1_src.exists():
        shutil.copy2(str(ref1_src), str(OUTPUT_DIR / "identidade_visual_escritorio_master.jpg"))
        print("✓ Imagem 1 salva como identidade_visual_escritorio_master.jpg")

    if ref2_src.exists():
        shutil.copy2(str(ref2_src), str(OUTPUT_DIR / "capa_dossie_mesa_forense_master.jpg"))
        print("✓ Imagem 2 salva como capa_dossie_mesa_forense_master.jpg")

def gerar_capa_dossie_personalizada(ep_num="010", caso="OPENAI vs ELON MUSK", titulo="A BATALHA PELO MONOPÓLIO DA INTELIGÊNCIA ARTIFICIAL", output_path=None):
    """
    Gera uma versão customizada com HUD tático a partir do template da mesa forense.
    """
    if not IMG2_REF.exists():
        print("Template base não encontrado.")
        return

    base = Image.open(IMG2_REF).convert("RGBA").resize((1920, 1080), Image.Resampling.LANCZOS)
    draw = ImageDraw.Draw(base)

    # Fontes
    font_hud_top = get_font("consolas", 12)
    font_brand = get_font("georgia_bold", 30)
    font_sub = get_font("consolas", 12)

    # 1. Faixa/HUD Inferior elegante
    bottom_y = 960
    # Retângulo semitransparente escuro
    overlay = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    d_ov = ImageDraw.Draw(overlay)
    d_ov.rectangle([(0, bottom_y - 20), (1920, 1080)], fill=(8, 8, 12, 220))
    d_ov.line([(0, bottom_y - 20), (1920, bottom_y - 20)], fill=(153, 27, 27, 240), width=2)
    base = Image.alpha_composite(base, overlay)
    draw = ImageDraw.Draw(base)

    brand_text = "CÓDICE CORPORATIVO"
    bw = font_brand.getlength(brand_text)
    draw.text(((1920 - bw) // 2, bottom_y - 10), brand_text, font=font_brand, fill=(255, 255, 255))

    ep_info = f"ARQUIVO {ep_num} · {caso.upper()} · {titulo.upper()}"
    iw = font_sub.getlength(ep_info)
    draw.text(((1920 - iw) // 2, bottom_y + 35), ep_info, font=font_sub, fill=(248, 113, 113))

    # 2. HUD Superior Tático
    top_y = 35
    tag_left = f"• DOSSIÊ CLASSIFICADO  |  ARQUIVO {ep_num} · CASO {caso.upper()}"
    tag_right = "SISTEMA INVESTIGATIVO · CÓDICE CORPORATIVO"
    
    draw.rectangle([(25, top_y - 10), (1920 - 25, top_y + 25)], fill=(10, 10, 14, 180), outline=(153, 27, 27, 200), width=1)
    draw.text((45, top_y - 2), tag_left, font=font_hud_top, fill=(254, 202, 202))
    
    rw = font_hud_top.getlength(tag_right)
    draw.text((1920 - 45 - rw, top_y - 2), tag_right, font=font_hud_top, fill=(148, 163, 184))

    if output_path is None:
        output_path = OUTPUT_DIR / f"capa_dossie_ep{ep_num.lower()}_customizada.jpg"

    base.convert("RGB").save(str(output_path), quality=96)
    print(f"✓ Capa de Dossiê customizada gerada: {output_path.name}")
    return output_path

if __name__ == "__main__":
    copy_master_assets()
    gerar_capa_dossie_personalizada()
