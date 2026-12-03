"""
Gerador do Short Âncora Fullscreen 9:16 · Episódio 03 (A Queda da Theranos)
Códice Corporativo — Gancho centrado no segredo da Caixa Preta sem resumir o desfecho.
"""

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR / "scripts"))
from renderizador_short_fullscreen import COLOR_GOLD, COLOR_CARMINE, COLOR_RED_BRIGHT, COLOR_WHITE, render_anchor_short

CONFIG = {
    "ep_label": "EPISÓDIO 03",
    "title": "O Segredo Escondido Atrás da Caixa Preta de US$ 9 Bilhões (Theranos)",
    "accent_color": COLOR_GOLD,
    "border_color": COLOR_CARMINE,
    "cta_sub": "Toque no vídeo relacionado abaixo",
    "base_hz": 49.0,
    "pulse_hz": 1.25,
    "audio_dir": BASE_DIR / "producao" / "ep03" / "shorts" / "audio",
    "thumb_path": BASE_DIR / "episodios" / "ep03_a_queda_da_theranos" / "thumbnails" / "thumbnail_ep03_youtube.jpg",
    "out_paths": [
        BASE_DIR / "producao" / "ep03" / "shorts" / "Short_Ep03_A_Queda_da_Theranos_9x16.mp4",
        BASE_DIR / "episodios" / "ep03_a_queda_da_theranos" / "video" / "Short_Ep03_A_Queda_da_Theranos_9x16.mp4",
    ],
    "beats": [
        {
            "id": "b1_promessa",
            "narration": "Com uma única gota de sangue do dedo, ela prometeu detectar do colesterol até o câncer.",
            "badge": "PALO ALTO · US$ 9 BILHÕES",
            "image": BASE_DIR / "producao" / "ep03" / "imagens" / "c1_b.jpg",
            "trim": (45, 115, 45),
            "fx_start": 0.48, "fx_end": 0.48, "fy_start": 0.36, "fy_end": 0.32,
            "zoom_start": 1.00, "zoom_end": 1.08,
            "flash": True,
            "sfx": "sub_boom",
            "subtitles": [
                [("UMA GOTA DE ", COLOR_WHITE), ("SANGUE", COLOR_RED_BRIGHT)],
                [("CONTRA ", COLOR_WHITE), ("TODO O MERCADO!", COLOR_GOLD)],
            ],
        },
        {
            "id": "b2_jobs",
            "narration": "Copiando a gola preta de Steve Jobs e forçando uma voz grave falsa, convenceu titãs bilionários.",
            "badge": "O CULTO DA GOLA PRETA",
            "image": BASE_DIR / "producao" / "ep03" / "acervo_bruto" / "steve_jobs.jpg",
            "fx_start": 0.50, "fx_end": 0.54, "fy_start": 0.25, "fy_end": 0.28,
            "zoom_start": 1.00, "zoom_end": 1.07,
            "flash": False,
            "sfx": "whoosh",
            "subtitles": [
                [("IMITOU ", COLOR_WHITE), ("STEVE JOBS", COLOR_GOLD)],
                [("PARA ARRECADAR ", COLOR_WHITE), ("BILHÕES!", COLOR_RED_BRIGHT)],
            ],
        },
        {
            "id": "b3_segredo",
            "narration": "Mas dentro da sede vigiada por seguranças, havia uma ordem absoluta: nunca abra a caixa preta.",
            "badge": "PROIBIDO ABRIR · SIGILO TOTAL",
            "image": BASE_DIR / "producao" / "ep03" / "imagens" / "c3_a.jpg",
            "trim": (45, 115, 45),
            "fx_start": 0.42, "fx_end": 0.62, "fy_start": 0.45, "fy_end": 0.45,
            "zoom_start": 1.01, "zoom_end": 1.08,
            "flash": True,
            "sfx": "camera_click",
            "subtitles": [
                [("NINGUÉM PODIA ", COLOR_WHITE), ("ABRIR", COLOR_RED_BRIGHT)],
                [("A ", COLOR_WHITE), ("CAIXA PRETA!", COLOR_GOLD)],
            ],
        },
        {
            "id": "b4_sangue",
            "narration": "Atrás das portas trancadas, a máquina superaquecia, quebrava e espirrava sangue nas paredes.",
            "badge": "CAOS NO LABORATÓRIO",
            "image": BASE_DIR / "producao" / "ep03" / "imagens" / "c3_b.jpg",
            "trim": (45, 115, 45),
            "fx_start": 0.36, "fx_end": 0.66, "fy_start": 0.40, "fy_end": 0.42,
            "zoom_start": 1.00, "zoom_end": 1.06,
            "flash": False,
            "sfx": "tension_rise",
            "subtitles": [
                [("A MÁQUINA ", COLOR_WHITE), ("QUEBRAVA", COLOR_RED_BRIGHT)],
                [("E ESPIRRAVA ", COLOR_WHITE), ("SANGUE!", COLOR_RED_BRIGHT)],
            ],
        },
        {
            "id": "b5_subsolo",
            "narration": "Então como os testes ao vivo funcionavam? No subsolo secreto, técnicos rodavam tudo em máquinas rivais.",
            "badge": "FRAUDE NO SUBSOLO",
            "image": BASE_DIR / "producao" / "ep03" / "acervo_bruto" / "automated_analyzer.jpg",
            "fx_start": 0.50, "fx_end": 0.50, "fy_start": 0.40, "fy_end": 0.45,
            "zoom_start": 1.00, "zoom_end": 1.08,
            "flash": True,
            "sfx": "sub_boom",
            "subtitles": [
                [("NO SUBSOLO, USAVAM ", COLOR_WHITE), ("MÁQUINAS", COLOR_GOLD)],
                [("DA ", COLOR_WHITE), ("CONCORRÊNCIA!", COLOR_RED_BRIGHT)],
            ],
        },
        {
            "id": "b6_risco",
            "narration": "Quando pacientes reais passaram a receber falsos laudos de câncer e aborto, o silêncio rachou.",
            "badge": "VIDAS EM RISCO NO ARIZONA",
            "image": BASE_DIR / "producao" / "ep03" / "acervo_bruto" / "walgreens_store.jpg",
            "fx_start": 0.46, "fx_end": 0.56, "fy_start": 0.42, "fy_end": 0.42,
            "zoom_start": 1.00, "zoom_end": 1.07,
            "flash": False,
            "sfx": "paper_slide",
            "subtitles": [
                [("DIAGNÓSTICOS ", COLOR_WHITE), ("FALSOS", COLOR_RED_BRIGHT)],
                [("DE CÂNCER E ", COLOR_WHITE), ("ABORTO!", COLOR_GOLD)],
            ],
        },
        {
            "id": "b7_cta",
            "narration": "Veja quem arriscou tudo para derrubar essa farsa de nove bilhões no dossiê completo logo abaixo!",
            "badge": "A QUEDA DA THERANOS · COMPLETO",
            "image": BASE_DIR / "producao" / "ep03" / "acervo_bruto" / "tyler_shultz.jpg",
            "fx_start": 0.46, "fx_end": 0.50, "fy_start": 0.30, "fy_end": 0.28,
            "zoom_start": 1.00, "zoom_end": 1.06,
            "flash": True,
            "is_cta": True,
            "sfx": "record_ping",
            "subtitles": [
                [("A FARSA DE ", COLOR_WHITE), ("US$ 9 BILHÕES:", COLOR_GOLD)],
                [("TOQUE NO ", COLOR_WHITE), ("VÍDEO ABAIXO!", COLOR_GOLD)],
            ],
        },
    ],
}


if __name__ == "__main__":
    render_anchor_short(CONFIG)
