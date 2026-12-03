"""
Gerador do Short Âncora Fullscreen 9:16 · Episódio 01 (Adidas vs. Puma)
Códice Corporativo — Gancho de mistério sem resumir o vídeo completo.
"""

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR / "scripts"))
from renderizador_short_fullscreen import COLOR_GOLD, COLOR_CARMINE, COLOR_RED_BRIGHT, COLOR_WHITE, render_anchor_short

CONFIG = {
    "ep_label": "EPISÓDIO 01",
    "title": "A Cidade Onde Olhar Para os Pés Era Questão de Sobrevivência (Adidas vs Puma)",
    "accent_color": COLOR_GOLD,
    "border_color": COLOR_CARMINE,
    "cta_sub": "Toque no vídeo relacionado abaixo",
    "base_hz": 48.0,
    "pulse_hz": 1.15,
    "audio_dir": BASE_DIR / "producao" / "ep01" / "shorts" / "audio",
    "thumb_path": BASE_DIR / "episodios" / "ep01_adidas_vs_puma" / "thumbnails" / "thumbnail_youtube.jpg",
    "out_paths": [
        BASE_DIR / "producao" / "ep01" / "shorts" / "Short_Ep01_Adidas_vs_Puma_9x16.mp4",
        BASE_DIR / "episodios" / "ep01_adidas_vs_puma" / "video" / "Short_Ep01_Adidas_vs_Puma_9x16.mp4",
    ],
    "beats": [
        {
            "id": "b1_gancho",
            "narration": "Existe uma cidade na Alemanha onde, por meio século, ninguém olhava nos olhos de ninguém...",
            "badge": "HERZOGENAURACH · ALEMANHA",
            "image": BASE_DIR / "producao" / "ep01" / "ato1" / "imagens" / "cena_01_hook.jpg",
            "fx_start": 0.68, "fx_end": 0.72, "fy_start": 0.55, "fy_end": 0.52,
            "zoom_start": 1.00, "zoom_end": 1.08,
            "flash": True,
            "sfx": "sub_boom",
            "subtitles": [
                [("POR 50 ANOS ", COLOR_GOLD), ("NINGUÉM SE", COLOR_WHITE)],
                [("OLHAVA ", COLOR_WHITE), ("NOS OLHOS...", COLOR_RED_BRIGHT)],
            ],
        },
        {
            "id": "b2_pes",
            "narration": "...antes de olhar para os pés. Se você calçasse a marca errada na padaria, era expulso na hora.",
            "badge": "APARTHEID DOS TÊNIS",
            "image": BASE_DIR / "producao" / "ep01" / "ato4" / "imagens" / "cena_01_apartheid_dos_sapatos.jpg",
            "fx_start": 0.44, "fx_end": 0.58, "fy_start": 0.50, "fy_end": 0.55,
            "zoom_start": 1.02, "zoom_end": 1.09,
            "flash": False,
            "sfx": "whoosh",
            "subtitles": [
                [("OLHAVAM PRIMEIRO ", COLOR_WHITE), ("PARA OS PÉS!", COLOR_GOLD)],
                [("MARCA ERRADA = ", COLOR_WHITE), ("EXPULSO NA HORA", COLOR_RED_BRIGHT)],
            ],
        },
        {
            "id": "b3_irmaos",
            "narration": "Tudo começou com dois irmãos pobres: Adolf e Rudolf Dassler, que ergueram uma potência numa lavanderia.",
            "badge": "OS IRMÃOS DASSLER · 1924",
            "image": BASE_DIR / "producao" / "ep01" / "ato2" / "imagens" / "adolf_dassler_lavanderia_1920.jpg",
            "fx_start": 0.52, "fx_end": 0.62, "fy_start": 0.40, "fy_end": 0.42,
            "zoom_start": 1.00, "zoom_end": 1.07,
            "flash": True,
            "sfx": "camera_click",
            "subtitles": [
                [("DOIS IRMÃOS ", COLOR_WHITE), ("NUMA LAVANDERIA", COLOR_GOLD)],
                [("ERGUERAM UMA ", COLOR_WHITE), ("POTÊNCIA MUNDIAL", COLOR_GOLD)],
            ],
        },
        {
            "id": "b4_abrigo",
            "narration": "Até uma noite de bombardeio em 1943, quando uma única frase mal interpretada num abrigo escuro...",
            "badge": "NOITE DE TERROR · 1943",
            "image": BASE_DIR / "producao" / "ep01" / "ato3" / "imagens" / "cena_02_abrigo_antiaereo.jpg",
            "fx_start": 0.30, "fx_end": 0.72, "fy_start": 0.42, "fy_end": 0.44,
            "zoom_start": 1.00, "zoom_end": 1.06,
            "flash": True,
            "sfx": "tension_rise",
            "subtitles": [
                [("UMA FRASE NUM ", COLOR_WHITE), ("ABRIGO ESCURO", COLOR_RED_BRIGHT)],
                [("ACENDEU O ", COLOR_WHITE), ("ÓDIO MORTAL...", COLOR_GOLD)],
            ],
        },
        {
            "id": "b5_ruptura",
            "narration": "...selou uma guerra mortal que rachou a fábrica, os operários e até a própria cidade ao meio.",
            "badge": "O DIVÓRCIO DE 1948",
            "image": BASE_DIR / "producao" / "ep01" / "ato3" / "imagens" / "cena_05_partilha_1948.jpg",
            "fx_start": 0.24, "fx_end": 0.76, "fy_start": 0.46, "fy_end": 0.48,
            "zoom_start": 1.01, "zoom_end": 1.07,
            "flash": False,
            "sfx": "sub_boom",
            "subtitles": [
                [("A FÁBRICA E A CIDADE", COLOR_WHITE)],
                [("RACHADAS AO MEIO!", COLOR_RED_BRIGHT)],
            ],
        },
        {
            "id": "b6_cemiterio",
            "narration": "Eles morreram sem trocar uma palavra e foram enterrados nos extremos opostos do mesmo cemitério.",
            "badge": "ÓDIO ATÉ A MORTE",
            "image": BASE_DIR / "producao" / "ep01" / "ato1" / "imagens" / "cena_04_cemiterio.jpg",
            "fx_start": 0.50, "fx_end": 0.50, "fy_start": 0.45, "fy_end": 0.40,
            "zoom_start": 1.00, "zoom_end": 1.09,
            "flash": True,
            "sfx": "camera_click",
            "subtitles": [
                [("SEPULTADOS NOS ", COLOR_WHITE), ("EXTREMOS OPOSTOS", COLOR_RED_BRIGHT)],
                [("DO MESMO ", COLOR_WHITE), ("CEMITÉRIO!", COLOR_GOLD)],
            ],
        },
        {
            "id": "b7_cta",
            "narration": "Da fuga da Gestapo ao golpe secreto com Pelé na Copa de 70: o dossiê completo de Adidas contra Puma está aqui embaixo!",
            "badge": "ADIDAS VS. PUMA · COMPLETO",
            "image": BASE_DIR / "producao" / "ep01" / "ato1" / "imagens" / "cena_05_b_pura.jpg",
            "fx_start": 0.48, "fx_end": 0.54, "fy_start": 0.46, "fy_end": 0.46,
            "zoom_start": 1.00, "zoom_end": 1.06,
            "flash": False,
            "is_cta": True,
            "sfx": "record_ping",
            "subtitles": [
                [("ADIDAS VS. PUMA: ", COLOR_GOLD), ("DOSSIÊ COMPLETO", COLOR_WHITE)],
                [("TOQUE NO ", COLOR_WHITE), ("VÍDEO ABAIXO!", COLOR_GOLD)],
            ],
        },
    ],
}


if __name__ == "__main__":
    render_anchor_short(CONFIG)
