"""
Gerador de HTML Completo para PDF · Episódio 04: Netflix vs. Blockbuster
Cria o documento HTML estruturado e formatado em A4 retrato com todas as imagens,
timestamps precisos, notas de movimento Ken Burns, sound design, HUDs e locução integral.
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep04"
HTML_OUT = BASE_DIR / "roteiro_visual_ep04_para_pdf.html"

# Dados estruturados de todos os atos, cenas e cortes
EPISODE_DATA = {
    "title": "Netflix vs. Blockbuster",
    "subtitle": "A Soberba de US$ 50 Milhões que Destruiu um Império",
    "meta_badge": "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA · EPISÓDIO 04",
    "hero_image": "thumbnail_ep04_youtube.jpg",
    "conclusion_image": "producao/ep04/imagens/c5_g.jpg",
    "stats": {
        "duration": "14m 00s",
        "acts": 5,
        "cuts": 32,
        "pacing": "8 a 15s"
    },
    "acts": [
        {
            "num": 1,
            "title": "O Gancho Fatal & A Sala de Dallas",
            "period": "ANO: 2000",
            "time": "00:00 — 02:45",
            "cover": "producao/ep04/capas/capa_ato1.jpg",
            "desc": "A reunião no 27º andar em Dallas, a oferta humilde de US$ 50 milhões e o deboche corporativo.",
            "scenes": [
                {
                    "num": "01",
                    "title": "A Reunião Que Custou 300 Bilhões",
                    "time": "00:00 — 01:30",
                    "cuts": [
                        {
                            "id": "c1_a",
                            "img": "producao/ep04/imagens/c1_a.jpg",
                            "time": "00:00 — 00:15 (15s)",
                            "title": "A Sede do Império em Dallas",
                            "tag": "ARQUIVO HISTÓRICO",
                            "hud": "SEDE DA BLOCKBUSTER · DALLAS, TEXAS (ANO 2000)",
                            "motion": "Tilt-Up imponente revelando o arranha-céu espelhado de Dallas",
                            "sfx": "Sintetizador grave, vento abafado de outono e eco de passos em mármore",
                            "narration": "No início do outono do ano 2000, dois homens exaustos entraram em um arranha-céu espelhado em Dallas, no Texas. Eles haviam pegado um voo de madrugada na classe econômica vindos de São Francisco. Suas contas bancárias estavam no vermelho e a empresa deles sangrava quase sessenta milhões de dólares por ano no estouro da bolha pontocom."
                        },
                        {
                            "id": "c1_b",
                            "img": "producao/ep04/imagens/c1_b.jpg",
                            "time": "00:15 — 00:30 (15s)",
                            "title": "Marc Randolph & Reed Hastings",
                            "tag": "OS DESAFIANTES",
                            "hud": "REED HASTINGS & MARC RANDOLPH · FUNDADORES DA NETFLIX",
                            "motion": "Ken Burns: Zoom-In lento nos rostos tensos dos jovens fundadores",
                            "sfx": "Mala de viagem batendo e som mecânico de portas de elevador",
                            "narration": "Seus nomes eram Reed Hastings e Marc Randolph. E a empresa se chamava Netflix. Do outro lado da mesa de mogno, cercado por assistentes e trajando um terno italiano impecável, estava John Antioco, o todo-poderoso CEO da Blockbuster."
                        },
                        {
                            "id": "c1_c",
                            "img": "producao/ep04/imagens/c1_c.jpg",
                            "time": "00:30 — 00:45 (15s)",
                            "title": "John Antioco: O Titã do Varejo",
                            "tag": "O GIGANTE",
                            "hud": "JOHN ANTIOCO · CEO GLOBAL DA BLOCKBUSTER INC.",
                            "motion": "Zoom-In lento destacando a postura imponente e o terno de alfaiataria",
                            "sfx": "Caneta de ouro rabiscando e murmúrio de advogados em sala fechada",
                            "narration": "A Blockbuster não era apenas uma empresa: era um colosso cultural global. Tinha mais de nove mil lojas espalhadas pelo planeta, sessenta e cinco milhões de clientes cadastrados e uma nova loja aberta no mundo a cada dezessete horas."
                        },
                        {
                            "id": "c1_d",
                            "img": "producao/ep04/imagens/c1_d.jpg",
                            "time": "00:45 — 01:30 (45s)",
                            "title": "A Reunião de Dallas: US$ 50 Milhões",
                            "tag": "CONFRONTO DIRETO 50/50",
                            "hud": "REED HASTINGS (NETFLIX) VS. JOHN ANTIOCO (BLOCKBUSTER)",
                            "motion": "Split-Screen oficial 50/50 com linha carmim e choque dramático",
                            "sfx": "Batimento cardíaco tenso com eco e choque de taças de vidro",
                            "narration": "Hastings respirou fundo e fez a proposta mais humilde da história do capitalismo: Ele venderia 100% da Netflix para a Blockbuster por apenas cinquenta milhões de dólares. Em troca, a Netflix cuidaria do site e da operação online, enquanto a Blockbuster reinaria nas ruas. John Antioco ouviu a proposta em silêncio. Seus lábios se curvaram em um sorriso debochado. E com a soberba típica dos impérios intocáveis, ele quase riu na cara dos fundadores e disparou: 'O nicho das pontocom é uma aberração passageira. Vocês não valem cinquenta milhões de dólares. A reunião acabou.'"
                        }
                    ]
                },
                {
                    "num": "02",
                    "title": "A Ironia dos Números",
                    "time": "01:30 — 02:45",
                    "cuts": [
                        {
                            "id": "c1_e",
                            "img": "producao/ep04/imagens/c1_e.jpg",
                            "time": "01:30 — 02:05 (35s)",
                            "title": "O Monopólio das 9.000 Lojas",
                            "tag": "EXPANSÃO GLOBAL",
                            "hud": "REDE BLOCKBUSTER · 9.000 LOJAS E 65 MILHÕES DE CLIENTES",
                            "motion": "Pan lateral pelo letreiro azul e amarelo repleto de clientes",
                            "sfx": "Sino de porta de loja e ruído de caixas de fita sendo manuseadas",
                            "narration": "Vinte anos depois daquela gargalhada no Texas, o valor de mercado da Netflix ultrapassava trezentos bilhões de dólares, superando a Disney e a Comcast. A Blockbuster? Entrou em falência fraudulenta, acumulou mais de um bilhão de dólares em dívidas e fechou nove mil lojas, deixando apenas uma única unidade sobrevivente no meio do deserto do Oregon."
                        },
                        {
                            "id": "c1_f",
                            "img": "producao/ep04/imagens/c1_f.jpg",
                            "time": "02:05 — 02:45 (40s)",
                            "title": "O Envelope Vermelho de Papel",
                            "tag": "A APOSTA INICIAL",
                            "hud": "NETFLIX DVD MAILER · O DESIGN QUE REVOLUCIONOU O CONSUMO",
                            "motion": "Zoom-In macro no envelope vermelho de correio com selo postal",
                            "sfx": "Assinatura sonora oficial do Códice Corporativo com gongo grave",
                            "narration": "Esta não é apenas uma história sobre o avanço tecnológico. É a autópsia definitiva de como a arrogância corporativa financia a própria destruição. Bem-vindos ao Códice Corporativo."
                        }
                    ]
                }
            ]
        },
        {
            "num": 2,
            "title": "O Império da Multa & O Envelope Vermelho",
            "period": "PERÍODO: 1985 — 2002",
            "time": "02:45 — 05:30",
            "cover": "producao/ep04/capas/capa_ato2.jpg",
            "desc": "A máquina predatória de Huizenga, os US$ 800 milhões em multas e o trauma dos US$ 40 por Apollo 13.",
            "scenes": [
                {
                    "num": "01",
                    "title": "A Máquina de Monopólio de Huizenga",
                    "time": "02:45 — 04:00",
                    "cuts": [
                        {
                            "id": "c2_a",
                            "img": "producao/ep04/imagens/c2_a.jpg",
                            "time": "02:45 — 03:10 (25s)",
                            "title": "H. Wayne Huizenga: O Construtor",
                            "tag": "O CONSTRUTOR",
                            "hud": "H. WAYNE HUIZENGA · FUNDADOR DA WASTE MANAGEMENT & BLOCKBUSTER",
                            "motion": "Zoom-In lento com enquadramento Face-First respeitando headroom",
                            "sfx": "Trilha rítmica industrial anos 90 e cliques de computadores antigos",
                            "narration": "Para entender a cegueira de Dallas, é preciso entender a magnitude da máquina que a Blockbuster construiu. Nos anos oitenta e noventa, o entretenimento caseiro era um caos de pequenas locadoras de bairro, com catálogos desorganizados e cópias pirateadas."
                        },
                        {
                            "id": "c2_b",
                            "img": "producao/ep04/imagens/c2_b.jpg",
                            "time": "03:10 — 04:00 (50s)",
                            "title": "O Domínio das Megastores",
                            "tag": "MÁQUINA INDUSTRIAL",
                            "hud": "REDE DE VAREJO BLOCKBUSTER · MAIS DE 20.000 LOCADORAS ELIMINADAS",
                            "motion": "Pan horizontal mostrando os corredores infinitos de fitas VHS",
                            "sfx": "Bipe contínuo de leitor de código de barras nas caixas plásticas",
                            "narration": "Wayne Huizenga, um veterano implacável que havia construído um império de coleta de lixo, comprou o controle da Blockbuster e aplicou a lógica industrial: Megastores iluminadas com milhares de fitas VHS, computadores com leitura de código de barras nas prateleiras e um monopólio implacável que comprou ou destruiu mais de vinte mil locadoras independentes nos Estados Unidos. Mas havia uma engrenagem oculta e perversa que sustentava essa montanha de dinheiro: As famigeradas multas por atraso."
                        }
                    ]
                },
                {
                    "num": "02",
                    "title": "A Fita Apollo 13 & O Ódio à Multa",
                    "time": "04:00 — 05:30",
                    "cuts": [
                        {
                            "id": "c2_c",
                            "img": "producao/ep04/imagens/c2_c.jpg",
                            "time": "04:00 — 04:25 (25s)",
                            "title": "A Fita Apollo 13 & A Multa de US$ 40",
                            "tag": "O TRAUMA FUNDADOR",
                            "hud": "FITA VHS APOLLO 13 · ETIQUETA 'BE KIND, REWIND' & MULTA",
                            "motion": "Close macro no adesivo de penalidade da fita magnética",
                            "sfx": "Som mecânico de fita rebobinando rápido com zumbido elétrico",
                            "narration": "No modelo da Blockbuster, alugar uma fita custava cerca de três dólares. Mas se você esquecesse de devolver no domingo à noite, a multa cobrada era de um dólar por dia de atraso. Em 1997, Reed Hastings foi até uma loja devolver uma fita do filme Apollo 13. A fita estava seis semanas atrasada porque ele havia esquecido no porta-malas. No caixa, a penalidade anunciada: quarenta dólares."
                        },
                        {
                            "id": "c2_d",
                            "img": "producao/ep04/imagens/c2_d.jpg",
                            "time": "04:25 — 04:45 (20s)",
                            "title": "A Ideia da Mensalidade Sem Multas",
                            "tag": "O INSURGENTE",
                            "hud": "REED HASTINGS · A INSPIRAÇÃO NO MODELO DE ASSINATURA",
                            "motion": "Zoom-In expressivo na face de Reed Hastings",
                            "sfx": "Batimento cardíaco e clique de ideia com sintetizador claro",
                            "narration": "Hastings pagou com um nó na garganta, humilhado. Enquanto dirigia para a academia, uma pergunta não saía de sua cabeça: 'Por que alugar um filme não funciona como a mensalidade de uma academia? Você paga um valor fixo por mês e assiste o quanto quiser, sem culpa e sem punição?'"
                        },
                        {
                            "id": "c2_e",
                            "img": "producao/ep04/imagens/c2_e.jpg",
                            "time": "04:45 — 05:00 (15s)",
                            "title": "Marc Randolph: Arquitetura da Netflix",
                            "tag": "ARQUITETURA DO PRODUTO",
                            "hud": "MARC RANDOLPH · PRIMEIRO CEO E ESTRATEGISTA DA NETFLIX",
                            "motion": "Pan suave em foto de arquivo dos fundadores no escritório modesto",
                            "sfx": "Teclado mecânico digitando linhas de código e cliques de mouse",
                            "narration": "Ele ligou para o sócio Marc Randolph. Nascia a Netflix: sem multas, sem prazos de entrega e com entregas de discos DVD pelo correio dentro de icônicos envelopes de papel vermelho impermeável."
                        },
                        {
                            "id": "c2_f",
                            "img": "producao/ep04/imagens/c2_f.jpg",
                            "time": "05:00 — 05:15 (15s)",
                            "title": "O Fim da Multa por Atraso",
                            "tag": "RUPTURA DO MERCADO",
                            "hud": "NO LATE FEES · O CONCEITO QUE DESTRUIU O MODELO ANTIGO",
                            "motion": "Zoom-In no selo 'No Late Fees' com iluminação vermelha",
                            "sfx": "Selo de carimbo metálico batendo com autoridade",
                            "narration": "O que Reed Hastings não sabia na época é que a Blockbuster jamais aceitaria mudar seu modelo por livre e espontânea vontade. Porque a empresa era literalmente viciada na punição dos seus próprios clientes."
                        },
                        {
                            "id": "c2_g",
                            "img": "producao/ep04/imagens/c2_g.jpg",
                            "time": "05:15 — 05:30 (15s)",
                            "title": "US$ 800 Milhões em Multas por Ano",
                            "tag": "A LINHA PERVERSA",
                            "hud": "RECEITA DE MULTAS · 16% DO FATURAMENTO ANUAL DA BLOCKBUSTER",
                            "motion": "Pan gráfico em dados contábeis com realce carmim de alerta",
                            "sfx": "Caixa registradora abrindo com som de moedas pesadas caindo",
                            "narration": "No final dos anos noventa, dezesseis por cento de todo o faturamento da Blockbuster vinha exclusivamente de multas por atraso. Eram mais de oitocentos milhões de dólares por ano de lucro puro gerado pelo ódio do consumidor. Era um castelo de cartas construído sobre o ressentimento popular."
                        }
                    ]
                }
            ]
        },
        {
            "num": 3,
            "title": "A Batalha do 'Total Access' & Carl Icahn",
            "period": "PERÍODO: 2004 — 2007",
            "time": "05:30 — 08:30",
            "cover": "producao/ep04/capas/capa_ato3.jpg",
            "desc": "O contra-ataque feroz que quase quebrou a Netflix, a fúria de Wall Street e a demissão de Antioco.",
            "scenes": [
                {
                    "num": "01",
                    "title": "O Contra-Ataque do Total Access",
                    "time": "05:30 — 06:45",
                    "cuts": [
                        {
                            "id": "c3_a",
                            "img": "producao/ep04/imagens/c3_a.jpg",
                            "time": "05:30 — 05:55 (25s)",
                            "title": "Blockbuster Total Access: A Virada",
                            "tag": "A ARMA HÍBRIDA",
                            "hud": "BLOCKBUSTER TOTAL ACCESS (2006) · INTEGRAÇÃO ONLINE E LOJAS FÍSICAS",
                            "motion": "Zoom-In agressivo em John Antioco anunciando o serviço",
                            "sfx": "Flashes de câmeras de jornalistas e murmúrios de analistas",
                            "narration": "Três anos após recusar a compra da Netflix por cinquenta milhões, John Antioco percebeu o erro colossal. A Netflix havia aberto capital na Nasdaq e os envelopes vermelhos já invadiam os lares de milhões de americanos. Antioco decidiu usar a única arma que a Netflix jamais teria: a capilaridade física das 9.000 lojas."
                        },
                        {
                            "id": "c3_b",
                            "img": "producao/ep04/imagens/c3_b.jpg",
                            "time": "05:55 — 06:20 (25s)",
                            "title": "A Troca Imediata no Balcão",
                            "tag": "O CERCO DA NETFLIX",
                            "hud": "DOIS MILHÕES DE ASSINANTES EM POUCOS MESES",
                            "motion": "Pan rápido pela fila de clientes trocando envelopes por filmes novos",
                            "sfx": "Som de discos sendo ejetados e passos rápidos",
                            "narration": "Em 2006, ele lançou o Blockbuster Total Access: Você assinava o plano pela internet, recebia o DVD pelo correio e, quando terminava de assistir, podia entrar em qualquer loja da esquina, entregar o disco e sair com outro filme imediatamente na mão. Em poucos meses, o Total Access atraiu mais de dois milhões de novos assinantes."
                        },
                        {
                            "id": "c3_c",
                            "img": "producao/ep04/imagens/c3_c.jpg",
                            "time": "06:20 — 06:45 (25s)",
                            "title": "O Pânico em Los Gatos",
                            "tag": "PÂNICO EM LOS GATOS",
                            "hud": "REED HASTINGS · 'O MOMENTO MAIS ATERRORIZANTE DA NOSSA HISTÓRIA'",
                            "motion": "Zoom-In tenso em Reed Hastings no quartel-general da Netflix",
                            "sfx": "Batimento cardíaco acelerado e teclado sob tensão",
                            "narration": "Pela primeira vez desde a sua fundação, a Netflix começou a perder clientes líquidos semana após semana. Reed Hastings admitiria anos depois em sua biografia: 'Foi o momento mais aterrorizante da história da Netflix. A Blockbuster colocou todo o seu peso sobre nosso pescoço e nós quase quebramos.'"
                        }
                    ]
                },
                {
                    "num": "02",
                    "title": "A Fúria de Carl Icahn & O Homem do 7-Eleven",
                    "time": "06:45 — 08:30",
                    "cuts": [
                        {
                            "id": "c3_d",
                            "img": "producao/ep04/imagens/c3_d.jpg",
                            "time": "06:45 — 07:15 (30s)",
                            "title": "Carl Icahn: O Invasor de Wall Street",
                            "tag": "A INTERVENÇÃO",
                            "hud": "CARL ICAHN · INVESTIDOR ATIVISTA BILIONÁRIO",
                            "motion": "Enquadramento Face-First com olhar austero sob iluminação dura",
                            "sfx": "Burburinho na bolsa de Nova York e telefone antigo tocando",
                            "narration": "A vitória da Blockbuster estava ao alcance das mãos. Mas então, a política interna e a ganância de Wall Street entraram em cena. Para fazer o Total Access vencer, Antioco havia extinguido as multas das lojas e investido duzentos milhões de dólares na estrutura digital. Para o investidor ativista Carl Icahn, aquilo era inaceitável."
                        },
                        {
                            "id": "c3_e",
                            "img": "producao/ep04/imagens/c3_e.jpg",
                            "time": "07:15 — 07:45 (30s)",
                            "title": "Confronto no Conselho: Antioco vs. Icahn",
                            "tag": "SPLIT-SCREEN 50/50",
                            "hud": "JOHN ANTIOCO (EXPANSÃO DIGITAL) VS. CARL ICAHN (CORTE DE CUSTOS)",
                            "motion": "Split-Screen 50/50 com divisória carmim e badges individuais",
                            "sfx": "Martelo de leilão batendo forte e papéis sendo rasgados",
                            "narration": "Icahn não entendia de tecnologia. Ele só enxergava o fluxo de caixa caindo no trimestre. Liderando uma revolta furiosa no conselho de administração, Icahn acusou Antioco de gastar dinheiro demais com uma fantasia digital e forçou a demissão sumária do CEO."
                        },
                        {
                            "id": "c3_f",
                            "img": "producao/ep04/imagens/c3_f.jpg",
                            "time": "07:45 — 08:10 (25s)",
                            "title": "Jim Keyes: A Visão do 7-Eleven",
                            "tag": "A VISÃO ANACRÔNICA",
                            "hud": "JIM KEYES · EX-CEO DA 7-ELEVEN NOMEADO POR ICAHN",
                            "motion": "Zoom-In em Jim Keyes com enquadramento de retrato nítido",
                            "sfx": "Pipoca estourando e campainha de caixa registradora de conveniência",
                            "narration": "No lugar de Antioco, Carl Icahn nomeou Jim Keyes, o ex-presidente da rede 7-Eleven. Keyes chegou a Dallas com a visão de um comerciante dos anos setenta: declarou que o futuro da Blockbuster não estava na internet, mas em vender pipocas, refrigerantes e doces nas lojas físicas."
                        },
                        {
                            "id": "c3_g",
                            "img": "producao/ep04/imagens/c3_g.jpg",
                            "time": "08:10 — 08:30 (20s)",
                            "title": "O Suicídio Estratégico",
                            "tag": "O RESPIRO DE HASTINGS",
                            "hud": "CANCELAMENTO DO TOTAL ACCESS E VOLTA DAS TAXAS",
                            "motion": "Pan lateral por prateleiras de brinquedos em lojas vazias",
                            "sfx": "Som de tiro distante ecoando em sala vazia",
                            "narration": "Keyes cancelou o orçamento do Total Access, reinstituiu taxas e chamou a Netflix de 'concorrente minúscula que nem fazia cócegas'. Na sede da Netflix, Hastings não conseguia acreditar no milagre que acabavam de receber: a Blockbuster acabava de puxar o próprio gatilho na própria têmpora."
                        }
                    ]
                }
            ]
        },
        {
            "num": 4,
            "title": "O Ponto de Não-Retorno & A Falência",
            "period": "PERÍODO: 2007 — 2010",
            "time": "08:30 — 11:15",
            "cover": "producao/ep04/capas/capa_ato4.jpg",
            "desc": "O botão Watch Instantly, a sangria dos aluguéis e a falência de US$ 1 bilhão em Manhattan.",
            "scenes": [
                {
                    "num": "01",
                    "title": "O Botão Vermelho & A Hemorragia",
                    "time": "08:30 — 10:00",
                    "cuts": [
                        {
                            "id": "c4_a",
                            "img": "producao/ep04/imagens/c4_a.jpg",
                            "time": "08:30 — 09:00 (30s)",
                            "title": "O Botão 'Watch Instantly' (2007)",
                            "tag": "O SALTO DIGITAL",
                            "hud": "STREAMING INSTANTÂNEO NETFLIX · O INÍCIO DA ERA DIGITAL",
                            "motion": "Zoom-In na tela com cursor clicando no botão 'Watch Now'",
                            "sfx": "Zumbido digital de conexão de fibra ótica e ruído de modem silenciado",
                            "narration": "Enquanto a diretoria da Blockbuster decorava prateleiras com bichos de pelúcia, a Netflix dava o passo mais arriscado do século XXI. Em janeiro de 2007, Hastings liberou o streaming de filmes pela internet. O consumidor não queria alugar um plástico de 120 gramas: queria a história instantânea na tela da sua casa."
                        },
                        {
                            "id": "c4_b",
                            "img": "producao/ep04/imagens/c4_b.jpg",
                            "time": "09:00 — 09:30 (30s)",
                            "title": "A Âncora dos Aluguéis Comerciais",
                            "tag": "O PESO DA ESTRUTURA",
                            "hud": "CONTRATOS DE LONGO PRAZO · CENTENAS DE MILHÕES AO MÊS",
                            "motion": "Pan noturno por vitrine deserta sob iluminação de postes",
                            "sfx": "Vento uivando por portas automáticas desligadas",
                            "narration": "O modelo da Blockbuster tinha uma âncora de chumbo amarrada ao pescoço: contratos de aluguel comercial de longo prazo. Para manter nove mil lojas abertas, a empresa precisava pagar centenas de milhões de dólares todos os meses em aluguel, eletricidade e dezenas de milhares de balconistas. A Netflix operava com servidores na nuvem."
                        },
                        {
                            "id": "c4_c",
                            "img": "producao/ep04/imagens/c4_c.jpg",
                            "time": "09:30 — 10:00 (30s)",
                            "title": "A Crise de 2008 & O Crédito Fechado",
                            "tag": "HEMORRAGIA FINANCEIRA",
                            "hud": "DÍVIDA ACUMULADA: ULTRAPASSANDO US$ 1 BILHÃO",
                            "motion": "Pan lento em gráficos de ações em queda livre",
                            "sfx": "Trompetes graves dissonantes e alarme financeiro silencioso",
                            "narration": "Quando a crise financeira global de 2008 estourou, a sangria virou hemorragia incontrolável. As dívidas acumuladas durante os anos de expansão desenfreada ultrapassaram um bilhão de dólares. E os bancos fecharam as portas."
                        }
                    ]
                },
                {
                    "num": "02",
                    "title": "O Colapso em Manhattan",
                    "time": "10:00 — 11:15",
                    "cuts": [
                        {
                            "id": "c4_d",
                            "img": "producao/ep04/imagens/c4_d.jpg",
                            "time": "10:00 — 10:40 (40s)",
                            "title": "Falência: Chapter 11 (2010)",
                            "tag": "O COLAPSO OFICIAL",
                            "hud": "CORTE FEDERAL DE MANHATTAN · US$ 965 MILHÕES EM DÍVIDAS VENCIDAS",
                            "motion": "Zoom-In no protocolo judicial de falência da Blockbuster Inc.",
                            "sfx": "Martelo judicial de madeira batendo e silêncio pesado",
                            "narration": "No dia vinte e três de setembro de 2010, exatamente dez anos após a reunião em que ridicularizou Reed Hastings, a Blockbuster protocolou o pedido oficial de falência sob o Capítulo 11 no tribunal de Manhattan. Com novecentos e sessenta e cinco milhões de dólares em dívidas e sem dinheiro para os estúdios de Hollywood, as lojas começaram a ser liquidadas em massa."
                        },
                        {
                            "id": "c4_e",
                            "img": "producao/ep04/imagens/c4_e.jpg",
                            "time": "10:40 — 11:15 (35s)",
                            "title": "Liquidação Total de 9.000 Lojas",
                            "tag": "O FIM DE UMA ERA",
                            "hud": "LEILÃO DE ATIVOS · LETREIROS ARRANCADOS EM TODAS AS CIDADES",
                            "motion": "Pan melancólico por letreiro sendo retirado por guindaste",
                            "sfx": "Ruído de ferro retorcido e vento soprando poeira",
                            "narration": "Em cada esquina da América e do mundo, letreiros amarelos foram arrancados das fachadas e leiloados por centavos de dólar. A gigante que governara a cultura popular por um quarto de século estava morta."
                        }
                    ]
                }
            ]
        },
        {
            "num": 5,
            "title": "A Última Loja da Terra & O Caso nas Telas",
            "period": "PERÍODO: 2010 — PRESENTE",
            "time": "11:15 — 14:00",
            "cover": "producao/ep04/capas/capa_ato5.jpg",
            "desc": "A lendária loja de Bend (Oregon), as obras audiovisuais e a lição definitiva sobre servir o cliente.",
            "scenes": [
                {
                    "num": "01",
                    "title": "A Resistência em Bend, Oregon",
                    "time": "11:15 — 12:30",
                    "cuts": [
                        {
                            "id": "c5_a",
                            "img": "producao/ep04/imagens/c5_a.jpg",
                            "time": "11:15 — 11:40 (25s)",
                            "title": "A Última Blockbuster da Terra",
                            "tag": "O SANTUÁRIO",
                            "hud": "BEND, OREGON · A ÚLTIMA LOJA OFICIAL SOBREVIVENTE NO PLANETA",
                            "motion": "Pan pelo letreiro azul e amarelo iluminado na noite de Oregon",
                            "sfx": "Violão solo melancólico e suave campainha de porta abrindo",
                            "narration": "Hoje, em todo o planeta Terra, resta apenas uma única loja com a placa oficial da Blockbuster. Ela fica na cidade de Bend, no estado do Oregon, a cerca de duzentos quilômetros de Portland."
                        },
                        {
                            "id": "c5_b",
                            "img": "producao/ep04/imagens/c5_b.jpg",
                            "time": "11:40 — 12:05 (25s)",
                            "title": "Sandi Harding & A Nostalgia Viva",
                            "tag": "NOSTALGIA GLOBAL",
                            "hud": "SANDI HARDING · A GERENTE QUE MANTEVE A HISTÓRIA VIVA",
                            "motion": "Zoom-In suave nas prateleiras com caixas de DVD originais",
                            "sfx": "Estalo plástico inconfundível de caixa de DVD sendo aberta",
                            "narration": "Gerenciada com amor incondicional por Sandi Harding e sua família, a loja se transformou em uma meca de peregrinação turística global. Viajantes de todas as partes do mundo vão até lá apenas para sentir o cheiro do carpete com plástico e ouvir o estalo de abrir uma caixa de DVD."
                        },
                        {
                            "id": "c5_c",
                            "img": "producao/ep04/imagens/c5_c.jpg",
                            "time": "12:05 — 12:30 (25s)",
                            "title": "O Cartão Azul e Amarelo",
                            "tag": "ARQUIVO HISTÓRICO",
                            "hud": "CARTÃO DE ASSOCIADO BLOCKBUSTER · RELÍQUIA DA CULTURA POP",
                            "motion": "Close macro no cartão azul e amarelo com código de barras",
                            "sfx": "Passar de cartão magnético antigo com bipe agradável",
                            "narration": "É o túmulo nostálgico de uma era analógica que nunca mais voltará. Uma lembrança palpável de quando as noites de sexta-feira eram decididas andando pelos corredores."
                        }
                    ]
                },
                {
                    "num": "02",
                    "title": "O Caso nas Telas & O Códice da Soberba",
                    "time": "12:30 — 14:00",
                    "cuts": [
                        {
                            "id": "c5_d",
                            "img": "producao/ep04/imagens/c5_d.jpg",
                            "time": "12:30 — 12:50 (20s)",
                            "title": "Pôster Oficial: The Last Blockbuster (2020)",
                            "tag": "REFERÊNCIA CINEMATOGRÁFICA",
                            "hud": "DOCUMENTÁRIO: THE LAST BLOCKBUSTER (2020) · PÔSTER OFICIAL",
                            "motion": "Ken Burns suave pelo pôster oficial destacando a fita amarela e Bend",
                            "sfx": "Trilha sonora moderna de documentário com sintetizador elegante",
                            "narration": "A derrocada da Blockbuster foi tão emblemática que virou tema central da cultura pop: No premiado documentário 'The Last Blockbuster', lançado em 2020, o público acompanha a batalha comovente e divertida da equipe de Bend para manter as portas abertas, com depoimentos de Kevin Smith e executivos da época."
                        },
                        {
                            "id": "c5_e",
                            "img": "producao/ep04/imagens/c5_e.jpg",
                            "time": "12:50 — 13:15 (25s)",
                            "title": "Pôster Oficial: Série 'Blockbuster' (Netflix, 2022)",
                            "tag": "REFERÊNCIA AUDIOVISUAL",
                            "hud": "SÉRIE ORIGINAL NETFLIX: BLOCKBUSTER (2022) · PÔSTER OFICIAL",
                            "motion": "Ken Burns destacando o logo da série e o elenco estelar",
                            "sfx": "Vinheta clássica 'Tudum' da Netflix e risada cômica sutil",
                            "narration": "E em 2022, o destino completou sua vingança mais irônica: A própria Netflix produziu e lançou uma série de comédia chamada 'Blockbuster', estrelada por Randall Park. A empresa que um dia foi rejeitada por cinquenta milhões agora transformava a carcaça da rival em entretenimento para duzentos e setenta milhões de assinantes."
                        },
                        {
                            "id": "c5_f",
                            "img": "producao/ep04/imagens/c5_f.jpg",
                            "time": "13:15 — 13:35 (20s)",
                            "title": "A Fita Magnética em Ruínas",
                            "tag": "A LIÇÃO MORAL",
                            "hud": "A SOBERBA FINANCIA SUA PRÓPRIA DERROTA",
                            "motion": "Zoom-Out dramático da fita magnética desfiando sob luz dourada",
                            "sfx": "Assinatura sonora oficial do Códice Corporativo com gongo imponente",
                            "narration": "A história de Netflix contra Blockbuster é a lição definitiva sobre empatia e respeito ao consumidor: O modelo de negócios que vive de punir, multar e extorquir seu próprio cliente está fatalmente condenado a ser destruído pelo primeiro competidor que decidir servi-lo com dignidade."
                        },
                        {
                            "id": "c5_g",
                            "img": "producao/ep04/imagens/c5_g.jpg",
                            "time": "13:35 — 14:00 (25s)",
                            "title": "Códice Corporativo: Dossiê Concluído",
                            "tag": "ENCERRAMENTO OFICIAL",
                            "hud": "CÓDICE CORPORATIVO · ONDE OS IMPÉRIOS SÃO DESVENDADOS",
                            "motion": "Capa oficial de conclusão e CTA do canal",
                            "sfx": "Gongo grave oficial e fechamento da trilha orquestral",
                            "narration": "A soberba executiva constrói arranha-céus em Dallas. Mas a história é escrita por quem sabe ouvir o sussurro do futuro. Dossiê concluído. Este é o Códice Corporativo. Inscreva-se e decifre os bastidores do poder toda semana."
                        }
                    ]
                }
            ]
        }
    ]
}

def generate_html():
    print("Gerando HTML completo do Roteiro Visual para PDF (Ep 04)...")
    
    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>{EPISODE_DATA['title']} · Dossiê Visual Completo · Códice Corporativo</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800;900&family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">
  <style>
    :root {{
      --bg-dark: #07090E;
      --card-bg: #0D1117;
      --card-border: rgba(220, 38, 38, 0.35);
      --carmine-primary: #DC2626;
      --carmine-light: #F87171;
      --gold-primary: #D4AF37;
      --gold-light: #F3E5AB;
      --amber-accent: #E5A93C;
      --text-primary: #F8FAFC;
      --text-secondary: #94A3B8;
      --text-muted: #64748B;
      --badge-bg: #161B22;
      --border-subtle: #21262D;
      --font-display: 'Cinzel', Georgia, serif;
      --font-body: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      --font-mono: 'JetBrains Mono', Consolas, monospace;
    }}

    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    @page {{
      size: A4 portrait;
      margin: 10mm 10mm 12mm 10mm;
      @bottom-right {{
        content: counter(page);
        color: #64748B;
        font-family: 'JetBrains Mono', monospace;
        font-size: 8pt;
      }}
    }}

    body {{
      background-color: var(--bg-dark);
      color: var(--text-primary);
      font-family: var(--font-body);
      line-height: 1.45;
      font-size: 10pt;
      -webkit-print-color-adjust: exact !important;
      print-color-adjust: exact !important;
    }}

    .container {{
      max-width: 100%;
      margin: 0 auto;
    }}

    /* CAPA OFICIAL DO DOSSIÊ */
    .cover-page {{
      height: 95vh;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      border: 2px solid var(--card-border);
      padding: 24px;
      background: radial-gradient(circle at 50% 15%, rgba(220, 38, 38, 0.14) 0%, transparent 60%),
                  radial-gradient(circle at 50% 85%, rgba(212, 175, 55, 0.1) 0%, transparent 60%),
                  #07090E;
      box-sizing: border-box;
      page-break-inside: avoid;
      page-break-after: always;
      break-after: page;
    }}

    .cover-top {{
      text-align: center;
      border-bottom: 1px solid var(--border-subtle);
      padding-bottom: 14px;
    }}

    .brand-badge {{
      display: inline-block;
      border: 1px solid var(--gold-primary);
      color: var(--gold-primary);
      background: rgba(212, 175, 55, 0.1);
      font-family: var(--font-mono);
      font-size: 8.5pt;
      font-weight: 700;
      letter-spacing: 2px;
      text-transform: uppercase;
      padding: 4px 14px;
      border-radius: 4px;
      margin-bottom: 8px;
    }}

    .cover-title {{
      font-family: var(--font-display);
      font-size: 26pt;
      font-weight: 900;
      line-height: 1.15;
      color: #FFF;
      letter-spacing: -0.5px;
      margin-bottom: 6px;
    }}

    .cover-title span.gold {{
      color: var(--gold-primary);
    }}

    .cover-subtitle {{
      font-size: 11pt;
      color: var(--text-secondary);
      font-weight: 400;
      max-width: 90%;
      margin: 0 auto;
    }}

    .cover-hero-image-wrap {{
      text-align: center;
      margin: 14px 0;
      border: 2px solid rgba(212, 175, 55, 0.3);
      border-radius: 8px;
      overflow: hidden;
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.8);
      position: relative;
    }}

    .cover-hero-image-wrap img {{
      width: 100%;
      height: 380px;
      object-fit: cover;
      display: block;
    }}

    .cover-stats-grid {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 10px;
      margin-top: 10px;
    }}

    .stat-card {{
      background: var(--card-bg);
      border: 1px solid var(--border-subtle);
      padding: 10px 8px;
      text-align: center;
      border-radius: 6px;
    }}

    .stat-label {{
      font-family: var(--font-mono);
      font-size: 6.5pt;
      color: var(--text-muted);
      text-transform: uppercase;
      letter-spacing: 1px;
      margin-bottom: 3px;
    }}

    .stat-val {{
      font-family: var(--font-mono);
      font-size: 11pt;
      font-weight: 700;
      color: var(--gold-primary);
    }}

    /* SEPARADOR DE ATO */
    .act-separator {{
      margin-top: 10px;
      margin-bottom: 16px;
      border: 1px solid var(--border-subtle);
      border-radius: 6px;
      overflow: hidden;
      background: var(--card-bg);
      page-break-before: always;
      break-before: page;
      page-break-after: avoid;
      break-after: avoid;
    }}

    .act-cover-wrap {{
      width: 100%;
      height: 180px;
      position: relative;
      background: #000;
      overflow: hidden;
    }}

    .act-cover-wrap img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      display: block;
    }}

    .act-cover-overlay {{
      position: absolute;
      bottom: 0;
      left: 0;
      right: 0;
      background: linear-gradient(to top, rgba(7, 9, 14, 0.96) 0%, rgba(7, 9, 14, 0.7) 60%, transparent 100%);
      padding: 10px 16px;
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
    }}

    .act-header-title {{
      font-family: var(--font-display);
      font-size: 14pt;
      font-weight: 800;
      color: #FFF;
      letter-spacing: 0.5px;
      line-height: 1.2;
    }}

    .act-header-meta {{
      font-family: var(--font-mono);
      font-size: 7.5pt;
      color: var(--gold-light);
      background: rgba(212, 175, 55, 0.15);
      border: 1px solid var(--gold-primary);
      padding: 3px 8px;
      border-radius: 3px;
      text-transform: uppercase;
      letter-spacing: 1px;
      white-space: nowrap;
    }}

    .act-desc-box {{
      padding: 8px 14px;
      font-size: 8.5pt;
      color: var(--text-secondary);
      background: #0B0E14;
      border-top: 1px solid var(--border-subtle);
      font-style: italic;
    }}

    /* BLOCO DE CENA */
    .scene-block {{
      background: var(--card-bg);
      border: 1px solid var(--border-subtle);
      border-radius: 6px;
      margin-bottom: 16px;
      overflow: hidden;
    }}

    .scene-header {{
      background: #111620;
      border-bottom: 1px solid var(--border-subtle);
      padding: 8px 12px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      border-left: 4px solid var(--carmine-primary);
      page-break-after: avoid;
      break-after: avoid;
    }}

    .scene-title-left {{
      display: flex;
      align-items: baseline;
      gap: 8px;
    }}

    .scene-num-badge {{
      font-family: var(--font-mono);
      font-size: 7.5pt;
      font-weight: 700;
      color: var(--carmine-light);
      background: rgba(220, 38, 38, 0.12);
      border: 1px solid rgba(220, 38, 38, 0.3);
      padding: 2px 6px;
      border-radius: 3px;
      text-transform: uppercase;
    }}

    .scene-name {{
      font-family: var(--font-display);
      font-size: 11pt;
      font-weight: 700;
      color: #FFF;
    }}

    .scene-tc-badge {{
      font-family: var(--font-mono);
      font-size: 8pt;
      color: var(--gold-primary);
      font-weight: 700;
    }}

    /* CARD DE CORTE */
    .cuts-showcase-container {{
      padding: 10px;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }}

    .cut-card {{
      display: grid;
      grid-template-columns: 210px 1fr;
      gap: 12px;
      background: #090D13;
      border: 1px solid var(--border-subtle);
      border-radius: 5px;
      overflow: hidden;
      padding: 8px;
      page-break-inside: avoid;
      break-inside: avoid;
    }}

    .cut-image-box {{
      width: 210px;
      height: 118px;
      border-radius: 4px;
      overflow: hidden;
      background: #000;
      border: 1px solid rgba(212, 175, 55, 0.2);
      position: relative;
      flex-shrink: 0;
    }}

    .cut-image-box img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      display: block;
    }}

    .cut-img-overlay {{
      position: absolute;
      top: 3px;
      left: 3px;
      background: rgba(0, 0, 0, 0.75);
      border: 1px solid rgba(255, 255, 255, 0.2);
      padding: 2px 5px;
      border-radius: 2px;
      font-family: var(--font-mono);
      font-size: 6pt;
      font-weight: 700;
      color: #FFF;
      letter-spacing: 0.5px;
    }}

    .cut-content {{
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }}

    .cut-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 4px;
      border-bottom: 1px solid rgba(255, 255, 255, 0.06);
      padding-bottom: 3px;
    }}

    .cut-tag {{
      font-family: var(--font-mono);
      font-size: 7pt;
      font-weight: 700;
      color: var(--carmine-light);
      background: rgba(220, 38, 38, 0.15);
      padding: 1px 5px;
      border-radius: 3px;
    }}

    .cut-time-tag {{
      font-family: var(--font-mono);
      font-size: 7pt;
      color: var(--gold-light);
    }}

    .cut-title-text {{
      font-size: 9pt;
      font-weight: 700;
      color: #FFF;
      margin-bottom: 3px;
    }}

    .cut-narration {{
      font-size: 8.5pt;
      color: #CBD5E1;
      font-style: italic;
      line-height: 1.35;
      margin-bottom: 6px;
    }}

    .cut-footer {{
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      font-size: 7pt;
      background: rgba(0, 0, 0, 0.3);
      padding: 4px 6px;
      border-radius: 3px;
      border: 1px solid rgba(255, 255, 255, 0.04);
    }}

    .cut-footer-pill {{
      color: var(--text-secondary);
    }}

    .cut-footer-pill strong {{
      color: var(--gold-primary);
    }}
  </style>
</head>
<body>
  <div class="container">
    <!-- CAPA DO DOSSIÊ -->
    <div class="cover-page">
      <div class="cover-top">
        <div class="brand-badge">{EPISODE_DATA['meta_badge']}</div>
        <h1 class="cover-title">{EPISODE_DATA['title']}: <span class="gold">A Soberba de US$ 50M</span></h1>
        <p class="cover-subtitle">{EPISODE_DATA['subtitle']}</p>
      </div>

      <div class="cover-hero-image-wrap">
        <img src="{EPISODE_DATA['hero_image']}" alt="Capa Oficial">
      </div>

      <div class="cover-stats-grid">
        <div class="stat-card">
          <div class="stat-label">Duração Prevista</div>
          <div class="stat-val">{EPISODE_DATA['stats']['duration']}</div>
        </div>
        <div class="stat-card">
          <div class="stat-label">Atos Oficiais</div>
          <div class="stat-val">{EPISODE_DATA['stats']['acts']} Atos</div>
        </div>
        <div class="stat-card">
          <div class="stat-label">Cortes Auditados</div>
          <div class="stat-val">{EPISODE_DATA['stats']['cuts']} Cortes</div>
        </div>
        <div class="stat-card">
          <div class="stat-label">Ritmo de Retenção</div>
          <div class="stat-val">{EPISODE_DATA['stats']['pacing']}</div>
        </div>
      </div>
    </div>
"""

    # Gerar os Atos e Cenas
    for act in EPISODE_DATA["acts"]:
        html += f"""
    <!-- ATO {act['num']} -->
    <div class="act-separator">
      <div class="act-cover-wrap">
        <img src="{act['cover']}" alt="Capa Ato {act['num']}">
        <div class="act-cover-overlay">
          <div class="act-header-title">ATO {act['num']} · {act['title'].upper()}</div>
          <div class="act-header-meta">⏱️ {act['time']} · {act['period']}</div>
        </div>
      </div>
      <div class="act-desc-box">{act['desc']}</div>
    </div>
"""
        for sc in act["scenes"]:
            html += f"""
    <div class="scene-block">
      <div class="scene-header">
        <div class="scene-title-left">
          <span class="scene-num-badge">CENA {sc['num']}</span>
          <span class="scene-name">{sc['title']}</span>
        </div>
        <span class="scene-tc-badge">⏱️ {sc['time']}</span>
      </div>
      <div class="cuts-showcase-container">
"""
            for cut in sc["cuts"]:
                hud_display = cut.get("hud", "")
                html += f"""
        <!-- CORTE {cut['id']} -->
        <div class="cut-card">
          <div class="cut-image-box">
            <img src="{cut['img']}" alt="{cut['title']}">
            <div class="cut-img-overlay">{cut['id'].upper()}</div>
          </div>
          <div class="cut-content">
            <div>
              <div class="cut-header">
                <span class="cut-tag">{cut.get('tag', 'CORTE CINEMATOGRÁFICO')}</span>
                <span class="cut-time-tag">⏱️ {cut['time']}</span>
              </div>
              <div class="cut-title-text">{cut['title']}</div>
              <div class="cut-narration">"{cut['narration']}"</div>
            </div>
            <div class="cut-footer">
              <span class="cut-footer-pill">🎥 <strong>Câmera:</strong> {cut.get('motion', 'Ken Burns contínuo')}</span>
              <span class="cut-footer-pill">🏷️ <strong>HUD:</strong> {hud_display}</span>
              <span class="cut-footer-pill">🎧 <strong>SFX:</strong> {cut.get('sfx', 'Trilha ambiente')}</span>
            </div>
          </div>
        </div>
"""
            html += """
      </div>
    </div>
"""

    html += """
  </div>
</body>
</html>
"""
    with open(HTML_OUT, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"✓ HTML do Roteiro Visual gerado com sucesso em: {HTML_OUT} ({len(html)/1024:.1f} KB)")
    return HTML_OUT

if __name__ == "__main__":
    generate_html()
