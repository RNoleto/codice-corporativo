"""
Gerador de HTML Completo para PDF & Showcase · Episódio 06: A Espiã que Derrubou a Nvidia
Códice Corporativo
Gera o Showcase Interativo HTML e o PDF diagramado com todas as 28 imagens reais,
timestamps precisos, notas de movimento Ken Burns, sound design, HUDs e locução integral.
"""

import sys
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep06"
HTML_OUT = BASE_DIR / "roteiro_visual_ep06_para_pdf.html"
PDF_OUT = BASE_DIR / "A_Espia_Que_Derrubou_a_Nvidia_Roteiro_Visual.pdf"
SHOWCASE_HTML = BASE_DIR / "a-espia-que-derrubou-a-nvidia.html"

EPISODE_DATA = {
    "title": "A Espiã que Derrubou a Nvidia",
    "subtitle": "Como o Homem de 3 Trilhões de Dólares Caiu em Uma Armadilha Chinesa",
    "meta_badge": "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA · EPISÓDIO 06",
    "hero_image": "thumbnail_ep06_youtube.jpg",
    "conclusion_image": "producao/ep06/imagens/c5_f.jpg",
    "stats": {
        "duration": "11m 45s",
        "acts": 5,
        "scenes": 15,
        "cuts": 28,
        "pacing": "8 a 15s"
    },
    "acts": [
        {
            "num": 1,
            "title": "O Imperador de 3 Trilhões & O Auge Absoluto",
            "period": "ANO: 2023 – 2024",
            "time": "00:00 — 02:25",
            "cover": "producao/ep06/capas/capa_ato1.jpg",
            "desc": "A ascensão estratosférica da Nvidia na corrida do ouro da IA, a aclamação de Jensen Huang e o embargo de Washington.",
            "scenes": [
                {
                    "num": "01",
                    "title": "O Deus do Silício e a Febre da IA",
                    "time": "00:00 — 00:50",
                    "cuts": [
                        {
                            "id": "c1_a",
                            "img": "producao/ep06/imagens/c1_a.jpg",
                            "time": "00:00 — 00:25 (25s)",
                            "title": "O Homem da Jaqueta de Couro",
                            "tag": "LIDERANÇA GLOBAL",
                            "hud": "JENSEN HUANG · GTC SANTA CLARA | O ARQUITETO DA REVOLUÇÃO DA IA",
                            "motion": "Tilt-Up cinematográfico revelando Jensen Huang no palco sob iluminação verde neon",
                            "sfx": "Zumbido grave de supercomputadores, aclamação e flashes de câmeras",
                            "narration": "Na história do capitalismo moderno, nenhum executivo concentrou tanto poder sobre o futuro da humanidade quanto Jensen Huang. Em sua clássica jaqueta de couro preta, o co-fundador da Nvidia transformou uma modesta fabricante de placas de videogame no motor indispensável de toda a civilização digital."
                        },
                        {
                            "id": "c1_b",
                            "img": "producao/ep06/imagens/c1_b.jpg",
                            "time": "00:25 — 00:50 (25s)",
                            "title": "O Acelerador H100 Tensor Core",
                            "tag": "HARDWARE REVOLUCIONÁRIO",
                            "hud": "ACELERADOR NVIDIA H100 TENSOR CORE | O RECURSO MAIS DISPUTADO DO MUNDO",
                            "motion": "Zoom-In macro nos circuitos integrados e logo dourado do processador H100",
                            "sfx": "Pulso elétrico de alta frequência e ruído sutil de ventilação",
                            "narration": "Com o estouro da inteligência artificial generativa, os processadores gráficos da Nvidia tornaram-se o novo petróleo do século vinte e um. Governos, big techs e fundos soberanos formavam filas bilionárias e esperavam meses para adquirir um único lote de chips H100."
                        }
                    ]
                },
                {
                    "num": "02",
                    "title": "A Coroação em Wall Street (US$ 3 Trilhões)",
                    "time": "00:50 — 01:40",
                    "cuts": [
                        {
                            "id": "c1_c",
                            "img": "producao/ep06/imagens/c1_c.jpg",
                            "time": "00:50 — 01:15 (25s)",
                            "title": "A Sede Futurista de Santa Clara",
                            "tag": "IMPÉRIO CORPORATIVO",
                            "hud": "SEDE GLOBAL DA NVIDIA · SANTA CLARA · CALIFÓRNIA | AVALIAÇÃO DE US$ 3 TRILHÕES",
                            "motion": "Panorâmica lateral do complexo envidraçado refletindo o sol da Califórnia",
                            "sfx": "Passos em mármore polido e sussurros de analistas de mercado",
                            "narration": "Em meados de dois mil e vinte e quatro, a Nvidia atingiu um valor de mercado estarrecedor de três trilhões de dólares, superando gigantes como Apple e Microsoft para se tornar a empresa mais valiosa do planeta Terra."
                        },
                        {
                            "id": "c1_d",
                            "img": "producao/ep06/imagens/c1_d.jpg",
                            "time": "01:15 — 01:40 (25s)",
                            "title": "O Triunfo na Nasdaq",
                            "tag": "WALL STREET RECORD",
                            "hud": "NASDAQ: NVDA | A MAIOR VALORIZAÇÃO DA HISTÓRIA MODERNA",
                            "motion": "Zoom-Out de painel financeiro exibindo a curva ascendente íngreme da ação",
                            "sfx": "Sinos de abertura da bolsa e murmúrios acelerados do pregão",
                            "narration": "Jensen Huang não era apenas reverenciado como um gênio visionário pela imprensa financeira; ele operava como o monarca incontestável de um monopólio tecnológico que nenhum rival conseguia sequer arranhar."
                        }
                    ]
                },
                {
                    "num": "03",
                    "title": "O Calcanhar de Aquiles: A Barreira de Washington",
                    "time": "01:40 — 02:25",
                    "cuts": [
                        {
                            "id": "c1_e",
                            "img": "producao/ep06/imagens/c1_e.jpg",
                            "time": "01:40 — 02:05 (25s)",
                            "title": "O Bloqueio do BIS",
                            "tag": "SEGURANÇA NACIONAL",
                            "hud": "DEPARTAMENTO DE COMÉRCIO DOS EUA | RESTRIÇÕES DE EXPORTAÇÃO DE SEMICONDUTORES",
                            "motion": "Zoom-In solene no carimbo governamental vermelho de restrição de exportação",
                            "sfx": "Batida de carimbo governamental pesado em papel e eco solene",
                            "narration": "Mas o império trilionário repousava sobre uma das fronteiras mais perigosas da geopolítica mundial. Apavorado com a possibilidade de o exército chinês usar a inteligência artificial para modernizar suas forças armadas, o governo americano proibiu a Nvidia de vender seus chips mais avançados para a China."
                        },
                        {
                            "id": "c1_f",
                            "img": "producao/ep06/imagens/c1_f.jpg",
                            "time": "02:05 — 02:25 (20s)",
                            "title": "A Guerra dos Semicondutores",
                            "tag": "TENSÃO GEOPOLÍTICA",
                            "hud": "O EMBARGO DOS CHIPS DE IA | A GUERRA FRIA TECNOLÓGICA ENTRE EUA E CHINA",
                            "motion": "Rota gráfica estilizada mostrando o estreito de Taiwan sob tensão militar",
                            "sfx": "Pulso tenso de sonar e ruído estático de rádio militar",
                            "narration": "Para Pequim, a proibição representava um estrangulamento fatal de suas ambições tecnológicas. E para superar esse bloqueio de segurança nacional, os serviços secretos chineses não usaram mísseis ou ciberataques. Eles ativaram uma das táticas de espionagem mais antigas e letais da história."
                        }
                    ]
                }
            ]
        },
        {
            "num": 2,
            "title": "A Conexão de Cingapura & A Fachada",
            "period": "ANO: 2024 – 2025",
            "time": "02:25 — 04:45",
            "cover": "producao/ep06/capas/capa_ato2.jpg",
            "desc": "Como Cingapura tornou-se o ponto cego das sanções e a ascensão da misteriosa Megaspeed International de Alice Huang.",
            "scenes": [
                {
                    "num": "04",
                    "title": "O Hub Neutro do Sudeste Asiático",
                    "time": "02:25 — 03:10",
                    "cuts": [
                        {
                            "id": "c2_a",
                            "img": "producao/ep06/imagens/c2_a.jpg",
                            "time": "02:25 — 02:50 (25s)",
                            "title": "A Baía de Cingapura",
                            "tag": "LOGÍSTICA GLOBAL",
                            "hud": "CINGAPURA · ÁSIA | O HUB ESTRATÉGICO DE TRANSIBILIDADE GLOBAL",
                            "motion": "Slow-Pan panorâmico dos cargueiros no porto de Cingapura",
                            "sfx": "Buzina de navio cargueiro distante e vento marítimo",
                            "narration": "Com o mercado chinês formalmente bloqueado pelas sanções da Casa Branca, Cingapura emergiu rapidamente como a encruzilhada perfeita: uma praça financeira moderna, neutra e estrategicamente posicionada a poucas horas de voo de Shenzhen e Hong Kong."
                        },
                        {
                            "id": "c2_b",
                            "img": "producao/ep06/imagens/c2_b.jpg",
                            "time": "02:50 — 03:10 (20s)",
                            "title": "A Sede da Megaspeed",
                            "tag": "EMPRESA DE FACHADA",
                            "hud": "MEGASPEED INTERNATIONAL · CINGAPURA | INFRAESTRUTURA DE NUVEM E COMPUTAÇÃO DE IA",
                            "motion": "Tilt-Up revelando a fachada corporativa envidraçada da Megaspeed",
                            "sfx": "Passos em saguão corporativo silencioso e clique de portas automáticas",
                            "narration": "Foi ali que uma empresa praticamente desconhecida no ocidente começou a chamar a atenção de analistas de mercado: a Megaspeed International, registrada oficialmente como provedora de infraestrutura de computação em nuvem de alta densidade."
                        }
                    ]
                },
                {
                    "num": "05",
                    "title": "O Enigma de Alice Huang",
                    "time": "03:10 — 03:55",
                    "cuts": [
                        {
                            "id": "c2_c",
                            "img": "producao/ep06/imagens/c2_c.jpg",
                            "time": "03:10 — 03:35 (25s)",
                            "title": "Alice Huang: Retrato nos Bastidores",
                            "tag": "PERSONAGEM CENTRAL",
                            "hud": "ALICE HUANG · EXECUTIVA DA MEGASPEED | A MULHER NO CENTRO DO ESCÂNDALO",
                            "motion": "Zoom-In cinematográfico preservando o enquadramento no Documentary Canvas",
                            "sfx": "Música clássica de cordas suave em coquetel e tilintar de taças",
                            "narration": "No centro das operações da Megaspeed estava Alice Huang: uma executiva chinesa carismática, cosmopolita e com trânsito livre nos mais altos círculos empresariais da Ásia. Apesar do sobrenome idêntico, ela não possuía qualquer laço de parentesco com o chefe da Nvidia."
                        },
                        {
                            "id": "c2_d",
                            "img": "producao/ep06/imagens/c2_d.jpg",
                            "time": "03:35 — 03:55 (20s)",
                            "title": "Trânsito Livre nos Círculos VIP",
                            "tag": "REDE DE INFLUÊNCIA",
                            "hud": "CONEXÕES DE ALTO NÍVEL | ACESSO EXCLUSIVO AOS BASTIDORES DA INDÚSTRIA",
                            "motion": "Foco seletivo em crachás dourados de conferências restritas",
                            "sfx": "Conversas abafadas em línguas orientais e risadas diplomáticas",
                            "narration": "Alice Huang dominava com maestria os bastidores da indústria de tecnologia, frequentava os eventos mais fechados do setor e apresentava planos ousados de construir data centers de última geração em território cingapurense."
                        }
                    ]
                },
                {
                    "num": "06",
                    "title": "Ordens de Compra Bilionárias",
                    "time": "03:55 — 04:45",
                    "cuts": [
                        {
                            "id": "c2_e",
                            "img": "producao/ep06/imagens/c2_e.jpg",
                            "time": "03:55 — 04:20 (25s)",
                            "title": "Armazém com Caixas de Chips",
                            "tag": "LOGÍSTICA DE LUXO",
                            "hud": "REMESSAS INTERNACIONAIS | BILHÕES DE DÓLARES EM CHIPS H100 E BLACKWELL",
                            "motion": "Tracking shot horizontal ao longo de paletes empilhados de chips Nvidia",
                            "sfx": "Bipes de leitor de código de barras e empilhadeiras em operação",
                            "narration": "Em um curto espaço de tempo, a Megaspeed tornou-se uma das maiores compradoras mundiais de processadores Nvidia fora dos Estados Unidos, emitindo faturas que totalizavam bilhões de dólares em aceleradores gráficos de última linha."
                        },
                        {
                            "id": "c2_f",
                            "img": "producao/ep06/imagens/c2_f.jpg",
                            "time": "04:20 — 04:45 (25s)",
                            "title": "Aprovação Sem Filas de Espera",
                            "tag": "PRIVILÉGIO EXCLUSIVO",
                            "hud": "ALOCAÇÃO PRIVILEGIADA DE HARDWARE | ORDENS APROVADAS SEM FILAS DE ESPERA",
                            "motion": "Interface de logística corporativa marcando status APROVADO IMEDIATO",
                            "sfx": "Carimbo digital aprovando pedido e clique de tecla enter",
                            "narration": "Em um mercado onde até mesmo corporações do porte da Meta e da Microsoft lutavam por meses para receber suas entregas, a Megaspeed recebia milhares de placas com uma rapidez e prioridade que desafiavam toda a lógica comercial do Vale do Silício."
                        }
                    ]
                }
            ]
        },
        {
            "num": 3,
            "title": "A Armadilha de Mel & O Contrabando Clandestino",
            "period": "ANO: 2025 – 2026",
            "time": "04:45 — 07:15",
            "cover": "producao/ep06/capas/capa_ato3.jpg",
            "desc": "O caso amoroso secreto, a manipulação de alocações e a ponte clandestina de chips para laboratórios militares em Pequim.",
            "scenes": [
                {
                    "num": "07",
                    "title": "A Aproximação e o Romance Secreto",
                    "time": "04:45 — 05:35",
                    "cuts": [
                        {
                            "id": "c3_a",
                            "img": "producao/ep06/imagens/c3_a.jpg",
                            "time": "04:45 — 05:10 (25s)",
                            "title": "Jantar na Computex de Taipei",
                            "tag": "ENCONTRO SIGILOSO",
                            "hud": "TAIPEI · TAIWAN | JANTAR RESERVADO DURANTE A FEIRA COMPUTEX",
                            "motion": "Slow Zoom-In na mesa reservada com vista para o skyline noturno de Taipei",
                            "sfx": "Música melancólica de piano e chuva suave contra a vidraça",
                            "narration": "A explicação para o tratamento privilegiado não constava em relatórios de auditoria, mas na intimidade de jantares sigilosos. Durante viagens e conferências na Ásia, Jensen Huang e Alice Huang iniciaram um intenso relacionamento extraconjugal mantido sob rigoroso segredo."
                        },
                        {
                            "id": "c3_b",
                            "img": "producao/ep06/imagens/c3_b.jpg",
                            "time": "05:10 — 05:35 (25s)",
                            "title": "O Gênio vs A Operadora",
                            "tag": "SPLIT-SCREEN OFICIAL",
                            "hud": "SPLIT-SCREEN: JENSEN HUANG (NVIDIA) VS ALICE HUANG (MEGASPEED)",
                            "motion": "Split-Screen 50%/50% com linha divisória carmim e ouro",
                            "sfx": "Acorde dramático de cordas tensas revelando o choque dos dois mundos",
                            "narration": "Casado há mais de trinta anos com sua esposa Lori, que o acompanhou desde os tempos em que a Nvidia não passava de um projeto de garagem, Jensen Huang caiu no que os manuais de inteligência militar classificam como a mais clássica das armadilhas: o honeytrap."
                        }
                    ]
                },
                {
                    "num": "08",
                    "title": "A Vista Grossa e os Envios Clandestinos",
                    "time": "05:35 — 06:25",
                    "cuts": [
                        {
                            "id": "c3_c",
                            "img": "producao/ep06/imagens/c3_c.jpg",
                            "time": "05:35 — 06:00 (25s)",
                            "title": "Contêineres Içados à Meia-Noite",
                            "tag": "ROTA CLANDESTINA",
                            "hud": "TERMINAL DE CARGAS DE CINGAPURA | ROTA CLANDESTINA DE TRANSIÇÃO",
                            "motion": "Zoom-Out cinematográfico de guindaste portuário movimentando cargas no escuro",
                            "sfx": "Ruído mecânico de cabos de aço e ondas batendo no cais",
                            "narration": "Enquanto o romance avançava, os servidores comprados pela Megaspeed em Cingapura começaram a seguir um caminho que violava frontalmente as leis americanas. Em vez de permanecerem em data centers locais, centenas de gabinetes de alta computação eram reembalados e despachados para Hong Kong e a China continental."
                        },
                        {
                            "id": "c3_d",
                            "img": "producao/ep06/imagens/c3_d.jpg",
                            "time": "06:00 — 06:25 (25s)",
                            "title": "Os Superchips na China Militar",
                            "tag": "DESTINO FINAL",
                            "hud": "LABORATÓRIO DE PESQUISA MILITAR · SHENZHEN | CHIPS OCIDENTAIS EM OPERAÇÃO",
                            "motion": "Tilt-Down em corredores refrigerados de supercomputadores com luzes piscantes",
                            "sfx": "Zumbido estridente de refrigeração e fluxo massivo de dados digitais",
                            "narration": "Processadores que a Casa Branca havia proibido terminantemente de cruzar a fronteira chinesa estavam agora alimentando centros de supercomputação ligados a universidades estatais e laboratórios de pesquisa aeroespacial e defesa de Pequim."
                        }
                    ]
                },
                {
                    "num": "09",
                    "title": "O Ministério de Segurança do Estado (MSS)",
                    "time": "06:25 — 07:15",
                    "cuts": [
                        {
                            "id": "c3_e",
                            "img": "producao/ep06/imagens/c3_e.jpg",
                            "time": "06:25 — 06:50 (25s)",
                            "title": "A Sede do MSS em Pequim",
                            "tag": "CONTRAESPIONAGEM",
                            "hud": "GUOANBU · MINISTÉRIO DE SEGURANÇA DO ESTADO (MSS) | PEQUIM · CHINA",
                            "motion": "Zoom-In solene na fachada monumental do Guoanbu em Pequim",
                            "sfx": "Tom militar grave e passos ritmados de guardas",
                            "narration": "Investigações posteriores de contraespionagem indicariam que a aproximação de Alice Huang não fora mero fruto do acaso. Relatórios confidenciais passaram a apontá-la como um ativo de inteligência recrutado para orbitar a liderança da maior fornecedora de hardware do mundo ocidental."
                        },
                        {
                            "id": "c3_f",
                            "img": "producao/ep06/imagens/c3_f.jpg",
                            "time": "06:50 — 07:15 (25s)",
                            "title": "O Diagrama da Infiltração",
                            "tag": "INFOGRÁFICO INVESTIGATIVO",
                            "hud": "REDE DE INFILTRAÇÃO ESTRATÉGICA | A MAIOR OPERAÇÃO DE HONEYTRAP DA ERA DA IA",
                            "motion": "Linhas vetoriais vermelhas conectando Pequim a Cingapura e à Califórnia",
                            "sfx": "Bipes rápidos de terminal de inteligência e clique tático",
                            "narration": "Sem disparar um único tiro e sem precisar violar os firewalls dos servidores da Nvidia, a inteligência chinesa havia encontrado a chave mestra de acesso aos semicondutores mais avançados do planeta no bolso do próprio presidente da corporação."
                        }
                    ]
                }
            ]
        },
        {
            "num": 4,
            "title": "O Cerco do FBI & O Bombardeio da Imprensa",
            "period": "ANO: OUTUBRO – NOVEMBRO DE 2026",
            "time": "07:15 — 09:35",
            "cover": "producao/ep06/capas/capa_ato4.jpg",
            "desc": "A vigilância da contraespionagem americana, a manchete demolidora do The New York Times e o pânico do conselho.",
            "scenes": [
                {
                    "num": "10",
                    "title": "O Rastreamento da Divisão de Contraespionagem",
                    "time": "07:15 — 08:00",
                    "cuts": [
                        {
                            "id": "c4_a",
                            "img": "producao/ep06/imagens/c4_a.jpg",
                            "time": "07:15 — 07:38 (23s)",
                            "title": "Quartel-General do FBI em Washington",
                            "tag": "JUSTIÇA FEDERAL",
                            "hud": "DIVISÃO DE CONTRAESPIONAGEM DO FBI | INVESTIGAÇÃO DE SEGURANÇA NACIONAL",
                            "motion": "Tilt-Up solene revelando a fachada do J. Edgar Hoover Building",
                            "sfx": "Sirene distante de viatura federal e passos acelerados em linóleo",
                            "narration": "O primeiro alerta disparou nos radares da Divisão de Contraespionagem do FBI e do Departamento de Justiça dos Estados Unidos. Cruzando registros aduaneiros de Cingapura com o volume desproporcional de semicondutores entregues à Megaspeed, os analistas federais montaram o quebra-cabeça."
                        },
                        {
                            "id": "c4_b",
                            "img": "producao/ep06/imagens/c4_b.jpg",
                            "time": "07:38 — 08:00 (22s)",
                            "title": "Fotos de Vigilância nos Aeroportos",
                            "tag": "ARQUIVO CLASSIFICADO",
                            "hud": "VIGILÂNCIA DE INTELIGÊNCIA | RASTREAMENTO DE DESLOCAMENTOS E COMUNICAÇÕES",
                            "motion": "Fotos em preto e branco com marca d'água vermelha CLASSIFIED deslizando",
                            "sfx": "Obturador rápido de máquina fotográfica e estática de gravação",
                            "narration": "Os relatórios de vigilância confirmavam o pesadelo de segurança nacional: o principal executivo da empresa que sustentava a liderança americana em inteligência artificial estava mantendo um romance clandestino com a operadora da rota de contrabando."
                        }
                    ]
                },
                {
                    "num": "11",
                    "title": "A Manchete Demolidora do The New York Times",
                    "time": "08:00 — 08:48",
                    "cuts": [
                        {
                            "id": "c4_c",
                            "img": "producao/ep06/imagens/c4_c.jpg",
                            "time": "08:00 — 08:25 (25s)",
                            "title": "A Primeira Página do New York Times",
                            "tag": "IMPACTO NA MÍDIA",
                            "hud": "THE NEW YORK TIMES · INVESTIGAÇÃO ESPECIAL | OUTUBRO DE 2026",
                            "motion": "Zoom-In dramático na manchete impressa destacando o nome de Jensen Huang",
                            "sfx": "Som de rotativas industriais de jornal rodando a toda velocidade",
                            "narration": "No final de outubro de dois mil e vinte e seis, a bomba explodiu diante do planeta. Em uma reportagem investigativa devastadora, o New York Times revelou todos os detalhes do relacionamento secreto entre Jensen Huang e Alice Huang, ligando a executiva da Megaspeed a investigações do governo americano por espionagem chinesa."
                        },
                        {
                            "id": "c4_d",
                            "img": "producao/ep06/imagens/c4_d.jpg",
                            "time": "08:25 — 08:48 (23s)",
                            "title": "A Capa Paródia da TIME & A Repercussão Viral",
                            "tag": "MEMES & REDES",
                            "hud": "A REAÇÃO VIRAL DA INTERNET | A CAPA PARÓDIA DA TIME: “MOTHER OF CHINESE AI”",
                            "motion": "Slow Zoom-Out revelando a capa viral satírica da revista TIME compartilhada milhões de vezes nas redes",
                            "sfx": "Notificações aceleradas de redes sociais e risos abafados em tom irônico",
                            "narration": "Em minutos, o escândalo tomou conta dos noticiários globais e da internet. No Reddit e no X, o caso explodiu em milhares de memes—incluindo uma célebre capa paródia da revista TIME elegendo Alice Huang como a 'Mãe da IA Chinesa'. A imagem do fundador visionário, antes reverenciado como semideus da tecnologia, colapsou perante o mundo."
                        }
                    ]
                },
                {
                    "num": "12",
                    "title": "A Confissão Pública e o Caos no Conselho",
                    "time": "08:48 — 09:35",
                    "cuts": [
                        {
                            "id": "c4_e",
                            "img": "producao/ep06/imagens/c4_e.jpg",
                            "time": "08:48 — 09:12 (24s)",
                            "title": "Reunião de Crise do Conselho",
                            "tag": "CRISE INTERNA",
                            "hud": "REUNIÃO DE EMERGÊNCIA DO BOARD | AUDITORIA INDEPENDENTE INSTAURADA",
                            "motion": "Câmera lenta entrando em sala de reuniões com documentos espalhados",
                            "sfx": "Tosse nervosa e som pesado de portas de carvalho se fechando",
                            "narration": "Sem saída perante as evidências documentadas pela imprensa e pressionado pelos membros independentes do conselho de administração, Jensen Huang viu-se obrigado a admitir publicamente a infidelidade à esposa e ao código de conduta da empresa."
                        },
                        {
                            "id": "c4_f",
                            "img": "producao/ep06/imagens/c4_f.jpg",
                            "time": "09:12 — 09:35 (23s)",
                            "title": "Intimações Criminais do DOJ e SEC",
                            "tag": "PROCESSO CRIMINAL",
                            "hud": "SUBPOENAS JUDICIAIS · DOJ E SEC | INTIMAÇÕES POR VIOLAÇÃO DE GOVERNANÇA",
                            "motion": "Zoom-In em notificações judiciais com selos de tribunais federais da Califórnia",
                            "sfx": "Caneta assinando intimação e eco metálico de tribunal",
                            "narration": "Como se não bastasse o drama pessoal, investigações internas revelaram que o executivo mantivera outros relacionamentos não declarados na estrutura corporativa, desencadeando intimações formais do Departamento de Justiça e da comissão de valores mobiliários."
                        }
                    ]
                }
            ]
        },
        {
            "num": 5,
            "title": "A Queda Histórica & A Lição do Códice Corporativo",
            "period": "ANO: NOVEMBRO DE 2026",
            "time": "09:35 — 11:45",
            "cover": "producao/ep06/capas/capa_ato5.jpg",
            "desc": "A renúncia humilhante de Jensen Huang, o colapso de US$ 200 bilhões na Nasdaq e o veredito final com chamada de CTA.",
            "scenes": [
                {
                    "num": "13",
                    "title": "A Renúncia do Imperador",
                    "time": "09:35 — 10:20",
                    "cuts": [
                        {
                            "id": "c5_a",
                            "img": "producao/ep06/imagens/c5_a.jpg",
                            "time": "09:35 — 10:00 (25s)",
                            "title": "A Saída Solitária de Jensen Huang",
                            "tag": "O FIM DE UMA ERA",
                            "hud": "15 DE NOVEMBRO DE 2026 | A RENÚNCIA OFICIAL APÓS 33 ANOS NO COMANDO",
                            "motion": "Jensen Huang caminhando solitário em direção à saída da sede da Nvidia",
                            "sfx": "Passos lentos ecoando em piso de mármore e silêncio sepulcral",
                            "narration": "Na manhã de quinze de novembro de dois mil e vinte e seis, encerrou-se a era mais vitoriosa do setor de tecnologia. Sob pressão insustentável de acionistas institucionais e diante do risco de perder contratos governamentais trilionários, Jensen Huang renunciou aos cargos de CEO, presidente e membro do conselho da Nvidia."
                        },
                        {
                            "id": "c5_b",
                            "img": "producao/ep06/imagens/c5_b.jpg",
                            "time": "10:00 — 10:20 (20s)",
                            "title": "Colette Kress Assume o Comando",
                            "tag": "TRANSIÇÃO DE PODER",
                            "hud": "COLETTE KRESS · CEO INTERINA DA NVIDIA | A MISSÃO DE SALVAR A GOVERNANÇA",
                            "motion": "Retrato corporativo sério no Documentary Canvas da nova liderança",
                            "sfx": "Flashes discretos de fotógrafos e murmúrios contidos",
                            "narration": "A diretora financeira Colette Kress foi alçada às pressas ao posto de diretora-executiva interina com a missão quase impossível de acalmar os investidores, restabelecer a governança corporativa e provar ao governo americano que a Nvidia não havia se tornado refém de Pequim."
                        }
                    ]
                },
                {
                    "num": "14",
                    "title": "O Sangramento de Wall Street",
                    "time": "10:20 — 11:00",
                    "cuts": [
                        {
                            "id": "c5_c",
                            "img": "producao/ep06/imagens/c5_c.jpg",
                            "time": "10:20 — 10:40 (20s)",
                            "title": "O Derretimento na Nasdaq (-$200 Bi)",
                            "tag": "COLAPSO DO MERCADO",
                            "hud": "NASDAQ: NVDA · SANGRAMENTO HISTÓRICO | PERDA DE US$ 200 BILHÕES EM VALOR",
                            "motion": "Gráfico descendente vermelho vertiginoso nos painéis de Times Square",
                            "sfx": "Sirene de alarme financeiro e exclamações de corretores de bolsa",
                            "narration": "O mercado financeiro reagiu com terror. Em poucas sessões de negociação, as ações da Nvidia desabaram, evaporando mais de duzentos bilhões de dólares em valor de mercado e arrastando consigo todo o índice do setor de semicondutores."
                        },
                        {
                            "id": "c5_d",
                            "img": "producao/ep06/imagens/c5_d.jpg",
                            "time": "10:40 — 11:00 (20s)",
                            "title": "Recortes da Imprensa Global: A Queda do Imperador",
                            "tag": "IMPRENSA MUNDIAL",
                            "hud": "THE FALL OF JENSEN HUANG · A QUEDA DO IMPERADOR DA IA | RECORTES DA IMPRENSA GLOBAL REVELAM O ESCÂNDALO",
                            "motion": "Panorâmica sobre a mesa investigativa com recortes reais do Wall Street Journal, Financial Times e Washington Post",
                            "sfx": "Cliques secos de teletipo e respiração profunda",
                            "narration": "O homem que havia construído a empresa mais valiosa do mundo partia sem homenagens ou volta da vitória, transformado no protagonista da maior crise de segurança corporativa já documentada no Vale do Silício."
                        }
                    ]
                },
                {
                    "num": "15",
                    "title": "A Lição Final & Chamada para Ação (CTA)",
                    "time": "11:00 — 11:45",
                    "cuts": [
                        {
                            "id": "c5_e",
                            "img": "producao/ep06/imagens/c5_e.jpg",
                            "time": "11:00 — 11:20 (20s)",
                            "title": "O Império vs A Fraqueza Humana",
                            "tag": "CONCLUSÃO",
                            "hud": "LIÇÃO DO CÓDICE CORPORATIVO | O IMPÉRIO DE 3 TRILHÕES E A FRAQUEZA HUMANA",
                            "motion": "Split-Screen reflexivo: Jensen Huang no auge à esquerda vs. Tribunal federal à direita",
                            "sfx": "Violoncelo solene dramático e vento reflexivo",
                            "narration": "A queda de Jensen Huang gravou na pedra uma das lições mais definitivas do Códice Corporativo: você pode construir a tecnologia mais avançada da história humana, erguer muralhas trilionárias e deter o monopólio da inteligência artificial. Mas nenhum algoritmo é capaz de blindar uma corporação contra as armadilhas mais primitivas da fraqueza e da vaidade humana."
                        },
                        {
                            "id": "c5_f",
                            "img": "producao/ep06/imagens/c5_f.jpg",
                            "time": "11:20 — 11:45 (25s)",
                            "title": "Capa Oficial de Conclusão & CTA",
                            "tag": "CÓDICE CORPORATIVO",
                            "hud": "CÓDICE CORPORATIVO | DEIXE SEU LIKE & INSCREVA-SE · PRÓXIMO: EA VS TAKE-TWO",
                            "motion": "Fade-in solene do selo carmim e cantoneiras douradas com botões destacados de Like e Inscrição",
                            "sfx": "Carimbo oficial de cera carmim fechando o dossiê, clique de sino e silêncio contemplativo",
                            "narration": "Se este dossiê revelou os bastidores que você não conhecia sobre o escândalo mais explosivo de Wall Street, deixe o seu like agora mesmo e inscreva-se no canal Códice Corporativo. Ative o sino de notificações para não perder a nossa próxima investigação: a batalha épica de dois bilhões de dólares entre a Electronic Arts e a dona do GTA. Comente abaixo o que você achou desta história e até o próximo dossiê."
                        }
                    ]
                }
            ]
        }
    ]
}

def generate_html_document():
    print("🎨 Gerando HTML A4 ultra-estruturado com todas as 28 imagens do Episódio 06...")
    
    acts_html = ""
    for act in EPISODE_DATA["acts"]:
        cover_path = BASE_DIR / act["cover"]
        cover_uri = cover_path.resolve().as_uri() if cover_path.exists() else act["cover"]
        
        scenes_html = ""
        for sc in act["scenes"]:
            cuts_html = ""
            for cut in sc["cuts"]:
                cimg_path = BASE_DIR / cut["img"]
                cimg_uri = cimg_path.resolve().as_uri() if cimg_path.exists() else cut["img"]
                
                cuts_html += f"""
                <div class="cut-card">
                    <div class="cut-header">
                        <span class="cut-id">CORTE {cut['id'].upper()}</span>
                        <span class="cut-time">{cut['time']}</span>
                        <span class="cut-tag">{cut['tag']}</span>
                    </div>
                    <div class="cut-body">
                        <div class="cut-image-col">
                            <div class="img-wrapper">
                                <img src="{cimg_uri}" alt="{cut['title']}" />
                                <div class="img-badge">{cut['id'].upper()}</div>
                            </div>
                            <div class="hud-box">
                                <span class="hud-label">HUD / LOWER THIRD:</span>
                                <span class="hud-text">{cut['hud']}</span>
                            </div>
                        </div>
                        <div class="cut-details-col">
                            <h4 class="cut-title">{cut['title']}</h4>
                            
                            <div class="meta-row">
                                <span class="meta-icon">🎬</span>
                                <span class="meta-label">Ken Burns:</span>
                                <span class="meta-val">{cut['motion']}</span>
                            </div>
                            
                            <div class="meta-row">
                                <span class="meta-icon">🎧</span>
                                <span class="meta-label">Sound Design:</span>
                                <span class="meta-val">{cut['sfx']}</span>
                            </div>
                            
                            <div class="narration-box">
                                <div class="narration-label">🎙️ LOCUÇÃO NEURAL (pt-BR-AntonioNeural · 1.0):</div>
                                <p class="narration-text">"{cut['narration']}"</p>
                            </div>
                        </div>
                    </div>
                </div>
                """
                
            scenes_html += f"""
            <div class="scene-block">
                <div class="scene-header">
                    <span class="scene-num">CENA {sc['num']}</span>
                    <h3 class="scene-title">{sc['title']}</h3>
                    <span class="scene-time">⏱️ {sc['time']}</span>
                </div>
                <div class="cuts-grid">
                    {cuts_html}
                </div>
            </div>
            """
            
        acts_html += f"""
        <div class="act-section" id="ato{act['num']}">
            <div class="act-cover-banner">
                <div class="act-cover-img">
                    <img src="{cover_uri}" alt="Capa do Ato {act['num']}" />
                </div>
                <div class="act-cover-info">
                    <div class="act-badge">ATO {act['num']} · TRANSIÇÃO CAPITULAR OFICIAL</div>
                    <h2 class="act-title">{act['title']}</h2>
                    <div class="act-period">📅 {act['period']} · ⏱️ {act['time']}</div>
                    <p class="act-desc">{act['desc']}</p>
                </div>
            </div>
            
            <div class="scenes-container">
                {scenes_html}
            </div>
        </div>
        """
        
    hero_path = BASE_DIR / EPISODE_DATA["hero_image"]
    hero_uri = hero_path.resolve().as_uri() if hero_path.exists() else EPISODE_DATA["hero_image"]
    
    html_content = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Dossiê Visual · {EPISODE_DATA['title']} · Códice Corporativo</title>
    <style>
        @page {{
            size: A4 portrait;
            margin: 14mm 12mm 14mm 12mm;
            @bottom-right {{
                content: counter(page) " / " counter(pages);
                font-family: 'Segoe UI', Arial, sans-serif;
                font-size: 8pt;
                color: #64748b;
            }}
            @bottom-left {{
                content: "Códice Corporativo · Episódio 06 · A Espiã que Derrubou a Nvidia";
                font-family: 'Segoe UI', Arial, sans-serif;
                font-size: 8pt;
                color: #64748b;
            }}
        }}
        
        * {{
            box-sizing: border-box;
            -webkit-print-color-adjust: exact !important;
            print-color-adjust: exact !important;
        }}
        
        body {{
            font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif;
            background-color: #07090e;
            color: #f1f5f9;
            margin: 0;
            padding: 0;
            line-height: 1.45;
            font-size: 10pt;
        }}
        
        /* HEADER / HERO */
        .doc-header {{
            background: linear-gradient(135deg, #0a1f10 0%, #0d1117 60%, #1a0a0f 100%);
            border: 2px solid #76b900;
            border-radius: 10px;
            padding: 22px;
            margin-bottom: 22px;
            page-break-after: avoid;
        }}
        
        .header-top {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 12px;
            border-bottom: 1px solid rgba(118, 185, 0, 0.3);
            padding-bottom: 8px;
        }}
        
        .channel-brand {{
            font-size: 13pt;
            font-weight: 800;
            color: #ffea00;
            letter-spacing: 2px;
            text-transform: uppercase;
        }}
        
        .doc-badge {{
            background: rgba(118, 185, 0, 0.15);
            color: #76b900;
            border: 1px solid #76b900;
            padding: 4px 12px;
            border-radius: 4px;
            font-size: 8.5pt;
            font-weight: 700;
            letter-spacing: 1px;
        }}
        
        .header-main {{
            display: flex;
            gap: 20px;
            align-items: center;
        }}
        
        .header-thumb {{
            width: 240px;
            height: 135px;
            flex-shrink: 0;
            border-radius: 8px;
            overflow: hidden;
            border: 2px solid #ffea00;
            box-shadow: 0 4px 15px rgba(0,0,0,0.6);
        }}
        
        .header-thumb img {{
            width: 100%;
            height: 100%;
            object-fit: cover;
            display: block;
        }}
        
        .header-titles {{
            flex: 1;
        }}
        
        .main-title {{
            font-family: 'Georgia', serif;
            font-size: 20pt;
            font-weight: 800;
            color: #ffffff;
            margin: 0 0 6px 0;
            line-height: 1.15;
            letter-spacing: -0.5px;
        }}
        
        .sub-title {{
            font-size: 11pt;
            color: #94a3b8;
            margin: 0 0 14px 0;
            font-weight: 400;
        }}
        
        .stats-bar {{
            display: flex;
            gap: 14px;
            background: rgba(0,0,0,0.4);
            padding: 8px 14px;
            border-radius: 6px;
            border-left: 3px solid #ffea00;
        }}
        
        .stat-item {{
            font-size: 8.5pt;
            color: #cbd5e1;
        }}
        
        .stat-item strong {{
            color: #76b900;
            font-weight: 700;
        }}
        
        /* ACTS */
        .act-section {{
            margin-bottom: 24px;
            page-break-inside: auto;
        }}
        
        .act-cover-banner {{
            background: linear-gradient(90deg, #0a1f10 0%, #0d131f 100%);
            border: 2px solid #76b900;
            border-radius: 8px;
            padding: 12px 16px;
            display: flex;
            gap: 16px;
            align-items: center;
            margin-bottom: 14px;
            page-break-after: avoid;
            page-break-inside: avoid;
        }}
        
        .act-cover-img {{
            width: 180px;
            height: 101px;
            flex-shrink: 0;
            border-radius: 6px;
            overflow: hidden;
            border: 1px solid #76b900;
        }}
        
        .act-cover-img img {{
            width: 100%;
            height: 100%;
            object-fit: cover;
            display: block;
        }}
        
        .act-cover-info {{
            flex: 1;
        }}
        
        .act-badge {{
            color: #76b900;
            font-size: 7.5pt;
            font-weight: 800;
            letter-spacing: 1.5px;
            text-transform: uppercase;
            margin-bottom: 3px;
        }}
        
        .act-title {{
            font-family: 'Georgia', serif;
            font-size: 14pt;
            color: #ffffff;
            margin: 0 0 4px 0;
            font-weight: 700;
        }}
        
        .act-period {{
            font-size: 8pt;
            color: #ffea00;
            font-weight: 700;
            margin-bottom: 4px;
        }}
        
        .act-desc {{
            font-size: 8.5pt;
            color: #94a3b8;
            margin: 0;
            line-height: 1.35;
        }}
        
        /* SCENE BLOCK */
        .scene-block {{
            margin-bottom: 14px;
            page-break-inside: auto;
        }}
        
        .scene-header {{
            background: rgba(118, 185, 0, 0.08);
            border-left: 3px solid #76b900;
            padding: 6px 12px;
            display: flex;
            align-items: center;
            gap: 12px;
            border-radius: 0 4px 4px 0;
            margin-bottom: 10px;
            page-break-after: avoid;
        }}
        
        .scene-num {{
            background: #76b900;
            color: #07090e;
            font-weight: 800;
            font-size: 8pt;
            padding: 2px 6px;
            border-radius: 3px;
        }}
        
        .scene-title {{
            font-size: 10pt;
            font-weight: 700;
            color: #ffffff;
            margin: 0;
            flex: 1;
        }}
        
        .scene-time {{
            font-size: 8pt;
            color: #94a3b8;
            font-weight: 600;
        }}
        
        /* CUT CARDS */
        .cuts-grid {{
            display: flex;
            flex-direction: column;
            gap: 10px;
        }}
        
        .cut-card {{
            background: #0d1117;
            border: 1px solid #1e293b;
            border-radius: 6px;
            padding: 10px;
            page-break-inside: avoid;
        }}
        
        .cut-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 1px solid #1e293b;
            padding-bottom: 5px;
            margin-bottom: 8px;
        }}
        
        .cut-id {{
            color: #ffea00;
            font-weight: 800;
            font-size: 8.5pt;
            letter-spacing: 1px;
        }}
        
        .cut-time {{
            color: #94a3b8;
            font-size: 8pt;
            font-weight: 600;
        }}
        
        .cut-tag {{
            background: rgba(118, 185, 0, 0.12);
            color: #76b900;
            font-size: 7.5pt;
            padding: 2px 8px;
            border-radius: 3px;
            font-weight: 700;
        }}
        
        .cut-body {{
            display: flex;
            gap: 14px;
        }}
        
        .cut-image-col {{
            width: 200px;
            flex-shrink: 0;
        }}
        
        .img-wrapper {{
            position: relative;
            width: 200px;
            height: 112px;
            border-radius: 4px;
            overflow: hidden;
            border: 1px solid #334155;
            background: #000;
        }}
        
        .img-wrapper img {{
            width: 100%;
            height: 100%;
            object-fit: cover;
            display: block;
        }}
        
        .img-badge {{
            position: absolute;
            top: 4px;
            left: 4px;
            background: rgba(0,0,0,0.75);
            color: #ffea00;
            font-weight: 800;
            font-size: 7.5pt;
            padding: 1px 5px;
            border-radius: 2px;
            border: 1px solid #ffea00;
        }}
        
        .hud-box {{
            background: #06090e;
            border-left: 2px solid #76b900;
            padding: 4px 6px;
            margin-top: 5px;
            border-radius: 2px;
            font-size: 6.5pt;
        }}
        
        .hud-label {{
            color: #76b900;
            font-weight: 800;
            display: block;
            margin-bottom: 1px;
        }}
        
        .hud-text {{
            color: #cbd5e1;
            font-family: monospace;
            word-break: break-all;
        }}
        
        .cut-details-col {{
            flex: 1;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }}
        
        .cut-title {{
            font-size: 10.5pt;
            font-weight: 700;
            color: #ffffff;
            margin: 0 0 6px 0;
        }}
        
        .meta-row {{
            font-size: 8pt;
            color: #94a3b8;
            margin-bottom: 4px;
            display: flex;
            gap: 5px;
            align-items: flex-start;
        }}
        
        .meta-icon {{
            font-size: 8pt;
        }}
        
        .meta-label {{
            color: #cbd5e1;
            font-weight: 700;
            flex-shrink: 0;
        }}
        
        .meta-val {{
            color: #94a3b8;
        }}
        
        .narration-box {{
            background: rgba(118, 185, 0, 0.05);
            border: 1px solid rgba(118, 185, 0, 0.25);
            border-radius: 4px;
            padding: 6px 10px;
            margin-top: 6px;
        }}
        
        .narration-label {{
            color: #76b900;
            font-size: 7pt;
            font-weight: 800;
            letter-spacing: 0.5px;
            margin-bottom: 2px;
        }}
        
        .narration-text {{
            color: #f8fafc;
            font-size: 8.5pt;
            font-style: italic;
            margin: 0;
            line-height: 1.4;
        }}
    </style>
</head>
<body>

    <!-- DOCUMENT HEADER -->
    <div class="doc-header">
        <div class="header-top">
            <span class="channel-brand">🏛️ CÓDICE CORPORATIVO</span>
            <span class="doc-badge">{EPISODE_DATA['meta_badge']}</span>
        </div>
        <div class="header-main">
            <div class="header-thumb">
                <img src="{hero_uri}" alt="{EPISODE_DATA['title']}" />
            </div>
            <div class="header-titles">
                <h1 class="main-title">{EPISODE_DATA['title']}</h1>
                <p class="sub-title">{EPISODE_DATA['subtitle']}</p>
                <div class="stats-bar">
                    <span class="stat-item">⏱️ Duração: <strong>{EPISODE_DATA['stats']['duration']}</strong></span>
                    <span class="stat-item">📑 Atos: <strong>{EPISODE_DATA['stats']['acts']}</strong></span>
                    <span class="stat-item">🎬 Cenas: <strong>{EPISODE_DATA['stats']['scenes']}</strong></span>
                    <span class="stat-item">🖼️ Cortes Visuais: <strong>{EPISODE_DATA['stats']['cuts']}</strong></span>
                    <span class="stat-item">⚡ Pacing: <strong>{EPISODE_DATA['stats']['pacing']}</strong></span>
                </div>
            </div>
        </div>
    </div>

    <!-- ACTS & SCENES -->
    <div class="acts-wrapper">
        {acts_html}
    </div>

</body>
</html>
"""

    with open(HTML_OUT, "w", encoding="utf-8") as f:
        f.write(html_content)
        
    with open(SHOWCASE_HTML, "w", encoding="utf-8") as f:
        f.write(html_content)
        
    print(f"✓ HTML A4 gerado: {HTML_OUT.name}")
    print(f"✓ Showcase Interativo salvo na raiz: {SHOWCASE_HTML.name}")
    return HTML_OUT

def compile_pdf(html_path):
    print("📄 Compilando Roteiro Visual em PDF com todas as 28 imagens (Chrome Headless)...")
    chrome_paths = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"
    ]
    chrome_exe = None
    for p in chrome_paths:
        if Path(p).exists():
            chrome_exe = p
            break

    if not chrome_exe:
        print("❌ Google Chrome não encontrado para compilação do PDF.")
        return None

    cmd = [
        chrome_exe,
        "--headless",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={PDF_OUT}",
        str(html_path.resolve())
    ]
    subprocess.run(cmd, check=True)
    if PDF_OUT.exists():
        size_mb = PDF_OUT.stat().st_size / (1024 * 1024)
        print(f"🎉 PDF Visual Completo compilado com sucesso: {PDF_OUT} ({size_mb:.2f} MB)")
        return PDF_OUT
    return None

def main():
    html_p = generate_html_document()
    compile_pdf(html_p)

if __name__ == "__main__":
    main()
