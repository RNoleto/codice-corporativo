"""
Gerador Especializado de Thumbnails GTA IV vs. EA Games · Episódio 07
Códice Corporativo
Gera 4 variações de miniatura baseadas na arte vetorial autêntica estilo GTA IV / Rockstar Games.
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance
import sys

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR))
from tools.google_drive_manager import GoogleDriveManager

EP_DIR = BASE_DIR / "producao" / "ep07"
THUMBS_DIR = EP_DIR / "thumbnails"
RAW_IMG_PATH = Path(r"C:\Users\ramon\.gemini\antigravity-cli\brain\49eadb30-05f3-4f2d-8c1c-f666b869a302\gta_iv_rockstar_vs_ea_thumbnail_1795297069280.jpg")

THUMBS_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1280
HEIGHT = 720

COLOR_GOLD = (255, 234, 0)      # #FFEA00 Hi-Vis Yellow
COLOR_CARMINE = (220, 38, 38)   # Bright Red
COLOR_WHITE = (255, 255, 255)
COLOR_BLACK = (0, 0, 0)
COLOR_BLUE = (14, 165, 233)     # Cyan/Tech Blue
COLOR_ORANGE = (249, 115, 22)   # GTA IV Amber Orange

def get_font(size):
    font_paths = [
        r"C:\Windows\Fonts\impact.ttf",
        r"C:\Windows\Fonts\arialbd.ttf",
        r"C:\Windows\Fonts\segoeuib.ttf"
    ]
    for p in font_paths:
        if Path(p).exists():
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()

def draw_text_3d(draw, text, x, y, font, fill_color, stroke_color=COLOR_BLACK, stroke_width=8, shadow_depth=6, anchor="mm"):
    # Sombra 3D projetada para baixo e direita
    for d in range(1, shadow_depth + 1):
        draw.text((x + d, y + d + 3), text, font=font, fill=COLOR_BLACK, anchor=anchor)
        
    # Contorno espesso (stroke)
    for ox in range(-stroke_width, stroke_width + 1):
        for oy in range(-stroke_width, stroke_width + 1):
            if ox * ox + oy * oy <= stroke_width * stroke_width:
                draw.text((x + ox, y + oy), text, font=font, fill=stroke_color, anchor=anchor)
                
    # Texto frontal
    draw.text((x, y), text, font=font, fill=fill_color, anchor=anchor)

def prepare_base_canvas():
    """Carrega a imagem gerada no estilo GTA IV e ajusta saturação/contraste para YouTube Feed."""
    if not RAW_IMG_PATH.exists():
        raise FileNotFoundError(f"Imagem base não encontrada em {RAW_IMG_PATH}")
        
    img = Image.open(RAW_IMG_PATH).convert("RGB")
    img = ImageOps.fit(img, (WIDTH, HEIGHT), centering=(0.5, 0.5))
    
    # Realce sutil de contraste e saturação (estilo capa de jogo eletrônico)
    enh_c = ImageEnhance.Contrast(img)
    img = enh_c.enhance(1.12)
    enh_s = ImageEnhance.Color(img)
    img = enh_s.enhance(1.18)
    
    return img

def add_top_tag(canvas, text="HISTÓRIA REAL"):
    draw = ImageDraw.Draw(canvas)
    tag_w, tag_h = 240, 38
    tx = (WIDTH - tag_w) // 2
    draw.rounded_rectangle([tx, 20, tx + tag_w, 20 + tag_h], radius=6, fill=(8, 12, 18, 240), outline=COLOR_GOLD, width=2)
    draw.text((WIDTH // 2, 38), text, font=get_font(20), fill=COLOR_GOLD, anchor="mm")

def generate_option_1_a_recusa(base_img):
    """Opção 1: 'A RECUSA DE 2 BILHÕES' + GTA IV VS EA"""
    im = base_img.copy()
    draw = ImageDraw.Draw(im)
    add_top_tag(im, "HISTÓRIA REAL")
    
    # Badges nos cantos inferiores
    # Lado Esquerdo: GTA IV / ROCKSTAR
    draw.rounded_rectangle([30, HEIGHT - 110, 420, HEIGHT - 45], radius=8, fill=(10, 14, 22, 240), outline=COLOR_ORANGE, width=3)
    draw.text((225, HEIGHT - 78), "⭐ ROCKSTAR GAMES", font=get_font(25), fill=COLOR_WHITE, anchor="mm")
    
    # Lado Direito: EA GAMES / US$ 2 BILHÕES
    draw.rounded_rectangle([WIDTH - 420, HEIGHT - 110, WIDTH - 30, HEIGHT - 45], radius=8, fill=(10, 14, 22, 240), outline=COLOR_CARMINE, width=3)
    draw.text((WIDTH - 225, HEIGHT - 78), "ELECTRONIC ARTS 🚨", font=get_font(25), fill=COLOR_WHITE, anchor="mm")
    
    # Tipografia Central Superior e Média
    draw_text_3d(draw, "A RECUSA", WIDTH // 2, 130, get_font(88), COLOR_WHITE, stroke_width=9, shadow_depth=8)
    draw_text_3d(draw, "DE 2 BILHÕES", WIDTH // 2, 220, get_font(98), COLOR_GOLD, stroke_width=10, shadow_depth=8)
    
    # Faixa Central 'GTA IV VS EA'
    sub_w, sub_h = 560, 48
    sx = (WIDTH - sub_w) // 2
    sy = 290
    draw.rounded_rectangle([sx, sy, sx + sub_w, sy + sub_h], radius=8, fill=(185, 28, 28, 240), outline=COLOR_GOLD, width=3)
    draw.text((WIDTH // 2, sy + sub_h // 2), "A DONA DO GTA HUMILHOU A EA", font=get_font(26), fill=COLOR_WHITE, anchor="mm")
    
    out_path = THUMBS_DIR / "thumb_gta4_ea_opcao1_a_recusa.jpg"
    im.save(out_path, "JPEG", quality=95)
    print(f"✓ Opção 1 gerada: {out_path.name}")
    return im

def generate_option_2_gta_vs_ea(base_img):
    """Opção 2: 'GTA IV VS EA' (Confronto Direto Brutal)"""
    im = base_img.copy()
    draw = ImageDraw.Draw(im)
    add_top_tag(im, "CASO REAL · 2008")
    
    # Badges nos cantos inferiores
    draw.rounded_rectangle([30, HEIGHT - 110, 460, HEIGHT - 45], radius=8, fill=(10, 14, 22, 240), outline=COLOR_GOLD, width=3)
    draw.text((245, HEIGHT - 78), "CRIOU O GTA IV", font=get_font(26), fill=COLOR_GOLD, anchor="mm")
    
    draw.rounded_rectangle([WIDTH - 460, HEIGHT - 110, WIDTH - 30, HEIGHT - 45], radius=8, fill=(10, 14, 22, 240), outline=COLOR_CARMINE, width=3)
    draw.text((WIDTH - 245, HEIGHT - 78), "TENTOU ENGOLIR A ROCKSTAR", font=get_font(23), fill=COLOR_WHITE, anchor="mm")
    
    # Título Central Brutal
    draw_text_3d(draw, "GTA IV", (WIDTH // 2) - 170, 140, get_font(95), COLOR_GOLD, stroke_width=9, shadow_depth=8)
    draw_text_3d(draw, "VS", WIDTH // 2, 140, get_font(75), COLOR_CARMINE, stroke_width=8, shadow_depth=7)
    draw_text_3d(draw, "EA", (WIDTH // 2) + 160, 140, get_font(95), COLOR_WHITE, stroke_width=9, shadow_depth=8)
    
    draw_text_3d(draw, "HUMILHOU A EA", WIDTH // 2, 245, get_font(92), COLOR_GOLD, stroke_width=10, shadow_depth=8)
    
    out_path = THUMBS_DIR / "thumb_gta4_ea_opcao2_duelo.jpg"
    im.save(out_path, "JPEG", quality=95)
    print(f"✓ Opção 2 gerada: {out_path.name}")
    return im

def generate_option_3_nunca_venda(base_img):
    """Opção 3: 'NUNCA VENDA O GTA' (Curiosidade Máxima)"""
    im = base_img.copy()
    draw = ImageDraw.Draw(im)
    add_top_tag(im, "INVESTIGAÇÃO CORPORATIVA")
    
    # Badges inferiores
    draw.rounded_rectangle([30, HEIGHT - 100, 480, HEIGHT - 45], radius=8, fill=(10, 14, 22, 240), outline=COLOR_GOLD, width=3)
    draw.text((255, HEIGHT - 72), "O IMPÉRIO DE 30 BILHÕES", font=get_font(23), fill=COLOR_GOLD, anchor="mm")
    
    draw.rounded_rectangle([WIDTH - 480, HEIGHT - 100, WIDTH - 30, HEIGHT - 45], radius=8, fill=(10, 14, 22, 240), outline=COLOR_CARMINE, width=3)
    draw.text((WIDTH - 255, HEIGHT - 72), "O MAIOR FRACASSO DA EA", font=get_font(23), fill=COLOR_WHITE, anchor="mm")
    
    draw_text_3d(draw, "NUNCA VENDA", WIDTH // 2, 130, get_font(92), COLOR_WHITE, stroke_width=9, shadow_depth=8)
    draw_text_3d(draw, "O SEU JOGO", WIDTH // 2, 225, get_font(98), COLOR_GOLD, stroke_width=10, shadow_depth=8)
    
    # Badge Chamada
    sub_w, sub_h = 580, 46
    sx = (WIDTH - sub_w) // 2
    sy = 295
    draw.rounded_rectangle([sx, sy, sx + sub_w, sy + sub_h], radius=8, fill=(16, 24, 38, 240), outline=COLOR_GOLD, width=2)
    draw.text((WIDTH // 2, sy + sub_h // 2), "RECUSARAM US$ 2.000.000.000 DA EA", font=get_font(23), fill=COLOR_GOLD, anchor="mm")
    
    out_path = THUMBS_DIR / "thumb_gta4_ea_opcao3_nunca_venda.jpg"
    im.save(out_path, "JPEG", quality=95)
    print(f"✓ Opção 3 gerada: {out_path.name}")
    return im

def generate_option_4_art_clean(base_img):
    """Opção 4: Arte Limpa Estilo GTA IV com Identificação Minimalista de Marcas"""
    im = base_img.copy()
    draw = ImageDraw.Draw(im)
    add_top_tag(im, "CÓDICE CORPORATIVO · CASO #07")
    
    # Logos estilizados nos cantos inferiores
    draw.rounded_rectangle([40, HEIGHT - 110, 380, HEIGHT - 45], radius=8, fill=(10, 14, 22, 230), outline=COLOR_ORANGE, width=3)
    draw.text((210, HEIGHT - 78), "GTA IV / ROCKSTAR", font=get_font(26), fill=COLOR_WHITE, anchor="mm")
    
    draw.rounded_rectangle([WIDTH - 380, HEIGHT - 110, WIDTH - 40, HEIGHT - 45], radius=8, fill=(10, 14, 22, 230), outline=COLOR_CARMINE, width=3)
    draw.text((WIDTH - 210, HEIGHT - 78), "EA GAMES / OPA", font=get_font(26), fill=COLOR_WHITE, anchor="mm")
    
    # Título no topo elegante
    draw_text_3d(draw, "A RECUSA DE 2 BILHÕES", WIDTH // 2, 120, get_font(72), COLOR_GOLD, stroke_width=8, shadow_depth=6)
    
    out_path = THUMBS_DIR / "thumb_gta4_ea_opcao4_art_clean.jpg"
    im.save(out_path, "JPEG", quality=95)
    print(f"✓ Opção 4 gerada: {out_path.name}")
    return im

def main():
    print("🎨 Gerando pacote de Thumbnails estilo GTA IV vs. EA Games...")
    base_img = prepare_base_canvas()
    
    # Salva também a arte crua 16:9 em acervo_bruto
    raw_dest = EP_DIR / "acervo_bruto" / "gta_iv_vs_ea_illustration_raw.jpg"
    base_img.save(raw_dest, "JPEG", quality=95)
    
    t1 = generate_option_1_a_recusa(base_img)
    t2 = generate_option_2_gta_vs_ea(base_img)
    t3 = generate_option_3_nunca_venda(base_img)
    t4 = generate_option_4_art_clean(base_img)
    
    # Define Opção 1 como miniatura oficial do YouTube do episódio
    oficial_dest = BASE_DIR / "thumbnail_ep07_youtube.jpg"
    t1.save(oficial_dest, "JPEG", quality=95)
    print(f"🌟 Miniatura Oficial salva em: {oficial_dest}")
    
    # Upload para o Google Drive
    print("\n☁️ Enviando as novas miniaturas GTA IV vs EA para o Google Drive...")
    manager = GoogleDriveManager()
    manager.authenticate()
    ep_folder_id = "1nREhEvIHee3FsZXsC2LqmbL6vxLg7YUu"
    
    manager.upload_file(oficial_dest, ep_folder_id, custom_name="thumbnail_ep07_oficial_gta4_vs_ea.jpg")
    manager.upload_file(THUMBS_DIR / "thumb_gta4_ea_opcao1_a_recusa.jpg", ep_folder_id, custom_name="thumb_gta4_ea_opcao1_a_recusa.jpg")
    manager.upload_file(THUMBS_DIR / "thumb_gta4_ea_opcao2_duelo.jpg", ep_folder_id, custom_name="thumb_gta4_ea_opcao2_duelo.jpg")
    manager.upload_file(THUMBS_DIR / "thumb_gta4_ea_opcao3_nunca_venda.jpg", ep_folder_id, custom_name="thumb_gta4_ea_opcao3_nunca_venda.jpg")
    manager.upload_file(THUMBS_DIR / "thumb_gta4_ea_opcao4_art_clean.jpg", ep_folder_id, custom_name="thumb_gta4_ea_opcao4_art_clean.jpg")
    
    print("\n🎉 Todas as miniaturas estilo GTA IV e EA foram geradas e enviadas ao Google Drive!")
    print(f"🔗 Link da Pasta no Drive: https://drive.google.com/drive/folders/{ep_folder_id}")

if __name__ == "__main__":
    main()
