"""
Renderizador Especializado do Primeiro Corte · Episódio 07: EA vs. Take-Two
Códice Corporativo
Gera:
1. c1_a_primeiro_corte.mp4: O primeiro corte narrado com voz neural, Ken Burns, HUD e Watermark oficial.
2. abertura_ato1_completa.mp4: A abertura completa do episódio (Capa Capitular do Ato 1 com o Logo Oficial de 3.5s + Corte c1_a narrado).
3. Faz o upload direto para o Google Drive para visualização imediata do usuário.
"""

import sys
import subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR / "scripts" / "ep07"))
sys.path.insert(0, str(BASE_DIR))
from tools.google_drive_manager import GoogleDriveManager

EP_DIR = BASE_DIR / "producao" / "ep07"
IMG_DIR = EP_DIR / "imagens"
AUDIO_DIR = EP_DIR / "audio"
CLIPS_DIR = EP_DIR / "video" / "clips"
CLIPS_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1920
HEIGHT = 1080
FPS = 24

COLOR_CARMINE = (220, 38, 38)
COLOR_GOLD = (255, 234, 0)
COLOR_AMBER = (252, 165, 165)
COLOR_WHITE = (248, 250, 252)
COLOR_GRAY = (148, 163, 184)
COLOR_CARD_BG = (10, 14, 22, 240)
COLOR_BADGE_BG = (22, 28, 38, 245)

def get_font(size, bold=False):
    font_paths = [
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
        r"C:\Windows\Fonts\georgiab.ttf" if bold else r"C:\Windows\Fonts\georgia.ttf",
    ]
    for p in font_paths:
        p_obj = Path(p)
        if p_obj.exists():
            try:
                return ImageFont.truetype(str(p_obj), size)
            except Exception:
                pass
    return ImageFont.load_default()

def get_audio_duration(path):
    cmd = [FFMPEG, "-i", str(path)]
    res = subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    for line in res.stderr.splitlines():
        if "Duration:" in line:
            dur_str = line.split("Duration:")[1].split(",")[0].strip()
            h, m, s = dur_str.split(":")
            return float(h)*3600 + float(m)*60 + float(s)
    return 10.0

def compute_motion(t, in_start, in_dur, hold_dur, out_dur, slide_dist=30, direction="x"):
    t_in_end = in_start + in_dur
    t_hold_end = t_in_end + hold_dur
    t_out_end = t_hold_end + out_dur
    
    if t < in_start:
        ox = -slide_dist if direction == "x" else 0
        oy = slide_dist if direction == "y" else 0
        return 0.0, ox, oy
    elif t < t_in_end:
        p = (t - in_start) / in_dur
        eased = 1.0 - (1.0 - p) ** 3
        ox = int(-slide_dist * (1.0 - eased)) if direction == "x" else 0
        oy = int(slide_dist * (1.0 - eased)) if direction == "y" else 0
        return eased, ox, oy
    elif t < t_hold_end:
        return 1.0, 0, 0
    elif t < t_out_end:
        p = (t - t_hold_end) / out_dur
        eased = p * p
        ox = int(slide_dist * eased) if direction == "x" else 0
        oy = int(slide_dist * eased) if direction == "y" else 0
        return 1.0 - eased, ox, oy
    else:
        ox = slide_dist if direction == "x" else 0
        oy = slide_dist if direction == "y" else 0
        return 0.0, ox, oy

def paste_animated_patch(canvas_rgba, patch_rgba, x, y, opacity, offset_x=0, offset_y=0):
    if opacity <= 0.005:
        return
    pos_x = x + offset_x
    pos_y = y + offset_y
    if opacity >= 0.995:
        canvas_rgba.alpha_composite(patch_rgba, (pos_x, pos_y))
    else:
        lut = [int(i * opacity) for i in range(256)]
        r, g, b, a = patch_rgba.split()
        a_faded = a.point(lut)
        patch_faded = Image.merge("RGBA", (r, g, b, a_faded))
        canvas_rgba.alpha_composite(patch_faded, (pos_x, pos_y))

def create_hud_card_patch(title, subtitle=None, tag="INVESTIGAÇÃO CORPORATIVA"):
    f_badge = get_font(13, bold=True)
    f_title = get_font(21, bold=True)
    f_sub = get_font(14, bold=False)
    
    dummy = Image.new("RGBA", (10, 10))
    d_dummy = ImageDraw.Draw(dummy)
    
    w_title = d_dummy.textbbox((0, 0), title, font=f_title)[2]
    w_sub = d_dummy.textbbox((0, 0), subtitle, font=f_sub)[2] if subtitle else 0
    w_badge = d_dummy.textbbox((0, 0), tag, font=f_badge)[2] + 24
    
    content_w = max(w_title, w_sub, w_badge)
    box_w = max(content_w + 50, 520)
    box_h = 100 if subtitle else 72
    
    patch = Image.new("RGBA", (box_w + 10, box_h + 10), (0, 0, 0, 0))
    draw = ImageDraw.Draw(patch)
    
    draw.rectangle([3, 3, box_w + 3, box_h + 3], fill=(0, 0, 0, 140))
    draw.rectangle([0, 0, box_w, box_h], fill=COLOR_CARD_BG, outline=(*COLOR_CARMINE, 160), width=1)
    draw.rectangle([0, 0, 5, box_h], fill=(*COLOR_CARMINE, 255))
    
    cur_y = 12
    draw.rectangle([18, cur_y, 18 + w_badge, cur_y + 22], fill=COLOR_BADGE_BG, outline=(*COLOR_CARMINE, 200), width=1)
    draw.text((18 + w_badge // 2, cur_y + 11), tag, fill=(*COLOR_AMBER, 255), font=f_badge, anchor="mm")
    cur_y += 30
    
    draw.text((18, cur_y), title, fill=(*COLOR_WHITE, 255), font=f_title)
    if subtitle:
        cur_y += 25
        draw.text((18, cur_y), subtitle, fill=(*COLOR_GOLD, 240), font=f_sub)
        
    return patch

def create_watermark_patch():
    wm_w, wm_h = 490, 70
    patch = Image.new("RGBA", (wm_w, wm_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(patch)
    
    # Carrega o logo oficial em 48x48
    logo_p = BASE_DIR / "assets" / "logo" / "logo_wm_64.png"
    if logo_p.exists():
        logo_im = Image.open(logo_p).convert("RGBA").resize((48, 48), Image.Resampling.LANCZOS)
        patch.paste(logo_im, (wm_w - 52, 10), logo_im)
    else:
        draw.ellipse([wm_w - 45, 15, wm_w - 25, 35], fill=(*COLOR_CARMINE, 255))
        
    f_wm = get_font(18, bold=True)
    f_sub = get_font(12, bold=False)
    
    text_x = wm_w - 65
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1), (1, 1), (2, 2)]:
        draw.text((text_x + dx, 16 + dy), "CÓDICE CORPORATIVO", fill=(0, 0, 0, 210), font=f_wm, anchor="rm")
        draw.text((text_x + dx, 38 + dy), "DOSSIÊ DE INVESTIGAÇÃO · EP 07", fill=(0, 0, 0, 190), font=f_sub, anchor="rm")
        
    draw.text((text_x, 16), "CÓDICE CORPORATIVO", fill=(*COLOR_WHITE, 255), font=f_wm, anchor="rm")
    draw.text((text_x, 38), "DOSSIÊ DE INVESTIGAÇÃO · EP 07", fill=(*COLOR_GOLD, 240), font=f_sub, anchor="rm")
    return patch

def render_clip(base_img, duration_sec, output_path, hud_data=None,
                zoom_in=True, fade_in=False, fade_out=False, show_wm=True):
    num_frames = int(duration_sec * FPS)
    hud_patch = None
    if hud_data:
        hud_patch = create_hud_card_patch(
            title=hud_data.get("title", ""),
            subtitle=hud_data.get("subtitle"),
            tag=hud_data.get("tag", "DOSSIÊ INVESTIGATIVO")
        )
    wm_patch = create_watermark_patch()
    
    in_start = 0.5
    in_dur = 0.5
    out_dur = 0.5
    hold_dur = max(2.0, min(duration_sec - 1.5, 6.0))
    hud_timing = {"in_start": in_start, "in_dur": in_dur, "hold_dur": hold_dur, "out_dur": out_dur}
    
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
        
        # Ken Burns suave: 1.00 a 1.04
        if zoom_in:
            scale = 1.0 + 0.04 * progress
        else:
            scale = 1.04 - 0.04 * progress
            
        crop_w = int(WIDTH / scale)
        crop_h = int(HEIGHT / scale)
        crop_x = (WIDTH - crop_w) // 2
        crop_y = (HEIGHT - crop_h) // 2
        
        frame = base_rgba.crop((crop_x, crop_y, crop_x + crop_w, crop_y + crop_h))
        frame = frame.resize((WIDTH, HEIGHT), Image.Resampling.BILINEAR)
        
        if show_wm:
            paste_animated_patch(frame, wm_patch, WIDTH - 490 - 40, 16, 0.40)
            
        if hud_patch:
            h_op, h_ox, _ = compute_motion(t, hud_timing["in_start"], hud_timing["in_dur"],
                                           hud_timing["hold_dur"], hud_timing["out_dur"],
                                           slide_dist=30, direction="x")
            paste_animated_patch(frame, hud_patch, 45, 26, h_op, offset_x=h_ox, offset_y=0)
            
        frame_rgb = frame.convert("RGB")
        if fade_in and f < 14:
            frame_rgb = Image.blend(black_frame, frame_rgb, f / 14.0)
        if fade_out and f >= num_frames - 14:
            frame_rgb = Image.blend(black_frame, frame_rgb, (num_frames - 1 - f) / 14.0)
            
        proc.stdin.write(frame_rgb.tobytes())
        
    proc.stdin.close()
    proc.wait()

def generate_ambient_drone(duration_sec, out_path):
    sr = 44100
    total_samples = int(duration_sec * sr)
    t = np.linspace(0, duration_sec, total_samples, endpoint=False)
    
    lfo = 0.5 + 0.5 * np.sin(2 * np.pi * 0.08 * t)
    s1 = np.sin(2 * np.pi * 52.0 * t) * 0.50
    s2 = np.sin(2 * np.pi * 78.0 * t) * 0.25 * (0.8 + 0.2 * lfo)
    s3 = np.sin(2 * np.pi * 104.0 * t) * 0.15 * lfo
    
    drone = (s1 + s2 + s3) * 0.70
    
    fade_len = int(2.0 * sr)
    if total_samples > 2 * fade_len:
        drone[:fade_len] *= np.linspace(0, 1, fade_len)
        drone[-fade_len:] *= np.linspace(1, 0, fade_len)
        
    drone_int16 = (drone * 32767).astype(np.int16)
    
    tmp_wav = out_path.with_suffix(".tmp.wav")
    import wave
    with wave.open(str(tmp_wav), "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(drone_int16.tobytes())
        
    cmd = [
        FFMPEG, "-y", "-i", str(tmp_wav),
        "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
        str(out_path)
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if tmp_wav.exists():
        tmp_wav.unlink()

def main():
    print("=======================================================")
    print("🎬 RENDERIZANDO APENAS O PRIMEIRO CORTE DO VÍDEO")
    print("📌 Episódio 07: A Recusa de 2 Bilhões (EA vs. Take-Two)")
    print("=======================================================")
    
    # 1. Dados do corte c1_a
    img_c1_a = IMG_DIR / "c1_a.jpg"
    audio_c1_a = AUDIO_DIR / "c1_a.mp3"
    
    dur_c1_a = get_audio_duration(audio_c1_a)
    print(f"🎙️ Áudio de c1_a: {dur_c1_a:.2f} segundos")
    
    # 2. Renderizar vídeo de c1_a
    video_c1_a = CLIPS_DIR / "clip_c1_a_video.mp4"
    hud_data = {
        "title": "A Ofensiva de Redwood City",
        "subtitle": "REDWOOD CITY, CALIFÓRNIA · FEVEREIRO DE 2008 | JOHN RICCITIELLO · CEO DA ELECTRONIC ARTS",
        "tag": "INVESTIGAÇÃO CORPORATIVA"
    }
    
    print("🎥 Renderizando animação visual de c1_a (Ken Burns + HUD + Watermark)...")
    im = Image.open(img_c1_a)
    render_clip(im, dur_c1_a, video_c1_a, hud_data=hud_data, zoom_in=True, fade_in=False, fade_out=False, show_wm=True)
    
    # 3. Trilha ambiente drone para c1_a
    drone_c1_a = CLIPS_DIR / "drone_c1_a.aac"
    generate_ambient_drone(dur_c1_a, drone_c1_a)
    
    # 4. Mixagem de áudio: Voz (1.0) + Drone (0.16)
    audio_mixed_c1_a = CLIPS_DIR / "mixed_c1_a.aac"
    cmd_mix = [
        FFMPEG, "-y",
        "-i", str(audio_c1_a),
        "-i", str(drone_c1_a),
        "-filter_complex", "[0:a]volume=1.0[v];[1:a]volume=0.16[d];[v][d]amix=inputs=2:duration=first:dropout_transition=2[a]",
        "-map", "[a]",
        "-c:a", "aac", "-b:a", "192k",
        str(audio_mixed_c1_a)
    ]
    subprocess.run(cmd_mix, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    # 5. Mux final de c1_a isolado
    final_c1_a = BASE_DIR / "Ep07_Primeiro_Corte_c1_a.mp4"
    cmd_mux = [
        FFMPEG, "-y",
        "-i", str(video_c1_a),
        "-i", str(audio_mixed_c1_a),
        "-c:v", "copy",
        "-c:a", "aac",
        "-shortest",
        str(final_c1_a)
    ]
    subprocess.run(cmd_mux, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"🎉 Primeiro corte c1_a renderizado: {final_c1_a.name} ({dur_c1_a:.1f}s)")
    
    # 6. Renderizar também a Abertura Completa do Ato 1 (Capa Capitular 3.5s + Corte c1_a)
    capa_img = IMG_DIR / "capa_ato1.jpg"
    video_capa = CLIPS_DIR / "clip_capa_ato1.mp4"
    print("🎨 Renderizando Capa Capitular do Ato 1 com o Logo Oficial (3.5s)...")
    im_capa = Image.open(capa_img)
    render_clip(im_capa, 3.5, video_capa, hud_data=None, zoom_in=True, fade_in=True, fade_out=False, show_wm=False)
    
    drone_capa = CLIPS_DIR / "drone_capa.aac"
    generate_ambient_drone(3.5, drone_capa)
    
    capa_final = CLIPS_DIR / "capa_ato1_final.mp4"
    cmd_capa = [
        FFMPEG, "-y",
        "-i", str(video_capa),
        "-i", str(drone_capa),
        "-c:v", "copy",
        "-c:a", "aac",
        "-shortest",
        str(capa_final)
    ]
    subprocess.run(cmd_capa, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    # Concatena Capa + c1_a
    concat_txt = CLIPS_DIR / "abertura_concat.txt"
    with open(concat_txt, "w", encoding="utf-8") as f:
        f.write(f"file '{capa_final.resolve()}'\n")
        f.write(f"file '{final_c1_a.resolve()}'\n")
        
    final_abertura = BASE_DIR / "Ep07_Abertura_e_Primeiro_Corte.mp4"
    cmd_concat = [
        FFMPEG, "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", str(concat_txt),
        "-c", "copy",
        str(final_abertura)
    ]
    subprocess.run(cmd_concat, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    tot_dur = get_audio_duration(final_abertura)
    size_mb = final_abertura.stat().st_size / (1024 * 1024)
    print(f"🎉 Abertura Completa + Primeiro Corte renderizados: {final_abertura.name} ({tot_dur:.1f}s, {size_mb:.2f} MB)")
    
    # 7. Upload direto para o Google Drive na pasta do Episódio 07
    print("\n☁️ Enviando os vídeos de teste para o Google Drive...")
    manager = GoogleDriveManager()
    manager.authenticate()
    ep_folder_id = "1nREhEvIHee3FsZXsC2LqmbL6vxLg7YUu"
    
    manager.upload_file(final_abertura, ep_folder_id, custom_name="Ep07_Abertura_e_Primeiro_Corte.mp4")
    manager.upload_file(final_c1_a, ep_folder_id, custom_name="Ep07_Primeiro_Corte_c1_a.mp4")
    
    print("\n🎉 Uploads finalizados!")
    print(f"🔗 Pasta no Google Drive: https://drive.google.com/drive/folders/1nREhEvIHee3FsZXsC2LqmbL6vxLg7YUu")

if __name__ == "__main__":
    main()
