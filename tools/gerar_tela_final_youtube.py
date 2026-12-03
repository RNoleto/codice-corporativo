"""
Gerador de Tela Final Padrão (End Screen / Outro) · Códice Corporativo
Cria a tela de encerramento em 1920x1080 compatível com os elementos interativos do YouTube:
- Slot 1 (16:9): Próximo Dossiê Recomendado
- Slot 2 (16:9): Melhor para o Espectador / Playlist
- Slot 3 (Círculo): Botão oficial de Inscrição no Canal
- Tríade de CTA (Like, Comentário e Notificações)
"""

import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE_DIR = Path(__file__).resolve().parent.parent
IMG_REF_PATH = Path.home() / ".gemini" / "antigravity-cli" / "brain" / "a96f7912-b15f-44aa-bf5e-921c271b12e5" / ".user_uploaded" / "uploaded_media_0_1795449569910.jpg"
LOGO_PATH = BASE_DIR / "assets" / "logo" / "logo_140.png"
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

def draw_corner_brackets(draw, x0, y0, x1, y1, length=24, color=(234, 179, 8, 220), width=3):
    # Superior Esquerdo
    draw.line([(x0, y0), (x0 + length, y0)], fill=color, width=width)
    draw.line([(x0, y0), (x0, y0 + length)], fill=color, width=width)
    # Superior Direito
    draw.line([(x1, y0), (x1 - length, y0)], fill=color, width=width)
    draw.line([(x1, y0), (x1, y0 + length)], fill=color, width=width)
    # Inferior Esquerdo
    draw.line([(x0, y1), (x0 + length, y1)], fill=color, width=width)
    draw.line([(x0, y1), (x0, y1 - length)], fill=color, width=width)
    # Inferior Direito
    draw.line([(x1, y1), (x1 - length, y1)], fill=color, width=width)
    draw.line([(x1, y1), (x1, y1 - length)], fill=color, width=width)

def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    print("Gerando Tela Final Padrão (End Screen 1080p)...")

    # 1. Carrega e prepara a imagem de fundo (Imagem 1)
    if not IMG_REF_PATH.exists():
        print(f"Erro: Imagem de referência não encontrada em {IMG_REF_PATH}")
        return

    base_img = Image.open(IMG_REF_PATH).convert("RGBA")
    # Redimensiona para exatamente 1920x1080
    bg = base_img.resize((1920, 1080), Image.Resampling.LANCZOS)

    # Aplica um leve escurecimento e vinheta cinematográfica para destacar os elementos do YouTube
    overlay = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    draw_ov = ImageDraw.Draw(overlay)
    draw_ov.rectangle([(0, 0), (1920, 1080)], fill=(5, 5, 8, 90)) # Leve escurecimento geral

    # Dimensões exatas dos elementos do YouTube End Screen
    # Vídeo 1 (Esquerda): 580x326 (16:9)
    v1_w, v1_h = 580, 326
    v1_x0, v1_y0 = 100, 290
    v1_x1, v1_y1 = v1_x0 + v1_w, v1_y0 + v1_h

    # Vídeo 2 (Direita): 580x326 (16:9)
    v2_w, v2_h = 580, 326
    v2_x0, v2_y0 = 1920 - 100 - v2_w, 290
    v2_x1, v2_y1 = v2_x0 + v2_w, v2_y0 + v2_h

    # Canal Circular (Centro): 160x160
    sub_size = 150
    sub_x0 = (1920 - sub_size) // 2
    sub_y0 = 360
    sub_x1 = sub_x0 + sub_size
    sub_y1 = sub_y0 + sub_size

    # Fundo escuro translúcido para os slots de vídeo
    draw_ov.rectangle([(v1_x0, v1_y0), (v1_x1, v1_y1)], fill=(12, 12, 16, 175), outline=(234, 179, 8, 140), width=1)
    draw_ov.rectangle([(v2_x0, v2_y0), (v2_x1, v2_y1)], fill=(12, 12, 16, 175), outline=(220, 38, 38, 140), width=1)

    # Círculo escuro translúcido para o botão de inscrição
    draw_ov.ellipse([(sub_x0 - 5, sub_y0 - 5), (sub_x1 + 5, sub_y1 + 5)], fill=(10, 10, 14, 210), outline=(234, 179, 8, 220), width=2)

    # Cantoneiras táticas nos retângulos de vídeo
    draw_corner_brackets(draw_ov, v1_x0, v1_y0, v1_x1, v1_y1, length=22, color=(234, 179, 8, 240), width=3)
    draw_corner_brackets(draw_ov, v2_x0, v2_y0, v2_x1, v2_y1, length=22, color=(220, 38, 38, 240), width=3)

    # Combina overlay com fundo
    final = Image.alpha_composite(bg, overlay)
    draw = ImageDraw.Draw(final)

    # Fontes
    font_badge = get_font("consolas", 14)
    font_header = get_font("georgia_bold", 38)
    font_sub = get_font("arial", 16)
    font_slot_title = get_font("georgia_bold", 17)
    font_slot_desc = get_font("arial_bold", 13)
    font_cta_btn = get_font("arial_bold", 15)

    # 1. Cabeçalho Superior Central
    badge_text = "• CÓDICE CORPORATIVO · DOSSIÊ INVESTIGATIVO •"
    badge_w = font_badge.getlength(badge_text)
    badge_x = (1920 - badge_w) // 2
    # Caixa do badge
    draw.rectangle([(badge_x - 16, 50), (badge_x + badge_w + 16, 78)], fill=(153, 27, 27, 200), outline=(220, 38, 38, 230), width=1)
    draw.text((badge_x, 56), badge_text, font=font_badge, fill=(255, 235, 235))

    title_text = "O PRÓXIMO CASO JÁ ESTÁ NA MESA"
    title_w = font_header.getlength(title_text)
    # Sombra do título
    draw.text(((1920 - title_w) // 2 + 2, 92), title_text, font=font_header, fill=(0, 0, 0, 240))
    draw.text(((1920 - title_w) // 2, 90), title_text, font=font_header, fill=(255, 255, 255))

    sub_header = "Selecione a próxima investigação ou inscreva-se para acompanhar os próximos dossiês semanais"
    sub_w = font_sub.getlength(sub_header)
    draw.text(((1920 - sub_w) // 2, 145), sub_header, font=font_sub, fill=(148, 163, 184))

    # 2. Textos dos Slots de Vídeo
    # Slot 1 (Esquerda)
    s1_title = "PRÓXIMO DOSSIÊ RECOMENDADO"
    s1_tw = font_slot_title.getlength(s1_title)
    draw.text((v1_x0 + (v1_w - s1_tw) // 2, v1_y0 + 130), s1_title, font=font_slot_title, fill=(254, 240, 138))
    s1_desc = "[ POSICIONE O VÍDEO DO YOUTUBE AQUI ]"
    s1_dw = font_slot_desc.getlength(s1_desc)
    draw.text((v1_x0 + (v1_w - s1_dw) // 2, v1_y0 + 162), s1_desc, font=font_slot_desc, fill=(161, 161, 170))

    # Slot 2 (Direita)
    s2_title = "INVESTIGAÇÃO SELECIONADA"
    s2_tw = font_slot_title.getlength(s2_title)
    draw.text((v2_x0 + (v2_w - s2_tw) // 2, v2_y0 + 130), s2_title, font=font_slot_title, fill=(254, 202, 202))
    s2_desc = "[ POSICIONE A PLAYLIST / VÍDEO AQUI ]"
    s2_dw = font_slot_desc.getlength(s2_desc)
    draw.text((v2_x0 + (v2_w - s2_dw) // 2, v2_y0 + 162), s2_desc, font=font_slot_desc, fill=(161, 161, 170))

    # 3. Logo central dentro do círculo de Inscrição
    if LOGO_PATH.exists():
        logo_img = Image.open(LOGO_PATH).convert("RGBA")
        logo_resized = logo_img.resize((120, 120), Image.Resampling.LANCZOS)
        logo_x = (1920 - 120) // 2
        logo_y = sub_y0 + 15
        final.paste(logo_resized, (logo_x, logo_y), logo_resized)

    # Texto abaixo do círculo de inscrição
    sub_badge = "INSCREVA-SE"
    sub_bw = font_cta_btn.getlength(sub_badge)
    btn_x = (1920 - sub_bw) // 2
    btn_y = sub_y1 + 18
    draw.rectangle([(btn_x - 14, btn_y - 4), (btn_x + sub_bw + 14, btn_y + 24)], fill=(180, 20, 20, 220), outline=(234, 179, 8, 220), width=1)
    draw.text((btn_x, btn_y), sub_badge, font=font_cta_btn, fill=(255, 255, 255))

    # 4. Rodapé Tático Inferior: Tríade de Engajamento
    footer_y = 960
    # Linha divisória fina carmim
    draw.line([(250, footer_y - 25), (1670, footer_y - 25)], fill=(80, 30, 35, 180), width=1)

    c1 = "👍 DEIXE SEU LIKE"
    c2 = "💬 COMENTE O QUE ACHOU"
    c3 = "🔔 ATIVE AS NOTIFICAÇÕES"
    cta_full = f"{c1}       •       {c2}       •       {c3}"
    cta_w = font_cta_btn.getlength(cta_full)
    draw.text(((1920 - cta_w) // 2, footer_y), cta_full, font=font_cta_btn, fill=(203, 213, 225))

    sub_footer = "CÓDICE CORPORATIVO · MINI-DOCUMENTÁRIOS INVESTIGATIVOS · TODOS OS DIREITOS RESERVADOS"
    sf_w = font_sub.getlength(sub_footer)
    draw.text(((1920 - sf_w) // 2, footer_y + 35), sub_footer, font=get_font("consolas", 12), fill=(100, 116, 139))

    # Salva o arquivo oficial final
    out_path = OUTPUT_DIR / "tela_final_outro_oficial_youtube_1080p.jpg"
    final.convert("RGB").save(str(out_path), quality=96)
    print(f"✓ Tela Final gerada com sucesso: {out_path.name}")

if __name__ == "__main__":
    main()
