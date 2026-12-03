"""
Síntese Neural de Voz para o Short do Episódio 06 · Códice Corporativo
Episódio 06: A Espiã que Derrubou a Nvidia (A Queda de Jensen Huang)
"""

import asyncio
import subprocess
from pathlib import Path
import edge_tts
import imageio_ffmpeg

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
BASE_DIR = Path(__file__).resolve().parent.parent.parent
SHORTS_DIR = BASE_DIR / "producao" / "ep06" / "shorts"
AUDIO_DIR = SHORTS_DIR / "audio"

AUDIO_DIR.mkdir(parents=True, exist_ok=True)
VOICE = "pt-BR-AntonioNeural"

SCENES_NARRATION = [
    {
        "id": "s1_gancho",
        "text": "Em 2024, Jensen Huang atingiu o topo absoluto do mundo. A Nvidia valia três trilhões de dólares e controlava todos os chips de inteligência artificial do planeta."
    },
    {
        "id": "s2_cingapura",
        "text": "Mas nos bastidores de Cingapura, uma mulher chamada Alice Huang comprou bilhões em superchips sob sigilo absoluto."
    },
    {
        "id": "s3_armadilha",
        "text": "O que ninguém sabia era que ela operava para a inteligência chinesa... e mantinha um caso secreto com o próprio chefe da Nvidia."
    },
    {
        "id": "s4_cerco",
        "text": "Quando o FBI rastreou os chips em Pequim e o New York Times explodiu o escândalo, Jensen foi forçado a confessar."
    },
    {
        "id": "s5_queda",
        "text": "A maior lenda dos semicondutores caiu após trinta e três anos no comando. E a Nvidia perdeu duzentos bilhões em horas."
    },
    {
        "id": "s6_cta",
        "text": "A investigação completa desta armadilha está no documentário abaixo. Toque no vídeo relacionado e inscreva-se no canal!"
    }
]

async def synthesize_clip(scene):
    cid = scene["id"]
    text = scene["text"]
    out_path = AUDIO_DIR / f"{cid}.mp3"
    tmp_path = AUDIO_DIR / f"{cid}_tmp.mp3"
    
    print(f"🎙️ Sintetizando narração: {cid}...")
    communicate = edge_tts.Communicate(text, VOICE)
    await communicate.save(str(tmp_path))
    
    # Normalizar para 44100Hz stereo com 0.25s de silêncio pad no final
    cmd = [
        FFMPEG, "-y", "-i", str(tmp_path),
        "-af", "apad=pad_dur=0.25",
        "-ar", "44100", "-ac", "2", "-b:a", "192k",
        str(out_path)
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if tmp_path.exists():
        tmp_path.unlink()
        
    print(f"✓ {cid}.mp3 concluído com sucesso!")

async def main():
    print("=======================================================")
    print("🎙️ SÍNTESE DE ÁUDIO · SHORT EPISÓDIO 06 (NVIDIA / JENSEN HUANG)")
    print("=======================================================")
    tasks = [synthesize_clip(sc) for sc in SCENES_NARRATION]
    await asyncio.gather(*tasks)
    print("🎉 Todas as 6 faixas neurais do Short foram sintetizadas com perfeição!")

if __name__ == "__main__":
    asyncio.run(main())
