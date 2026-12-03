import os
import subprocess
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import imageio_ffmpeg

BASE_DIR = Path(__file__).resolve().parent.parent
PROD_DIR = BASE_DIR / "producao" / "ato3"
AUDIO_DIR = PROD_DIR / "audio"
IMG_DIR = PROD_DIR / "imagens"
VIDEO_DIR = PROD_DIR / "video"
FINAL_VIDEO = BASE_DIR / "video_ato3_adidas_vs_puma.mp4"

VIDEO_DIR.mkdir(parents=True, exist_ok=True)

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

WIDTH = 1920
HEIGHT = 1080
FPS = 24

# PALETA CROMÁTICA OFICIAL - CÓDICE CORPORATIVO (VERMELHO CARIMBO & ÔNIX)
COLOR_GOLD = (220, 38, 38)          # #DC2626 - Vermelho Carimbo Confidencial
COLOR_AMBER = (252, 165, 165)        # #FCA5A5 - Escarlate Alerta Suave
COLOR_WHITE = (248, 250, 252)        # #F8FAFC - Branco Platina
COLOR_GRAY = (148, 163, 184)         # #94A3B8 - Cinza Dossiê
COLOR_CARD_BG = (14, 19, 26, 225)   # Glassmorphism Ônix 88%
COLOR_BADGE_BG = (25, 33, 42, 240)  # Fundo da Tag / Badge

def get_font(size, bold=False):
    font_paths = [
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
        r"C:\Windows\Fonts\georgiab.ttf" if bold else r"C:\Windows\Fonts\georgia.ttf",
    ]
    for p in font_paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except:
                pass
    return ImageFont.load_default()

def fit_to_canvas(img, target_w=WIDTH, target_h=HEIGHT, anchor_y="center", anchor_x="center"):
    orig_w, orig_h = img.size
    ratio = max(target_w / orig_w, target_h / orig_h)
    new_w, new_h = int(orig_w * ratio), int(orig_h * ratio)
    resized = img.resize((new_w, new_h), Image.Resampling.LANCZOS)
    
    if anchor_x == "left":
        left = 0
    elif anchor_x == "right":
        left = new_w - target_w
    else:
        left = (new_w - target_w) // 2
        
    max_top = new_h - target_h
    if anchor_y == "top":
        top = 0
    elif anchor_y == "top_head":
        top = int(max_top * 0.04)
    elif anchor_y == "bottom":
        top = max_top
    else:
        top = max_top // 2
        
    cropped = resized.crop((left, top, left + target_w, top + target_h))
    return cropped

def get_watermark_opacity(t, is_opening=False, show_wm=True):
    if not show_wm:
        return 0.0
    if is_opening:
        if t < 0.5:
            return t / 0.5
        elif t < 3.2:
            return 1.0
        elif t < 4.8:
            p = (t - 3.2) / 1.6
            eased = 1.0 - (1.0 - p) ** 2
            return 1.0 - eased * (1.0 - 0.28)
        else:
            return 0.28
    else:
        return 0.28

def compute_motion(t, in_start, in_dur, hold_dur, out_dur, slide_dist=30, direction="x"):
    t_in_end = in_start + in_dur
    t_hold_end = t_in_end + hold_dur
    t_out_end = t_hold_end + out_dur
    
    if t < in_start:
        op = 0.0
        ox = -slide_dist if direction == "x" else 0
        oy = slide_dist if direction == "y" else 0
    elif t < t_in_end:
        p = (t - in_start) / in_dur
        eased = 1.0 - (1.0 - p) ** 3
        op = eased
        ox = int(-slide_dist * (1.0 - eased)) if direction == "x" else 0
        oy = int(slide_dist * (1.0 - eased)) if direction == "y" else 0
    elif t < t_hold_end:
        op = 1.0
        ox = 0
        oy = 0
    elif t < t_out_end:
        p = (t - t_hold_end) / out_dur
        eased = p ** 2
        op = max(0.0, 1.0 - eased)
        ox = int(-slide_dist * eased) if direction == "x" else 0
        oy = int(-slide_dist * eased) if direction == "y" else 0
    else:
        op = 0.0
        ox = -slide_dist if direction == "x" else 0
        oy = -slide_dist if direction == "y" else 0
        
    return op, ox, oy

def paste_animated_patch(frame_img, patch_img, base_x, base_y, opacity, offset_x=0, offset_y=0):
    if opacity <= 0.005:
        return
    x = int(base_x + offset_x)
    y = int(base_y + offset_y)
    
    if opacity >= 0.995:
        p_to_paste = patch_img
    else:
        p_to_paste = patch_img.copy()
        alpha = p_to_paste.split()[3]
        alpha = alpha.point(lambda p: int(p * opacity))
        p_to_paste.putalpha(alpha)
        
    frame_img.alpha_composite(p_to_paste, (x, y))

def create_watermark_patch():
    patch_w = 420
    patch_h = 36
    patch = Image.new("RGBA", (patch_w, patch_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(patch)
    f_wm1 = get_font(13, bold=True)
    f_wm2 = get_font(11, bold=False)
    
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1), (1, 1), (-1, -1)]:
        draw.text((patch_w - 5 + dx, 6 + dy), "CÓDICE CORPORATIVO", fill=(0, 0, 0, 240), font=f_wm1, anchor="ra")
        draw.text((patch_w - 5 + dx, 22 + dy), "DOSSIÊ DE INVESTIGAÇÃO · EP 01", fill=(0, 0, 0, 240), font=f_wm2, anchor="ra")
        
    draw.text((patch_w - 5, 6), "CÓDICE CORPORATIVO", fill=(*COLOR_WHITE, 255), font=f_wm1, anchor="ra")
    draw.text((patch_w - 5, 22), "DOSSIÊ DE INVESTIGAÇÃO · EP 01", fill=(*COLOR_GOLD, 255), font=f_wm2, anchor="ra")
    return patch

def create_hud_card_patch(hud_data, width=540, height=96):
    patch = Image.new("RGBA", (width + 10, height + 10), (0, 0, 0, 0))
    draw = ImageDraw.Draw(patch)
    
    f_tag = get_font(10, bold=True)
    f_main = get_font(16, bold=True)
    f_sub = get_font(12, bold=False)
    
    draw.rectangle([3, 3, width + 3, height + 3], fill=(0, 0, 0, 140))
    draw.rectangle([0, 0, width, height], fill=COLOR_CARD_BG, outline=(*COLOR_GOLD, 100), width=1)
    draw.rectangle([0, 0, 4, height], fill=(*COLOR_GOLD, 255))
    
    tag_text = hud_data.get("badge", "DOSSIÊ")
    bbox = draw.textbbox((0, 0), tag_text, font=f_tag)
    tag_w = bbox[2] - bbox[0] + 16
    draw.rectangle([16, 12, 16 + tag_w, 28], fill=COLOR_BADGE_BG, outline=(*COLOR_GOLD, 160), width=1)
    draw.text((16 + tag_w // 2, 20), tag_text, fill=(*COLOR_AMBER, 255), font=f_tag, anchor="mm")
    
    year_text = hud_data.get("year", "1939 — 1948")
    draw.ellipse([16 + tag_w + 10, 17, 16 + tag_w + 16, 23], fill=(*COLOR_GOLD, 255))
    draw.text((16 + tag_w + 22, 20), year_text, fill=(*COLOR_GRAY, 220), font=f_tag, anchor="lm")
    
    draw.text((16, 44), hud_data.get("line1", ""), fill=(*COLOR_WHITE, 255), font=f_main)
    draw.text((16, 68), hud_data.get("line2", ""), fill=(*COLOR_GRAY, 230), font=f_sub)
    
    return patch

def render_clip(base_img, duration_sec, output_path, hud_data=None,
                zoom_in=True, fade_in=False, fade_out=False,
                is_opening=False, show_wm=True, skip_if_exists=False):
    if skip_if_exists and output_path.exists() and output_path.stat().st_size > 0:
        print(f"⏩ Pulando (já existe): {output_path.name}")
        return
        
    num_frames = int(duration_sec * FPS)
    
    hud_patch = create_hud_card_patch(hud_data) if hud_data else None
    wm_patch = create_watermark_patch()
    
    # HUD surge em 0.8s, fica ~6.0s e sai suavemente
    hud_timing = {"in_start": 0.8, "in_dur": 0.7, "hold_dur": 6.0, "out_dur": 0.7}
    
    cmd = [
        FFMPEG, "-y",
        "-f", "rawvideo",
        "-vcodec", "rawvideo",
        "-s", f"{WIDTH}x{HEIGHT}",
        "-pix_fmt", "rgb24",
        "-r", str(FPS),
        "-i", "-",
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-preset", "veryfast",
        "-crf", "18",
        str(output_path)
    ]
    
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    base_rgba = base_img.convert("RGBA")
    black_frame = Image.new("RGB", (WIDTH, HEIGHT), (0, 0, 0))
    
    for f in range(num_frames):
        t = f / FPS
        progress = f / num_frames
        
        # Ken Burns suave
        if zoom_in:
            scale = 1.0 + 0.05 * progress
        else:
            scale = 1.05 - 0.05 * progress
            
        crop_w = int(WIDTH / scale)
        crop_h = int(HEIGHT / scale)
        crop_x = (WIDTH - crop_w) // 2
        crop_y = (HEIGHT - crop_h) // 2
        
        frame = base_rgba.crop((crop_x, crop_y, crop_x + crop_w, crop_y + crop_h))
        frame = frame.resize((WIDTH, HEIGHT), Image.Resampling.BILINEAR)
        
        # Watermark
        wm_op = get_watermark_opacity(t, is_opening=is_opening, show_wm=show_wm)
        if wm_op > 0:
            paste_animated_patch(frame, wm_patch, WIDTH - 420 - 45, 16, wm_op, offset_x=0, offset_y=0)
            
        # HUD Top-Left
        if hud_patch:
            hud_op, hud_ox, _ = compute_motion(t, hud_timing["in_start"], hud_timing["in_dur"],
                                                hud_timing["hold_dur"], hud_timing["out_dur"],
                                                slide_dist=30, direction="x")
            paste_animated_patch(frame, hud_patch, 45, 18, hud_op, offset_x=hud_ox, offset_y=0)
            
        frame_rgb = frame.convert("RGB")
        
        if fade_in and f < 14:
            alpha = f / 14.0
            frame_rgb = Image.blend(black_frame, frame_rgb, alpha)
            
        if fade_out and f >= num_frames - 12:
            alpha = (num_frames - 1 - f) / 12.0
            frame_rgb = Image.blend(black_frame, frame_rgb, alpha)
            
        proc.stdin.write(frame_rgb.tobytes())
        
    proc.stdin.close()
    proc.wait()
    print(f"✓ Renderizado: {output_path.name} ({duration_sec:.1f}s)")

def get_audio_duration(path):
    cmd = [FFMPEG, "-i", str(path)]
    res = subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    for line in res.stderr.splitlines():
        if "Duration:" in line:
            dur_str = line.split("Duration:")[1].split(",")[0].strip()
            h, m, s = dur_str.split(":")
            return float(h)*3600 + float(m)*60 + float(s)
    return 10.0

def main():
    print("=== PRODUZINDO VÍDEO DO ATO 3: A FALHA OCULTA & O INCÊNDIO DA GUERRA ===")
    
    # 1. Carregar imagens
    img_capa = Image.open(IMG_DIR / "capa_ato3.jpg").convert("RGB")
    img_cena1 = Image.open(IMG_DIR / "cena_01_mansao_conflito.jpg").convert("RGB")
    img_cena2 = Image.open(IMG_DIR / "cena_02_abrigo_antiaereo.jpg").convert("RGB")
    img_cena3 = Image.open(IMG_DIR / "cena_03_panzerschreck_fabrica.jpg").convert("RGB")
    img_cena4 = Image.open(IMG_DIR / "cena_04_hammelburg_tribunal.jpg").convert("RGB")
    img_cena5 = Image.open(IMG_DIR / "cena_05_partilha_1948.jpg").convert("RGB")
    
    canvas_capa = fit_to_canvas(img_capa)
    canvas_c1 = fit_to_canvas(img_cena1, anchor_y="top_head")
    canvas_c2 = fit_to_canvas(img_cena2)
    canvas_c3 = fit_to_canvas(img_cena3)
    canvas_c4 = fit_to_canvas(img_cena4, anchor_y="top_head")
    canvas_c5 = fit_to_canvas(img_cena5)
    
    # 2. Durações dos áudios
    durs = {
        1: get_audio_duration(AUDIO_DIR / "cena_01_mansao_conflito_esposas.mp3"),
        2: get_audio_duration(AUDIO_DIR / "cena_02_abrigo_antiaereo_1943.mp3"),
        3: get_audio_duration(AUDIO_DIR / "cena_03_esforco_guerra_panzerschreck.mp3"),
        4: get_audio_duration(AUDIO_DIR / "cena_04_delacoes_hammelburg.mp3"),
        5: get_audio_duration(AUDIO_DIR / "cena_05_grande_partilha_1948.mp3"),
    }
    
    # 3. Renderizar Capa Oficial de Abertura (0 a 3.5s)
    dur_capa = 3.5
    v_capa = VIDEO_DIR / "v_capa_ato3.mp4"
    render_clip(canvas_capa, dur_capa, v_capa, hud_data=None, zoom_in=True,
                fade_in=True, fade_out=False, is_opening=False, show_wm=False, skip_if_exists=False)
                
    # 4. Renderizar Cenas
    # Cena 1: Mansão & Conflito das Esposas
    hud_01 = {
        "line1": "A GUERRA DAS CUNHADAS (KÄTHE vs. FRIEDL)",
        "line2": "A Mansão na Hindenburgstraße e o Fim do Diálogo Familiar",
        "badge": "CONFLITO DOMÉSTICO",
        "year": "1939 · HINDENBURGSTRASSE"
    }
    v_c1 = VIDEO_DIR / "v_cena_01.mp4"
    render_clip(canvas_c1, durs[1], v_c1, hud_data=hud_01, zoom_in=True,
                fade_in=False, fade_out=False, is_opening=True, show_wm=True, skip_if_exists=False)
                
    # Cena 2: Abrigo Antiaéreo
    hud_02 = {
        "line1": "O INCIDENTE DO ABRIGO SUBTERRÂNEO",
        "line2": "'Os Bastardos Sujos Estão de Volta' · O Estopim Irreversível",
        "badge": "PONTO DE NÃO-RETORNO",
        "year": "1943 · BOMBARDEIOS DA RAF"
    }
    v_c2 = VIDEO_DIR / "v_cena_02.mp4"
    render_clip(canvas_c2, durs[2], v_c2, hud_data=hud_02, zoom_in=True,
                fade_in=False, fade_out=False, is_opening=False, show_wm=True, skip_if_exists=False)
                
    # Cena 3: Panzerschreck & Guerra Total
    hud_03 = {
        "line1": "A PRODUÇÃO DO PANZERSCHRECK",
        "line2": "Rudolf no Front Oriental vs. Adolf Protegido na Indústria",
        "badge": "ESFORÇO DE GUERRA",
        "year": "1943 — 1945"
    }
    v_c3 = VIDEO_DIR / "v_cena_03.mp4"
    render_clip(canvas_c3, durs[3], v_c3, hud_data=hud_03, zoom_in=True,
                fade_in=False, fade_out=False, is_opening=False, show_wm=True, skip_if_exists=False)
                
    # Cena 4: Prisão de Hammelburg & Tribunal Militar
    hud_04 = {
        "line1": "A GUERRA DE DELAÇÕES MÚTUAS",
        "line2": "Rudolf Encarcerado em Hammelburg e o Julgamento de Desnazificação",
        "badge": "TRIBUNAIS DOS EUA",
        "year": "1945 — 1946"
    }
    v_c4 = VIDEO_DIR / "v_cena_04.mp4"
    render_clip(canvas_c4, durs[4], v_c4, hud_data=hud_04, zoom_in=True,
                fade_in=False, fade_out=False, is_opening=False, show_wm=True, skip_if_exists=False)
                
    # Cena 5: A Partilha de Abril de 1948
    hud_05 = {
        "line1": "O MURO DE BERLIM DA BAVIERA",
        "line2": "A Grande Partilha das Máquinas · Puma ao Norte e Adidas ao Sul",
        "badge": "A PARTILHA DE 1948",
        "year": "ABRIL DE 1948 · HERZOGENAURACH"
    }
    v_c5 = VIDEO_DIR / "v_cena_05.mp4"
    render_clip(canvas_c5, durs[5], v_c5, hud_data=hud_05, zoom_in=True,
                fade_in=False, fade_out=True, is_opening=False, show_wm=True, skip_if_exists=False)
                
    # 5. Concatenar clipes de vídeo
    concat_list = VIDEO_DIR / "concat_list.txt"
    clips = [v_capa, v_c1, v_c2, v_c3, v_c4, v_c5]
    with open(concat_list, "w") as f:
        for c in clips:
            f.write(f"file '{c.resolve()}'\n")
            
    video_only = VIDEO_DIR / "video_raw_concat.mp4"
    cmd_cat = [
        FFMPEG, "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", str(concat_list),
        "-c", "copy",
        str(video_only)
    ]
    subprocess.run(cmd_cat, check=True)
    print("✓ Trilha de vídeo concatenada.")
    
    # 6. Silêncio na Capa + Concatenação de Áudios de Narração
    audio_capa = VIDEO_DIR / "silence_capa.mp3"
    cmd_silence = [
        FFMPEG, "-y",
        "-f", "lavfi",
        "-i", f"anullsrc=r=24000:cl=mono",
        "-t", str(dur_capa),
        "-q:a", "9",
        "-acodec", "libmp3lame",
        str(audio_capa)
    ]
    subprocess.run(cmd_silence, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    
    audio_concat_list = VIDEO_DIR / "audio_concat_list.txt"
    audios = [
        audio_capa,
        AUDIO_DIR / "cena_01_mansao_conflito_esposas.mp3",
        AUDIO_DIR / "cena_02_abrigo_antiaereo_1943.mp3",
        AUDIO_DIR / "cena_03_esforco_guerra_panzerschreck.mp3",
        AUDIO_DIR / "cena_04_delacoes_hammelburg.mp3",
        AUDIO_DIR / "cena_05_grande_partilha_1948.mp3",
    ]
    with open(audio_concat_list, "w") as f:
        for a in audios:
            f.write(f"file '{a.resolve()}'\n")
            
    voice_full = VIDEO_DIR / "voice_full.mp3"
    cmd_audio_cat = [
        FFMPEG, "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", str(audio_concat_list),
        "-c", "copy",
        str(voice_full)
    ]
    subprocess.run(cmd_audio_cat, check=True)
    print("✓ Narração completa concatenada.")
    
    # 7. Trilha sonora ambiente com sub-bass cinematográfico na capa
    total_dur = dur_capa + sum(durs.values())
    ambient_audio = VIDEO_DIR / "ambient_drone.mp3"
    sr = 44100
    t = np.linspace(0, total_dur, int(sr * total_dur), False)
    
    # Frequências sombrias de tensão militar e sirene distante sutil
    f1 = 52.0 + 0.35 * np.sin(2 * np.pi * 0.07 * t)
    f2 = 78.0 + 0.25 * np.sin(2 * np.pi * 0.05 * t)
    f3 = 104.0 + 0.45 * np.cos(2 * np.pi * 0.09 * t)
    drone = (0.38 * np.sin(2 * np.pi * f1 * t) + 0.28 * np.sin(2 * np.pi * f2 * t) + 0.16 * np.sin(2 * np.pi * f3 * t))
    drone = drone / np.max(np.abs(drone)) * 0.18
    
    # Impacto Sub-bass cinematográfico na entrada da capa
    boom_mask = t < dur_capa
    t_boom = t[boom_mask]
    f_boom = 55.0 * np.exp(-0.35 * t_boom)
    boom_env = np.exp(-0.90 * t_boom)
    drone[boom_mask] += 0.38 * np.sin(2 * np.pi * f_boom * t_boom) * boom_env
    
    fade_len = int(sr * 2.0)
    drone[:fade_len] *= np.linspace(0, 1, fade_len)
    drone[-fade_len:] *= np.linspace(1, 0, fade_len)
    raw_path = VIDEO_DIR / "temp_drone.raw"
    with open(raw_path, "wb") as f:
        f.write((drone * 32767).astype(np.int16).tobytes())
    cmd_drone = [
        FFMPEG, "-y", "-f", "s16le", "-ar", "44100", "-ac", "1",
        "-i", str(raw_path), "-c:a", "libmp3lame", "-b:a", "192k", str(ambient_audio)
    ]
    subprocess.run(cmd_drone, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if raw_path.exists():
        raw_path.unlink()
        
    # 8. Mixagem Final e Exportação
    cmd_final = [
        FFMPEG, "-y",
        "-i", str(video_only),
        "-i", str(voice_full),
        "-i", str(ambient_audio),
        "-filter_complex", "[1:a]volume=1.0[v1];[2:a]volume=0.22[v2];[v1][v2]amix=inputs=2:duration=first:dropout_transition=2[aout]",
        "-map", "0:v",
        "-map", "[aout]",
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        str(FINAL_VIDEO)
    ]
    print("Exportando vídeo final do Ato 3...")
    subprocess.run(cmd_final, check=True)
    print(f"🎉 VÍDEO DO ATO 3 RENDERIZADO COM SUCESSO EM: {FINAL_VIDEO}")

if __name__ == "__main__":
    main()
