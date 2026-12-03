"""
Gerador do Short Âncora Fullscreen 9:16 · Episódio 02 (Ferrari vs. Lamborghini)
Códice Corporativo — Gancho centrado no insulto de 1962 sem resumir o episódio.
"""

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR / "scripts"))
from renderizador_short_fullscreen import COLOR_GOLD, COLOR_CARMINE, COLOR_RED_BRIGHT, COLOR_WHITE, render_anchor_short

CONFIG = {
    "ep_label": "EPISÓDIO 02",
    "title": "A Frase Arrogante que Custou a Hegemonia da Ferrari",
    "accent_color": COLOR_GOLD,
    "border_color": COLOR_CARMINE,
    "cta_sub": "Toque no vídeo relacionado abaixo",
    "base_hz": 52.0,
    "pulse_hz": 1.30,
    "audio_dir": BASE_DIR / "producao" / "ep02" / "shorts" / "audio",
    "thumb_path": BASE_DIR / "episodios" / "ep02_ferrari_vs_lamborghini" / "thumbnails" / "thumbnail_ep02_youtube.jpg",
    "out_paths": [
        BASE_DIR / "producao" / "ep02" / "shorts" / "Short_Ep02_Ferrari_vs_Lamborghini_9x16.mp4",
        BASE_DIR / "episodios" / "ep02_ferrari_vs_lamborghini" / "video" / "Short_Ep02_Ferrari_vs_Lamborghini_9x16.mp4",
    ],
    "beats": [
        {
            "id": "b1_gancho",
            "narration": "Como uma única frase arrogante destruiu um império no luxo mundial?",
            "badge": "ITÁLIA · MARANELLO (1962)",
            "image": BASE_DIR / "producao" / "ep02" / "acervo_completo_roteiro" / "01_ato1_insulto_maranello" / "01_estrada_emilia_romagna_ferrari_250gt.jpg",
            "fx_start": 0.42, "fx_end": 0.56, "fy_start": 0.46, "fy_end": 0.46,
            "zoom_start": 1.00, "zoom_end": 1.08,
            "flash": True,
            "sfx": "sub_boom",
            "subtitles": [
                [("UMA FRASE ", COLOR_WHITE), ("ARROGANTE", COLOR_RED_BRIGHT)],
                [("QUE CRIOU UM ", COLOR_WHITE), ("PESADELO!", COLOR_GOLD)],
            ],
        },
        {
            "id": "b2_maranello",
            "narration": "Em 1962, um milionário fabricante de tratores comprou quatro Ferraris... mas todas viviam quebrando.",
            "badge": "CLIENTE FURIOSO EM MARANELLO",
            "image": BASE_DIR / "producao" / "ep02" / "acervo_completo_roteiro" / "01_ato1_insulto_maranello" / "06_portao_historico_maranello.jpg",
            "fx_start": 0.50, "fx_end": 0.62, "fy_start": 0.48, "fy_end": 0.44,
            "zoom_start": 1.00, "zoom_end": 1.07,
            "flash": False,
            "sfx": "whoosh",
            "subtitles": [
                [("4 FERRARIS ", COLOR_RED_BRIGHT), ("NOVAS QUEBRAVAM", COLOR_WHITE)],
                [("TODA ", COLOR_WHITE), ("SEMANA!", COLOR_GOLD)],
            ],
        },
        {
            "id": "b3_descoberta",
            "narration": "Ao mandar abrir o carro na própria oficina, Ferruccio Lamborghini teve um choque brutal.",
            "badge": "A DESCOBERTA NA OFICINA",
            "image": BASE_DIR / "producao" / "ep02" / "acervo_completo_roteiro" / "01_ato1_insulto_maranello" / "05_disco_friccao_borg_beck.jpg",
            "fx_start": 0.48, "fx_end": 0.55, "fy_start": 0.46, "fy_end": 0.46,
            "zoom_start": 1.02, "zoom_end": 1.10,
            "flash": True,
            "sfx": "camera_click",
            "subtitles": [
                [("FERRUCCIO ABRIU ", COLOR_WHITE), ("A TRANSMISSÃO", COLOR_GOLD)],
                [("E TEVE UM ", COLOR_WHITE), ("CHOQUE BRUTAL!", COLOR_RED_BRIGHT)],
            ],
        },
        {
            "id": "b4_liras",
            "narration": "A embreagem caríssima da Ferrari era a mesma peça que ele vendia nos tratores por dez liras.",
            "badge": "1.000 LIRAS VS. 10 LIRAS",
            "image": BASE_DIR / "producao" / "ep02" / "acervo_bruto" / "ferrari_250gt_engine.jpg",
            "fx_start": 0.40, "fx_end": 0.60, "fy_start": 0.46, "fy_end": 0.46,
            "zoom_start": 1.00, "zoom_end": 1.07,
            "flash": False,
            "sfx": "paper_slide",
            "subtitles": [
                [("A MESMA PEÇA DE ", COLOR_WHITE), ("UM TRATOR", COLOR_GOLD)],
                [("COBRADA A ", COLOR_WHITE), ("PREÇO DE OURO!", COLOR_RED_BRIGHT)],
            ],
        },
        {
            "id": "b5_insulto",
            "narration": "Quando confrontou Enzo Ferrari cara a cara, ouviu o insulto fatal: você só sabe dirigir tratores!",
            "badge": "O INSULTO FATAL DE ENZO",
            "image": BASE_DIR / "producao" / "ep02" / "acervo_completo_roteiro" / "01_ato1_insulto_maranello" / "07_escritorio_enzo_ferrari_confronto.jpg",
            "fx_start": 0.22, "fx_end": 0.78, "fy_start": 0.40, "fy_end": 0.40,
            "zoom_start": 1.00, "zoom_end": 1.06,
            "flash": True,
            "sfx": "sub_boom",
            "subtitles": [
                [("\"VOCÊ SÓ SABE ", COLOR_RED_BRIGHT), ("DIRIGIR", COLOR_WHITE)],
                [("TRATORES, ", COLOR_GOLD), ("LAMBORGHINI!\"", COLOR_WHITE)],
            ],
        },
        {
            "id": "b6_juramento",
            "narration": "Ferruccio saiu calado e jurou criar o maior esportivo do mundo a trinta quilômetros de Maranello.",
            "badge": "SANT'AGATA · A VINGANÇA",
            "image": BASE_DIR / "assets" / "capas" / "ep02" / "capa_ato3_ia_raw.jpg",
            "fx_start": 0.20, "fx_end": 0.74, "fy_start": 0.48, "fy_end": 0.48,
            "zoom_start": 1.00, "zoom_end": 1.07,
            "flash": False,
            "sfx": "riser",
            "subtitles": [
                [("NASCE O TOURO ", COLOR_GOLD), ("A 30 KM", COLOR_WHITE)],
                [("DO PORTÃO ", COLOR_WHITE), ("DA FERRARI!", COLOR_RED_BRIGHT)],
            ],
        },
        {
            "id": "b7_cta",
            "narration": "Como essa vingança criou o primeiro supercarro da história está no documentário completo abaixo!",
            "badge": "FERRARI VS. LAMBORGHINI",
            "image": BASE_DIR / "assets" / "capas" / "ep02" / "capa_ato4_ia_raw.jpg",
            "fx_start": 0.46, "fx_end": 0.56, "fy_start": 0.46, "fy_end": 0.46,
            "zoom_start": 1.00, "zoom_end": 1.06,
            "flash": True,
            "is_cta": True,
            "sfx": "record_ping",
            "subtitles": [
                [("A VINGANÇA COMPLETA ", COLOR_GOLD), ("ESTÁ AQUI", COLOR_WHITE)],
                [("TOQUE NO ", COLOR_WHITE), ("VÍDEO ABAIXO!", COLOR_GOLD)],
            ],
        },
    ],
}


if __name__ == "__main__":
    render_anchor_short(CONFIG)
