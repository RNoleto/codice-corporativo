"""
Síntese Neural de Voz para o Short 9:16 · Episódio 08: Sony vs. Nintendo
Códice Corporativo
Gera as 6 locuções neurais em pt-BR-AntonioNeural para o Short vertical.
"""

import asyncio
from pathlib import Path
import edge_tts

BASE_DIR = Path(__file__).resolve().parent.parent.parent
SHORTS_DIR = BASE_DIR / "producao" / "ep08" / "shorts"
AUDIO_DIR = SHORTS_DIR / "audio"
AUDIO_DIR.mkdir(parents=True, exist_ok=True)

VOICE = "pt-BR-AntonioNeural"

SHORT_SCENES = [
    {
        "id": "s1_gancho",
        "narration": "Em 2 de junho de 1991, a Nintendo cometeu a maior burrice da história dos negócios: humilhou a parceira Sony diante do mundo inteiro.",
        "badge": "A MAIOR BURRICE DA HISTÓRIA"
    },
    {
        "id": "s2_traicao",
        "narration": "A Sony tinha criado o leitor de CD do Super Nintendo. Mas na feira CES de Chicago, a Nintendo subiu ao palco e anunciou que trocou a Sony pela Philips.",
        "badge": "A TRAIÇÃO DE CHICAGO · 1991"
    },
    {
        "id": "s3_ordem",
        "narration": "No conselho da Sony em Tóquio, todos queriam recuar. Mas o CEO Norio Ohga bateu na mesa e ordenou a Ken Kutaragi: faça o videogame e derrote-os.",
        "badge": "A ORDEM DE GUERRA DA SONY"
    },
    {
        "id": "s4_vinganca",
        "narration": "Quatro anos depois, na feira E3 de 1995, a Sony destruiu os rivais com uma única palavra dita no púlpito: duzentos e noventa e nove dólares.",
        "badge": "E3 1995 · O GOLPE DE US$ 299"
    },
    {
        "id": "s5_destruicao",
        "narration": "O PlayStation vendeu mais de cem milhões de consoles e esmagou a concorrência. Ao tentar sabotar a Sony, a Nintendo gerou seu maior carrasco.",
        "badge": "102 MILHÕES DE CONSOLES"
    },
    {
        "id": "s6_cta",
        "narration": "A investigação completa dessa guerra bilionária está no documentário aqui embaixo. Toque no vídeo relacionado e inscreva-se no Códice Corporativo!",
        "badge": "DOCUMENTÁRIO COMPLETO"
    }
]

async def synthesize_short_audio():
    print(f"🎙️ Sintetizando áudios neurais do Short Ep 08 com {VOICE} (rate=+12%)...")
    for scene in SHORT_SCENES:
        sid = scene["id"]
        text = scene["narration"]
        out_mp3 = AUDIO_DIR / f"{sid}.mp3"
        comm = edge_tts.Communicate(text, VOICE, rate="+12%")
        await comm.save(str(out_mp3))
        print(f"✓ {sid}.mp3 gerado com sucesso!")

if __name__ == "__main__":
    asyncio.run(synthesize_short_audio())
