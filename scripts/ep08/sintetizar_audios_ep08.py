"""
Síntese Neural de Áudio com Edge-TTS · Episódio 08: Sony vs. Nintendo
Códice Corporativo
Gera todas as 35 locuções neurais em pt-BR-AntonioNeural para os cortes c1_a até c5_h.
"""

import sys
import asyncio
from pathlib import Path
import edge_tts

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR / "scripts" / "ep08"))
from gerar_html_para_pdf_ep08 import EPISODE_DATA

AUDIO_DIR = BASE_DIR / "producao" / "ep08" / "audio"
AUDIO_DIR.mkdir(parents=True, exist_ok=True)

VOICE = "pt-BR-AntonioNeural"

async def synthesize_all():
    print(f"🎙️ Iniciando síntese neural de voz com Edge-TTS ({VOICE}) para o Episódio 08...")
    total = 0
    for act in EPISODE_DATA["acts"]:
        for scene in act["scenes"]:
            for cut in scene["cuts"]:
                cut_id = cut["id"]
                text = cut["narration"]
                out_path = AUDIO_DIR / f"{cut_id}.mp3"
                total += 1
                
                print(f"🎙️ [{cut_id}] Sintetizando ({len(text)} caracteres)...")
                communicate = edge_tts.Communicate(text, VOICE)
                await communicate.save(str(out_path))
                print(f"   ✓ Salvo: {out_path.name} ({out_path.stat().st_size} bytes)")
                
    print(f"\n🎉 Síntese concluída com sucesso! Total de locuções geradas: {total}")

if __name__ == "__main__":
    asyncio.run(synthesize_all())
