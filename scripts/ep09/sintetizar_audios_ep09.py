"""
Síntese Neural de Voz com Edge-TTS · Episódio 09: A Morte da Kodak
Códice Corporativo
Gera as 25 locuções neurais em pt-BR-AntonioNeural para os cortes do Episódio 09.
"""

import sys
import asyncio
from pathlib import Path
import edge_tts

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR / "scripts" / "ep09"))
from gerar_html_para_pdf_ep09 import EPISODE_DATA

AUDIO_DIR = BASE_DIR / "producao" / "ep09" / "audio"
AUDIO_DIR.mkdir(parents=True, exist_ok=True)

VOICE = "pt-BR-AntonioNeural"

async def synthesize_all():
    print(f"🎙️ Iniciando síntese neural de voz com Edge-TTS ({VOICE})...")
    total = 0
    
    for act in EPISODE_DATA["acts"]:
        act_num = act["num"]
        print(f"\n🏛️ ATO {act_num}: {act['title']}")
        for scene in act["scenes"]:
            for cut in scene["cuts"]:
                cid = cut["id"]
                text = cut["narration"]
                out_path = AUDIO_DIR / f"{cid}.mp3"
                
                # Síntese
                comm = edge_tts.Communicate(text, VOICE)
                await comm.save(str(out_path))
                total += 1
                sz = out_path.stat().st_size
                print(f"  ✓ [{cid}] {sz} bytes: {text[:60]}...")
                
    print(f"\n🎉 Síntese concluída com sucesso! Total de locuções geradas: {total}")

if __name__ == "__main__":
    asyncio.run(synthesize_all())
