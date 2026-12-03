"""
Síntese Neural de Voz para o Short 9:16 · Episódio 10: A Dinastia Gucci
Códice Corporativo
Gera as 6 locuções neurais em pt-BR-AntonioNeural (+12% rate) para o Short vertical.
"""

import asyncio
import hashlib
from pathlib import Path
import edge_tts

BASE_DIR = Path(__file__).resolve().parent.parent.parent
SHORTS_DIR = BASE_DIR / "producao" / "ep10" / "shorts"
AUDIO_DIR = SHORTS_DIR / "audio"
AUDIO_DIR.mkdir(parents=True, exist_ok=True)

VOICE = "pt-BR-AntonioNeural"

SHORT_SCENES = [
    {
        "id": "s1_gancho",
        "narration": "Em 1995, o último herdeiro da Gucci foi executado com quatro tiros em Milão. Mas quem ordenou o crime dormia dentro da sua própria casa.",
        "badge": "CRIME EM MILÃO · 1995",
    },
    {
        "id": "s2_ascensao",
        "narration": "Guccio Gucci fundou o império após lavar pratos em Londres. Mas ensinou os próprios filhos a guerrearem entre si pelo controle da empresa.",
        "badge": "O IMPÉRIO DE US$ 10 BI",
    },
    {
        "id": "s3_traicao_irs",
        "narration": "Na terceira geração, a briga virou sangue na diretoria. Humilhado, Paolo entregou fitas secretas ao fisco americano e mandou o próprio pai de 81 anos para a prisão.",
        "badge": "O FILHO CONTRA O PAI · 1986",
    },
    {
        "id": "s4_expulsao",
        "narration": "O sobrinho Maurizio assumiu, torrou fortunas e acumulou quarenta milhões em dívidas. Em 1993, banqueiros o forçaram a vender tudo — varrendo os Gucci da marca.",
        "badge": "O ÚLTIMO HERDEIRO · 1993",
    },
    {
        "id": "s5_viuva_negra",
        "narration": "Rejeitada no divórcio, Patrizia Reggiani contratou um pistoleiro. No dia dos disparos, escreveu no diário: Paraíso. Foi condenada a vinte e nove anos de prisão.",
        "badge": "PARADEISOS · A VIÚVA NEGRA",
    },
    {
        "id": "s6_cta",
        "narration": "A família se destruiu, mas a Gucci renasceu valendo bilhões. O dossiê completo está no vídeo abaixo — toque e inscreva-se no Códice Corporativo!",
        "badge": "DOCUMENTÁRIO COMPLETO",
    },
]


async def synthesize_short_audio():
    print("=======================================================")
    print("🎙️ SINTETIZANDO ÁUDIOS DO SHORT 9:16 · EPISÓDIO 10 (GUCCI)")
    print(f"Voz: {VOICE} | Taxa: +14% | Pacing: Rápido & Dinâmico (<60s)")
    print("=======================================================\n")

    for scene in SHORT_SCENES:
        sid = scene["id"]
        text = scene["narration"]
        out_file = AUDIO_DIR / f"{sid}.mp3"
        md5_file = AUDIO_DIR / f"{sid}.md5"
        h = hashlib.md5(f"{text}|+14%".encode("utf-8")).hexdigest()[:12]

        if not (out_file.exists() and md5_file.exists() and md5_file.read_text(encoding="utf-8").strip() == h and out_file.stat().st_size > 2000):
            print(f"Gerando áudio para [{sid}]: \"{text[:50]}...\"")
            communicate = edge_tts.Communicate(text, VOICE, rate="+14%", pitch="+0Hz")
            await communicate.save(str(out_file))
            md5_file.write_text(h, encoding="utf-8")
        print(f"  ✓ Salvo: {out_file.name} ({out_file.stat().st_size} bytes)")

    print("\n🎉 Todas as 6 locuções do Short Ep10 foram sintetizadas com sucesso!")


if __name__ == "__main__":
    asyncio.run(synthesize_short_audio())
