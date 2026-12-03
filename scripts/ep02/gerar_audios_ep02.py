"""
Gerador de Áudios de Locução (Edge-TTS) · Códice Corporativo
Episódio 02 · A Guerra do Cavalo e do Touro: Ferrari vs. Lamborghini
"""

import asyncio
from pathlib import Path
import edge_tts

BASE_DIR = Path(__file__).resolve().parent.parent.parent / "producao" / "ep02"
VOICE = "pt-BR-AntonioNeural"

ATOS_DATA = {
    "ato1": [
        {
            "id": "cena_01_gancho_fatal",
            "title": "Cena 01 · A Fita Métrica do Orgulho",
            "text": (
                "Há momentos na história do capitalismo em que uma única frase dita com arrogância "
                "é capaz de incendiar um império e criar, do mais absoluto nada, o seu maior pesadelo. "
                "No início dos anos sessenta, as estradas de terra batida da Emilia-Romagna, no norte da Itália, "
                "eram o palco de um contraste brutal. De um lado, camponeses puxavam arados sob o sol escaldante. "
                "Do outro, ricos aristocratas aceleravam as mais barulhentas máquinas já construídas pela mão humana: "
                "as lendárias Ferraris do comendador Enzo Ferrari. Mas havia um homem na região que não se curvava "
                "à lenda de Maranello. O seu nome era Ferruccio Lamborghini. E ele estava furioso."
            )
        },
        {
            "id": "cena_02_embreagem_10_liras",
            "title": "Cena 02 · A Embreagem de Dez Liras",
            "text": (
                "Ferruccio era o fabricante de tratores mais próspero da Itália pós-guerra. Ele entendia de engrenagens, "
                "de torque e de aço como poucos homens vivos. Apaixonado por velocidade, comprou não uma, mas quatro Ferraris de rua. "
                "Mas havia um problema crônico e irritante: a embreagem daqueles carros refinados quebrava repetidamente. "
                "Cansado de viagens frustrantes a Maranello para consertos que demoravam semanas, Ferruccio mandou seus próprios "
                "mecânicos de tratores abrirem a transmissão do seu bólido. Quando a peça foi colocada sobre a bancada, o choque foi imediato. "
                "A embreagem que a Ferrari instalava em seus esportivos de luxo e cobrava mil liras por cada troca era rigorosamente "
                "o mesmo componente comercial comercializado nos seus próprios tratores rurais por míseras dez liras. "
                "Ferruccio não era um cliente ingênuo. Ele era um industrial. E decidiu que Enzo Ferrari precisava ouvir uma lição de engenharia."
            )
        },
        {
            "id": "cena_03_insulto_maranello",
            "title": "Cena 03 · O Portão de Maranello & O Desdém",
            "text": (
                "Naquela manhã de 1962, os dois maiores egos industriais da Itália sentaram-se frente a frente. "
                "Enzo Ferrari, o monarca absoluto das pistas, olhou para o homem robusto à sua frente com o desdém "
                "de quem não tolerava críticas de mortais comuns. Ferruccio expôs a falha técnica com precisão de mecânico: "
                "a embreagem era frágil demais para a potência do motor. Enzo mal esperou o fim da frase. Ergueu a cabeça e disparou "
                "as palavras que ecoariam para sempre: 'A embreagem está perfeita, Lamborghini. O problema não é o carro. "
                "É você, que é apenas um fabricante de tratores que não sabe guiar uma Ferrari. Volte para os seus campos e deixe os esportivos "
                "para quem realmente entende!'. Houve um silêncio cortante na sala. Ferruccio levantou-se em silêncio. "
                "Naquele exato segundo, a história do automobilismo mundial mudava para sempre."
            )
        }
    ],
    "ato2": [
        {
            "id": "cena_01_infancia_guerra",
            "title": "Cena 01 · A Lama de Renazzo & A Forja da Guerra",
            "text": (
                "Para entender a fúria e a determinação de Ferruccio Lamborghini, é preciso voltar à terra. "
                "Nascido em 1916 em Renazzo di Cento, filho de produtores de uva, todos esperavam que ele seguisse a tradição da família na lavoura. "
                "Mas Ferruccio odiava a monotonia da terra e era fascinado pelo motor a combustão. Enquanto os outros jovens cuidavam das videiras, "
                "ele passava as tardes desmontando motores de bombas de irrigação no celeiro do pai. "
                "Quando a Segunda Guerra Mundial estourou, Ferruccio foi enviado para a ilha grega de Rodes como chefe da seção de mecânica da Força Aérea Italiana. "
                "Longe do continente e sob escassez total de suprimentos, ele aprendeu a mais valiosa de todas as artes: "
                "fazer máquinas perfeitas funcionarem utilizando apenas sucata, peças remendadas e pura inventividade."
            )
        },
        {
            "id": "cena_02_trator_carioca",
            "title": "Cena 02 · O Trator Carioca & A Reconstrução",
            "text": (
                "Em 1945, a Itália acordou das cinzas da guerra arrasada, mas faminta por reconstrução. "
                "Os camponeses precisavam mecanizar o campo com urgência, mas tratores importados eram inacessíveis. "
                "Ferruccio teve uma sacada genial de negócios: comprou a preços irrisórios carcaças de tanques, jipes e caminhões abandonados pelas tropas aliadas. "
                "Em sua pequena oficina de Cento, criou o lendário Trator Carioca. Ele desenvolveu um vaporizador mecânico revolucionário "
                "que permitia ao motor ligar com gasolina e, após aquecido, rodar com óleo combustível pesado e muito barato. "
                "Foi um estrondo de vendas. Em poucos anos, a Lamborghini Trattori tornou-se uma das maiores potências agrícolas de toda a Europa."
            )
        },
        {
            "id": "cena_03_imperio_bruciatori",
            "title": "Cena 03 · O Magnata das Chamas",
            "text": (
                "Ferruccio não parou por aí. Percebendo a rápida modernização dos edifícios italianos, fundou a Lamborghini Bruciatori, "
                "fabricando queimadores industriais de caldeiras e modernos aparelhos de ar-condicionado. "
                "Aos quarenta e cinco anos de idade, ele era um multimilionário consagrado que podia comprar praticamente qualquer coisa no planeta. "
                "Mas enquanto a maioria dos novos ricos gastava fortunas em iates e festas na Riviera, a verdadeira obsessão de Ferruccio "
                "permanecia onde sempre esteve: no rugido dos motores mais velozes do mundo."
            )
        }
    ],
    "ato3": [
        {
            "id": "cena_01_fabrica_sant_agata",
            "title": "Cena 01 · A Fábrica no Quintal de Maranello",
            "text": (
                "Em maio de 1963, a placa de bronze foi fixada no solo: nascia oficialmente a Automobili Ferruccio Lamborghini. "
                "E a localização não foi escolhida por acaso. Ferruccio ergueu um complexo industrial ultramoderno em Sant'Agata Bolognese, "
                "a exatos trinta quilômetros da sede da Ferrari em Maranello. Era uma afronta geográfica calculada com requintes de crueldade: "
                "Enzo Ferrari sentiria a fumaça das chaminés de Lamborghini todos os dias pela manhã. "
                "Quando a imprensa financeira zombou de Ferruccio, dizendo que um fabricante de tratores perderia até o último centavo "
                "tentando construir carros esportivos, o italiano apenas sorriu. Ele não queria construir carros de corrida. "
                "Ele queria construir algo muito mais perigoso: o melhor carro de rua de todo o planeta."
            )
        },
        {
            "id": "cena_02_fuga_cerebros_bizzarrini",
            "title": "Cena 02 · A Traição dos Cérebros: Giotto Bizzarrini",
            "text": (
                "O golpe mais impiedoso contra Enzo veio através dos seus próprios generais. Dois anos antes, em 1961, "
                "uma revolta interna na Ferrari havia culminado na demissão em massa dos maiores talentos de engenharia de Maranello. "
                "Ferruccio foi direto na ferida aberta: contratou Giotto Bizzarrini, o homem genial que havia projetado o motor da Ferrari 250 GTO. "
                "A ordem dada a Bizzarrini foi simples e selvagem: 'Eu quero um motor V12 com o mesmo deslocamento da Ferrari, "
                "mas com o dobro de potência e que funcione com a suavidade de uma seda suíça'. "
                "Para completar o esquadrão de elite, contratou dois jovens prodígios: Gian Paolo Dallara, de apenas 26 anos, para o chassi, "
                "e Paolo Stanzani para coordenar a produção."
            )
        },
        {
            "id": "cena_03_o_touro_350gtv",
            "title": "Cena 03 · O Touro contra o Cavalo & O Salão de Turim",
            "text": (
                "Para o emblema da nova marca, Ferruccio dispensou escudos aristocráticos e brasões monárquicos. "
                "Nascido sob o signo de Touro, ele escolheu o animal que definia sua própria personalidade: o Touro Miura, imponente, "
                "musculoso e pronto para a investida mortal. Era o oposto do esbelto Cavalo Rampante de Enzo. "
                "No Salão do Automóvel de Turim de 1963, a Lamborghini revelou ao mundo o 350 GTV. "
                "Sob o capô, um motor V12 de 3,5 litros com quatro comandos de válvulas e seis carburadores Weber entregando brutais 360 cavalos, "
                "superando com folga qualquer Ferrari de série da época. O mundo automotivo estava atônito: o homem dos tratores não estava brincando."
            )
        }
    ],
    "ato4": [
        {
            "id": "cena_01_conspiracao_miura",
            "title": "Cena 01 · A Conspiração Noturna de Dallara e Gandini",
            "text": (
                "Mas o verdadeiro míssil de destruição em massa foi concebido às escondidas. Nas noites de 1965, "
                "após o expediente formal da fábrica, Dallara, Stanzani e o piloto de testes Bob Wallace ficavam até de madrugada desenhando "
                "um chassi secreto, conhecido como Projeto 400 TP. Eles queriam fazer o que a Ferrari considerava impossível para carros de passeio: "
                "colocar o gigantesco motor V12 no meio do carro, atrás das costas do motorista e na frente do eixo traseiro, "
                "exatamente como nos protótipos das 24 Horas de Le Mans. Quando Ferruccio viu o protótipo, não hesitou: "
                "aprovou o orçamento imediatamente. E entregou as linhas da carroceria para um jovem desenhista de 27 anos do estúdio Bertone: Marcello Gandini."
            )
        },
        {
            "id": "cena_02_salao_genebra_1966",
            "title": "Cena 02 · Salão de Genebra de 1966: Nasce o Supercarro",
            "text": (
                "O que aconteceu no Salão de Genebra em março de 1966 entrou para a eternidade do design. "
                "Quando o manto de seda caiu e revelou o Lamborghini Miura, o salão inteiro emudeceu. "
                "As linhas baixas, sensuais e agressivas de Gandini, com os faróis escamoteáveis cercados por cílios pretos "
                "e entradas de ar esculpidas nas portas, pareciam ter sido forjadas em outra galáxia. "
                "Capaz de atingir estonteantes 280 quilômetros por hora, o Miura não era apenas um carro esportivo rápido. "
                "Os jornalistas internacionais tiveram que inventar uma categoria inteiramente nova para descrevê-lo: nascia o primeiro Supercarro da história."
            )
        },
        {
            "id": "cena_03_sinatra_panico_ferrari",
            "title": "Cena 03 · Sinatra, o Rock & O Pânico em Maranello",
            "text": (
                "Em questão de semanas, as Ferraris de motor dianteiro começaram a parecer obsoletas, pesadas e arcaicas. "
                "O Miura virou o símbolo supremo do poder global. De Miles Davis a Rod Stewart, de astros do cinema a reis árabes, "
                "todos queriam exibir o touro de Sant'Agata. Quando Frank Sinatra comprou seu Miura laranja com interior em couro de javali, "
                "ele resumiu a rivalidade de forma fulminante: 'Você compra uma Ferrari quando quer ser alguém. Você compra um Lamborghini quando já é alguém'. "
                "Em Maranello, o pânico técnico se instalou. Enzo Ferrari foi forçado a engolir o próprio orgulho e ordenar a criação às pressas "
                "de modelos com motor central para não ser varrido do mercado. A vingança da embreagem estava consagrada."
            )
        }
    ],
    "ato5": [
        {
            "id": "cena_01_crise_petroleo_1973",
            "title": "Cena 01 · A Tormenta de 1973 & O Adeus sem Dívidas",
            "text": (
                "Mas o mundo dos negócios não perdoa reviravoltas geopolíticas. Em outubro de 1973, a Guerra do Yom Kippur "
                "deflagrou a primeira grande Crise Global do Petróleo. O preço do barril quadruplicou da noite para o dia, "
                "a gasolina foi severamente racionada no Ocidente e o mercado de monstros devoradores de combustível despencou no abismo. "
                "Ao mesmo tempo, greves sindicais paralisaram as exportações da fábrica de tratores de Ferruccio. "
                "Muitos industriais teriam quebrado ou insistido até a ruína judicial. Mas Ferruccio era, acima de tudo, um homem da terra. "
                "Entre 1972 e 1974, vendeu todas as suas ações da Automobili Lamborghini para investidores suíços, "
                "pagou cada um dos seus credores e fornecedores até o último centavo, e despediu-se da fábrica de cabeça erguida."
            )
        },
        {
            "id": "cena_02_vinhas_la_fiorita",
            "title": "Cena 02 · As Vinhas de La Fiorita & O Sangue di Miura",
            "text": (
                "Ferruccio retirou-se para uma propriedade de 32 hectares chamada La Fiorita, às margens do sereno Lago Trasimeno. "
                "Nos vinte anos seguintes, voltou às suas raízes ancestrais: plantou vinhedos premiados, produziu o celebrado vinho tinto "
                "batizado de Sangue di Miura, construiu seu próprio campo de golfe e viveu com a paz de quem não devia nada a ninguém. "
                "Quando faleceu em fevereiro de 1993, aos 76 anos, um detalhe comovente marcou seu funeral: seu caixão de mogno não foi levado "
                "em uma limusine de luxo, mas puxado lentamente pelas ruas de sua terra natal por um de seus primeiros tratores de 1948."
            )
        },
        {
            "id": "cena_03_caso_nas_telas_filme",
            "title": "Cena 03 · O Caso nas Telas: O Filme de 2022",
            "text": (
                "A história desse choque de titãs foi imortalizada no cinema no filme de 2022, 'Lamborghini: O Homem por Trás da Lenda', "
                "estrelado por Frank Grillo como Ferruccio e Gabriel Byrne no papel de Enzo. O filme captura com fidelidade cirúrgica "
                "a tensão daquele diálogo decisivo de 1962 que mudou a engenharia mundial. E a ironia do capitalismo é poética: "
                "Enzo Ferrari também perdeu o controle independente da sua empresa, precisando vendê-la para o gigante FIAT para não falir. "
                "Já a Lamborghini, resgatada pelo Grupo Volkswagen e Audi, transformou-se em uma máquina bilionária que continua batendo "
                "recordes históricos de faturamento ano após ano."
            )
        },
        {
            "id": "cena_04_licao_moral_encerramento",
            "title": "Cena 04 · A Lição Moral & Encerramento",
            "text": (
                "A história de Enzo Ferrari e Ferruccio Lamborghini ensina uma lição imutável para qualquer líder corporativo: "
                "a arrogância é o maior presente que você pode entregar ao seu concorrente. Quando você desdenha de um homem que possui inteligência prática, "
                "recursos e determinação inabalável, você não está apenas insultando um cliente insatisfeito. "
                "Você está financiando o arquiteto da sua própria humilhação. "
                "Este é o Códice Corporativo. Se você aprecia os bastidores reais dos maiores impérios do mundo, inscreva-se no canal e ative o sino. "
                "Até o próximo episódio."
            )
        }
    ]
}

async def generate_audio(ato_key, scene):
    out_dir = BASE_DIR / ato_key / "audio"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / f"{scene['id']}.mp3"
    print(f"🎙️ Gerando locução ({ato_key}): {scene['title']} -> {out_file.name}")
    communicate = edge_tts.Communicate(scene["text"], VOICE, rate="+0%", volume="+0%")
    await communicate.save(str(out_file))
    print(f"✓ Concluído: {out_file.name} ({out_file.stat().st_size / 1024:.1f} KB)")

async def main():
    print("=======================================================")
    print("🎙️ INICIANDO GERAÇÃO DE LOCUÇÃO DE TODOS OS 5 ATOS (EP 02)")
    print("=======================================================\n")
    for ato_key, scenes in ATOS_DATA.items():
        print(f"\n--- {ato_key.upper()} ---")
        for scene in scenes:
            await generate_audio(ato_key, scene)
    print("\n=======================================================")
    print("🎉 TODAS AS LOCUÇÕES DOS 5 ATOS FORAM GERADAS COM SUCESSO!")
    print("=======================================================\n")

if __name__ == "__main__":
    asyncio.run(main())
