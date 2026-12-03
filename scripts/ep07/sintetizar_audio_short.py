"""
Síntese Neural de Voz para o Short 9:16 · Episódio 07: EA vs. Take-Two
Códice Corporativo
Gera as 6 locuções neurais em pt-BR-AntonioNeural para o Short vertical.
"""

import asyncio
from pathlib import Path
import edge_tts

BASE_DIR = Path(__file__).resolve().parent.parent.parent
SHORTS_DIR = BASE_DIR / "producao" / "ep07" / "shorts"
AUDIO_DIR = SHORTS_DIR / "audio"
AUDIO_DIR.mkdir(parents=True, exist_ok=True)

VOICE = "pt-BR-AntonioNeural"

SHORT_SCENES = [
    {
        "id": "s1_gancho",
        "narration": "Em 2008, a dona do FIFA colocou dois bilhões de dólares na mesa para comprar a Rockstar Games antes do lançamento de GTA 4.",
        "badge": "OFERTA DE US$ 2 BILHÕES"
    },
    {
        "id": "s2_ultimato",
        "narration": "A Electronic Arts achava que a dona do GTA estava falindo. Eles deram um ultimato aos acionistas: aceitem o dinheiro ou nós vamos esmagar vocês.",
        "badge": "O ULTIMATO DE WALL STREET"
    },
    {
        "id": "s3_recusa",
        "narration": "Mas o presidente Strauss Zelnick e os criadores do GTA fizeram o impensável: rasgaram a proposta e chamaram a oferta de predatória e oportunista.",
        "badge": "A RECUSA HISTÓRICA"
    },
    {
        "id": "s4_climax",
        "narration": "Duas semanas depois, GTA 4 explodia nas lojas. Em apenas vinte e quatro horas, faturou quinhentos milhões de dólares e quebrou o recorde mundial do entretenimento.",
        "badge": "US$ 500 MILHÕES EM 24H"
    },
    {
        "id": "s5_imperio",
        "narration": "A Take-Two humilhou a EA em Wall Street. E aquela oferta de dois bilhões virou um império que hoje ultrapassa trinta bilhões de dólares.",
        "badge": "DE 2 BI PARA 30 BILHÕES"
    },
    {
        "id": "s6_cta",
        "narration": "A história completa dessa guerra bilionária está no documentário aqui embaixo. Toque no vídeo relacionado e inscreva-se no Códice Corporativo!",
        "badge": "DOCUMENTÁRIO COMPLETO"
    }
]

async def synthesize_short_audio():
    print(f"🎙️ Sintetizando áudios neurais do Short com {VOICE} (rate=+12%)...")
    for scene in SHORT_SCENES:
        sid = scene["id"]
        text = scene["narration"]
        out_mp3 = AUDIO_DIR / f"{sid}.mp3"
        comm = edge_tts.Communicate(text, VOICE, rate="+12%")
        await comm.save(str(out_mp3))
        print(f"✓ {sid}.mp3 gerado com sucesso!")

if __name__ == "__main__":
    asyncio.run(synthesize_short_audio())
