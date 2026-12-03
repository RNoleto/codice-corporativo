"""
Gerador de HTML Completo para PDF · Episódio 05: O Hack do Século (GTA VI / Rockstar Games)
Cria o documento HTML estruturado e formatado em A4 retrato com todas as 28 imagens reais,
timestamps precisos, notas de movimento Ken Burns, sound design, HUDs e locução integral.
"""

import sys
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep05"
HTML_OUT = BASE_DIR / "roteiro_visual_ep05_para_pdf.html"
PDF_OUT = BASE_DIR / "O_Hack_do_Seculo_GTA_6_Rockstar_Games_Roteiro_Visual.pdf"
SHOWCASE_HTML = BASE_DIR / "o-hack-do-seculo-gta-6-rockstar-games.html"

# Dados estruturados de todos os atos, cenas e cortes
EPISODE_DATA = {
    "title": "O Hack do Século: Grand Theft Auto VI",
    "subtitle": "Como um Garoto de 17 Anos Num Hotel Barato Deixou de Joelhos a Maior Franquia da História",
    "meta_badge": "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA · EPISÓDIO 05",
    "hero_image": "thumbnail_ep05_youtube.jpg",
    "conclusion_image": "producao/ep05/imagens/c5_f.jpg",
    "stats": {
        "duration": "12m 45s",
        "acts": 5,
        "scenes": 15,
        "cuts": 28,
        "pacing": "8 a 15s"
    },
    "acts": [
        {
            "num": 1,
            "title": "A Fortaleza de 2 Bilhões & O Alerta Vermelho",
            "period": "ANO: 2022",
            "time": "00:00 — 02:30",
            "cover": "producao/ep05/capas/capa_ato1.jpg",
            "desc": "A cultura do sigilo absoluto da Rockstar Games desmorona na manhã de um domingo com o vazamento de 90 vídeos confidenciais de GTA VI.",
            "scenes": [
                {
                    "num": "01",
                    "title": "A Fortaleza Impenetrável da Rockstar",
                    "time": "00:00 — 00:50",
                    "cuts": [
                        {
                            "id": "c1_a",
                            "img": "producao/ep05/imagens/c1_a.jpg",
                            "time": "00:00 — 00:25 (25s)",
                            "title": "A Sede Blindada em Edimburgo",
                            "tag": "ARQUIVO HISTÓRICO",
                            "hud": "ROCKSTAR NORTH · EDIMBURGO · REINO UNIDO | QG DO DESENVOLVIMENTO DE GTA",
                            "motion": "Tilt-Up imponente revelando a fachada de vidro e pedra da Rockstar North sob céu cinzento",
                            "sfx": "Vento sutil escocês, passos ecoando em mármore e clique de catraca eletrônica",
                            "narration": "Na indústria global do entretenimento, não existe fortaleza mais impenetrável do que a Rockstar Games. Para cruzar as portas dos seus estúdios em Edimburgo e Nova York, funcionários são obrigados a lacrar celulares em sacolas blindadas, assinar acordos de confidencialidade com penalidades milionárias e trabalhar em redes desconectadas da internet externa."
                        },
                        {
                            "id": "c1_b",
                            "img": "producao/ep05/imagens/c1_b.jpg",
                            "time": "00:25 — 00:50 (25s)",
                            "title": "A Obra Mais Cara da Humanidade",
                            "tag": "ORÇAMENTO RECORDE",
                            "hud": "GRAND THEFT AUTO VI · ORÇAMENTO ESTIMADO: US$ 2 BILHÕES | A MAIOR PRODUÇÃO CULTURAL",
                            "motion": "Ken Burns: Zoom-In lento na estrela dourada da Rockstar sobre servidores refrigerados",
                            "sfx": "Zumbido grave de ventiladores de data center e pulso eletrônico misterioso",
                            "narration": "Ali, ao longo de quase uma década, estava sendo forjado o projeto mais confidencial e caro de toda a história humana: Grand Theft Auto VI. Uma obra orçada em até dois bilhões de dólares, criada para quebrar todos os recordes econômicos da civilização moderna."
                        }
                    ]
                },
                {
                    "num": "02",
                    "title": "O Despertar do GTAForums",
                    "time": "00:50 — 01:40",
                    "cuts": [
                        {
                            "id": "c1_c",
                            "img": "producao/ep05/imagens/c1_c.jpg",
                            "time": "00:50 — 01:15 (25s)",
                            "title": "O Post de Teapotuberhacker",
                            "tag": "O INCIDENTE",
                            "hud": "GTAFORUMS.COM · 18 DE SETEMBRO DE 2022 | O POST DO APOCALIPSE",
                            "motion": "Scan tático deslizando verticalmente sobre a tela do fórum e os links de download",
                            "sfx": "Alerta sonoro digital, cliques frenéticos de mouse e notificações em cascata",
                            "narration": "Mas às sete horas da manhã do domingo, dezoito de setembro de dois mil e vinte e dois, o império do sigilo virou cinzas. Um usuário anônimo autointitulado 'teapotuberhacker' publicou um arquivo compactado de três gigabytes contendo nada menos que noventa vídeos de desenvolvimento interno do novo GTA."
                        },
                        {
                            "id": "c1_d",
                            "img": "producao/ep05/imagens/c1_d.jpg",
                            "time": "01:15 — 01:40 (25s)",
                            "title": "Vice City Sob o Microscópio",
                            "tag": "DADOS EXPOSTOS",
                            "hud": "TEST BUILD CONFIDENCIAL | MENUS DE DEBUG E A PROTAGONISTA LUCIA EM VICE CITY",
                            "motion": "Pan lateral sobre as telas de coordenadas de física, modelos 3D inacabados e mapas",
                            "sfx": "Ruído estático de transmissão de dados e bipes de terminal",
                            "narration": "Pela primeira vez em dez anos, o mundo testemunhava o código bruto, os diálogos secretos de Vice City e os motores de física inacabados. Em poucas horas, os vídeos inundaram o Twitter, o YouTube e o Reddit, gerando um pânico absoluto nos corredores da Take-Two Interactive."
                        }
                    ]
                },
                {
                    "num": "03",
                    "title": "O Sangramento em Wall Street",
                    "time": "01:40 — 02:30",
                    "cuts": [
                        {
                            "id": "c1_e",
                            "img": "producao/ep05/imagens/c1_e.jpg",
                            "time": "01:40 — 02:05 (25s)",
                            "title": "O Pânico na Nasdaq",
                            "tag": "MERCADO FINANCEIRO",
                            "hud": "WALL STREET · NASDAQ: TTWO | QUEDA DE 6% NO PRÉ-MERCADO DE NOVA YORK",
                            "motion": "Zoom-In dramático no gráfico de vela vermelha das ações da Take-Two Interactive",
                            "sfx": "Murmúrio tenso de pregão financeiro e telefone de emergência discando",
                            "narration": "Nas primeiras horas da segunda-feira, as ações da controladora Take-Two despencaram mais de seis por cento antes mesmo da abertura da bolsa de Nova York. A liderança executiva convocou reuniões de crise de emergência com especialistas do FBI e da inteligência britânica."
                        },
                        {
                            "id": "c1_f",
                            "img": "producao/ep05/imagens/c1_f.jpg",
                            "time": "02:05 — 02:30 (25s)",
                            "title": "Strauss Zelnick & O Choque Corporativo",
                            "tag": "GESTÃO DE CRISE",
                            "hud": "STRAUSS ZELNICK · CEO DA TAKE-TWO INTERACTIVE | MOBILIZAÇÃO GLOBAL DE SEGURANÇA",
                            "motion": "Documentary Canvas: Retrato nítido com fundo desfocado e iluminação fria",
                            "sfx": "Acorde fúnebre de violoncelo e eco de sala de conferência",
                            "narration": "A pergunta que ecoava entre os executivos em choque parecia saída de um pesadelo: que estado nacional ou organização de ciberespionagem militar teria sido capaz de quebrar as barreiras digitais da Rockstar Games?"
                        }
                    ]
                }
            ]
        },
        {
            "num": 2,
            "title": "O Adolescente do Quarto de Hotel",
            "period": "ANO: 2021 – 2022",
            "time": "02:30 — 05:00",
            "cover": "producao/ep05/capas/capa_ato2.jpg",
            "desc": "A improvável gangue de ciberataques Lapsus$ e o garoto de 17 anos sob custódia policial que desafiou gigantes globais.",
            "scenes": [
                {
                    "num": "04",
                    "title": "A Ascensão Caótica do Lapsus$",
                    "time": "02:30 — 03:20",
                    "cuts": [
                        {
                            "id": "c2_a",
                            "img": "producao/ep05/imagens/c2_a.jpg",
                            "time": "02:30 — 02:55 (25s)",
                            "title": "O Rastro de Destruição Corporativa",
                            "tag": "GANGUE CIBERCRIMINOSA",
                            "hud": "GRUPO LAPSUS$ · ALVOS: NVIDIA, UBER, MICROSOFT, SAMSUNG | INVASÕES EM CADEIA",
                            "motion": "Split-Screen 50/50 exibindo os logos das multinacionais violadas pelo grupo",
                            "sfx": "Teclado mecânico furioso e notificações metálicas em sequência",
                            "narration": "A resposta não estava em Moscou, Pequim ou Teerã. A origem do ataque atendia pelo nome de Lapsus$: um coletivo caótico e desorganizado de adolescentes que, nos meses anteriores, havia invadido com espantosa facilidade os servidores de titãs como Nvidia, Uber, Microsoft e Samsung."
                        },
                        {
                            "id": "c2_b",
                            "img": "producao/ep05/imagens/c2_b.jpg",
                            "time": "02:55 — 03:20 (25s)",
                            "title": "A Humilhação via Telegram",
                            "tag": "MODUS OPERANDI",
                            "hud": "CANAIS DE TELEGRAM DO LAPSUS$ | EXTORSÃO E HUMILHAÇÃO PÚBLICA DE MEGACORPORAÇÕES",
                            "motion": "Rolagem tática de tela de mensagens zombando dos diretores de segurança da informação",
                            "sfx": "Mensagem recebida de chat e risadas digitais abafadas",
                            "narration": "Eles não usavam ferramentas avançadas de inteligência militar. Seu método favorito era o deboche, o suborno de funcionários de suporte e o caos social absoluto em grupos abertos de Telegram."
                        }
                    ]
                },
                {
                    "num": "05",
                    "title": "A Custódia no Travelodge",
                    "time": "03:20 — 04:10",
                    "cuts": [
                        {
                            "id": "c2_c",
                            "img": "producao/ep05/imagens/c2_c.jpg",
                            "time": "03:20 — 03:45 (25s)",
                            "title": "O Esconderijo Sob Fianca",
                            "tag": "LOCALIZAÇÃO TÁTICA",
                            "hud": "TRAVELODGE HOTEL · BICESTER · OXFORDSHIRE | CUSTÓDIA SOB LIBERDADE PROVISÓRIA",
                            "motion": "Enquadramento cinematográfico da fachada do hotel Travelodge sob chuva inglesa",
                            "sfx": "Chuva no asfalto, limpador de para-brisa e motor de viatura policial distante",
                            "narration": "O cérebro por trás dos ataques mais brutais do Lapsus$ era Arion Kurtaj, um garoto britânico de apenas dezessete anos com diagnóstico de autismo severo. Após ser preso no início de dois mil e vinte e dois, Arion foi colocado sob fiança pela polícia de Londres e abrigado em um modesto hotel Travelodge na cidade de Bicester."
                        },
                        {
                            "id": "c2_d",
                            "img": "producao/ep05/imagens/c2_d.jpg",
                            "time": "03:45 — 04:10 (25s)",
                            "title": "A Proibição da Internet",
                            "tag": "ORDEM JUDICIAL",
                            "hud": "TERMO DE FIANÇA JUDICIAL | PROIBIÇÃO EXPRESSA DE ACESSO A QUALQUER COMPUTADOR",
                            "motion": "Zoom-In na cláusula judicial destacada em vermelho carmim",
                            "sfx": "Papel timbrado sendo carimbado e caneta assinando termo",
                            "narration": "Suas condições de custódia eram expressas e inegociáveis: seu computador havia sido apreendido e ele estava terminantemente proibido de conectar qualquer dispositivo à internet enquanto aguardava julgamento."
                        }
                    ]
                },
                {
                    "num": "06",
                    "title": "O Arsenal Improvável de US$ 40",
                    "time": "04:10 — 05:00",
                    "cuts": [
                        {
                            "id": "c2_e",
                            "img": "producao/ep05/imagens/c2_e.jpg",
                            "time": "04:10 — 04:35 (25s)",
                            "title": "O Amazon Fire Stick",
                            "tag": "O HARDWARE",
                            "hud": "AMAZON FIRE TV STICK (US$ 40) | PLUGADO NA TELEVISÃO DO QUARTO DE HOTEL",
                            "motion": "Macro fotográfico detalhando o plug HDMI na parte traseira da TV do hotel",
                            "sfx": "Clique de encaixe de cabo HDMI e estalo característico de eletrônico ligando",
                            "narration": "Para a justiça britânica, o garoto estava neutralizado. Mas para Kurtaj, o isolamento era apenas um jogo a ser burlado. Sem computador, ele comprou um Amazon Fire TV Stick de quarenta dólares, conectou o aparelho na televisão do quarto do hotel e o pareou com um teclado e mouse sem fio."
                        },
                        {
                            "id": "c2_f",
                            "img": "producao/ep05/imagens/c2_f.jpg",
                            "time": "04:35 — 05:00 (25s)",
                            "title": "A Conexão Clandestina",
                            "tag": "VETOR DE ACESSO",
                            "hud": "ROTEADOR 4G DISFARÇADO | TETHERING VIA SMARTPHONE PRÉ-PAGO",
                            "motion": "Lenta aproximação na tela iluminada da TV no quarto escuro do hotel",
                            "sfx": "Digitação abafada no escuro e zumbido leve de sinal 4G",
                            "narration": "Utilizando a conexão 4G de um celular recém-adquirido, Kurtaj transformou a tela da televisão do hotel em um terminal de comando completo. A fortaleza de dois bilhões da Rockstar estava prestes a ser invadida por uma engenhoca que custou menos de cem dólares."
                        }
                    ]
                }
            ]
        },
        {
            "num": 3,
            "title": "O Cavalo de Troia no Slack Corporativo",
            "period": "ANO: 2022",
            "time": "05:00 — 07:30",
            "cover": "producao/ep05/capas/capa_ato3.jpg",
            "desc": "A engenharia social silenciosa que abriu os servidores centrais e o momento em que o invasor anunciou sua presença a todos os funcionários.",
            "scenes": [
                {
                    "num": "07",
                    "title": "A Engenharia Social Silenciosa",
                    "time": "05:00 — 05:50",
                    "cuts": [
                        {
                            "id": "c3_a",
                            "img": "producao/ep05/imagens/c3_a.jpg",
                            "time": "05:00 — 05:25 (25s)",
                            "title": "MFA Fatigue Attack",
                            "tag": "ENGENHARIA SOCIAL",
                            "hud": "ATAQUE DE FADIGA DE MFA | DEZENAS DE NOTIFICAÇÕES NA MADRUGADA DO FUNCIONÁRIO",
                            "motion": "Infográfico procedural exibindo a repetição contínua de solicitações de aprovação push",
                            "sfx": "Toque de notificação de push insistente em loop",
                            "narration": "A invasão não explorou nenhuma falha no código criptográfico da Rockstar. Kurtaj mirou o elo mais fraco de qualquer império corporativo: o ser humano. Usando credenciais comprometidas de um desenvolvedor terceiro, ele disparou dezenas de solicitações de autenticação de dois fatores no celular do funcionário até que, por cansaço ou engano, o acesso foi aprovado."
                        },
                        {
                            "id": "c3_b",
                            "img": "producao/ep05/imagens/c3_b.jpg",
                            "time": "05:25 — 05:50 (25s)",
                            "title": "Os Portões do Slack Abertos",
                            "tag": "ACESSO CONCEDIDO",
                            "hud": "SLACK ENTERPRISE · ROCKSTAR GAMES | REDE INTERNA DE COMUNICAÇÃO DE EDIMBURGO",
                            "motion": "Zoom-In na interface do Slack carregando centenas de canais internos de GTA VI",
                            "sfx": "Som de conexão autorizada e ruído suave de ambiente corporativo",
                            "narration": "Em questão de segundos, o adolescente estava dentro do coração pulsante da Rockstar Games: o ambiente de trabalho colaborativo onde programadores, designers e roteiristas trocavam arquivos e compilações confidenciais diariamente."
                        }
                    ]
                },
                {
                    "num": "08",
                    "title": "A Mensagem Fantasma",
                    "time": "05:50 — 06:40",
                    "cuts": [
                        {
                            "id": "c3_c",
                            "img": "producao/ep05/imagens/c3_c.jpg",
                            "time": "05:50 — 06:15 (25s)",
                            "title": "Eu Sou Um Invasor",
                            "tag": "O IMPACTO",
                            "hud": "17 DE SETEMBRO DE 2022 · CANAL #GENERAL | 'I AM NOT A ROCKSTAR EMPLOYEE'",
                            "motion": "Destaque tático na mensagem com contorno vermelho brilhante sobre o texto",
                            "sfx": "Tom grave e perturbador de alerta de violação de segurança",
                            "narration": "Na noite de dezessete de setembro, uma notificação congelou o sangue de centenas de engenheiros. Na tela de todos os computadores da empresa, surgiu o comunicado: 'Eu não sou desenvolvedor da Rockstar. Sou um invasor. Se a liderança da empresa não me contatar no Telegram em vinte e quatro horas, começarei a vazar os dados'."
                        },
                        {
                            "id": "c3_d",
                            "img": "producao/ep05/imagens/c3_d.jpg",
                            "time": "06:15 — 06:40 (25s)",
                            "title": "A Invasão dos Repositórios",
                            "tag": "SISTEMAS VIOLADOS",
                            "hud": "REPOSITÓRIOS PERFORCE & SERVIDORES DE ASSETS | VARREDURA NÃO AUTORIZADA",
                            "motion": "Pan veloz sobre linhas de logs de acesso e diretórios de assets de GTA VI",
                            "sfx": "Disco rígido lendo em alta velocidade e bipes rápidos",
                            "narration": "Sem esperar resposta, Kurtaj começou a vasculhar os repositórios mais secretos da companhia, localizando as compilações em andamento de Grand Theft Auto VI."
                        }
                    ]
                },
                {
                    "num": "09",
                    "title": "A Sangria de Dados",
                    "time": "06:40 — 07:30",
                    "cuts": [
                        {
                            "id": "c3_e",
                            "img": "producao/ep05/imagens/c3_e.jpg",
                            "time": "06:40 — 07:05 (25s)",
                            "title": "90 Arquivos Secretos",
                            "tag": "EXTRAÇÃO",
                            "hud": "DOWNLOAD MASSIVO: 90 CLIPES MP4 | FÍSICA, ANIMAÇÕES, DIÁLOGOS E TEST BUILDS",
                            "motion": "Gráfico de barra de download enchendo rapidamente com contador de megabytes",
                            "sfx": "Transferência de pacotes de dados e zumbido contínuo",
                            "narration": "Ao longo daquela noite, noventa gravações de alta fidelidade mostrando sistemas de combate, menus de depuração, inteligência artificial de pedestres e cenas de história foram transferidas para o armazenamento clandestino do invasor."
                        },
                        {
                            "id": "c3_f",
                            "img": "producao/ep05/imagens/c3_f.jpg",
                            "time": "07:05 — 07:30 (25s)",
                            "title": "O Pacote do Século",
                            "tag": "VAZAMENTO GLOBAL",
                            "hud": "ARQUIVO 3.14 GB COMPACTADO | O SEGREDO DE UMA DÉCADA DESPEJADO NA INTERNET",
                            "motion": "Fade-out lento com o arquivo pronto para ser publicado em massa",
                            "sfx": "Batida dramática de tambor e eco de sirene",
                            "narration": "O maior segredo da indústria do entretenimento acabava de escapar dos cofres de Edimburgo para ser despejado na praça pública da internet."
                        }
                    ]
                }
            ]
        },
        {
            "num": 4,
            "title": "A Caçada Internacional (FBI & Polícia Britânica)",
            "period": "ANO: 2022",
            "time": "07:30 — 10:00",
            "cover": "producao/ep05/capas/capa_ato4.jpg",
            "desc": "A chantagem pelo código-fonte, a força-tarefa da NCA com o FBI e a batida policial no quarto de hotel em Bicester.",
            "scenes": [
                {
                    "num": "10",
                    "title": "O Ultimato e a Chantagem",
                    "time": "07:30 — 08:20",
                    "cuts": [
                        {
                            "id": "c4_a",
                            "img": "producao/ep05/imagens/c4_a.jpg",
                            "time": "07:30 — 07:55 (25s)",
                            "title": "O Leilão do Código-Fonte",
                            "tag": "EXTORSÃO",
                            "hud": "CANAL DE TELEGRAM: TEAPOTUBERHACKER | CÓDIGO DE GTA V E VI À VENDA EM CRIPTO",
                            "motion": "Zoom no anúncio de venda com lances mínimos de US$ 10.000 em Bitcoin",
                            "sfx": "Clique de mensagem de Telegram e som metálico de transação",
                            "narration": "Com o estrago público consumado, Kurtaj elevou o nível da chantagem. No Telegram, anunciou que estava em posse das dez mil linhas do código-fonte do motor gráfico e que aceitaria propostas financeiras de até cinco dígitos em criptomoedas para não liberar o material completo."
                        },
                        {
                            "id": "c4_b",
                            "img": "producao/ep05/imagens/c4_b.jpg",
                            "time": "07:55 — 08:20 (25s)",
                            "title": "A Resposta das Agências Federais",
                            "tag": "FORÇA-TAREFA",
                            "hud": "NATIONAL CRIME AGENCY (UK) & CYBER DIVISION (FBI) | OPERAÇÃO DE SEGURANÇA NACIONAL",
                            "motion": "Split-Screen institucional: Brasão da NCA à esquerda e Selo do FBI à direita",
                            "sfx": "Acorde pesado de suspense e eco de passos de agentes federais",
                            "narration": "A Take-Two não negociou. Imediatamente, a empresa acionou a Divisão Cibernética do FBI e a National Crime Agency do Reino Unido, tratando a invasão como um ataque coordenado contra a segurança nacional econômica."
                        }
                    ]
                },
                {
                    "num": "11",
                    "title": "A Triangulação Forense",
                    "time": "08:20 — 09:10",
                    "cuts": [
                        {
                            "id": "c4_c",
                            "img": "producao/ep05/imagens/c4_c.jpg",
                            "time": "08:20 — 08:45 (25s)",
                            "title": "A Pegada Digital no Hotel",
                            "tag": "INVESTIGAÇÃO TÁTICA",
                            "hud": "ANÁLISE DE LOGS FORENSES | RASTREAMENTO DE IP APONTANDO PARA OXFORDSHIRE",
                            "motion": "Mapa tático de satélite aproximando-se da cidade de Bicester e do perímetro do Travelodge",
                            "sfx": "Bipes de radar de localização e som de teclado tático",
                            "narration": "Apesar de toda a habilidade em engenharia social, o jovem cometeu erros de principiante em sua pegada digital. Peritos forenses cruzaram os endereços IP de upload com os logs dos servidores de autenticação do hotel e das operadoras móveis locais."
                        },
                        {
                            "id": "c4_d",
                            "img": "producao/ep05/imagens/c4_d.jpg",
                            "time": "08:45 — 09:10 (25s)",
                            "title": "O Cerco Policial",
                            "tag": "OPERAÇÃO POLICIAL",
                            "hud": "CYBER CRIME UNIT · POLÍCIA DE LONDRES | VEÍCULOS NO ESTACIONAMENTO DO HOTEL",
                            "motion": "Documentary Canvas: Imagem de arquivo de viaturas descaracterizadas sob chuva",
                            "sfx": "Rádio policial comunicando códigos e chuva batendo no vidro",
                            "narration": "Em menos de noventa e seis horas após a postagem inicial, os agentes britânicos descobriram com perplexidade que o ataque não vinha de um bunker sofisticado no leste europeu, mas sim de um hóspede solitário sob custódia estatal."
                        }
                    ]
                },
                {
                    "num": "12",
                    "title": "A Batida e o Flagrante",
                    "time": "09:10 — 10:00",
                    "cuts": [
                        {
                            "id": "c4_e",
                            "img": "producao/ep05/imagens/c4_e.jpg",
                            "time": "09:10 — 09:35 (25s)",
                            "title": "O Arrombamento da Porta",
                            "tag": "FLAGRANTE DELITO",
                            "hud": "22 DE SETEMBRO DE 2022 · QUARTO DE HOTEL | INVASÃO TÁTICA DA POLÍCIA",
                            "motion": "Zoom rápido na porta aberta e a televisão ainda acesa transmitindo o terminal",
                            "sfx": "Arrombamento com estrondo, grito de polícia e algemas estalando",
                            "narration": "Na quinta-feira, vinte e dois de setembro de dois mil e vinte e dois, os investigadores da Unidade de Cibercrime invadiram o quarto de hotel de Kurtaj. O garoto foi pego em flagrante, com a televisão ainda transmitindo telas ativas e o Fire Stick conectado à entrada traseira."
                        },
                        {
                            "id": "c4_f",
                            "img": "producao/ep05/imagens/c4_f.jpg",
                            "time": "09:35 — 10:00 (25s)",
                            "title": "O Hardware do Crime",
                            "tag": "EVIDÊNCIA POLICIAL",
                            "hud": "EVIDÊNCIA POLICIAL 01 · SACOLA FORENSE | O HARDWARE QUE PAROU WALL STREET",
                            "motion": "Pan lento detalhando o pequeno Fire Stick com etiqueta de evidência da polícia britânica",
                            "sfx": "Zíper plástico de saco de evidência sendo fechado e porta de camburão batendo",
                            "narration": "Todo o equipamento foi lacrado e apreendido. O garoto de dezessete anos que havia colocado o maior conglomerado de entretenimento dos Estados Unidos sob toque de recolher voltava algemado para a prisão."
                        }
                    ]
                }
            ]
        },
        {
            "num": 5,
            "title": "O Veredito Inédito & A Fênix de Vice City",
            "period": "ANO: 2023 – 2024",
            "time": "10:00 — 12:45",
            "cover": "producao/ep05/capas/capa_ato5.jpg",
            "desc": "A condenação à internação por tempo indeterminado, o trailer recordista do Guinness e a lição corporativa final.",
            "scenes": [
                {
                    "num": "13",
                    "title": "O Julgamento Histórico",
                    "time": "10:00 — 10:55",
                    "cuts": [
                        {
                            "id": "c5_a",
                            "img": "producao/ep05/imagens/c5_a.jpg",
                            "time": "10:00 — 10:25 (25s)",
                            "title": "Southwark Crown Court",
                            "tag": "TRIBUNAL DE JUSTIÇA",
                            "hud": "SOUTHWARK CROWN COURT · LONDRES | O JULGAMENTO DO CIBERCRIME HISTÓRICO",
                            "motion": "Tilt-Up solene revelando a fachada neoclássica do tribunal de Londres",
                            "sfx": "Passos ecoando no tribunal, murmúrios solenes e tosse abafada",
                            "narration": "Em dezembro de dois mil e vinte e três, a corte de Southwark encerrou um dos julgamentos mais atípicos dos anais judiciais britânicos. A Take-Two revelou aos jurados que a invasão havia custado mais de cinco milhões de dólares em reparos emergenciais e milhares de horas de trabalho técnico."
                        },
                        {
                            "id": "c5_b",
                            "img": "producao/ep05/imagens/c5_b.jpg",
                            "time": "10:25 — 10:55 (30s)",
                            "title": "A Sentença Perpétua de Internação",
                            "tag": "VEREDITO HISTÓRICO",
                            "hud": "SENTENÇA: HOSPITAL ORDER (SECTION 37) | INTERNAÇÃO PSIQUIÁTRICA POR TEMPO INDETERMINADO",
                            "motion": "Zoom-In focado na decisão da juíza Patricia Lees",
                            "sfx": "Martelo do juiz batendo com força na madeira e silêncio absoluto",
                            "narration": "Considerado inapto mentalmente para um julgamento criminal comum, mas com laudos periciais atestando que ele expressava a intenção explícita de voltar ao crime cibernético assim que fosse solto, a juíza Patricia Lees sentenciou Arion Kurtaj a uma internação psiquiátrica por tempo indeterminado em hospital de segurança máxima. Uma pena equivalente à prisão perpétua, da qual ele só poderá sair se médicos atestarem que deixou de ser uma ameaça ao mundo."
                        }
                    ]
                },
                {
                    "num": "14",
                    "title": "A Resposta Triunfante",
                    "time": "10:55 — 11:50",
                    "cuts": [
                        {
                            "id": "c5_c",
                            "img": "producao/ep05/imagens/c5_c.jpg",
                            "time": "10:55 — 11:20 (25s)",
                            "title": "O Primeiro Trailer de GTA VI",
                            "tag": "O CONTRA-ATAQUE",
                            "hud": "GRAND THEFT AUTO VI · TRAILER 1 OFICIAL | DEZEMBRO DE 2023 · RECORDE MUNDIAL",
                            "motion": "Zoom-Out cinematográfico do pôster oficial de Jason e Lucia contra o pôr do sol de Vice City",
                            "sfx": "Trilha oitentista com sintetizadores enérgicos crescendo e aclamação",
                            "narration": "Muitos analistas de mercado previram que o vazamento devastaria a confiança e atrasaria o jogo por anos. Mas a Rockstar respondeu com a maior demonstração de força da história da publicidade moderna. Em dezembro de dois mil e vinte e três, o estúdio publicou o primeiro trailer oficial de GTA VI."
                        },
                        {
                            "id": "c5_d",
                            "img": "producao/ep05/imagens/c5_d.jpg",
                            "time": "11:20 — 11:50 (30s)",
                            "title": "Recorde Mundial do Guinness",
                            "tag": "IMPACTO GLOBAL",
                            "hud": "93 MILHÕES DE VIEWS EM 24 HORAS | O VÍDEO NÃO MUSICAL MAIS ASSISTIDO DO YOUTUBE",
                            "motion": "Contador de visualizações subindo vertiginosamente com gráfico de ações recuperadas",
                            "sfx": "Explosão sutil de aplausos e sino triunfante",
                            "narration": "Em vinte e quatro horas, o vídeo ultrapassou noventa e três milhões de visualizações, quebrou o recorde mundial do Guinness e restaurou o valor de mercado da Take-Two com juros e correção monetária. O jogo não havia morrido; ele havia se tornado ainda mais lendário."
                        }
                    ]
                },
                {
                    "num": "15",
                    "title": "A Lição do Códice Corporativo",
                    "time": "11:50 — 12:45",
                    "cuts": [
                        {
                            "id": "c5_e",
                            "img": "producao/ep05/imagens/c5_e.jpg",
                            "time": "11:50 — 12:15 (25s)",
                            "title": "A Fortaleza vs O Hardware de US$ 40",
                            "tag": "CONCLUSÃO",
                            "hud": "LIÇÃO DE INVESTIGAÇÃO CORPORATIVA | A FORTALEZA DE 2 BILHÕES VS O HARDWARE DE 40 DÓLARES",
                            "motion": "Split-Screen final: Sede imponente da Rockstar à esquerda vs. Amazon Fire Stick à direita",
                            "sfx": "Acorde grave e reflexivo de piano e vento sutil",
                            "narration": "A saga do hack do GTA VI gravou uma das lições mais brutais da era da informação: nenhuma corporação trilionária de Wall Street, nenhum sistema de segurança militar e nenhuma cifra com dezenas de zeros é capaz de anular a fragilidade de um simples clique humano."
                        },
                        {
                            "id": "c5_f",
                            "img": "producao/ep05/imagens/c5_f.jpg",
                            "time": "12:15 — 12:45 (30s)",
                            "title": "Capa Oficial de Conclusão & Chamada para Ação (CTA)",
                            "tag": "CÓDICE CORPORATIVO",
                            "hud": "CÓDICE CORPORATIVO | CURTA O VÍDEO & INSCREVA-SE · PRÓXIMO: EA VS TAKE-TWO",
                            "motion": "Fade-in solene do selo carmim e cantoneiras douradas com botões destacados de Like e Inscrição",
                            "sfx": "Carimbo oficial fechando o dossiê, clique sutil de sino e eco ambiente solene",
                            "narration": "O império dos irmãos Houser sobreviveu ao seu teste mais dramático, mas a memória de Bicester permanecerá para sempre como o dia em que o gigante de dois bilhões quase caiu por um controle remoto. Se este dossiê revelou os bastidores que você não conhecia, deixe o seu like e inscreva-se agora mesmo no Códice Corporativo. Ative o sino de notificações para não perder a nossa próxima grande investigação: a guerra hostil entre a Electronic Arts e a Take-Two pela dona do GTA. Deixe nos comentários a sua opinião e até o próximo dossiê."
                        }
                    ]
                }
            ]
        }
    ]
}

def generate_html_document():
    print("🎨 Gerando HTML A4 ultra-estruturado com todas as 28 imagens integradas...")
    
    acts_html = ""
    for act in EPISODE_DATA["acts"]:
        cover_path = BASE_DIR / act["cover"]
        cover_uri = cover_path.resolve().as_uri() if cover_path.exists() else act["cover"]
        
        scenes_html = ""
        for sc in act["scenes"]:
            cuts_html = ""
            for cut in sc["cuts"]:
                img_path = BASE_DIR / cut["img"]
                img_uri = img_path.resolve().as_uri() if img_path.exists() else cut["img"]
                
                cuts_html += f"""
                <div class="cut-card">
                  <div class="cut-image-box">
                    <img src="{img_uri}" alt="{cut['title']}">
                    <div class="cut-img-overlay">{cut['id'].upper()}</div>
                  </div>
                  <div class="cut-content">
                    <div class="cut-header">
                      <div class="cut-tag">{cut['tag']}</div>
                      <div class="cut-time-tag">⏱️ {cut['time']}</div>
                    </div>
                    <div class="cut-title-text">{cut['title']}</div>
                    <div class="cut-narration">"{cut['narration']}"</div>
                    <div class="cut-footer">
                      <div class="cut-footer-pill"><strong>HUD:</strong> {cut['hud']}</div>
                      <div class="cut-footer-pill"><strong>Ken Burns:</strong> {cut['motion']}</div>
                      <div class="cut-footer-pill"><strong>SFX:</strong> 🎧 {cut['sfx']}</div>
                    </div>
                  </div>
                </div>
                """
                
            scenes_html += f"""
            <div class="scene-block">
              <div class="scene-header">
                <div class="scene-title-left">
                  <span class="scene-num-badge">CENA {sc['num']}</span>
                  <span class="scene-name">{sc['title']}</span>
                </div>
                <div class="scene-tc-badge">{sc['time']}</div>
              </div>
              <div class="cuts-showcase-container">
                {cuts_html}
              </div>
            </div>
            """
            
        acts_html += f"""
        <div class="act-separator">
          <div class="act-cover-wrap">
            <img src="{cover_uri}" alt="Capa Oficial do Ato {act['num']}">
            <div class="act-cover-overlay">
              <div class="act-header-title">ATO {act['num']}: {act['title']}</div>
              <div class="act-header-meta">{act['period']} · {act['time']}</div>
            </div>
          </div>
          <div class="act-desc-box">
            {act['desc']}
          </div>
        </div>
        <div class="act-scenes-container">
          {scenes_html}
        </div>
        """

    hero_path = BASE_DIR / EPISODE_DATA["hero_image"]
    hero_uri = hero_path.resolve().as_uri() if hero_path.exists() else EPISODE_DATA["hero_image"]

    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>{EPISODE_DATA['title']} · Roteiro Visual Completo</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800;900&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;700&display=swap');

    :root {{
      --bg-dark: #07090E;
      --card-bg: #0E131F;
      --card-border: #1E2638;
      --carmine-primary: #DC2626;
      --carmine-light: #FCA5A5;
      --gold-primary: #D4AF37;
      --gold-light: #F3E5AB;
      --text-primary: #F8FAFC;
      --text-secondary: #94A3B8;
      --text-muted: #64748B;
      --border-subtle: #21262D;
      --font-display: 'Cinzel', Georgia, serif;
      --font-body: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      --font-mono: 'JetBrains Mono', Consolas, monospace;
    }}

    * {{ box-sizing: border-box; margin: 0; padding: 0; }}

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
      padding-top: 10px;
    }}

    .brand-badge {{
      display: inline-block;
      font-family: var(--font-mono);
      font-size: 8pt;
      font-weight: 700;
      color: var(--gold-primary);
      background: rgba(212, 175, 55, 0.12);
      border: 1px solid var(--gold-primary);
      padding: 4px 12px;
      border-radius: 4px;
      letter-spacing: 2px;
      text-transform: uppercase;
      margin-bottom: 12px;
    }}

    .cover-title {{
      font-family: var(--font-display);
      font-size: 26pt;
      font-weight: 900;
      color: #FFF;
      letter-spacing: 0.5px;
      line-height: 1.15;
      margin-bottom: 8px;
    }}

    .cover-title .gold {{
      color: var(--gold-primary);
    }}

    .cover-subtitle {{
      font-size: 11pt;
      color: var(--carmine-light);
      font-weight: 500;
      letter-spacing: 0.5px;
      max-width: 85%;
      margin: 0 auto;
    }}

    .cover-hero-image-wrap {{
      width: 100%;
      height: 380px;
      margin: 15px 0;
      border: 2px solid var(--gold-primary);
      border-radius: 8px;
      overflow: hidden;
      background: #000;
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.6);
    }}

    .cover-hero-image-wrap img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      display: block;
    }}

    .cover-stats-grid {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 12px;
      margin-bottom: 10px;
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
        <h1 class="cover-title">Grand Theft Auto VI: <span class="gold">O Hack do Século</span></h1>
        <p class="cover-subtitle">{EPISODE_DATA['subtitle']}</p>
      </div>

      <div class="cover-hero-image-wrap">
        <img src="{hero_uri}" alt="Capa Oficial">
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

    <!-- ATOS E CENAS -->
    {acts_html}
  </div>
</body>
</html>
"""
    with open(HTML_OUT, "w", encoding="utf-8") as f:
        f.write(html)
    # Também salvar cópia no showcase
    with open(SHOWCASE_HTML, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"✓ HTML A4 gerado: {HTML_OUT}")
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
        print("❌ Google Chrome não encontrado.")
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
