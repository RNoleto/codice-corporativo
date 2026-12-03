"""
Processador de Identidade Oficial · Códice Corporativo
Gera PFP 800x800, Preview Circular e Marca-d'água 150x150 para:
1. Carimbo Dossiê Secreto (Confidencial)
"""

import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets" / "identidade"

concepts = [
    {
        "id": "carimbo",
        "raw": "raw_classified_stamp.jpg",
        "name": "Carimbo Dossiê Secreto (Confidencial)",
        "ring_color": (210, 45, 45, 255),
        "tag_bg": (160, 30, 30, 240)
    }
]

def process():
    for c in concepts:
        cid = c["id"]
        raw_path = ASSETS_DIR / c["raw"]
        if not raw_path.exists():
            print(f"Arquivo não encontrado: {raw_path}")
            continue
        
        img = Image.open(raw_path).convert("RGB")
        w, h = img.size
        min_side = min(w, h)
        cx, cy = w // 2, h // 2
        img_sq = img.crop((cx - min_side // 2, cy - min_side // 2, cx + min_side // 2, cy + min_side // 2))
        
        # 1. Foto de perfil 800x800
        pfp_800 = img_sq.resize((800, 800), Image.Resampling.LANCZOS)
        enh_c = ImageEnhance.Contrast(pfp_800).enhance(1.08)
        enh_s = ImageEnhance.Sharpness(enh_c).enhance(1.15)
        pfp_out = ASSETS_DIR / f"foto_perfil_{cid}_800x800.jpg"
        enh_s.save(pfp_out, quality=98)
        print(f"✓ Salvo PFP 800x800: {pfp_out.name}")
        
        # 2. Preview circular recortado
        mask = Image.new("L", (800, 800), 0)
        d_m = ImageDraw.Draw(mask)
        d_m.ellipse((8, 8, 792, 792), fill=255)
        
        ring = Image.new("RGBA", (800, 800), (0, 0, 0, 0))
        d_r = ImageDraw.Draw(ring)
        d_r.ellipse((8, 8, 792, 792), outline=c["ring_color"], width=5)
        
        circle_pfp = Image.new("RGBA", (800, 800), (0, 0, 0, 0))
        circle_pfp.paste(enh_s, (0, 0), mask=mask)
        circle_pfp.alpha_composite(ring)
        circle_out = ASSETS_DIR / f"preview_circular_{cid}.png"
        circle_pfp.save(circle_out)
        print(f"✓ Salvo Preview Circular: {circle_out.name}")
        
        # 3. Marca-d'água 150x150 PNG transparente
        wm_150 = enh_s.resize((150, 150), Image.Resampling.LANCZOS)
        wm_mask = Image.new("L", (150, 150), 0)
        d_wm = ImageDraw.Draw(wm_mask)
        d_wm.ellipse((3, 3, 147, 147), fill=255)
        
        wm_ring = Image.new("RGBA", (150, 150), (0, 0, 0, 0))
        d_wr = ImageDraw.Draw(wm_ring)
        d_wr.ellipse((3, 3, 147, 147), outline=c["ring_color"], width=2)
        
        # Selo de ação "INSCREVER"
        sub_tag = Image.new("RGBA", (150, 150), (0, 0, 0, 0))
        d_tag = ImageDraw.Draw(sub_tag)
        d_tag.rectangle([25, 118, 125, 140], fill=c["tag_bg"], outline=c["ring_color"], width=1)
        
        try:
            f_sub = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 10)
        except:
            f_sub = ImageFont.load_default()
            
        tb = d_tag.textbbox((0, 0), "INSCREVER", font=f_sub)
        tw = tb[2] - tb[0]
        d_tag.text(((150 - tw) // 2, 123), "INSCREVER", fill=(255, 255, 255, 255), font=f_sub)
        
        wm_final = Image.new("RGBA", (150, 150), (0, 0, 0, 0))
        wm_final.paste(wm_150, (0, 0), mask=wm_mask)
        wm_final.alpha_composite(wm_ring)
        wm_final.alpha_composite(sub_tag)
        
        wm_out = ASSETS_DIR / f"marca_dagua_{cid}_150x150.png"
        wm_final.save(wm_out)
        print(f"✓ Salvo Marca-d'água: {wm_out.name}")

if __name__ == "__main__":
    process()
