"""
Preparador do Ato 4 · Códice Corporativo
Episódio 01 · A Guerra dos Irmãos Dassler (Adidas vs Puma)
Ato 4: O Castelo Desmorona & As Guerras Globais (1948 — 1970)
"""

import os
import asyncio
from pathlib import Path
import edge_tts

BASE_DIR = Path(__file__).resolve().parent.parent
ATO4_DIR = BASE_DIR / "producao" / "ato4"
AUDIO_DIR = ATO4_DIR / "audio"
IMG_DIR = ATO4_DIR / "imagens"
VIDEO_DIR = ATO4_DIR / "video"

AUDIO_DIR.mkdir(parents=True, exist_ok=True)
IMG_DIR.mkdir(parents=True, exist_ok=True)
VIDEO_DIR.mkdir(parents=True, exist_ok=True)

SCENES = [
    {
        "id": "cena_01_apartheid_dos_sapatos",
        "title": "Cena 01 · A Cidade dos Pescoços Dobrados",
        "text": (
            "A partir daquele momento, Herzogenaurach ganhou nos jornais internacionais um apelido sombrio: "
            "A Cidade dos Pescoços Dobrados. Ao caminhar pelas ruas de pedra, antes de dar bom dia, as pessoas olhavam "
            "compulsoriamente para os pés uns dos outros. A cidade inteira foi fatiada ao meio. Se você calçasse Puma, "
            "só podia comprar no açougue alinhado à Puma e beber cerveja na taberna Bäcker. Se vestisse Adidas, frequentava "
            "a padaria rival e bebia no bar Krone. No futebol local, o time do norte jogava de Puma; o do sul jogava de Adidas. "
            "Casamentos entre famílias de lados opostos eram tratados como alta traição. Era uma guerra de trincheiras diária."
        )
    },
    {
        "id": "cena_02_soberba_herberger_adi",
        "title": "Cena 02 · A Soberba de Rudi & O Acordo Secreto",
        "text": (
            "Antes da Copa do Mundo de 1954, o técnico da Seleção da Alemanha Ocidental, Sepp Herberger, procurou seu amigo Rudolf Dassler. "
            "Herberger exigiu uma ajuda de custo mensal de mil marcos alemães para calçar o time com chuteiras Puma. "
            "Rudolf, cego pela soberba, achou a proposta um insulto e colocou o treinador para fora de seu escritório aos berros. "
            "Herberger desceu a colina, cruzou a ponte do Rio Aurach e foi bater na porta de Adi Dassler. "
            "Adi não só pagou a quantia imediatamente, como se ofereceu para ser o roupeiro oficial da delegação na Suíça. "
            "E ele levava na bagagem uma inovação secreta que mudaria os rumos do esporte mundial."
        )
    },
    {
        "id": "cena_03_diluvio_berna_travas",
        "title": "Cena 03 · O Dilúvio de Berna & As Travas de Rosca",
        "text": (
            "Até então, as chuteiras eram botas pesadas com travas fixas de madeira ou couro pregadas na sola. "
            "Se chovia, o couro encharcava, pesava mais de um quilo e as travas curtas perdiam a tração na lama. "
            "Quatro de julho de 1954. Final da Copa no Estádio Wankdorf, em Berna. A Alemanha enfrentava a temida Hungria de Ferenc Puskás, "
            "uma máquina de jogar futebol que estava invicta havia trinta e dois jogos. "
            "Minutos antes do início da partida, os céus se abriram num dilúvio devastador. O campo transformou-se em um pântano viscoso."
        )
    },
    {
        "id": "cena_04_milagre_berna_consagracao",
        "title": "Cena 04 · O Milagre de Berna & O Triunfo da Adidas",
        "text": (
            "Enquanto os astros húngaros escorregavam indefesos com suas travas fixas gastas, Adi Dassler reuniu os atletas alemães "
            "no vestiário e, com uma chave inglesa, desenroscou as travas baixas e instalou cravos longos de metal pontiagudo. "
            "Com tração impecável na lama, a Alemanha Ocidental virou heroicamente o placar para três a dois, conquistando o mundo "
            "no que a história batizou de O Milagre de Berna. A Adidas tornava-se o império soberano dos gramados mundiais. "
            "Do outro lado do rio, Rudolf Dassler assistia à consagração do irmão menor enquanto roía as unhas em um ódio mudo."
        )
    },
    {
        "id": "cena_05_segunda_geracao_pacto_pele",
        "title": "Cena 05 · A Segunda Geração & O Pacto Pelé",
        "text": (
            "Na década de 1960, a disputa foi herdada pela segunda geração familiar: Horst Dassler pela Adidas e Armin Dassler pela Puma. "
            "A rivalidade virou um jogo de espionagem. Emissários invadiam as Vilas Olímpicas com maletas de dinheiro vivo, subornando atletas "
            "para trocarem de patrocinador na calada da noite. Em 1970, exaustas, as diretorias concordaram em assinar um armistício secreto "
            "de cavalheiros: o Pacto Pelé. Nenhuma das duas faria qualquer proposta para Edson Arantes do Nascimento, pois sabiam que "
            "um leilão pelo maior atleta vivo levaria ambas as empresas à ruína financeira."
        )
    },
    {
        "id": "cena_06_traicao_mexico_1970",
        "title": "Cena 06 · A Traição de Guadalajara & A Chuteira do Rei",
        "text": (
            "Mas juramentos de honra não valiam nada diante da sede de vingança. Cladestinamente, Armin Dassler enviou cem mil dólares "
            "em dinheiro vivo e garantiu comissões da linha Puma King para Pelé quebrar o pacto na Copa do México. "
            "Quatorze de junho de 1970. Segundos antes do início de Brasil contra o Peru pelas quartas de final, Pelé ergue o braço para o árbitro "
            "e pede para amarrar os cadarços. O cinegrafista mexicano, previamente subornado pela Puma, dá um close fechado de dez segundos "
            "na televisão global: a Puma King brilhava em tela cheia para quinhentos milhões de espectadores. "
            "A Puma havia aplicado o golpe de marketing de guerrilha mais audacioso e lucrativo de toda a história."
        )
    }
]

async def gerar_audios():
    print("=== GERANDO NARRAÇÕES NEURAIS PARA O ATO 4 (pt-BR-AntonioNeural) ===")
    for sc in SCENES:
        mp3_path = AUDIO_DIR / f"{sc['id']}.mp3"
        print(f"🎙️ Gerando: {sc['title']} -> {mp3_path.name}")
        comm = edge_tts.Communicate(sc['text'], voice="pt-BR-AntonioNeural", rate="-4%")
        await comm.save(str(mp3_path))
        size_kb = mp3_path.stat().st_size / 1024
        print(f"✓ Concluído: {mp3_path.name} ({size_kb:.1f} KB)")

if __name__ == "__main__":
    asyncio.run(gerar_audios())
