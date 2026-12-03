"""
Síntese Neural de Voz para o Short 9:16 · Episódio 09: A Morte da Kodak
Códice Corporativo
Gera as 6 locuções neurais em pt-BR-AntonioNeural (+12% rate) para o Short vertical.
"""

import asyncio
from pathlib import Path
import edge_tts

BASE_DIR = Path(__file__).resolve().parent.parent.parent
SHORTS_DIR = BASE_DIR / "producao" / "ep09" / "shorts"
AUDIO_DIR = SHORTS_DIR / "audio"
AUDIO_DIR.mkdir(parents=True, exist_ok=True)

VOICE = "pt-BR-AntonioNeural"

SHORT_SCENES = [
    {
        "id": "s1_gancho",
        "narration": "Em 1975, um jovem engenheiro da Kodak construiu a primeira câmera digital do mundo. Mas a diretoria deu uma ordem que destruiu a empresa.",
        "badge": "A INVENÇÃO PROIBIDA · 1975"
    },
    {
        "id": "s2_reacao",
        "narration": "Quando Steve Sasson mostrou o protótipo, os homens de terno disseram: 'Isso é fofo, Steve... mas tranque isso no cofre e nunca conte para ninguém!'",
        "badge": "A SENTENÇA DO COFRE"
    },
    {
        "id": "s3_monopolio",
        "narration": "A Kodak dominava 90% do mercado com 80% de lucro vendendo caixinhas de filme. Eles tinham pânico de que a câmera digital matasse sua mina de ouro.",
        "badge": "O MONOPÓLIO DE 80%"
    },
    {
        "id": "s4_colapso",
        "narration": "Mas o futuro não perdoa: Sony e Canon adotaram o digital, e em 2007 Steve Jobs lançou o iPhone, aniquilando a fotografia tradicional.",
        "badge": "O GOLPE FATAL · 2007"
    },
    {
        "id": "s5_falencia",
        "narration": "Em 2012, a gigante centenária declarou falência. A Kodak foi morta exatamente pela tecnologia que ela mesma inventou e tentou esconder.",
        "badge": "FALÊNCIA DO CAPÍTULO 11"
    },
    {
        "id": "s6_cta",
        "narration": "A investigação completa desta autópsia corporativa está no documentário aqui embaixo. Toque no vídeo relacionado e inscreva-se no Códice Corporativo!",
        "badge": "DOCUMENTÁRIO COMPLETO"
    }
]

async def synthesize_short_audio():
    print("=======================================================")
    print("🎙️ SINTETIZANDO ÁUDIOS DO SHORT 9:16 · EPISÓDIO 09 (KODAK)")
    print(f"Voz: {VOICE} | Taxa: +12% | Pacing: Rápido & Dinâmico")
    print("=======================================================\n")
    
    for scene in SHORT_SCENES:
        sid = scene["id"]
        text = scene["narration"]
        out_file = AUDIO_DIR / f"{sid}.mp3"
        
        print(f"Gerando áudio para [{sid}]: \"{text[:45]}...\"")
        communicate = edge_tts.Communicate(text, VOICE, rate="+12%", pitch="+0Hz")
        await communicate.save(str(out_file))
        print(f"  ✓ Salvo: {out_file.name} ({out_file.stat().st_size} bytes)")
        
    print("\n🎉 Todas as 6 locuções do Short foram sintetizadas com sucesso!")

if __name__ == "__main__":
    asyncio.run(synthesize_short_audio())
