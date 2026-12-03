import asyncio
from pathlib import Path
import edge_tts

BASE_DIR = Path(__file__).resolve().parent.parent / "producao" / "ato2"
AUDIO_DIR = BASE_DIR / "audio"
AUDIO_DIR.mkdir(parents=True, exist_ok=True)

SCENES = [
    {
        "id": "cena_01_origens_lavanderia",
        "text": "Tudo começou em 1920, no rescaldo sombrio da Primeira Guerra Mundial. Na pacata Herzogenaurach, na Baviera, a Europa estava em ruínas e o desemprego devorava a Alemanha. O jovem Adolf Dassler — conhecido por todos apenas como Adi — decide montar uma modesta oficina de consertos. O endereço? Os fundos da lavanderia de sua mãe, Pauline, na Hindenburgstraße."
    },
    {
        "id": "cena_02_a_sucata_militar",
        "text": "Adi não tinha couro nobre nem máquinas industriais. Ele recolhia capacetes de soldados deixados nas trincheiras, bolsas de munição e restos de borracha de pneus para fabricar calçados de corrida. Adi era a personificação do artesão obsessivo."
    },
    {
        "id": "cena_02_b_obsessao_biomecanica",
        "text": "Enquanto outros jovens bebiam nas tabernas, Adi sentava-se na beira das pistas de atletismo para observar a mecânica dos passos. Sua obsessão era cirúrgica: um calçado esportivo deveria ser o prolongamento anatômico do pé do atleta."
    },
    {
        "id": "cena_03_rudolf_chegada",
        "text": "Mas um gênio técnico trancado numa lavanderia não constrói um império. Adi precisava de um braço para o mundo real. E esse braço chegou em 1924, na figura de seu irmão mais velho: Rudolf Dassler. Rudi era o exato oposto psicológico de Adolf. Se Adi era o silêncio e o cálculo milimétrico, Rudi era o carisma magnético, o bon-vivant, o orador impecável que dominava qualquer sala de reuniões com um charuto na boca."
    },
    {
        "id": "cena_04_registro_fabrica_expansao",
        "text": "Em primeiro de julho de 1924, a sociedade é registrada sob o nome de Gebrüder Dassler Schuhfabrik — a Fábrica de Calçados dos Irmãos Dassler. A divisão de tarefas era perfeita: Adi criava calçados cada vez mais leves e rápidos; Rudi colocava a mala no porta-malas de seu carro e convencia federações inteiras a comprar. Em menos de dez anos, eles já eram os principais fornecedores dos melhores atletas da Alemanha."
    },
    {
        "id": "cena_05_berlim_sombra_politica",
        "text": "Em 1933, Adolf Hitler assume o controle absoluto da Alemanha. Para os irmãos Dassler, o pragmatismo falou mais alto que a consciência: ambos filiaram-se formalmente ao Partido Nazista no mesmo dia de maio daquele ano. Não por fanatismo ideológico profundo, mas por puro oportunismo comercial. O regime colocava a juventude e a preparação física no centro de sua máquina de propaganda. As encomendas de calçados explodiram."
    },
    {
        "id": "cena_06_a_jesse_owens_spikes",
        "text": "Adi colocou vários pares de sapatilhas artesanais dentro de uma mala pesada de couro e viajou mais de quatrocentos quilômetros até Berlim. Entrando sorrateiramente na Vila Olímpica, ele bateu à porta de um homem negro americano: Jesse Owens. Ignorando a paranoia racial que o cercava, Adi colocou os calçados nos pés de Owens e pediu: 'Apenas corra com eles'. Owens calçou."
    },
    {
        "id": "cena_06_b_jesse_owens_podio",
        "text": "O resultado entrou para os anais da humanidade: quatro medalhas de ouro olímpicas humilhando o Terceiro Reich perante o planeta. O mundo inteiro viu as sapatilhas dos irmãos Dassler cruzarem a linha de chegada. Da noite para o dia, a fábrica familiar saltava de dez mil para mais de duzentos mil pares por ano. Eles estavam no topo do mundo."
    }
]

async def gerar_audios():
    for sc in SCENES:
        mp3_path = AUDIO_DIR / f"{sc['id']}.mp3"
        print(f"Gerando áudio: {sc['id']}...")
        communicate = edge_tts.Communicate(sc['text'], voice="pt-BR-AntonioNeural", rate="-4%")
        await communicate.save(str(mp3_path))
        print(f"✓ Áudio salvo: {mp3_path.name}")

if __name__ == "__main__":
    asyncio.run(gerar_audios())
    print("✓ Todos os áudios do Ato 2 foram gerados com sucesso!")
