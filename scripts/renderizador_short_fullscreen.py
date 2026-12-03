"""
Motor Universal de Shorts Âncora Fullscreen 9:16 (1080x1920 · 24fps) · Códice Corporativo
- Imagens 100% Fullscreen edge-to-edge (Image cover scaling com foco inteligente fx/fy e pan/zoom contínuo)
- Legendas cinéticas sincronizadas beat-a-beat com áudios Edge-TTS (zero dessincronia)
- Gradientes cinematográficos transparentes + marca d'água + card âncora flutuante para o vídeo completo
"""

import argparse
import asyncio
import hashlib
import json
import subprocess
import time
import wave
from pathlib import Path
import edge_tts
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
BASE_DIR = Path(__file__).resolve().parent.parent
SFX_DIR = BASE_DIR / "assets" / "sfx"

WIDTH = 1080
HEIGHT = 1920
FPS = 24
SR = 44100

COLOR_CARMINE = (227, 24, 55)
COLOR_RED_BRIGHT = (255, 68, 68)
COLOR_GOLD = (255, 234, 0)
COLOR_AMBER = (252, 165, 165)
COLOR_WHITE = (248, 250, 252)
COLOR_GRAY = (203, 213, 225)

FONT_SUB_PATH = r"C:\Windows\Fonts\impact.ttf"
FONT_BOLD_PATH = r"C:\Windows\Fonts\segoeuib.ttf"

font_wm_main = ImageFont.truetype(FONT_BOLD_PATH, 24)
font_wm_sub = ImageFont.truetype(FONT_BOLD_PATH, 15)
font_badge = ImageFont.truetype(FONT_BOLD_PATH, 21)
font_cta_title = ImageFont.truetype(FONT_BOLD_PATH, 24)
font_cta_sub = ImageFont.truetype(FONT_BOLD_PATH, 17)
font_ep_tag = ImageFont.truetype(FONT_BOLD_PATH, 14)


def load_logo(size=54) -> Image.Image:
    for p in [BASE_DIR / "assets" / "logo" / "logo_wm_64.png", BASE_DIR / "assets" / "logo" / "logo_oficial.png"]:
        if p.exists():
            return Image.open(p).convert("RGBA").resize((size, size), Image.Resampling.LANCZOS)
    return Image.new("RGBA", (size, size), (227, 24, 55, 255))


LOGO_IMG = load_logo(54)


def build_vignette_overlay() -> Image.Image:
    """Gradientes suaves no topo e base para legibilidade máxima mantendo imagem 100% fullscreen."""
    y = np.arange(HEIGHT, dtype=np.float32)[:, None]
    alpha = np.zeros((HEIGHT, WIDTH), dtype=np.float32)

    # Gradiente superior suave (0..310px)
    top_h = 310.0
    top_mask = np.clip(1.0 - y / top_h, 0.0, 1.0) ** 1.6 * 195.0
    # Gradiente inferior suave para legendas e CTA (1120..1920px)
    bot_start = 1120.0
    bot_mask = np.clip((y - bot_start) / (HEIGHT - bot_start), 0.0, 1.0) ** 1.35 * 225.0

    alpha = np.maximum(top_mask, bot_mask)
    rgba = np.zeros((HEIGHT, WIDTH, 4), dtype=np.uint8)
    rgba[..., 0] = 6
    rgba[..., 1] = 8
    rgba[..., 2] = 14
    rgba[..., 3] = alpha.astype(np.uint8)
    return Image.fromarray(rgba, mode="RGBA")


VIGNETTE_OVERLAY = build_vignette_overlay()


async def _synthesize_beat_tts(text: str, out_mp3: Path, md5_file: Path, voice="pt-BR-AntonioNeural", rate="+14%"):
    digest = hashlib.md5(f"{text}|{voice}|{rate}".encode("utf-8")).hexdigest()[:12]
    if out_mp3.exists() and md5_file.exists() and md5_file.read_text(encoding="utf-8").strip() == digest and out_mp3.stat().st_size > 1500:
        return
    comm = edge_tts.Communicate(text, voice, rate=rate, pitch="+0Hz")
    await comm.save(str(out_mp3))
    md5_file.write_text(digest, encoding="utf-8")


async def synthesize_all_beats(beats: list[dict], audio_dir: Path, voice="pt-BR-AntonioNeural", rate="+14%"):
    audio_dir.mkdir(parents=True, exist_ok=True)
    for b in beats:
        mp3_p = audio_dir / f"{b['id']}.mp3"
        md5_p = audio_dir / f"{b['id']}.md5"
        await _synthesize_beat_tts(b["narration"], mp3_p, md5_p, voice=voice, rate=rate)


def load_sfx_pcm(file_path: Path, max_duration=1.4, volume=0.22, fade_out=0.35):
    if not file_path.exists():
        return None
    cmd = [FFMPEG, "-i", str(file_path), "-f", "s16le", "-acodec", "pcm_s16le", "-ac", "1", "-ar", str(SR), "-"]
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL)
    raw = proc.stdout.read()
    proc.wait()
    if not raw:
        return None
    arr = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    arr = arr[: int(max_duration * SR)].copy()
    fo_n = int(fade_out * SR)
    if len(arr) > fo_n > 0:
        arr[-fo_n:] *= np.linspace(1.0, 0.0, fo_n)
    return arr * volume


def generate_cinematic_bed(total_samples: int, base_hz=50.0, pulse_hz=1.25):
    t = np.arange(total_samples, dtype=np.float32) / SR
    pulse = 0.84 + 0.16 * np.sin(2 * np.pi * pulse_hz * t)
    s1 = np.sin(2 * np.pi * base_hz * t) * 0.46
    s2 = np.sin(2 * np.pi * (base_hz * 1.5) * t) * 0.28 * pulse
    s3 = np.sin(2 * np.pi * (base_hz * 2.0) * t) * 0.15
    s4 = np.sin(2 * np.pi * (base_hz * 3.0) * t) * 0.07 * (0.8 + 0.2 * np.sin(2 * np.pi * 0.25 * t))
    raw = np.tanh((s1 + s2 + s3 + s4) * 1.15) * 0.13
    fi_n = min(int(1.0 * SR), total_samples // 4)
    fo_n = min(int(1.6 * SR), total_samples // 4)
    raw[:fi_n] *= np.linspace(0.0, 1.0, fi_n)
    raw[-fo_n:] *= np.linspace(1.0, 0.0, fo_n)
    return raw.astype(np.float32)


def prepare_audio_and_timeline(beats: list[dict], audio_dir: Path, base_hz=50.0, pulse_hz=1.25):
    arrays = []
    gap_samples = int(0.10 * SR)
    tail_pad_samples = int(0.85 * SR)

    for idx, b in enumerate(beats):
        mp3_p = audio_dir / f"{b['id']}.mp3"
        cmd = [FFMPEG, "-i", str(mp3_p), "-f", "s16le", "-acodec", "pcm_s16le", "-ac", "1", "-ar", str(SR), "-"]
        proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        raw = proc.stdout.read()
        proc.wait()
        arr = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
        # Trim silence excessiva no final de cada frase do TTS para ritmo ágil
        nz = np.where(np.abs(arr) > 0.012)[0]
        if len(nz) > 0:
            end_idx = min(len(arr), int(nz[-1]) + int(0.12 * SR))
            start_idx = max(0, int(nz[0]) - int(0.04 * SR))
            arr = arr[start_idx:end_idx]
        pad = tail_pad_samples if idx == len(beats) - 1 else gap_samples
        arrays.append((arr, pad))

    total_samples = sum(len(a) + p for a, p in arrays)
    total_duration = total_samples / SR
    voice_track = np.zeros(total_samples, dtype=np.float32)

    cur = 0
    for b, (arr, pad) in zip(beats, arrays):
        b["start_time"] = cur / SR
        b["start_sample"] = cur
        n = len(arr)
        voice_track[cur : cur + n] = arr
        cur += n + pad
        b["end_time"] = cur / SR
        b["duration"] = (b["end_time"] - b["start_time"])

    sfx_map = {
        "sub_boom": load_sfx_pcm(SFX_DIR / "sfx_boom_low_hit_sub.mp3", 1.3, 0.24, 0.40),
        "whoosh": load_sfx_pcm(SFX_DIR / "sfx_whoosh_medium_transition.mp3", 0.45, 0.18, 0.15),
        "camera_click": load_sfx_pcm(SFX_DIR / "sfx_camera_shutter_click.mp3", 0.35, 0.25, 0.10),
        "paper_slide": load_sfx_pcm(SFX_DIR / "sfx_paper_slide_handle_movement.mp3", 0.40, 0.22, 0.10),
        "tension_rise": load_sfx_pcm(SFX_DIR / "sfx_heartbeat_muffled_tension.mp3", 1.3, 0.22, 0.40),
        "riser": load_sfx_pcm(SFX_DIR / "sfx_riser_cinematic_reverse_impact.mp3", 1.2, 0.20, 0.30),
        "record_ping": load_sfx_pcm(SFX_DIR / "sfx_ui_alert_button_musical.mp3", 0.85, 0.22, 0.25),
    }

    sfx_track = np.zeros(total_samples, dtype=np.float32)
    for b in beats:
        sfx_key = b.get("sfx")
        s_arr = sfx_map.get(sfx_key)
        if s_arr is not None:
            ins = b["start_sample"] + int(0.05 * SR)
            if ins < total_samples:
                n_cp = min(len(s_arr), total_samples - ins)
                sfx_track[ins : ins + n_cp] += s_arr[:n_cp]

    bed_track = generate_cinematic_bed(total_samples, base_hz=base_hz, pulse_hz=pulse_hz)
    mix = voice_track * 1.0 + sfx_track + bed_track
    peak = float(np.max(np.abs(mix)))
    if peak > 0.95:
        mix = mix / peak * 0.95

    out_wav = audio_dir / "mixed_short_ancora.wav"
    with wave.open(str(out_wav), "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes((mix * 32767).astype(np.int16).tobytes())

    return out_wav, total_duration


def load_clean_image(path: Path, trim=None) -> Image.Image:
    im = Image.open(path).convert("RGB")
    if trim:
        t_top, t_bot, t_side = trim
        im = im.crop((t_side, t_top, im.width - t_side, im.height - t_bot))
    return im


def render_fullscreen_frame(img: Image.Image, progress: float, fx_start=0.5, fx_end=0.5,
                            fy_start=0.42, fy_end=0.42, zoom_start=1.0, zoom_end=1.08) -> Image.Image:
    """Preenche 100% do quadro 1080x1920 sem bordas nem barras com Ken Burns + pan focal."""
    zoom = zoom_start + (zoom_end - zoom_start) * progress
    fx = fx_start + (fx_end - fx_start) * progress
    fy = fy_start + (fy_end - fy_start) * progress

    base_scale = max(WIDTH / img.width, HEIGHT / img.height) * zoom
    new_w = max(WIDTH, int(round(img.width * base_scale)))
    new_h = max(HEIGHT, int(round(img.height * base_scale)))
    resized = img.resize((new_w, new_h), Image.Resampling.BILINEAR)

    cx = int(round((new_w - WIDTH) * np.clip(fx, 0.0, 1.0)))
    cy = int(round((new_h - HEIGHT) * np.clip(fy, 0.0, 1.0)))
    return resized.crop((cx, cy, cx + WIDTH, cy + HEIGHT)).convert("RGBA")


def draw_text_outlined(draw: ImageDraw.ImageDraw, x: int, y: int, text: str, font: ImageFont.FreeTypeFont,
                       fill, stroke_width=5):
    for ox in range(-stroke_width, stroke_width + 1):
        for oy in range(-stroke_width, stroke_width + 1):
            if ox * ox + oy * oy <= stroke_width * stroke_width:
                draw.text((x + ox, y + oy), text, fill=(0, 0, 0, 255), font=font)
    draw.text((x + 3, y + 4), text, fill=(0, 0, 0, 190), font=font)
    draw.text((x, y), text, fill=fill, font=font)


def draw_kinetic_subtitles(canvas: Image.Image, lines: list[list[tuple[str, tuple]]]):
    if not lines:
        return
    draw = ImageDraw.Draw(canvas)
    start_y = 1320 if len(lines) >= 2 else 1380
    line_step = 76

    for li, tokens in enumerate(lines):
        if not tokens:
            continue
        font_sz = 54
        font = ImageFont.truetype(FONT_SUB_PATH, font_sz)
        while True:
            widths = [draw.textbbox((0, 0), t, font=font)[2] - draw.textbbox((0, 0), t, font=font)[0] for t, _ in tokens]
            total_w = sum(widths)
            if total_w <= WIDTH - 84 or font_sz <= 36:
                break
            font_sz -= 2
            font = ImageFont.truetype(FONT_SUB_PATH, font_sz)

        cur_x = (WIDTH - total_w) // 2
        by = start_y + li * line_step
        for (txt, col), w in zip(tokens, widths):
            draw_text_outlined(draw, cur_x, by, txt, font, (*col, 255), stroke_width=5)
            cur_x += w


def _build_beat_overlay(ep_label: str, accent: tuple, border_col: tuple, badge_txt: str, subtitles: list) -> Image.Image:
    """Pré-renderiza 1x por beat: vinheta + marca d'água + badge + legendas com contorno (evita redesenho por frame)."""
    layer = VIGNETTE_OVERLAY.copy()
    draw = ImageDraw.Draw(layer)

    layer.paste(LOGO_IMG, (44, 52), LOGO_IMG)
    draw.text((112, 57), "CÓDICE CORPORATIVO", fill=(*COLOR_WHITE, 240), font=font_wm_main)
    draw.text((112, 86), f"{ep_label} · VÍDEO COMPLETO NO CANAL", fill=(*accent, 235), font=font_wm_sub)

    bbox = draw.textbbox((0, 0), badge_txt, font=font_badge)
    bw, bh = (bbox[2] - bbox[0]) + 42, (bbox[3] - bbox[1]) + 20
    bx, by = 44, 128
    draw.rounded_rectangle([bx, by, bx + bw, by + bh], radius=8, fill=(10, 14, 22, 200), outline=(*border_col, 230), width=2)
    draw.text((bx + bw // 2, by + bh // 2), badge_txt, fill=(*accent, 255), font=font_badge, anchor="mm")

    draw_kinetic_subtitles(layer, subtitles)
    return layer


def _build_cta_patch(ep_label: str, cta_sub: str, accent: tuple, border_col: tuple, mini_thumb: Image.Image | None, is_final: bool) -> Image.Image:
    """Pré-renderiza o card âncora do rodapé (estado normal e destaque final) para alpha_composite instantâneo."""
    card_w, card_h = WIDTH - 88, 156
    patch = Image.new("RGBA", (card_w, card_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(patch)
    card_fill = (16, 20, 30, 230) if not is_final else (120, 14, 28, 235)
    card_outline = (*border_col, 230) if not is_final else (*COLOR_GOLD, 255)
    draw.rounded_rectangle([0, 0, card_w - 1, card_h - 1], radius=16, fill=card_fill, outline=card_outline, width=2)

    text_left = 24
    if mini_thumb is not None:
        tx, ty = 18, (card_h - mini_thumb.height) // 2
        patch.paste(mini_thumb, (tx, ty))
        draw.rectangle([tx - 1, ty - 1, tx + mini_thumb.width, ty + mini_thumb.height], outline=(*accent, 220), width=2)
        text_left = tx + mini_thumb.width + 20

    draw.text((text_left, 26), f"DOSSIÊ COMPLETO · {ep_label}", fill=(*accent, 255), font=font_ep_tag)
    tri_x, tri_cy = text_left, 67
    draw.polygon([(tri_x, tri_cy - 10), (tri_x, tri_cy + 10), (tri_x + 17, tri_cy)], fill=(*accent, 255))
    draw.text((text_left + 26, 52), "ASSISTA AO VÍDEO COMPLETO", fill=(*COLOR_WHITE, 255), font=font_cta_title)
    draw.text((text_left, 92), cta_sub, fill=(*COLOR_GRAY, 255), font=font_cta_sub)
    return patch


def render_anchor_short(config: dict):
    t_start = time.perf_counter()
    ep_label = config["ep_label"]
    title = config["title"]
    accent = config.get("accent_color", COLOR_GOLD)
    border_col = config.get("border_color", COLOR_CARMINE)
    audio_dir: Path = config["audio_dir"]
    out_paths: list[Path] = config["out_paths"]
    thumb_path: Path = config["thumb_path"]
    beats: list[dict] = config["beats"]

    print(f"\n=================================================================")
    print(f"🎬 RENDERIZANDO SHORT ÂNCORA FULLSCREEN · {ep_label}")
    print(f"📌 {title}")
    print(f"=================================================================")

    asyncio.run(synthesize_all_beats(beats, audio_dir))
    mixed_wav, total_duration = prepare_audio_and_timeline(
        beats, audio_dir, base_hz=config.get("base_hz", 50.0), pulse_hz=config.get("pulse_hz", 1.25)
    )
    total_frames = int(total_duration * FPS)
    print(f"⏱️ Duração total: {total_duration:.2f}s ({total_frames} frames @ {FPS}fps)")

    loaded_imgs = {}
    for b in beats:
        key = (str(b["image"]), b.get("trim"))
        if key not in loaded_imgs:
            loaded_imgs[key] = load_clean_image(Path(b["image"]), trim=b.get("trim"))

    mini_thumb = None
    if thumb_path and Path(thumb_path).exists():
        mini_thumb = Image.open(thumb_path).convert("RGB").resize((208, 117), Image.Resampling.LANCZOS)

    # Pré-renderiza camadas por beat e cards CTA (otimização ~5-10x de CPU)
    beat_overlays = [
        _build_beat_overlay(ep_label, accent, border_col, b["badge"], b["subtitles"])
        for b in beats
    ]
    cta_normal = _build_cta_patch(ep_label, config["cta_sub"], accent, border_col, mini_thumb, is_final=False)
    cta_final = _build_cta_patch(ep_label, config["cta_sub"], accent, border_col, mini_thumb, is_final=True)

    raw_video = audio_dir.parent / "video_raw_ancora_9x16.mp4"
    raw_video.parent.mkdir(parents=True, exist_ok=True)
    for p in out_paths:
        p.parent.mkdir(parents=True, exist_ok=True)

    ffmpeg_cmd = [
        FFMPEG, "-y",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{WIDTH}x{HEIGHT}", "-r", str(FPS),
        "-i", "-",
        "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p",
        str(raw_video),
    ]
    proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)

    b_idx = 0
    num_beats = len(beats)
    for f_idx in range(total_frames):
        t = f_idx / FPS
        while b_idx < num_beats - 1 and t >= beats[b_idx]["end_time"]:
            b_idx += 1
        cur_beat = beats[b_idx]

        rel_t = max(0.0, t - cur_beat["start_time"])
        prog = float(np.clip(rel_t / max(0.2, cur_beat["duration"]), 0.0, 1.0))

        key = (str(cur_beat["image"]), cur_beat.get("trim"))
        canvas = render_fullscreen_frame(
            loaded_imgs[key],
            prog,
            fx_start=cur_beat.get("fx_start", 0.5),
            fx_end=cur_beat.get("fx_end", 0.5),
            fy_start=cur_beat.get("fy_start", 0.40),
            fy_end=cur_beat.get("fy_end", 0.40),
            zoom_start=cur_beat.get("zoom_start", 1.00),
            zoom_end=cur_beat.get("zoom_end", 1.07),
        )

        # Flash fotográfico sutil no início do beat
        if cur_beat.get("flash") and rel_t < 0.22:
            flash_alpha = int(165 * np.exp(-14.0 * rel_t))
            if flash_alpha > 4:
                canvas.alpha_composite(Image.new("RGBA", (WIDTH, HEIGHT), (255, 255, 255, flash_alpha)))

        # Composite instantâneo da camada pré-renderizada (vinheta + watermark + badge + legendas)
        canvas.alpha_composite(beat_overlays[b_idx])

        is_final = cur_beat.get("is_cta", False)
        pulse_y = int(round(4 * np.sin(rel_t * 5.0))) if is_final else 0
        canvas.alpha_composite(cta_final if is_final else cta_normal, (44, 1595 + pulse_y))

        proc.stdin.write(canvas.convert("RGB").tobytes())

    proc.stdin.close()
    err = proc.stderr.read().decode("utf-8", errors="ignore")
    ret = proc.wait()
    if ret != 0:
        raise RuntimeError(f"FFmpeg raw encode erro: {err}")

    primary_out = out_paths[0]
    mux_cmd = [
        FFMPEG, "-y",
        "-i", str(raw_video),
        "-i", str(mixed_wav),
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
        str(primary_out),
    ]
    subprocess.run(mux_cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    for extra_out in out_paths[1:]:
        extra_out.write_bytes(primary_out.read_bytes())

    elapsed = time.perf_counter() - t_start
    size_mb = primary_out.stat().st_size / (1024 * 1024)
    print(f"🎉 CONCLUÍDO: {primary_out.name} ({size_mb:.2f} MB · {total_duration:.2f}s · render em {elapsed:.1f}s)")
    return primary_out, total_duration, size_mb


COLOR_PRESETS = {
    "gold": COLOR_GOLD,
    "white": COLOR_WHITE,
    "carmine": COLOR_CARMINE,
    "red_bright": COLOR_RED_BRIGHT,
    "amber": COLOR_AMBER,
}


def _resolve_color(val, default):
    if isinstance(val, (list, tuple)) and len(val) >= 3:
        return tuple(int(v) for v in val[:3])
    if isinstance(val, str):
        return COLOR_PRESETS.get(val.lower(), default)
    return default


def load_config_from_json(json_path: Path) -> dict:
    raw = json.loads(json_path.read_text(encoding="utf-8"))
    def _p(s):
        p = Path(s)
        return p if p.is_absolute() else (BASE_DIR / p)

    beats = []
    for b in raw["beats"]:
        nb = dict(b)
        nb["image"] = _p(b["image"])
        if b.get("trim"):
            nb["trim"] = tuple(b["trim"])
        nb["subtitles"] = [
            [(txt, _resolve_color(col, COLOR_WHITE)) for txt, col in line]
            for line in b["subtitles"]
        ]
        beats.append(nb)

    return {
        "ep_label": raw["ep_label"],
        "title": raw["title"],
        "accent_color": _resolve_color(raw.get("accent_color"), COLOR_GOLD),
        "border_color": _resolve_color(raw.get("border_color"), COLOR_CARMINE),
        "cta_sub": raw.get("cta_sub", "Toque no vídeo relacionado abaixo"),
        "base_hz": raw.get("base_hz", 50.0),
        "pulse_hz": raw.get("pulse_hz", 1.25),
        "audio_dir": _p(raw["audio_dir"]),
        "thumb_path": _p(raw["thumb_path"]) if raw.get("thumb_path") else None,
        "out_paths": [_p(p) for p in raw["out_paths"]],
        "beats": beats,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Renderizador Fullscreen 9:16 dirigido por JSON")
    parser.add_argument("--config", required=True, help="Caminho para o JSON de definição do Short")
    args = parser.parse_args()
    render_anchor_short(load_config_from_json(Path(args.config)))
