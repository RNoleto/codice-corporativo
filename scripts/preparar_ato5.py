"""
Preparador do Ato 5 · Códice Corporativo
Episódio 01 · A Guerra dos Irmãos Dassler (Adidas vs Puma)
Ato 5: A Ruína Pessoal, O Caso nas Telas & A Lição Moral (1970 — Presente)
"""

import os
import asyncio
from pathlib import Path
import edge_tts

BASE_DIR = Path(__file__).resolve().parent.parent
ATO5_DIR = BASE_DIR / "producao" / "ato5"
AUDIO_DIR = ATO5_DIR / "audio"
IMG_DIR = ATO5_DIR / "imagens"
VIDEO_DIR = ATO5_DIR / "video"

AUDIO_DIR.mkdir(parents=True, exist_ok=True)
IMG_DIR.mkdir(parents=True, exist_ok=True)
VIDEO_DIR.mkdir(parents=True, exist_ok=True)

SCENES = [
    {
        "id": "cena_01_mortes_sepulturas_opostas",
        "title": "Cena 01 · O Ódio que Venceu a Morte (1974 — 1978)",
        "text": (
            "As vitórias nos estádios e os bilhões de faturamento cobraram um preço implacável na alma. "
            "Em 27 de outubro de 1974, Rudolf Dassler sucumbiu a um câncer de pulmão. Quase quatro anos depois, "
            "em 6 de setembro de 1978, Adolf sofreu um colapso cardíaco e partiu. Durante trinta anos, nenhum dos dois buscou reconciliação. "
            "Morreram como viveram: alimentando a ferida. E para que o rancor sobrevivesse à própria carne, foram sepultados "
            "nos cantos mais extremos possíveis do cemitério municipal de Herzogenaurach. Nem a terra sagrada teve permissão "
            "de aproximar os ossos dos dois irmãos."
        )
    },
    {
        "id": "cena_02_perda_controle_paz_2009",
        "title": "Cena 02 · A Perda do Controle Familiar & O Amistoso da Paz",
        "text": (
            "A ironia do capitalismo não perdoou a família Dassler. Na década de 1990, guerras amargas de herança, endividamento "
            "e má gestão forçaram os descendentes a venderem o controle total das duas marcas na bolsa de Frankfurt. "
            "Hoje, a Adidas vale dezenas de bilhões de euros e domina o segundo posto mundial, enquanto a Puma reina no lifestyle "
            "e automobilismo. Em 21 de setembro de 2009, num gesto diplomático promovido pela ONU, operários e executivos das duas companhias "
            "disputaram um histórico jogo amistoso com times mistos, pondo fim formal a sessenta anos de hostilidade sangrenta."
        )
    },
    {
        "id": "cena_03_caso_nas_telas_filme_livro",
        "title": "Cena 03 · O Caso nas Telas: Duelo de Irmãos & Sneaker Wars",
        "text": (
            "Essa tragédia moderna era cinematográfica demais para ficar restrita aos livros. Em 2016, a televisão alemã produziu "
            "o aclamado filme histórico Duelo de Irmãos, dirigido por Oliver Dommenget. A obra retrata com fidelidade cirúrgica "
            "a claustrofobia da mansão dividida, a audácia da sapatilha de Jesse Owens em Berlim e a tensão nos tribunais de guerra. "
            "Para quem busca a investigação documental crua, o livro clássico Sneaker Wars, da jornalista Barbara Smit, desenterra "
            "as atas secretas de espionagem e os interrogatórios militares que revelam os bastidores mais obscuros desse duelo."
        )
    },
    {
        "id": "cena_04_licao_moral_encerramento",
        "title": "Cena 04 · O Legado do Ódio & O Encerramento do Códice",
        "text": (
            "No fim das contas, o que resta do legado dos irmãos Dassler? Adolf e Rudolf provaram que a ambição e o ressentimento "
            "podem erguer impérios monumentais e revolucionar o marketing global. Mas o sucesso material é incapaz de comprar a paz de espírito. "
            "Eles calçaram os pés de reis do esporte e governaram o mundo... mas terminaram seus dias solitários, encarando o silêncio "
            "de sepulturas separadas pelo vazio. O império sobreviveu; a família foi aniquilada. "
            "Se esta investigação histórica agregou valor à sua visão dos bastidores dos grandes negócios, inscreva-se no Códice Corporativo, "
            "deixe seu like e ative o sino. Até o próximo dossiê."
        )
    }
]

async def gerar_audios():
    print("=== GERANDO NARRAÇÕES NEURAIS PARA O ATO 5 (pt-BR-AntonioNeural) ===")
    for sc in SCENES:
        mp3_path = AUDIO_DIR / f"{sc['id']}.mp3"
        print(f"🎙️ Gerando: {sc['title']} -> {mp3_path.name}")
        comm = edge_tts.Communicate(sc['text'], voice="pt-BR-AntonioNeural", rate="-4%")
        await comm.save(str(mp3_path))
        size_kb = mp3_path.stat().st_size / 1024
        print(f"✓ Concluído: {mp3_path.name} ({size_kb:.1f} KB)")

if __name__ == "__main__":
    asyncio.run(gerar_audios())
