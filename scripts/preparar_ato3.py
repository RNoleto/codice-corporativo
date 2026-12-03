"""
Preparador do Ato 3 · Códice Corporativo
Episódio 01 · A Guerra dos Irmãos Dassler (Adidas vs Puma)
Ato 3: A Falha Oculta & O Incêndio da Guerra (1939 — 1948)
"""

import os
import asyncio
from pathlib import Path
import edge_tts

BASE_DIR = Path(__file__).resolve().parent.parent
ATO3_DIR = BASE_DIR / "producao" / "ato3"
AUDIO_DIR = ATO3_DIR / "audio"
IMG_DIR = ATO3_DIR / "imagens"
VIDEO_DIR = ATO3_DIR / "video"

AUDIO_DIR.mkdir(parents=True, exist_ok=True)
IMG_DIR.mkdir(parents=True, exist_ok=True)
VIDEO_DIR.mkdir(parents=True, exist_ok=True)

SCENES = [
    {
        "id": "cena_01_mansao_conflito_esposas",
        "title": "Cena 01 · A Bomba-Relógio Doméstica",
        "text": (
            "O dinheiro entrava aos milhões após o triunfo de Berlim, mas uma bomba-relógio "
            "silenciosa estava armada sob o mesmo teto. Na opulenta mansão de três andares na Hindenburgstraße, "
            "os dois irmãos decidiram morar juntos com suas famílias. E foi ali que o veneno começou a circular. "
            "Friedl, a esposa submissa e ressentida de Rudolf, não tolerava a postura altiva de Käthe, "
            "a esposa de Adolf, que já tomava decisões estratégicas na fábrica. O clima na casa tornou-se irrespirável: "
            "as cunhadas não se cumprimentavam nos corredores e bilhetes ríspidos substituíram o diálogo familiar."
        )
    },
    {
        "id": "cena_02_abrigo_antiaereo_1943",
        "title": "Cena 02 · O Estopim Irreversível",
        "text": (
            "Então veio o fatídico ano de 1943. O céu sobre a Francônia ardia sob as bombas incendiárias "
            "da Real Força Aérea britânica. Quando as sirenes antiaéreas uivaram em Herzogenaurach, a família de "
            "Rudolf já estava abrigada no porão de concreto. Minutos depois, ao passar pela porta blindada sob o estrondo "
            "dos motores no céu, Adolf desabafou em voz alta: 'Die dreckigen Bastarde sind schon wieder da!' — "
            "'Os bastardos sujos estão de volta!'. Rudi teve a certeza absoluta de que o insulto era dirigido à sua família. "
            "Adolf jurou que se referia aos bombardeiros aliados. Mas a dúvida foi a centelha fatal: a irmandade havia acabado."
        )
    },
    {
        "id": "cena_03_esforco_guerra_panzerschreck",
        "title": "Cena 03 · Fábrica Bélica & Convocação",
        "text": (
            "Com o decreto de 'Guerra Total' pelo regime, a produção de calçados esportivos foi sumariamente proibida. "
            "As prensas da Gebrüder Dassler foram expropriadas para estampar e soldar peças do temido Panzerschreck, "
            "o lança-foguetes antitanque da infantaria alemã. E ali a rivalidade ganhou contornos de vida ou morte. "
            "Em 1943, Rudolf foi compulsoriamente convocado para a lama do front oriental na Polônia. "
            "Adolf, por sua vez, conseguiu um laudo como técnico industrial indispensável, permanecendo protegido "
            "no comando das instalações. Para Rudolf, aquilo foi uma traição imperdoável: o irmão havia articulado sua ida para a morte."
        )
    },
    {
        "id": "cena_04_delacoes_hammelburg",
        "title": "Cena 04 · As Denúncias Mútuas & Hammelburg",
        "text": (
            "Desesperado, Rudolf abandonou seu posto na Silésia para tentar salvar a empresa e foi preso pela Gestapo por deserção. "
            "Com o colapso nazista em 1945, foi imediatamente capturado pelo exército americano após uma denúncia anônima acusando-o "
            "de ser oficial da SS e espião da inteligência. Rudi passou um ano inteiro encarcerado no campo de prisioneiros de Hammelburg, "
            "convencido de que Adolf havia entregue seu dossiê aos aliados. Em 1946, nas audiências de desnazificação de Adolf, "
            "Rudi compareceu como testemunha de acusação, tentando destruir a reputação do irmão perante os tribunais militares dos Estados Unidos."
        )
    },
    {
        "id": "cena_05_grande_partilha_1948",
        "title": "Cena 05 · A Ruptura Definitiva (A Partilha de 1948)",
        "text": (
            "Em abril de 1948, a farsa acabou. Os dois irmãos sentaram-se em lados opostos de uma mesa e decretaram o divórcio total. "
            "Cada máquina industrial, cada bancada de couro e cada fôrma de sapato foi serrada e dividida rigorosamente meio a meio. "
            "No pátio da fábrica, os operários foram alinhados e obrigados a escolher publicamente a quem servir. "
            "Dois terços dos sapateiros ficaram com o artesão Adolf; toda a equipe comercial e de vendas seguiu o negociador Rudolf. "
            "Rudi cruzou a ponte sobre o Rio Aurach e fundou a PUMA na margem norte. Ao sul, Adolf registrou a ADIDAS. "
            "A Segunda Guerra havia terminado, mas a guerra mais sangrenta do mercado esportivo mundial estava apenas começando."
        )
    }
]

async def gerar_audios():
    print("=== GERANDO NARRAÇÕES NEURAIS PARA O ATO 3 (pt-BR-AntonioNeural) ===")
    for sc in SCENES:
        mp3_path = AUDIO_DIR / f"{sc['id']}.mp3"
        print(f"🎙️ Gerando: {sc['title']} -> {mp3_path.name}")
        comm = edge_tts.Communicate(sc['text'], voice="pt-BR-AntonioNeural", rate="-4%")
        await comm.save(str(mp3_path))
        size_kb = mp3_path.stat().st_size / 1024
        print(f"✓ Concluído: {mp3_path.name} ({size_kb:.1f} KB)")

if __name__ == "__main__":
    asyncio.run(gerar_audios())
