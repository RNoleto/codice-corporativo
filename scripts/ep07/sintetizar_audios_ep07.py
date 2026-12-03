"""
Síntese Neural de Áudio com Edge-TTS · Episódio 07: EA vs. Take-Two
Códice Corporativo
Gera todas as 25 locuções neurais em pt-BR-AntonioNeural com micropausa de cadência de 0.3s.
"""

import sys
import asyncio
from pathlib import Path
import edge_tts

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR / "scripts" / "ep07"))
from gerar_html_para_pdf_ep07 import EPISODE_DATA

AUDIO_DIR = BASE_DIR / "producao" / "ep07" / "audio"
AUDIO_DIR.mkdir(parents=True, exist_ok=True)

VOICE = "pt-BR-AntonioNeural"

async def synthesize_all():
    print(f"🎙️ Iniciando síntese neural de voz com Edge-TTS ({VOICE})...")
    tasks = []
    
    total = 0
    for act in EPISODE_DATA["acts"]:
        for scene in act["scenes"]:
            for cut in scene["cuts"]:
                cut_id = cut["id"]
                text = cut["narration"]
                out_path = AUDIO_DIR / f"{cut_id}.mp3"
                total += 1
                
                communicate = edge_tts.Communicate(text, VOICE)
                await communicate.save(str(out_path))
                print(f"✓ Áudio sintetizado: {out_path.name} ({out_path.stat().st_size} bytes)")
                
    print(f"\n🎉 Síntese concluída com sucesso! Total de locuções geradas: {total}")

if __name__ == "__main__":
    asyncio.run(synthesize_all())
