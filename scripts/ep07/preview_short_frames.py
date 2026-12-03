"""
Preview dos Frames Principais do Short 9:16 · Episódio 07: EA vs. Take-Two
Gera 1 frame representativo de cada uma das 6 cenas para conferência visual.
"""

from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

BASE = Path(__file__).resolve().parent.parent.parent
SHORTS_DIR = BASE / "producao" / "ep07" / "shorts"
PREVIEW_DIR = SHORTS_DIR / "preview_frames"
PREVIEW_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1080
HEIGHT = 1920

# Cores
COLOR_CARMINE = (220, 38, 38)
COLOR_GOLD = (255, 234, 0)
COLOR_AMBER = (252, 165, 165)
COLOR_WHITE = (248, 250, 252)
COLOR_GRAY = (148, 163, 184)
COLOR_DARK_BG = (10, 14, 22, 240)
COLOR_BADGE_BG = (22, 28, 38, 245)

font_sub_path = r"C:\Windows\Fonts\impact.ttf"
font_wm_path = r"C:\Windows\Fonts\segoeuib.ttf"

font_wm_main = ImageFont.truetype(font_wm_path, 26)
font_wm_sub = ImageFont.truetype(font_wm_path, 16)
font_badge = ImageFont.truetype(font_wm_path, 22)
font_subtitle = ImageFont.truetype(font_sub_path, 50)
font_cta_btn = ImageFont.truetype(font_wm_path, 26)
font_cta_sub = ImageFont.truetype(font_wm_path, 18)

# Logo oficial
logo_path = BASE / "assets" / "logo" / "logo_wm_64.png"
if not logo_path.exists():
    logo_path = BASE / "assets" / "logo" / "logo_oficial.png"
logo_img = Image.open(logo_path).convert("RGBA").resize((60, 60), Image.Resampling.LANCZOS)

def draw_top_watermark(canvas):
    """Desenha a marca d'água oficial no topo."""
    # Logo
    canvas.paste(logo_img, (50, 65), logo_img)
    draw = ImageDraw.Draw(canvas)
    
    # Texto
    draw.text((125, 78), "CÓDICE CORPORATIVO", fill=COLOR_WHITE, font=font_wm_main)
    draw.text((125, 108), "DOSSIÊ DE INVESTIGAÇÃO · CASO REAL", fill=COLOR_AMBER, font=font_wm_sub)
    
    # Linha sutil separadora
    draw.line([(50, 140), (WIDTH - 50, 140)], fill=(*COLOR_CARMINE, 120), width=1)

def draw_scene_tag(canvas, tag_text):
    """Desenha o badge do capítulo / gancho da cena."""
    draw = ImageDraw.Draw(canvas)
    bbox = draw.textbbox((0, 0), tag_text, font=font_badge)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    
    pad_x, pad_y = 28, 12
    box_w = tw + pad_x * 2
    box_h = th + pad_y * 2
    box_x = (WIDTH - box_w) // 2
    box_y = 160
    
    # Sombra
    draw.rounded_rectangle([box_x + 3, box_y + 3, box_x + box_w + 3, box_y + box_h + 3], radius=8, fill=(0, 0, 0, 180))
    # Caixa
    draw.rounded_rectangle([box_x, box_y, box_x + box_w, box_y + box_h], radius=8, fill=COLOR_BADGE_BG, outline=COLOR_CARMINE, width=2)
    # Texto
    draw.text((WIDTH // 2, box_y + box_h // 2), tag_text, fill=COLOR_GOLD, font=font_badge, anchor="mm")

def draw_subtitle_lines(canvas, line1_segments, line2_segments, y_center=1560):
    """Desenha as 2 linhas de legenda cinética com destaque de cores."""
    draw = ImageDraw.Draw(canvas)
    lines = [line1_segments, line2_segments]
    line_spacing = 65
    
    start_y = y_center - (len(lines) - 1) * line_spacing // 2
    
    for i, segments in enumerate(lines):
        cy = start_y + i * line_spacing
        total_w = sum(draw.textbbox((0, 0), txt, font=font_subtitle)[2] for txt, _ in segments)
        cur_x = (WIDTH - total_w) // 2
        
        for txt, col in segments:
            w = draw.textbbox((0, 0), txt, font=font_subtitle)[2]
            # Stroke 360 graus
            for dx in range(-4, 5):
                for dy in range(-4, 5):
                    if dx*dx + dy*dy <= 16:
                        draw.text((cur_x + dx, cy + dy), txt, font=font_subtitle, fill=(0, 0, 0, 255), anchor="lm")
            # Texto colorido
            draw.text((cur_x, cy), txt, font=font_subtitle, fill=col, anchor="lm")
            cur_x += w

def draw_bottom_cta(canvas, pulse_scale=1.0):
    """Desenha a barra inferior de CTA apontando para o Vídeo Relacionado."""
    draw = ImageDraw.Draw(canvas)
    
    box_w = 880
    box_h = 95
    box_x = (WIDTH - box_w) // 2
    box_y = 1720
    
    # Sombra
    draw.rounded_rectangle([box_x + 4, box_y + 4, box_x + box_w + 4, box_y + box_h + 4], radius=12, fill=(0, 0, 0, 200))
    # Caixa dourada/carmim de alto contraste
    draw.rounded_rectangle([box_x, box_y, box_x + box_w, box_y + box_h], radius=12, fill=(18, 22, 32, 245), outline=COLOR_GOLD, width=3)
    
    # Seta e textos
    draw.text((WIDTH // 2, box_y + 32), "👇 TOQUE NO VÍDEO RELACIONADO ABAIXO", fill=COLOR_GOLD, font=font_cta_btn, anchor="mm")
    draw.text((WIDTH // 2, box_y + 68), "ASSISTA AO DOCUMENTÁRIO COMPLETO (6 MINUTOS)", fill=COLOR_WHITE, font=font_cta_sub, anchor="mm")

def build_scene_frame(img_path, badge_text, line1, line2, face_first=False, is_cta=False):
    canvas = Image.new("RGBA", (WIDTH, HEIGHT), (10, 12, 18, 255))
    
    # 1. Carrega imagem original
    orig_img = Image.open(img_path).convert("RGBA")
    
    # 2. Fundo Documentário Ambient Canvas (Blurred & Darkened)
    # Redimensiona para cobrir toda a tela vertical 1080x1920
    bg_ratio = max(WIDTH / orig_img.width, HEIGHT / orig_img.height)
    bg_w, bg_h = int(orig_img.width * bg_ratio), int(orig_img.height * bg_ratio)
    bg_im = orig_img.resize((bg_w, bg_h), Image.Resampling.BILINEAR)
    bg_crop_x = (bg_w - WIDTH) // 2
    bg_crop_y = (bg_h - HEIGHT) // 2
    bg_cropped = bg_im.crop((bg_crop_x, bg_crop_y, bg_crop_x + WIDTH, bg_crop_y + HEIGHT))
    # Blur
    bg_blurred = bg_cropped.filter(ImageFilter.GaussianBlur(35))
    # Escurecimento (overlay preto translúcido 50%)
    dark_overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 130))
    canvas.paste(bg_blurred, (0, 0))
    canvas.alpha_composite(dark_overlay)
    
    # 3. Imagem em primeiro plano
    if face_first:
        # Se for retrato vertical (ex: Strauss Zelnick ou John Riccitiello)
        # Enquadramento Face-First preservando cabeça íntegra
        fg_w = 980
        scale = fg_w / orig_img.width
        fg_h = int(orig_img.height * scale)
        fg_resized = orig_img.resize((fg_w, fg_h), Image.Resampling.LANCZOS)
        
        # Se fg_h for muito alto, limita para a área visível y = 240 a 1400 (altura max 1160)
        max_h = 1140
        if fg_h > max_h:
            # Preserva o topo (rosto) e corta a base
            fg_cropped = fg_resized.crop((0, 0, fg_w, max_h))
            fg_h = max_h
        else:
            fg_cropped = fg_resized
            
        fg_x = (WIDTH - fg_w) // 2
        fg_y = 250 + (1140 - fg_h) // 2
        
        # Moldura com sombra
        draw_c = ImageDraw.Draw(canvas)
        draw_c.rectangle([fg_x + 6, fg_y + 6, fg_x + fg_w + 6, fg_y + fg_h + 6], fill=(0, 0, 0, 190))
        canvas.paste(fg_cropped, (fg_x, fg_y), fg_cropped)
        draw_c.rectangle([fg_x, fg_y, fg_x + fg_w, fg_y + fg_h], outline=COLOR_CARMINE, width=2)
        
    else:
        # Imagem 16:9 tradicional (ex: 1280x720 ou 1920x1080)
        fg_w = 1000
        scale = fg_w / orig_img.width
        fg_h = int(orig_img.height * scale)
        fg_resized = orig_img.resize((fg_w, fg_h), Image.Resampling.LANCZOS)
        
        fg_x = (WIDTH - fg_w) // 2
        fg_y = 260 + (1120 - fg_h) // 2
        
        # Moldura com sombra e cantoneiras
        draw_c = ImageDraw.Draw(canvas)
        draw_c.rectangle([fg_x + 8, fg_y + 8, fg_x + fg_w + 8, fg_y + fg_h + 8], fill=(0, 0, 0, 210))
        canvas.paste(fg_resized, (fg_x, fg_y), fg_resized)
        draw_c.rectangle([fg_x, fg_y, fg_x + fg_w, fg_y + fg_h], outline=(*COLOR_CARMINE, 200), width=2)
        
    # 4. Elementos de Interface
    draw_top_watermark(canvas)
    draw_scene_tag(canvas, badge_text)
    draw_subtitle_lines(canvas, line1, line2, y_center=1530)
    
    if is_cta:
        draw_bottom_cta(canvas)
    else:
        # Mini barra de branding / chamada
        draw_c = ImageDraw.Draw(canvas)
        draw_c.text((WIDTH // 2, 1780), "CÓDICE CORPORATIVO · CASO REAL", fill=COLOR_GRAY, font=font_cta_sub, anchor="mm")
        
    return canvas.convert("RGB")

def main():
    print("🎨 Gerando preview dos 6 frames do Short 9:16...")
    
    scenes_data = [
        (
            1,
            BASE / "producao" / "ep07" / "acervo_bruto" / "gta_iv_vs_ea_illustration_raw.jpg",
            "OFERTA DE US$ 2 BILHÕES",
            [("EM 2008, A DONA DO FIFA ", COLOR_WHITE), ("COLOCOU", COLOR_WHITE)],
            [("US$ 2 BILHÕES ", COLOR_GOLD), ("NA MESA!", COLOR_WHITE)],
            False,
            False
        ),
        (
            2,
            BASE / "producao" / "ep07" / "acervo_bruto" / "john_riccitiello_stage.jpg",
            "O ULTIMATO DE WALL STREET",
            [("A ", COLOR_WHITE), ("ELECTRONIC ARTS ", COLOR_GOLD), ("DEU UM ULTIMATO:", COLOR_WHITE)],
            [("ACEITEM OS 2 BI OU ", COLOR_WHITE), ("VAMOS ESMAGAR VOCÊS!", COLOR_CARMINE)],
            True,
            False
        ),
        (
            3,
            BASE / "producao" / "ep07" / "acervo_bruto" / "strauss_zelnick_portrait.jpg",
            "A RECUSA HISTÓRICA",
            [("O PRESIDENTE ", COLOR_WHITE), ("STRAUSS ZELNICK", COLOR_GOLD)],
            [("RASGOU A PROPOSTA ", COLOR_CARMINE), ("E DISSE NÃO!", COLOR_WHITE)],
            True,
            False
        ),
        (
            4,
            BASE / "producao" / "ep07" / "acervo_bruto" / "gta4_launch_las_vegas.jpg",
            "US$ 500 MILHÕES EM 24H",
            [("EM APENAS ", COLOR_WHITE), ("24 HORAS", COLOR_GOLD), (", O GTA 4", COLOR_WHITE)],
            [("FATUROU ", COLOR_WHITE), ("US$ 500 MILHÕES!", COLOR_GOLD)],
            False,
            False
        ),
        (
            5,
            BASE / "producao" / "ep07" / "imagens" / "c5_c.jpg",
            "DE 2 BI PARA 30 BILHÕES",
            [("A DONA DO GTA ", COLOR_WHITE), ("HUMILHOU A EA", COLOR_GOLD)],
            [("E HOJE VALE ", COLOR_WHITE), ("MAIS DE 30 BILHÕES!", COLOR_GOLD)],
            False,
            False
        ),
        (
            6,
            BASE / "episodios" / "ep07_a_recusa_de_2_bilhoes" / "thumbnails" / "thumbnail_ep07_youtube.jpg",
            "DOCUMENTÁRIO COMPLETO",
            [("A HISTÓRIA COMPLETA DESSA GUERRA", COLOR_WHITE)],
            [("ESTÁ NO ", COLOR_WHITE), ("VÍDEO RELACIONADO 👇", COLOR_GOLD)],
            False,
            True
        )
    ]
    
    for idx, path, badge, l1, l2, ff, cta in scenes_data:
        frame = build_scene_frame(path, badge, l1, l2, face_first=ff, is_cta=cta)
        out_p = PREVIEW_DIR / f"frame_cena_{idx}.jpg"
        frame.save(out_p, quality=95)
        print(f"✓ Frame {idx} salvo: {out_p.name}")
        
    print("\n🎉 Todos os 6 frames de preview foram gerados com sucesso!")

if __name__ == "__main__":
    main()
