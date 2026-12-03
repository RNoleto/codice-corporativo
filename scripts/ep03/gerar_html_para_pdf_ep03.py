"""
Gerador de HTML Completo para PDF · Episódio 03: A Queda da Theranos
Cria o documento HTML estruturado e formatado em A4 retrato com todas as imagens,
timestamps precisos, notas de movimento Ken Burns, sound design, HUDs e locução integral.
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep03"
HTML_OUT = BASE_DIR / "roteiro_visual_ep03_para_pdf.html"

# Dados estruturados de todos os atos, cenas e cortes
EPISODE_DATA = {
    "title": "A Queda da Theranos",
    "subtitle": "A Farsa de 9 Bilhões de Elizabeth Holmes no Vale do Silício",
    "meta_badge": "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA · EPISÓDIO 03",
    "hero_image": "producao/ep03/thumbnail_oficial.jpg",
    "conclusion_image": "producao/ep03/capa_conclusao_cta.jpg",
    "stats": {
        "duration": "14m 15s",
        "acts": 5,
        "cuts": 39,
        "pacing": "8 a 15s"
    },
    "acts": [
        {
            "num": 1,
            "title": "A Gota de Sangue de 9 Bilhões",
            "period": "ANO: 2014",
            "time": "00:00 — 02:45",
            "cover": "producao/ep03/capas/capa_ato1.jpg",
            "desc": "O ritual hipnótico no palco, a promessa da microcápsula e a fortaleza lacrada em Palo Alto.",
            "scenes": [
                {
                    "num": "01",
                    "title": "O Olhar Que Hipnotizou o Mundo",
                    "time": "00:00 — 01:25",
                    "cuts": [
                        {
                            "id": "c1_a",
                            "img": "producao/ep03/imagens/c1_a.jpg",
                            "time": "00:00 — 00:14 (14s)",
                            "title": "O Retrato Imóvel de Elizabeth Holmes",
                            "tag": "RETRATO CINEMATOGRÁFICO",
                            "hud": "ELIZABETH HOLMES · FUNDADORA & CEO DA THERANOS",
                            "motion": "Ken Burns: Zoom-In lento e contínuo nos olhos azuis (1.00x → 1.08x)",
                            "sfx": "Pulsação eletrônica profunda, ruído estático de microfone e silêncio tenso",
                            "narration": "No Vale do Silício, há uma regra não escrita que rege todos os unicórnios de tecnologia: finja que funciona até que funcione de verdade. Mas e se a promessa não for um aplicativo de entrega ou uma rede social? E se a promessa for a linha tênue entre a vida e a morte de milhões de seres humanos?"
                        },
                        {
                            "id": "c1_b",
                            "img": "producao/ep03/imagens/c1_b.jpg",
                            "time": "00:14 — 00:28 (14s)",
                            "title": "A Apresentação do Nanotainer",
                            "tag": "CLOSE MACRO 4K",
                            "hud": "NANOTAINER · MICRO-AMOSTRA CAPILAR DE 1,2 CM",
                            "motion": "Pan descendente lento focando na gota de sangue suspensa",
                            "sfx": "Eco de batimento cardíaco com reverb metálico",
                            "narration": "Em 2014, diante dos homens mais ricos, influentes e poderosos dos Estados Unidos, uma jovem de trinta anos com roupas pretas austeras e uma voz estranhamente profunda ergueu uma cápsula plástica de um centímetro e proclamou o fim da agulha tradicional."
                        },
                        {
                            "id": "c1_c",
                            "img": "producao/ep03/imagens/c1_c.jpg",
                            "time": "00:28 — 00:42 (14s)",
                            "title": "A Promessa dos 200 Exames Clínicos",
                            "tag": "INFOGRÁFICO TÁTICO",
                            "hud": "PAINEL DIAGNÓSTICO INTEGRADO · 200+ TESTES SIMULTÂNEOS",
                            "motion": "Zoom-Out sutil (1.06x → 1.00x) revelando a escala da promessa",
                            "sfx": "Bipes rápidos de equipamentos de UTI e sintetizador em crescendo",
                            "narration": "Com uma única gota de sangue da ponta do dedo, dizia ela, sua máquina secreta realizava centenas de diagnósticos em minutos. Do colesterol ao câncer mais agressivo."
                        },
                        {
                            "id": "c1_d",
                            "img": "producao/ep03/imagens/c1_d.jpg",
                            "time": "00:42 — 00:58 (16s)",
                            "title": "A Valuation Astronômica de 9 Bilhões",
                            "tag": "DADOS DE MERCADO",
                            "hud": "VALUATION PICO (2014) · US$ 9.000.000.000",
                            "motion": "Pan horizontal da esquerda para a direita sobre o gráfico financeiro",
                            "sfx": "Som de sino de bolsa de valores seguido por acorde sombrio de piano",
                            "narration": "A empresa chamava-se Theranos. Valia nove bilhões de dólares. E guardava o segredo mais sujo da história do capitalismo moderno."
                        }
                    ]
                },
                {
                    "num": "02",
                    "title": "A Fortaleza do Medo em Palo Alto",
                    "time": "01:25 — 02:45",
                    "cuts": [
                        {
                            "id": "c1_e",
                            "img": "producao/ep03/imagens/c1_e.jpg",
                            "time": "01:25 — 01:38 (13s)",
                            "title": "A Fachada Corporativa Blindada",
                            "tag": "ARQUITETURA CORPORATIVA",
                            "hud": "SEDE THERANOS · PAGE MILL ROAD, PALO ALTO (VALE DO SILÍCIO)",
                            "motion": "Tilt ascendente lento partindo da portaria vigiada até o topo espelhado",
                            "sfx": "Vento frio de ambiente urbano e passos pesados com coturnos",
                            "narration": "Para o público externo e para as capas da Forbes e da Fortune, Elizabeth Holmes era a encarnação feminina de Steve Jobs. Uma visionária altruísta que iria salvar a humanidade da tirania dos laboratórios tradicionais."
                        },
                        {
                            "id": "c1_f",
                            "img": "producao/ep03/imagens/c1_f.jpg",
                            "time": "01:38 — 01:52 (14s)",
                            "title": "Biometria e Isolamento de Setores",
                            "tag": "SEGURANÇA & PARANOIA",
                            "hud": "PROTOCOLO DE SEGURANÇA MÁXIMA · ACESSO ULTRA-RESTRITO",
                            "motion": "Zoom-In agressivo em leitor biométrico e porta com vidro fosco",
                            "sfx": "Som mecânico de tranca eletrônica e bipe de alerta vermelho",
                            "narration": "Mas dentro da sede de Palo Alto, o ar era denso de paranóia. Ninguém podia falar com ninguém. Os engenheiros de software não sabiam o que os químicos faziam. Os químicos eram proibidos de ver o interior da máquina."
                        },
                        {
                            "id": "c1_g",
                            "img": "producao/ep03/imagens/c1_g.jpg",
                            "time": "01:52 — 02:08 (16s)",
                            "title": "A Caixa Preta Lacrada do Edison",
                            "tag": "EVIDÊNCIA INVESTIGATIVA",
                            "hud": "DISPOSITIVO PROPRIETÁRIO 'EDISON' · ACESSO NEGADO",
                            "motion": "Pan circular lento revelando o gabinete preto sem qualquer parafuso visível",
                            "sfx": "Zumbido de ventilador de computador industrial desacelerando",
                            "narration": "Quem ousasse fazer perguntas técnicas recebia visitas imediatas de seguranças armados e ameaças de processos judiciais impiedosos. Porque, atrás de portas de aço com fechaduras criptografadas, havia um segredo que não podia vazar sob nenhuma hipótese: a máquina milagrosa não passava de uma farsa grotesca."
                        }
                    ]
                }
            ]
        },
        {
            "num": 2,
            "title": "A Menina de Ouro do Vale do Silício & O Culto de Jobs",
            "period": "PERÍODO: 2003 — 2013",
            "time": "02:45 — 05:30",
            "cover": "producao/ep03/capas/capa_ato2.jpg",
            "desc": "A desistência de Stanford, a estética de gola alta e a sedução dos titãs da Guerra Fria.",
            "scenes": [
                {
                    "num": "01",
                    "title": "A Queda de Stanford & A Imitação de Cupertino",
                    "time": "02:45 — 04:10",
                    "cuts": [
                        {
                            "id": "c2_a",
                            "img": "producao/ep03/imagens/c2_a.jpg",
                            "time": "02:45 — 02:58 (13s)",
                            "title": "Stanford University e a Desistência Precoce",
                            "tag": "ARQUIVO HISTÓRICO",
                            "hud": "STANFORD UNIVERSITY (2003) · DEPARTAMENTO DE ENGENHARIA QUÍMICA",
                            "motion": "Pan suave pelos arcos históricos do campus universitário",
                            "sfx": "Passos em corredor acadêmico e som de folhas de papel sendo assinadas",
                            "narration": "A mitologia de Elizabeth Holmes começou aos dezenove anos, quando abandonou o segundo ano de Engenharia Química na prestigiosa Universidade de Stanford."
                        },
                        {
                            "id": "c2_b",
                            "img": "producao/ep03/imagens/c2_b.jpg",
                            "time": "02:58 — 03:12 (14s)",
                            "title": "O Alerta da Professora Phyllis Gardner",
                            "tag": "RIGOR CIENTÍFICO",
                            "hud": "DRA. PHYLLIS GARDNER · PROFESSORA DE MEDICINA EM STANFORD",
                            "motion": "Zoom-In lento na expressão cética da médica cientista",
                            "sfx": "Batida grave de tímpano marcando o prenúncio do erro",
                            "narration": "Sua professora e mentora, a Dra. Phyllis Gardner, foi a primeira a alertá-la com rigor científico: a ideia de colocar centenas de reagentes em uma gota de sangue retirado do dedo era fisiologicamente impossível. Ao apertar o dedo para tirar a gota, as células se rompem e o líquido intersticial contamina a amostra."
                        },
                        {
                            "id": "c2_c",
                            "img": "producao/ep03/imagens/c2_c.jpg",
                            "time": "03:12 — 03:26 (14s)",
                            "title": "O Clone de Steve Jobs",
                            "tag": "PARALELISMO DE IDENTIDADE",
                            "hud": "ESTÉTICA DE MARCA · GOLA ALTA PRETA ISSEY MIYAKE",
                            "motion": "Corte de split-screen sugerido comparando a silhueta de Jobs e Holmes",
                            "sfx": "Acorde melancólico de violoncelo solo",
                            "narration": "Holmes não deu ouvidos à ciência. Ela não queria ser uma acadêmica; ela queria ser um ícone cultural. Adotou o uniforme de Steve Jobs: gola alta preta da grife Issey Miyake todos os dias do ano. Contratou ex-designers da Apple para desenhar os equipamentos."
                        },
                        {
                            "id": "c2_d",
                            "img": "producao/ep03/imagens/c2_d.jpg",
                            "time": "03:26 — 03:40 (14s)",
                            "title": "A Farsa da Voz Barítono",
                            "tag": "CONSTRUÇÃO PSICOLÓGICA",
                            "hud": "ALTERAÇÃO VOCAL CONSCIENTE · PROJEÇÃO DE AUTORIDADE",
                            "motion": "Zoom-In fechado na boca e microfone de mesa",
                            "sfx": "Modulador de frequência com tom grave ressoando",
                            "narration": "E, mais bizarro de tudo: treinou exaustivamente para rebaixar o tom da sua voz natural em várias oitavas, projetando um barítono grave e autoritário que intimidava homens com o dobro da sua idade."
                        }
                    ]
                },
                {
                    "num": "02",
                    "title": "O Conselho da Guerra Fria & O Dinheiro Cego",
                    "time": "04:10 — 05:30",
                    "cuts": [
                        {
                            "id": "c2_e",
                            "img": "producao/ep03/imagens/c2_e.jpg",
                            "time": "04:10 — 04:24 (14s)",
                            "title": "Os Patriarcas de Washington no Conselho",
                            "tag": "CONSELHO DE ESTADO",
                            "hud": "GEORGE SHULTZ & HENRY KISSINGER · EX-SECRETÁRIOS DE ESTADO DOS EUA",
                            "motion": "Pan lateral exibindo os medalhões da política internacional",
                            "sfx": "Murmúrios respeitosos e tilintar de copos de cristal em sala nobre",
                            "narration": "Para blindar a empresa de qualquer escrutínio médico real, Elizabeth fez uma jogada de mestre digna dos maiores golpistas da história: ela não montou um conselho de cientistas ou médicos. Ela montou um conselho de homens de estado idosos e fascinados por sua juventude."
                        },
                        {
                            "id": "c2_f",
                            "img": "producao/ep03/imagens/c2_f.jpg",
                            "time": "04:24 — 04:38 (14s)",
                            "title": "A Validação Militar do General Mattis",
                            "tag": "INFLUÊNCIA PENTÁGONO",
                            "hud": "GENERAL JAMES MATTIS · COMANDO CENTRAL DAS FORÇAS ARMADAS",
                            "motion": "Zoom-In sutil no uniforme com condecorações militares",
                            "sfx": "Marcha militar abafada e som de helicóptero distante",
                            "narration": "George Shultz e Henry Kissinger, arquitetos da diplomacia americana da Guerra Fria; o General James Mattis, futuro Secretário de Defesa; senadores, almirantes e ex-diretores do CDC. Homens veneráveis que nada entendiam de bioquímica, mas estavam encantados com a jovem heroína."
                        },
                        {
                            "id": "c2_g",
                            "img": "producao/ep03/imagens/c2_g.jpg",
                            "time": "04:38 — 04:52 (14s)",
                            "title": "O Investimento de Rupert Murdoch",
                            "tag": "CAPITAL BILIONÁRIO",
                            "hud": "RUPERT MURDOCH · APORTE INDIVIDUAL DE US$ 125 MILHÕES",
                            "motion": "Pan descendente sobre caneta tinteiro assinando contrato de ações",
                            "sfx": "Assinatura em papel e carimbo seco de cartório",
                            "narration": "Fascinados, esses patriarcas abriram os cofres da elite global: Rupert Murdoch injetou 125 milhões de dólares do próprio bolso. A família dona do Walmart colocou centenas de milhões."
                        },
                        {
                            "id": "c2_h",
                            "img": "producao/ep03/imagens/c2_h.jpg",
                            "time": "04:52 — 05:08 (16s)",
                            "title": "A Apoteose na Capa da Forbes",
                            "tag": "CONSAGRAÇÃO DA MÍDIA",
                            "hud": "CAPA DA FORBES (2014) · 'A MAIS JOVEM BILIONÁRIA DO MUNDO'",
                            "motion": "Zoom-Out dramático revelando a revista em bancas do mundo todo",
                            "sfx": "Flash de dezenas de câmeras fotográficas e aplausos em auditório",
                            "narration": "A Theranos não precisava provar que a máquina funcionava; a palavra de Elizabeth e de seus generais era suficiente para a imprensa mundial considerá-la a salvadora da medicina moderna."
                        }
                    ]
                }
            ]
        },
        {
            "num": 3,
            "title": "O Monstro no Subsolo: A Falha Oculta do 'Edison'",
            "period": "PERÍODO: 2013 — 2014",
            "time": "05:30 — 08:30",
            "cover": "producao/ep03/capas/capa_ato3.jpg",
            "desc": "A falha dos protótipos, a farsa das máquinas Siemens e os testes perigosos no Walgreens.",
            "scenes": [
                {
                    "num": "01",
                    "title": "O Caos Mecânico Dentro da Caixa",
                    "time": "05:30 — 06:45",
                    "cuts": [
                        {
                            "id": "c3_a",
                            "img": "producao/ep03/imagens/c3_a.jpg",
                            "time": "05:30 — 05:44 (14s)",
                            "title": "A Dissecação do Edison",
                            "tag": "DESMONTAGEM TÉCNICA",
                            "hud": "GABINETE INTERNO DO 'EDISON' · COMPONENTES DE IMPRESSORA 3D",
                            "motion": "Pan horizontal mostrando fios desencapados e circuitos improvisados",
                            "sfx": "Ruído de engrenagem travando e motor de passo engasgando",
                            "narration": "O equipamento proprietário da Theranos, batizado em homenagem a Thomas Edison, era uma aberração da engenharia. Uma caixa retangular preta com um braço robótico adaptado de impressoras de computador baratas."
                        },
                        {
                            "id": "c3_b",
                            "img": "producao/ep03/imagens/c3_b.jpg",
                            "time": "05:44 — 05:58 (14s)",
                            "title": "Superaquecimento e Centrifugas Rompidas",
                            "tag": "COLAPSO QUÍMICO",
                            "hud": "FALHA TÉRMICA CRÍTICA · DESNATURAÇÃO DE PROTEÍNAS",
                            "motion": "Zoom-In em tubo plástico quebrado com líquido vermelho espalhado",
                            "sfx": "Som de vidro estilhaçando em microcentrífuga e alarme intermitente",
                            "narration": "Quando a máquina tentava puxar a minúscula gota de sangue do Nanotainer, a temperatura interna subia de forma descontrolada, desnaturando as proteínas das enzimas. As centrífugas internas quebravam e espirravam sangue contaminado pelas paredes do equipamento."
                        },
                        {
                            "id": "c3_c",
                            "img": "producao/ep03/imagens/c3_c.jpg",
                            "time": "05:58 — 06:14 (16s)",
                            "title": "Sunny Balwani: O Executor do Terror",
                            "tag": "DIRETORIA OPERACIONAL",
                            "hud": "RAMESH 'SUNNY' BALWANI · PRESIDENTE & COO DA THERANOS",
                            "motion": "Zoom-In lento no rosto austero de Balwani em frente aos monitores",
                            "sfx": "Batida sombria e eco metálico de passos em piso de epóxi",
                            "narration": "A máquina era incapaz de processar até mesmo exames básicos de glicose com o mínimo de precisão. A solução encontrada por Elizabeth Holmes e por seu sócio e namorado secreto, Sunny Balwani, não foi admitir o erro. A solução foi cruzar a linha definitiva do crime."
                        }
                    ]
                },
                {
                    "num": "02",
                    "title": "A Fraude das Máquinas Siemens no Subsolo",
                    "time": "06:45 — 08:30",
                    "cuts": [
                        {
                            "id": "c3_d",
                            "img": "producao/ep03/imagens/c3_d.jpg",
                            "time": "06:45 — 06:58 (13s)",
                            "title": "O Laboratório Clandestino",
                            "tag": "EVIDÊNCIA DE FRAUDE",
                            "hud": "SUBSOLO PRIVADO · ANALISADORES INDUSTRIAIS SIEMENS ADVIA 1800",
                            "motion": "Pan revelando dezenas de equipamentos alemães comprados em segredo",
                            "sfx": "Zumbido contínuo de compressores hospitalares e esteiras",
                            "narration": "No subsolo trancado da sede de Palo Alto, longe dos olhos dos auditores federais e investidores, a Theranos comprou dezenas de máquinas comerciais tradicionais fabricadas pela alemã Siemens."
                        },
                        {
                            "id": "c3_e",
                            "img": "producao/ep03/imagens/c3_e.jpg",
                            "time": "06:58 — 07:12 (14s)",
                            "title": "A Diluição Criminosa do Sangue",
                            "tag": "ADULTERAÇÃO LABORATORIAL",
                            "hud": "PROCESSO DE DILUIÇÃO ARBITRÁRIA · VIOLAÇÃO NORMA CLIA",
                            "motion": "Close macro em pipeta injetando soro fisiológico em microtubo",
                            "sfx": "Som de gotejamento de líquido e chiado eletrônico distorcido",
                            "narration": "Como a quantidade de sangue do Nanotainer não era suficiente para abastecer as máquinas da Siemens, os técnicos eram obrigados a diluir o sangue dos pacientes com soro fisiológico em proporções arbitrárias, destruindo qualquer calibração química."
                        },
                        {
                            "id": "c3_f",
                            "img": "producao/ep03/imagens/c3_f.jpg",
                            "time": "07:12 — 07:26 (14s)",
                            "title": "A Simulação para os Investidores",
                            "tag": "TEATRO CORPORATIVO",
                            "hud": "INTERFACE DE DEMONSTRAÇÃO · BARRA DE PROGRESSO SIMULADA",
                            "motion": "Zoom-In na tela touchscreen com animação falsa de análise",
                            "sfx": "Bipe agudo de confirmação falsa na tela",
                            "narration": "Pior: quando demonstrações ao vivo eram feitas para investidores no piso superior, a máquina Edison apenas simulava uma barra de carregamento na tela. Assim que o investidor saía para almoçar, o sangue era discretamente retirado por trás da parede e levado pelas escadas de serviço para o subsolo."
                        },
                        {
                            "id": "c3_g",
                            "img": "producao/ep03/imagens/c3_g.jpg",
                            "time": "07:26 — 07:40 (14s)",
                            "title": "Os Centros de Coleta no Walgreens",
                            "tag": "EXPANSÃO AO PÚBLICO",
                            "hud": "THERANOS WELLNESS CENTERS · 40+ UNIDADES NO ARIZONA",
                            "motion": "Pan pela entrada de uma farmácia movimentada com placas luminosas",
                            "sfx": "Portas automáticas abrindo e som ambiente de caixa registradora",
                            "narration": "Mas no final de 2013, o crime ganhou proporções humanas aterrorizantes. A Theranos fechou uma parceria gigantesca com o Walgreens, abrindo mais de quarenta centros de coleta públicos no Arizona. Pacientes reais estavam confiando suas vidas à farsa."
                        },
                        {
                            "id": "c3_h",
                            "img": "producao/ep03/imagens/c3_h.jpg",
                            "time": "07:40 — 07:58 (18s)",
                            "title": "Os Laudos Médicos Perigosamente Errados",
                            "tag": "RISCO A VIDAS HUMANAS",
                            "hud": "FALSOS RESULTADOS DE HIV, CÂNCER E POTÁSSIO CARDÍACO",
                            "motion": "Zoom-In trêmulo em formulário médico com carimbo 'URGENTE'",
                            "sfx": "Sintetizador tenso com frequências dissonantes e silêncio cortante",
                            "narration": "Mulheres grávidas receberam resultados dizendo que estavam sofrendo abortos quando seus fetos estavam saudáveis. Pacientes cardíacos receberam laudos de potássio normais quando estavam à beira de infartos fatais. Pessoas foram diagnosticadas erroneamente com câncer e até HIV. O castelo de vidro estava prestes a explodir."
                        }
                    ]
                }
            ]
        },
        {
            "num": 4,
            "title": "A Conspiração dos Justos: Os Delatores & Wall Street Journal",
            "period": "PERÍODO: 2014 — 2015",
            "time": "08:30 — 11:30",
            "cover": "producao/ep03/capas/capa_ato4.jpg",
            "desc": "Tyler Shultz arriscando a herança familiar, a fuga de Erika e a matéria histórica de Carreyrou.",
            "scenes": [
                {
                    "num": "01",
                    "title": "A Batalha Moral de Tyler Shultz",
                    "time": "08:30 — 09:50",
                    "cuts": [
                        {
                            "id": "c4_a",
                            "img": "producao/ep03/imagens/c4_a.jpg",
                            "time": "08:30 — 08:44 (14s)",
                            "title": "O Delator de 22 Anos",
                            "tag": "CORAGEM INDIVIDUAL",
                            "hud": "TYLER SHULTZ · BIÓLOGO MOLECULAR & NETO DE GEORGE SHULTZ",
                            "motion": "Zoom-In lento no rosto determinado do jovem cientista",
                            "sfx": "Teclas de computador sendo digitadas com urgência",
                            "narration": "O primeiro golpe fatal contra a Theranos não veio de um órgão regulador, mas de um recém-formado de vinte e dois anos: Tyler Shultz. Neto de George Shultz, o conselheiro mais leal de Elizabeth."
                        },
                        {
                            "id": "c4_b",
                            "img": "producao/ep03/imagens/c4_b.jpg",
                            "time": "08:44 — 08:58 (14s)",
                            "title": "Erika Cheung e a Resistência Científica",
                            "tag": "DENÚNCIA ÉTICA",
                            "hud": "ERIKA CHEUNG · PESQUISADORA ASSOCIADA DA THERANOS",
                            "motion": "Pan revelando pastas confidenciais sendo copiadas para um pendrive",
                            "sfx": "Porta de escritório fechando suavemente no escuro",
                            "narration": "Ao começar a trabalhar no laboratório, Tyler e a pesquisadora Erika Cheung perceberam que os testes de controle de qualidade falhavam diariamente e eram apagados do sistema para fraudar inspeções da agência de saúde."
                        },
                        {
                            "id": "c4_c",
                            "img": "producao/ep03/imagens/c4_c.jpg",
                            "time": "08:58 — 09:14 (16s)",
                            "title": "A Ruptura Familiar na Dinastia Shultz",
                            "tag": "TRAGÉDIA FAMILIAR",
                            "hud": "CONFRONTO FAMILIAR · O AVÔ DA GUERRA FRIA VS. O NETO DE SANGUE",
                            "motion": "Split-screen dramático contrastando o velho diplomata e o neto",
                            "sfx": "Voz grave ao telefone desligando bruscamente e silêncio gelado",
                            "narration": "Ao tentar abrir os olhos do próprio avô, a tragédia familiar atingiu o ápice: George Shultz escolheu acreditar na narrativa hipnótica de Elizabeth Holmes em vez do próprio neto de sangue, ameaçando deserdar o jovem."
                        }
                    ]
                },
                {
                    "num": "02",
                    "title": "A Investigação de John Carreyrou & O Cerco Boies",
                    "time": "09:50 — 11:30",
                    "cuts": [
                        {
                            "id": "c4_d",
                            "img": "producao/ep03/imagens/c4_d.jpg",
                            "time": "09:50 — 10:04 (14s)",
                            "title": "O Cerco dos Advogados Boies Schiller",
                            "tag": "INTIMIDAÇÃO JUDICIAL",
                            "hud": "DAVID BOIES · ADVOGADO PRINCIPAL & MEMBRO DO CONSELHO",
                            "motion": "Zoom-In em carro preto parado na esquina observando uma residência",
                            "sfx": "Som de motor V8 em marcha lenta e clique de lente teleobjetiva",
                            "narration": "O pânico tomou conta da cúpula da Theranos. Elizabeth contratou David Boies, o advogado mais feroz de Wall Street. Boies despachou detetives particulares para seguir Tyler Shultz e Erika Cheung dia e noite."
                        },
                        {
                            "id": "c4_e",
                            "img": "producao/ep03/imagens/c4_e.jpg",
                            "time": "10:04 — 10:18 (14s)",
                            "title": "John Carreyrou no Wall Street Journal",
                            "tag": "JORNALISMO INVESTIGATIVO",
                            "hud": "JOHN CARREYROU · REPÓRTER ESPECIAL DO THE WALL STREET JOURNAL",
                            "motion": "Pan pela redação de Nova York com documentos checados à mão",
                            "sfx": "Impressora laser imprimindo laudos e telefone tocando insistentemente",
                            "narration": "Mas os delatores haviam encontrado um aliado intransponível: o repórter investigativo John Carreyrou. Com rigor cirúrgico, Carreyrou cruzou depoimentos secretos, laudos adulterados e recusas de especialistas."
                        },
                        {
                            "id": "c4_f",
                            "img": "producao/ep03/imagens/c4_f.jpg",
                            "time": "10:18 — 10:32 (14s)",
                            "title": "O Pedido de Censura a Rupert Murdoch",
                            "tag": "BASTIDORES DO PODER",
                            "hud": "REUNIÃO CONFIDENCIAL · HOLMES IMPLORA O VETO EDITORIAL",
                            "motion": "Zoom-In lento na porta fechada de sala executiva de Manhattan",
                            "sfx": "Respiração ofegante e silêncio pesado de decisão ética",
                            "narration": "Elizabeth chegou a se reunir pessoalmente com Rupert Murdoch — dono do jornal e investidor de 125 milhões na Theranos — implorando para que ele censurasse a matéria. Murdoch respondeu com frieza que confiava nos seus editores."
                        },
                        {
                            "id": "c4_g",
                            "img": "producao/ep03/imagens/c4_g.jpg",
                            "time": "10:32 — 10:48 (16s)",
                            "title": "A Manchete de 15 de Outubro de 2015",
                            "tag": "A DETONAÇÃO PÚBLICA",
                            "hud": "THE WALL STREET JOURNAL · 15 DE OUTUBRO DE 2015",
                            "motion": "A primeira página do jornal batendo na tela com impacto tático",
                            "sfx": "Batida monumental de tambor de guerra e sirenes em cadeia",
                            "narration": "No dia 15 de outubro de 2015, a manchete de John Carreyrou caiu sobre o Vale do Silício como uma ogiva nuclear: 'A Prized Startup's Struggles: Theranos Relies on Lab Gear Made by Others'. A máscara caía diante de todo o planeta."
                        },
                        {
                            "id": "c4_h",
                            "img": "producao/ep03/imagens/c4_h.jpg",
                            "time": "10:48 — 11:06 (18s)",
                            "title": "A Batida Federal da FDA e Revogação",
                            "tag": "INTERVENÇÃO ESTATAL",
                            "hud": "FDA & CMS INSPECTION · INTERDIÇÃO IMEDIATA DOS LABORATÓRIOS",
                            "motion": "Pan em viaturas federais e fitas de isolamento nas portas da Theranos",
                            "sfx": "Sirene policial e som de carimbo oficial batendo: 'REVOKED'",
                            "narration": "Inspetores federais da FDA e do CMS invadiram as instalações. A máquina Edison foi declarada um risco biológico. Todos os testes foram anulados. A licença médica foi sumariamente revogada. O império de nove bilhões evaporava no ar."
                        }
                    ]
                }
            ]
        },
        {
            "num": 5,
            "title": "A Sentença Federal, A Ruína & O Caso nas Telas",
            "period": "PERÍODO: 2018 — PRESENTE",
            "time": "11:30 — 14:15",
            "cover": "producao/ep03/capas/capa_ato5.jpg",
            "desc": "O julgamento criminal, as penas de prisão e as obras-primas do cinema e streaming.",
            "scenes": [
                {
                    "num": "01",
                    "title": "O Veredito do Tribunal de San Jose",
                    "time": "11:30 — 12:45",
                    "cuts": [
                        {
                            "id": "c5_a",
                            "img": "producao/ep03/imagens/c5_a.jpg",
                            "time": "11:30 — 11:44 (14s)",
                            "title": "A Dissolução Total da Theranos",
                            "tag": "FALÊNCIA OFICIAL",
                            "hud": "LIQUIDAÇÃO JUDICIAL (2018) · PATRIMÔNIO ZERADO",
                            "motion": "Zoom-Out de caixas de escritório sendo carregadas em caminhões",
                            "sfx": "Eco de passos em saguão vazio e portas de vidro trancadas com cadeado",
                            "narration": "Em 2018, a Theranos encerrou formalmente suas operações. Centenas de funcionários foram demitidos e investidores amargaram o prejuízo histórico de quase um bilhão de dólares."
                        },
                        {
                            "id": "c5_b",
                            "img": "producao/ep03/imagens/c5_b.jpg",
                            "time": "11:44 — 11:58 (14s)",
                            "title": "O Banco dos Réus em San Jose",
                            "tag": "JULGAMENTO FEDERAL",
                            "hud": "TRIBUNAL DO DISTRITO NORTE DA CALIFÓRNIA · JUIZ EDWARD DAVILA",
                            "motion": "Pan solene pela bancada do júri federal",
                            "sfx": "Batida do martelo do juiz com reverb solene",
                            "narration": "Em 2021, Elizabeth Holmes sentou-se no banco dos réus em San Jose. Sem a gola alta preta, vestindo ternos sóbrios, tentou alegar que fora manipulada pelo sócio Sunny Balwani. O júri não comprou a encenação."
                        },
                        {
                            "id": "c5_c",
                            "img": "producao/ep03/imagens/c5_c.jpg",
                            "time": "11:58 — 12:12 (14s)",
                            "title": "A Condenação por Quatro Crimes Graves",
                            "tag": "CULPABILIDADE CONFIRMADA",
                            "hud": "VEREDITO: CULPADA DE FRAUDE ELETRÔNICA & CONSPIRAÇÃO",
                            "motion": "Zoom-In no documento da sentença assinado pelo magistrado",
                            "sfx": "Acorde sombrio e solene de cordas orquestrais",
                            "narration": "Ela foi considerada culpada de quatro acusações graves de fraude eletrônica e conspiração contra investidores."
                        },
                        {
                            "id": "c5_d",
                            "img": "producao/ep03/imagens/c5_d.jpg",
                            "time": "12:12 — 12:26 (14s)",
                            "title": "A Penitenciária Federal de Bryan",
                            "tag": "CUMPRIMENTO DE PENA",
                            "hud": "FPC BRYAN, TEXAS · PENA: 11 ANOS E 3 MESES DE PRISÃO",
                            "motion": "Pan pelos alambrados e guarita da prisão federal no Texas",
                            "sfx": "Portão de ferro fechando com baque surdo",
                            "narration": "A sentença: onze anos e três meses de prisão em regime fechado na Penitenciária Federal de Bryan, no Texas. A mulher que sonhou em ser a nova Steve Jobs trocou os palcos iluminados pelo uniforme prisional cáqui."
                        },
                        {
                            "id": "c5_e",
                            "img": "producao/ep03/imagens/c5_e.jpg",
                            "time": "12:26 — 12:40 (14s)",
                            "title": "O Destino de Sunny Balwani",
                            "tag": "CONDENAÇÃO DO SÓCIO",
                            "hud": "RAMESH BALWANI · PENA: 12 ANOS E 11 MESES DE PRISÃO",
                            "motion": "Zoom-In em fotografia policial de Balwani",
                            "sfx": "Segundo portão de ferro batendo e eco de correntes",
                            "narration": "Sunny Balwani recebeu uma pena ainda mais pesada: quase treze anos de prisão. Ambos foram condenados a pagar 452 milhões de dólares em restituição às vítimas."
                        }
                    ]
                },
                {
                    "num": "02",
                    "title": "O Caso nas Telas & O Códice da Fraude",
                    "time": "12:40 — 14:15",
                    "cuts": [
                        {
                            "id": "c5_f",
                            "img": "producao/ep03/imagens/c5_f.jpg",
                            "time": "12:40 — 12:54 (14s)",
                            "title": "Pôster Oficial: Minissérie 'The Dropout' (Star+ / Hulu)",
                            "tag": "REFERÊNCIA CINEMATOGRÁFICA",
                            "hud": "SÉRIE: THE DROPOUT (2022) · PÔSTER OFICIAL",
                            "motion": "Ken Burns suave pelo pôster oficial destacando o título e Amanda Seyfried",
                            "sfx": "Trilha sonora cinematográfica moderna com sintetizadores elegantes",
                            "narration": "A farsa da Theranos foi tão surreal que invadiu o cinema: Na aclamada minissérie 'The Dropout', disponível no Disney+ e Star+, Amanda Seyfried entregou uma atuação premiada com o Emmy, dissecando com precisão cirúrgica a obsessão doentia de Holmes e a criação da voz falsa."
                        },
                        {
                            "id": "c5_g",
                            "img": "producao/ep03/imagens/c5_g.jpg",
                            "time": "12:54 — 13:08 (14s)",
                            "title": "Pôster Oficial: Documentário 'A Inventora' (HBO)",
                            "tag": "REFERÊNCIA DOCUMENTAL",
                            "hud": "DOCUMENTÁRIO: A INVENTORA (2019) · PÔSTER OFICIAL",
                            "motion": "Ken Burns suave pelo pôster oficial destacando o título e a gota de sangue",
                            "sfx": "Fita cassete rodando e voz de Elizabeth gravada em depoimento",
                            "narration": "E no brilhante documentário da HBO, 'A Inventora', o cineasta Alex Gibney expõe as gravações de áudio confidenciais e as mentiras descaradas contadas aos investidores sob o pretexto de caridade médica."
                        },
                        {
                            "id": "c5_h",
                            "img": "producao/ep03/imagens/c5_h.jpg",
                            "time": "13:08 — 13:28 (20s)",
                            "title": "O Nanotainer no Arquivo Criminal",
                            "tag": "VEREDITO HISTÓRICO",
                            "hud": "EVIDÊNCIA #CR-18-00258 · ARQUIVO DO DEPARTAMENTO DE JUSTIÇA",
                            "motion": "Zoom-Out dramático do Nanotainer isolado sob holofote escuro",
                            "sfx": "Gongo grave e assinatura sonora oficial do Códice Corporativo",
                            "narration": "A história de Elizabeth Holmes é a certidão de óbito da arrogância no Vale do Silício. Quando um aplicativo falha, o usuário apaga a tela. Mas quando você finge na medicina, o resultado é a cadeia. E a gota de sangue de nove bilhões de dólares repousa para sempre nos arquivos federais como o símbolo da maior ilusão do século XXI."
                        }
                    ]
                }
            ]
        }
    ]
}

def generate_html():
    print("Gerando HTML completo do Roteiro Visual para PDF...")
    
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
      --gold-dim: rgba(212, 175, 55, 0.15);
      --amber-accent: #E5A93C;
      --text-primary: #F8FAFC;
      --text-secondary: #94A3B8;
      --text-muted: #64748B;
      --badge-bg: #161B22;
      --border-subtle: #21262D;
      --success-green: #10B981;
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

    .page-break-before {{
      page-break-before: always;
      break-before: page;
    }}

    .avoid-break {{
      page-break-inside: avoid;
      break-inside: avoid;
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

    .cover-title span.carmine {{
      color: var(--carmine-light);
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
      border: 1px solid var(--gold-dim);
      border-radius: 6px;
      overflow: hidden;
      box-shadow: 0 8px 30px rgba(0, 0, 0, 0.8);
      max-height: 380px;
      background: #000;
    }}

    .cover-hero-image-wrap img {{
      width: 100%;
      height: 380px;
      object-fit: cover;
      display: block;
    }}

    .cover-metrics-grid {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 10px;
      margin-top: 10px;
    }}

    .metric-card {{
      background: var(--card-bg);
      border: 1px solid var(--border-subtle);
      border-left: 3px solid var(--gold-primary);
      padding: 8px 10px;
      border-radius: 4px;
    }}

    .metric-label {{
      font-size: 7pt;
      font-family: var(--font-mono);
      color: var(--text-muted);
      text-transform: uppercase;
      letter-spacing: 1px;
      margin-bottom: 2px;
    }}

    .metric-val {{
      font-size: 13pt;
      font-weight: 800;
      color: var(--gold-light);
      font-family: var(--font-mono);
    }}

    .metric-sub {{
      font-size: 6.5pt;
      color: var(--text-secondary);
      margin-top: 1px;
    }}

    .cover-footer {{
      border-top: 1px solid var(--border-subtle);
      padding-top: 10px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-family: var(--font-mono);
      font-size: 7.5pt;
      color: var(--text-muted);
    }}

    /* SUMÁRIO E REGRAS */
    .summary-page {{
      padding: 10px 0;
      page-break-after: always;
      break-after: page;
    }}

    .section-title-wrap {{
      border-bottom: 2px solid var(--carmine-primary);
      padding-bottom: 6px;
      margin-bottom: 16px;
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
    }}

    .section-title {{
      font-family: var(--font-display);
      font-size: 15pt;
      font-weight: 800;
      color: #FFF;
      letter-spacing: 0.5px;
    }}

    .section-badge {{
      font-family: var(--font-mono);
      font-size: 7.5pt;
      background: var(--badge-bg);
      border: 1px solid var(--border-subtle);
      padding: 3px 8px;
      border-radius: 4px;
      color: var(--gold-primary);
    }}

    .acts-summary-table {{
      width: 100%;
      border-collapse: collapse;
      margin-bottom: 20px;
      font-size: 8.5pt;
    }}

    .acts-summary-table th {{
      background: #111620;
      color: var(--gold-primary);
      font-family: var(--font-mono);
      font-size: 7.5pt;
      text-transform: uppercase;
      letter-spacing: 1px;
      padding: 6px 8px;
      text-align: left;
      border-bottom: 2px solid var(--carmine-primary);
    }}

    .acts-summary-table td {{
      padding: 8px;
      border-bottom: 1px solid var(--border-subtle);
      vertical-align: top;
      background: rgba(13, 17, 23, 0.6);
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
      color: var(--gold-primary);
    }}

    .cut-title-text {{
      font-size: 8.5pt;
      font-weight: 700;
      color: #FFF;
      margin-bottom: 4px;
    }}

    .cut-narration {{
      font-size: 8pt;
      line-height: 1.4;
      color: #E2E8F0;
      background: rgba(255, 255, 255, 0.02);
      padding: 5px 8px;
      border-radius: 4px;
      border-left: 2px solid var(--gold-primary);
      font-style: italic;
    }}

    .cut-footer {{
      display: flex;
      justify-content: space-between;
      font-family: var(--font-mono);
      font-size: 6.5pt;
      color: var(--text-muted);
      border-top: 1px solid rgba(255, 255, 255, 0.04);
      padding-top: 3px;
      margin-top: 4px;
    }}

    .cut-footer-pill {{
      display: inline-flex;
      align-items: center;
      gap: 4px;
    }}

    .cut-footer-pill strong {{
      color: var(--gold-light);
    }}

    /* PÁGINA FINAL */
    .conclusion-page {{
      height: 95vh;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      border: 2px solid var(--gold-primary);
      padding: 24px;
      background: #07090E;
      page-break-before: always;
      break-before: page;
      box-sizing: border-box;
    }}
  </style>
</head>
<body>
<div class="container">

  <!-- 1. CAPA OFICIAL DO DOSSIÊ -->
  <div class="cover-page">
    <div class="cover-top">
      <div class="brand-badge">{EPISODE_DATA['meta_badge']}</div>
      <h1 class="cover-title">{EPISODE_DATA['title']}: <span class="carmine">A Farsa de 9 Bilhões</span></h1>
      <p class="cover-subtitle">{EPISODE_DATA['subtitle']}</p>
    </div>

    <div class="cover-hero-image-wrap">
      <img src="{EPISODE_DATA['hero_image']}" alt="Capa Oficial do Vídeo">
    </div>

    <div>
      <div class="cover-metrics-grid">
        <div class="metric-card">
          <div class="metric-label">Duração Prevista</div>
          <div class="metric-val">{EPISODE_DATA['stats']['duration']}</div>
          <div class="metric-sub">5 Atos Narrativos</div>
        </div>
        <div class="metric-card">
          <div class="metric-label">Cortes Visuais</div>
          <div class="metric-val">{EPISODE_DATA['stats']['cuts']} Cortes</div>
          <div class="metric-sub">Pacing 8 a 15s máx</div>
        </div>
        <div class="metric-card">
          <div class="metric-label">Resolução Master</div>
          <div class="metric-val">1080p 24fps</div>
          <div class="metric-sub">Ken Burns Fluido</div>
        </div>
        <div class="metric-card">
          <div class="metric-label">Pilar Editorial</div>
          <div class="metric-val">Pilar 2</div>
          <div class="metric-sub">Grandes Fraudes & Scams</div>
        </div>
      </div>
    </div>

    <div class="cover-footer">
      <div>CÓDICE CORPORATIVO · DOCUMENTÁRIO DE NEGÓCIOS & STORYTELLING</div>
      <div>CONFIDENCIAL · EXCLUSIVO PARA PRODUÇÃO AUDIOVISUAL</div>
    </div>
  </div>

  <!-- 2. PÁGINA DE SUMÁRIO & DIRETRIZES TÉCNICAS -->
  <div class="summary-page">
    <div class="section-title-wrap">
      <h2 class="section-title">SUMÁRIO EXECUTIVO DA PRODUÇÃO</h2>
      <span class="section-badge">EPISÓDIO 03 · PROTOCOLO OFICIAL</span>
    </div>

    <table class="acts-summary-table">
      <thead>
        <tr>
          <th>Ato</th>
          <th>Título do Bloco</th>
          <th>Período Histórico</th>
          <th>Timecode</th>
          <th>Cortes</th>
          <th>Foco da Narrativa</th>
        </tr>
      </thead>
      <tbody>
"""

    for act in EPISODE_DATA['acts']:
        total_act_cuts = sum(len(sc['cuts']) for sc in act['scenes'])
        html += f"""        <tr>
          <td><strong style="color:var(--gold-light);">Ato {act['num']}</strong></td>
          <td><strong>{act['title']}</strong></td>
          <td><code>{act['period']}</code></td>
          <td><code style="color:var(--gold-primary);">{act['time']}</code></td>
          <td><strong>{total_act_cuts} cortes</strong></td>
          <td>{act['desc']}</td>
        </tr>
"""

    html += """      </tbody>
    </table>

    <div class="section-title-wrap" style="margin-top: 24px;">
      <h3 class="section-title" style="font-size: 13pt;">REGRAS INEGOCIÁVEIS DA ESTEIRA (AGENTS.MD)</h3>
      <span class="section-badge">PADRÃO CÓDICE</span>
    </div>

    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 10px; font-size: 8pt;">
      <div style="background:var(--card-bg); border:1px solid var(--border-subtle); border-left:3px solid var(--carmine-primary); padding:8px; border-radius:4px;">
        <strong style="color:var(--gold-light);">1. Pacing de Retenção (8 a 15s Máximo)</strong>
        <p style="color:var(--text-secondary); margin-top:2px;">Proibido manter uma mesma imagem por mais de 15 segundos. Toda cena é subdividida em múltiplos planos com movimento Ken Burns contínuo.</p>
      </div>
      <div style="background:var(--card-bg); border:1px solid var(--border-subtle); border-left:3px solid var(--gold-primary); padding:8px; border-radius:4px;">
        <strong style="color:var(--gold-light);">2. Documentary Ambient Canvas</strong>
        <p style="color:var(--text-secondary); margin-top:2px;">Retratos de pessoas nunca têm olhos ou testa cortados. Fundo expandido e suavemente desfocado em 1920x1080 com fotografia nítida no centro.</p>
      </div>
      <div style="background:var(--card-bg); border:1px solid var(--border-subtle); border-left:3px solid var(--carmine-primary); padding:8px; border-radius:4px;">
        <strong style="color:var(--gold-light);">3. Capas Capitulares Oficiais</strong>
        <p style="color:var(--text-secondary); margin-top:2px;">Cada ato abre obrigatoriamente com a Capa Capitular oficial com cantoneiras táticas douradas, badge de ato e título serifado.</p>
      </div>
      <div style="background:var(--card-bg); border:1px solid var(--border-subtle); border-left:3px solid var(--gold-primary); padding:8px; border-radius:4px;">
        <strong style="color:var(--gold-light);">4. Mixagem Sonora & O Caso nas Telas</strong>
        <p style="color:var(--text-secondary); margin-top:2px;">Voz neural 1.0; trilha ambiente 0.16. Todo episódio reserva o Ato 5 para o quadro "O Caso nas Telas" conectando com cinema e streaming.</p>
      </div>
    </div>
  </div>
"""

    # 3. ATOS, CENAS E CORTES
    for act in EPISODE_DATA['acts']:
        html += f"""
  <!-- ATO {act['num']} -->
  <div class="act-separator">
    <div class="act-cover-wrap">
      <img src="{act['cover']}" alt="Capa Ato {act['num']}">
      <div class="act-cover-overlay">
        <div>
          <div style="font-family:var(--font-mono); font-size:7.5pt; color:var(--carmine-light); text-transform:uppercase; letter-spacing:1px; margin-bottom:2px;">TRANSIÇÃO CAPITULAR OFICIAL</div>
          <h2 class="act-header-title">ATO {act['num']} · {act['title']}</h2>
        </div>
        <div class="act-header-meta">{act['period']} · {act['time']}</div>
      </div>
    </div>
    <div class="act-desc-box">
      <strong>Diretriz do Ato:</strong> {act['desc']}
    </div>
  </div>
"""
        for sc in act['scenes']:
            html += f"""
    <!-- CENA {sc['num']} -->
    <div class="scene-block avoid-break">
      <div class="scene-header">
        <div class="scene-title-left">
          <span class="scene-num-badge">CENA {sc['num']}</span>
          <span class="scene-name">{sc['title']}</span>
        </div>
        <span class="scene-tc-badge">{sc['time']}</span>
      </div>

      <div class="cuts-showcase-container">
"""
            for cut in sc['cuts']:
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
                <span class="cut-tag">{cut['tag']}</span>
                <span class="cut-time-tag">⏱️ {cut['time']}</span>
              </div>
              <div class="cut-title-text">{cut['title']}</div>
              <div class="cut-narration">"{cut['narration']}"</div>
            </div>
            <div class="cut-footer">
              <span class="cut-footer-pill">🎥 <strong>Câmera:</strong> {cut['motion']}</span>
              <span class="cut-footer-pill">🏷️ <strong>HUD:</strong> {cut['hud']}</span>
              <span class="cut-footer-pill">🎧 <strong>SFX:</strong> {cut['sfx']}</span>
            </div>
          </div>
        </div>
"""
            html += """      </div>
    </div>
"""

    # 4. CAPA DE CONCLUSÃO / CTA
    html += f"""
  <!-- CAPA DE CONCLUSÃO / CTA -->
  <div class="conclusion-page">
    <div class="cover-top" style="border-bottom: 2px solid var(--gold-primary);">
      <div class="brand-badge" style="border-color:var(--carmine-primary); color:var(--carmine-light);">ENCERRAMENTO DO DOSSIÊ</div>
      <h2 class="cover-title" style="font-size: 22pt;">O Veredito da História: <span class="gold">Códice Corporativo</span></h2>
      <p class="cover-subtitle">A verdade não pode ser diluída. Inscreva-se no canal para acompanhar os próximos dossiês.</p>
    </div>

    <div class="cover-hero-image-wrap" style="max-height: 420px; border-color:var(--carmine-primary);">
      <img src="{EPISODE_DATA['conclusion_image']}" alt="Capa de Conclusão / CTA Oficial" style="height: 420px;">
    </div>

    <div class="cover-footer" style="border-top: 1px solid var(--gold-primary); font-size: 8pt;">
      <div>CÓDICE CORPORATIVO · CANAL OFICIAL NO YOUTUBE (@CODICECORPORATIVO)</div>
      <div>PRODUÇÃO EXECUTIVA · ESTEIRA AUDIOVISUAL AUTOMATIZADA</div>
    </div>
  </div>

</div>
</body>
</html>
"""

    HTML_OUT.write_text(html, encoding="utf-8")
    print(f"✓ HTML do Roteiro Visual gerado com sucesso em: {HTML_OUT} ({HTML_OUT.stat().st_size / 1024:.1f} KB)")

if __name__ == "__main__":
    generate_html()
