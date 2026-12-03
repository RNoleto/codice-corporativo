"""
Síntese Neural de Voz com Edge-TTS · Episódio 10: A Dinastia Gucci
Códice Corporativo
Gera todas as locuções neurais em pt-BR-AntonioNeural para os 26 cortes do Episódio 10.
"""

import asyncio
import hashlib
import sys
from pathlib import Path
import edge_tts

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR / "scripts" / "ep10"))
from gerar_html_para_pdf_ep10 import EPISODE_DATA

AUDIO_DIR = BASE_DIR / "producao" / "ep10" / "audio"
AUDIO_DIR.mkdir(parents=True, exist_ok=True)

VOICE = "pt-BR-AntonioNeural"


async def synthesize_all():
    print(f"🎙️ Iniciando síntese neural de voz com Edge-TTS ({VOICE}) · EP10...")
    total = 0

    for act in EPISODE_DATA["acts"]:
        act_num = act["num"]
        print(f"\n🏛️ ATO {act_num}: {act['title']}")
        for scene in act["scenes"]:
            for cut in scene["cuts"]:
                cid = cut["id"].lower()
                text = cut["narration"]
                out_path = AUDIO_DIR / f"{cid}.mp3"
                md5_path = AUDIO_DIR / f"{cid}.md5"
                h = hashlib.md5(text.encode("utf-8")).hexdigest()[:12]

                if not (out_path.exists() and md5_path.exists() and md5_path.read_text(encoding="utf-8").strip() == h and out_path.stat().st_size > 2000):
                    comm = edge_tts.Communicate(text, VOICE)
                    await comm.save(str(out_path))
                    md5_path.write_text(h, encoding="utf-8")
                total += 1
                sz = out_path.stat().st_size
                print(f"  ✓ [{cid}] {sz} bytes: {text[:58]}...")

    print(f"\n🎉 Síntese Ep10 concluída! Total de locuções: {total}")


if __name__ == "__main__":
    asyncio.run(synthesize_all())
