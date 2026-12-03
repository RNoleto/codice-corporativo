"""
Gerador de HTML Completo para PDF & Showcase · Episódio 09: A Morte da Kodak
Códice Corporativo
Gera o Showcase Interativo HTML e o PDF diagramado com todas as 35 imagens reais/procedimentais,
timestamps precisos, cantoneiras duplas 90° simétricas, efeito visual de Flash Fotográfico Kodak,
sound design, HUDs e locução integral.
"""

import sys
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep09"
HTML_OUT = BASE_DIR / "roteiro_visual_ep09_para_pdf.html"
PDF_OUT = BASE_DIR / "A_Morte_da_Kodak_Roteiro_Visual.pdf"
SHOWCASE_HTML = BASE_DIR / "a-morte-da-kodak-a-invencao-proibida.html"

EPISODE_DATA = {
    'title': 'A AUDÁCIA DO MEDO: Como a Kodak Inventou a Câmera Digital e a Escondeu Para Não Matar o Filme',
    'subtitle': 'A maior tragédia corporativa da era moderna: a empresa que inventou o futuro, trancou a tecnologia no cofre por medo de perder o lucro do filme e acabou engolida pela própria criação.',
    'meta_badge': 'DOCUMENTÁRIO FORENSE · EPISÓDIO 09 · CÓDICE CORPORATIVO',
    'hero_image': 'producao/ep09/capas/capa_ato1.jpg',
    'stats': {
        'duration': '8m 30s',
        'acts': 5,
        'scenes': 14,
        'cuts': 24,
        'pacing': '8.0s — 10.0s (Retenção Máxima)',
        'flash_fx': '⚡ Flash Strobe & Shutter SFX'
    },
    'acts': [
        {
            'num': 1,
            'title': 'O Império da Prata & A Máquina de Dinheiro',
            'period': 'PERÍODO HISTÓRICO: 1970 – 1975',
            'desc': 'A Eastman Kodak domina 90% do mercado de filmes e constrói a máquina de lucro mais perfeita do capitalismo.',
            'cover': 'producao/ep09/capas/capa_ato1.jpg',
            'time': '00:00 — 00:35',
            'scenes': [
                {
                    'num': '01',
                    'title': 'O Monopólio de Rochester',
                    'time': '00:00 — 00:35',
                    'cuts': [
                        {
                            'id': 'c1_a',
                            'title': 'A Torre Kodak em Rochester',
                            'time': '00:00 — 00:09 (9.0s)',
                            'tag': 'ARQUITETURA MONUMENTAL',
                            'flash': False,
                            'img': 'producao/ep09/imagens/c1_a.jpg',
                            'hud': 'ROCHESTER · NOVA YORK | O MONOPÓLIO DE 90% DO MERCADO MUNDIAL DE FILMES',
                            'motion': 'Ken Burns Zoom In suave (1.00 -> 1.05) focado no pináculo da Torre Kodak com cantoneiras duplas 90°',
                            'sfx': 'sfx_boom_low_hit_sub.mp3 (1.00s) + sfx_whoosh_medium_transition.mp3 (0.30s)',
                            'narration': 'Na década de 1970, poucas corporações no planeta possuíam tanto poder quanto a Eastman Kodak. Em Rochester, Nova York, o império fundado por George Eastman controlava noventa por cento de todo o mercado de filmes e oitenta e cinco por cento de todas as câmeras vendidas no mundo.'
                        },
                        {
                            'id': 'c1_b',
                            'title': 'O Modelo Navalha e Lâmina',
                            'time': '00:09 — 00:18 (8.5s)',
                            'tag': 'MODELO DE NEGÓCIOS',
                            'flash': True,
                            'img': 'producao/ep09/imagens/c1_b.jpg',
                            'hud': 'MODELO NAVALHA E LÂMINA | CÂMERAS BARATAS & MARGENS DE 80% NOS ROLOS DE FILME',
                            'motion': 'Pan horizontal com Flash de Câmera Kodak (0.20s) na revelação dos rolos de filme 35mm',
                            'sfx': 'sfx_camera_shutter_click.mp3 (disparo seco de obturador) + som mecânico industrial',
                            'narration': 'O modelo de negócios da Kodak era uma das máquinas de imprimir dinheiro mais lucrativas da história do capitalismo: eles vendiam câmeras a preço de custo para lucrar margens astronômicas de até oitenta por cento em cada rolinho de filme e papel químico de revelação.'
                        },
                        {
                            'id': 'c1_c',
                            'title': 'O Comercial do "Momento Kodak"',
                            'time': '00:18 — 00:26 (8.5s)',
                            'tag': 'CULTURA POPULAR',
                            'flash': True,
                            'img': 'producao/ep09/imagens/c1_c.jpg',
                            'hud': 'O "MOMENTO KODAK" | A EMPRESA QUE COMPROU O MONOPÓLIO DAS MEMÓRIAS HUMANAS',
                            'motion': 'Zoom Out suave com Flash de Câmera Vintage (0.25s) simulando o disparo de flash Instamatic',
                            'sfx': 'sfx_camera_shutter_click.mp3 + estalo de lâmpada vintage + sfx_whoosh_medium_transition.mp3',
                            'narration': 'O slogan era quase religioso: "Você aperta o botão, nós fazemos o resto". A Kodak não vendia apenas produtos químicos; ela monopolizava as memórias, casamentos, aniversários e férias de três gerações inteiras da humanidade.'
                        },
                        {
                            'id': 'c1_d',
                            'title': 'O Parque Químico Kodak Park',
                            'time': '00:26 — 00:35 (9.0s)',
                            'tag': 'COMPLEXO INDUSTRIAL',
                            'flash': False,
                            'img': 'producao/ep09/imagens/c1_d.jpg',
                            'hud': 'KODAK PARK · 145 MIL FUNCIONÁRIOS | O CORAÇÃO QUÍMICO DO CAPITALISMO FOTOGRÁFICO',
                            'motion': 'Ken Burns lento de afastamento (1.04 -> 1.00) pela vastidão da fábrica química',
                            'sfx': 'sfx_paper_slide_handle_movement.mp3 (1.20s) + drone contínuo 52Hz',
                            'narration': 'Com mais de cento e quarenta mil funcionários e cientistas laureados, a Kodak parecia intocável. Ninguém imaginava que a ameaça que destruiria esse império bilionário não viria do Japão ou de Wall Street — mas de um cubículo no subsolo do seu próprio centro de pesquisas.'
                        }
                    ]
                }
            ]
        },
        {
            'num': 2,
            'title': 'A Invenção Proibida no Laboratório',
            'period': 'PERÍODO HISTÓRICO: 1975 – 1976',
            'desc': 'Steve Sasson cria a primeira câmera digital da história em segredo usando peças descartadas e uma fita cassete.',
            'cover': 'producao/ep09/capas/capa_ato2.jpg',
            'time': '00:35 — 01:21',
            'scenes': [
                {
                    'num': '02',
                    'title': 'O Protótipo de Steve Sasson',
                    'time': '00:35 — 01:21',
                    'cuts': [
                        {
                            'id': 'c2_a',
                            'title': 'Steve Sasson no Laboratório de Aparatos',
                            'time': '00:35 — 00:44 (9.0s)',
                            'tag': 'RETRATO DO INVENTOR',
                            'flash': True,
                            'img': 'producao/ep09/imagens/c2_a.jpg',
                            'hud': 'LABORATÓRIO DE APARATOS · 1975 | STEVE SASSON: O ENGENHEIRO QUE DESAFIOU O FILME',
                            'motion': 'Ken Burns Face-First com Flash de Câmera (0.20s) na entrada do jovem cientista de 24 anos',
                            'sfx': 'sfx_camera_shutter_click.mp3 + sfx_typewriter_vintage_typing.mp3 suave',
                            'narration': 'Em 1975, um jovem engenheiro elétrico de apenas vinte e quatro anos chamado Steve Sasson recebeu uma tarefa secundária no laboratório de pesquisas da Kodak: testar um componente eletrônico recém-inventado, chamado sensor de carga acoplada, ou CCD.'
                        },
                        {
                            'id': 'c2_b',
                            'title': 'A Torradeira Digital de 3,6 kg',
                            'time': '00:44 — 00:53 (9.5s)',
                            'tag': 'HARDWARE HISTÓRICO',
                            'flash': True,
                            'img': 'producao/ep09/imagens/c2_b.jpg',
                            'hud': 'PROTÓTIPO HISTÓRICO · DEZEMBRO DE 1975 | 3,6 KG, FITA CASSETE E 0.01 MEGAPIXEL',
                            'motion': 'Zoom In dramático com Flash Fotográfico Kodak (0.25s) revelando o protótipo pioneiro',
                            'sfx': 'sfx_camera_shutter_click.mp3 + sfx_ui_alert_button_musical.mp3 + bipe eletrônico retrô',
                            'narration': 'Usando peças descartadas, uma lente de câmera de cinema Super 8, um conversor analógico da Motorola e dezesseis chips de memória, Sasson construiu algo revolucionário. O aparelho pesava três quilos e meio e gravava imagens em preto e branco de 0.01 megapixel em uma fita cassete.'
                        },
                        {
                            'id': 'c2_c',
                            'title': 'A Primeira Foto Digital (Joy Marshall)',
                            'time': '00:53 — 01:02 (8.5s)',
                            'tag': 'MARCO HISTÓRICO',
                            'flash': True,
                            'img': 'producao/ep09/imagens/c2_c.jpg',
                            'hud': 'PRIMEIRA CAPTURA DIGITAL | 23 SEGUNDOS PARA GRAVAR, 23 SEGUNDOS PARA EXIBIR NA TV',
                            'motion': 'Scanlines de TV CRT com Flash Duplo Histórico (0.25s) marcando o primeiro disparo digital',
                            'sfx': 'sfx_camera_shutter_click.mp3 duplo + ruído de fita cassete rodando e chiado de TV',
                            'narration': 'Em dezembro de 1975, Sasson apontou o aparelho para uma assistente do laboratório. O disparo demorou vinte e três segundos para gravar os dados magnéticos na fita, e mais vinte e três segundos para reproduzir a silhueta da mulher em uma televisão comum.'
                        },
                        {
                            'id': 'c2_d',
                            'title': 'Patente US 4.131.919 com Marcador Animado',
                            'time': '01:02 — 01:12 (9.5s)',
                            'tag': 'DOCUMENTO FORENSE USPTO',
                            'flash': True,
                            'img': 'producao/ep09/imagens/c2_d.jpg',
                            'hud': 'REGISTRO DE PATENTE · US 4.131.919 | A CERTIDÃO DE NASCIMENTO DA FOTOGRAFIA DIGITAL',
                            'motion': 'Deslizamento do marcador amarelo animado com Flash Fotográfico Forense no cabeçalho da patente',
                            'sfx': 'sfx_camera_shutter_click.mp3 + sfx_marker_highlighter_drag.mp3 + sfx_paper_slide_handle_movement.mp3',
                            'narration': 'A Kodak havia acabado de criar a primeira câmera digital do planeta Terra. O feito rendeu a Steve Sasson a cobiçada patente norte-americana número quatro milhões, cento e trinta e um mil, novecentos e dezenove: a certidão de nascimento de toda a fotografia moderna.'
                        },
                        {
                            'id': 'c2_e',
                            'title': 'Typewriter: O Depoimento de Steve Sasson',
                            'time': '01:12 — 01:21 (9.0s)',
                            'tag': 'FALA ANIMADA TYPEWRITER',
                            'flash': False,
                            'img': 'producao/ep09/imagens/c2_e.jpg',
                            'hud': 'DEPOIMENTO HISTÓRICO | STEVE SASSON (INVENTOR DA CÂMERA DIGITAL)',
                            'motion': 'Digitação cinética na tela em caixa com cantoneiras duplas 90° simétricas em ouro e carmim',
                            'sfx': 'sfx_typewriter_vintage_typing.mp3 (0.0s - 3.5s) + sfx_boom_low_hit_sub.mp3 (4.0s)',
                            'narration': 'Sasson acreditava que os executivos da empresa ficariam extasiados. Ele preparou uma apresentação formal para a diretoria, convicto de que a Kodak lideraria a maior revolução científica da história da imagem. Ele não poderia estar mais enganado.'
                        }
                    ]
                }
            ]
        },
        {
            'num': 3,
            'title': 'A Sala do Conselho & A Sentença do Cofre',
            'period': 'PERÍODO HISTÓRICO: 1976 – 1981',
            'desc': 'A liderança conservadora engaveta o protótipo e ignora o relatório que previa o fim do filme no ano 2000.',
            'cover': 'producao/ep09/capas/capa_ato3.jpg',
            'time': '01:21 — 02:06',
            'scenes': [
                {
                    'num': '03',
                    'title': 'A Rejeição dos Barões do Filme',
                    'time': '01:21 — 02:06',
                    'cuts': [
                        {
                            'id': 'c3_a',
                            'title': 'A Reunião no 19º Andar de Rochester',
                            'time': '01:21 — 01:30 (9.0s)',
                            'tag': 'CÚPULA CORPORATIVA',
                            'flash': False,
                            'img': 'producao/ep09/imagens/c3_a.jpg',
                            'hud': 'SEDE DA KODAK · ROCHESTER | A APRESENTAÇÃO SECRETA À ALTA CÚPULA DA EMPRESA',
                            'motion': 'Ken Burns panorâmico pelo ambiente executivo clássico de mogno com cantoneiras 90°',
                            'sfx': 'sfx_heartbeat_muffled_tension.mp3 (1.50s) marcando a atmosfera gélida',
                            'narration': 'Em 1976, Sasson foi convocado para o décimo nono andar da Torre Kodak para demonstrar sua máquina a gerentes de marketing, manufatura e aos chefes do departamento químico. O silêncio na sala foi ensurdecedor.'
                        },
                        {
                            'id': 'c3_b',
                            'title': 'Typewriter: A Sentença dos Diretores',
                            'time': '01:30 — 01:39 (9.0s)',
                            'tag': 'FALA ANIMADA TYPEWRITER',
                            'flash': True,
                            'img': 'producao/ep09/imagens/c3_b.jpg',
                            'hud': 'A REJEIÇÃO EXECUTIVA | A SENTENÇA QUE CONDENOU UM IMPÉRIO',
                            'motion': 'Texto datilografado com Flash de Choque Fotográfico (0.25s) no término da frase em vermelho e ouro',
                            'sfx': 'sfx_typewriter_vintage_typing.mp3 + sfx_camera_shutter_click.mp3 + sfx_boom_low_hit_sub.mp3',
                            'narration': 'A reação dos barões do filme foi imediata e hostil. Um dos chefes olhou para Sasson e disparou a frase que selaria o destino da companhia: "Isso é fofo, jovem. Mas não conte a ninguém. Isso é fotografia sem filme. Se você lançar isso, destrói a Kodak."'
                        },
                        {
                            'id': 'c3_c',
                            'title': 'O Dilema do Quarto Escuro',
                            'time': '01:39 — 01:48 (8.5s)',
                            'tag': 'QUÍMICA ANALÓGICA',
                            'flash': False,
                            'img': 'producao/ep09/imagens/c3_c.jpg',
                            'hud': 'O DILEMA DO QUARTO ESCURO | POR QUE TROCAR UM PAPEL DE US$ 2 POR UMA TELA DE TV?',
                            'motion': 'Ken Burns na bandeja de produtos químicos sob iluminação vermelha dramática',
                            'sfx': 'Som de gotejamento químico + papel sendo mergulhado + sfx_whoosh_medium_transition.mp3',
                            'narration': 'Os diretores ridicularizaram a ideia de que o público iria querer olhar fotos em uma televisão. O argumento era puramente comercial: a Kodak não ganhava dinheiro vendendo a máquina; ganhava dinheiro vendendo o filme, o papel e o banho químico da revelação.'
                        },
                        {
                            'id': 'c3_d',
                            'title': 'O Relatório Confidencial de 1981 (Larry Matteson)',
                            'time': '01:48 — 01:57 (9.5s)',
                            'tag': 'PROVA FORENSE CONFIDENCIAL',
                            'flash': True,
                            'img': 'producao/ep09/imagens/c3_d.jpg',
                            'hud': 'RELATÓRIO CONFIDENCIAL · 1981 | PREVISÃO EXATA: O DIGITAL ENGOLIRÁ O FILME EM 20 ANOS',
                            'motion': 'Traço de marca-texto amarelo com Flash Fotográfico Forense sobre a previsão de 20 anos',
                            'sfx': 'sfx_camera_shutter_click.mp3 + sfx_paper_slide_handle_movement.mp3 + sfx_stamp_press_marking_document.mp3',
                            'narration': 'Em 1981, a equipe de inteligência da Kodak concluiu um relatório ultrassecreto: o analista Larry Matteson calculou que a fotografia digital se tornaria viável para o público em massa exatamente no ano 2000. A Kodak tinha dezenove anos de vantagem para dominar o futuro.'
                        },
                        {
                            'id': 'c3_e',
                            'title': 'A Decisão de Trancar o Cofre',
                            'time': '01:57 — 02:06 (8.5s)',
                            'tag': 'METÁFORA DA CEGUEIRA',
                            'flash': False,
                            'img': 'producao/ep09/imagens/c3_e.jpg',
                            'hud': 'DECISÃO ESTRATÉGICA | A PATENTE FOI ENGAVETADA PARA PROTEGER O LUCRO TRIMESTRAL',
                            'motion': 'Zoom In lento em direção ao cofre fechado com baque de metal maciço',
                            'sfx': 'Impacto metálico pesado de fechamento de cofre + decaimento de sub-grave (48Hz)',
                            'narration': 'Em vez de acelerar a transição, a liderança da Kodak tomou a decisão mais catastrófica da história corporativa: trancou o protótipo no cofre, engavetou o relatório e usou seus lucros recordes para construir novas e gigantescas fábricas de filme químico.'
                        }
                    ]
                }
            ]
        },
        {
            'num': 4,
            'title': 'A Ilusão dos Lucros & A Queda Inevitável',
            'period': 'PERÍODO HISTÓRICO: 1990 – 2007',
            'desc': 'O pico histórico de Wall Street, a invasão das câmeras japonesas e o golpe mortal de Steve Jobs.',
            'cover': 'producao/ep09/capas/capa_ato4.jpg',
            'time': '02:06 — 02:51',
            'scenes': [
                {
                    'num': '04',
                    'title': 'O Início do Colapso',
                    'time': '02:06 — 02:51',
                    'cuts': [
                        {
                            'id': 'c4_a',
                            'title': 'O Pico Ilusório de Wall Street (1997)',
                            'time': '02:06 — 02:15 (8.5s)',
                            'tag': 'GRÁFICO FINANCEIRO 3D',
                            'flash': False,
                            'img': 'producao/ep09/imagens/c4_a.jpg',
                            'hud': 'WALL STREET · 1997 | PICO HISTÓRICO: AÇÕES A US$ 90 E LUCROS RECORDES',
                            'motion': 'Ken Burns subindo pela curva das ações até atingir o topo de US$ 92',
                            'sfx': 'sfx_boom_low_hit_sub.mp3 (1.20s) na explosão do gráfico',
                            'narration': 'Durante a década de 1990, a ilusão parecia perfeita. A Kodak registrou receitas anuais de dezesseis bilhões de dólares e suas ações atingiram a máxima histórica. Mas o dinheiro vinha de um mercado que estava com os dias contados.'
                        },
                        {
                            'id': 'c4_b',
                            'title': 'A Invasão Japonesa (Sony, Canon e Nikon)',
                            'time': '02:15 — 02:24 (9.0s)',
                            'tag': 'TECNOLOGIA COMPACTA',
                            'flash': True,
                            'img': 'producao/ep09/imagens/c4_b.jpg',
                            'hud': 'TÓQUIO · ANOS 2000 | SONY, CANON E NIKON INUNDAM O MUNDO COM CÂMERAS DIGITAIS',
                            'motion': 'Pan rápido com Metralhadora de Flashes Digitais (0.25s) simulando múltiplos disparos eletrônicos',
                            'sfx': 'Sequência rápida de 3 cliques com sfx_camera_shutter_click.mp3 + flashes eletrônicos estalando',
                            'narration': 'No final dos anos noventa, exatamente como o relatório secreto previra, as marcas japonesas Sony, Canon e Nikon invadiram o mercado. Os consumidores abandonaram as filas de revelação para comprar câmeras digitais compactas que cabiam na palma da mão.'
                        },
                        {
                            'id': 'c4_c',
                            'title': 'O Desespero Híbrido: Advantix e Photo CD',
                            'time': '02:24 — 02:33 (9.0s)',
                            'tag': 'PRODUTOS FALHOS',
                            'flash': False,
                            'img': 'producao/ep09/imagens/c4_c.jpg',
                            'hud': 'DESESPERO CORPORATIVO | PHOTO CD & ADVANTIX: TENTATIVAS DE FORÇAR A VENDA DE FILME',
                            'motion': 'Ken Burns focado no sistema de cartucho híbrido Advantix',
                            'sfx': 'sfx_paper_slide_handle_movement.mp3 + tom menor melancólico de derrota técnica',
                            'narration': 'Desesperada, a Kodak tentou criar híbridos artificiais: lançou CDs de fotos e filmes com chips magnéticos, sempre forçando o cliente a continuar comprando papel e revelação. Mas o público não queria papel. O público queria liberdade.'
                        },
                        {
                            'id': 'c4_d',
                            'title': 'Steve Jobs Apresenta o iPhone (2007)',
                            'time': '02:33 — 02:43 (9.5s)',
                            'tag': 'DISRUPÇÃO TECNOLÓGICA',
                            'flash': True,
                            'img': 'producao/ep09/imagens/c4_d.jpg',
                            'hud': 'SAN FRANCISCO · 2007 | STEVE JOBS APRESENTA O IPHONE: O FIM DAS CÂMERAS COMPACTAS',
                            'motion': 'Zoom na mão segurando o iPhone sob Enxurrada de Flashes da Imprensa Mundial (0.25s)',
                            'sfx': 'Aplausos de convenção + estalos massivos de sfx_camera_shutter_click.mp3 + sfx_boom_low_hit_sub.mp3',
                            'narration': 'Em janeiro de 2007, veio o golpe de misericórdia. Steve Jobs subiu ao palco em San Francisco para apresentar o iPhone. A câmera deixava de ser um acessório exclusivo; a partir daquele dia, todo ser humano teria uma câmera digital de alta resolução conectada à internet no próprio bolso.'
                        },
                        {
                            'id': 'c4_e',
                            'title': 'O Colapso de 90% na Venda de Filmes',
                            'time': '02:43 — 02:51 (8.5s)',
                            'tag': 'INFOGRÁFICO DE RUÍNA',
                            'flash': False,
                            'img': 'producao/ep09/imagens/c4_e.jpg',
                            'hud': 'COLAPSO DE MERCADO | A QUEDA DE 90% NA VENDA DE FILMES EM MENOS DE UMA DÉCADA',
                            'motion': 'Gráfico de barras despencando verticalmente em vermelho carmim com cantoneiras 90°',
                            'sfx': 'Som de queda descendente com sub-grave contínuo + sfx_whoosh_medium_transition.mp3',
                            'narration': 'Em menos de uma década, o mercado de filmes químicos evaporou noventa por cento. As lojas de revelação em esquinas do mundo inteiro começaram a fechar suas portas da noite para o dia.'
                        }
                    ]
                }
            ]
        },
        {
            'num': 5,
            'title': 'A Falência do Capítulo 11 & A Lição Suprema',
            'period': 'PERÍODO HISTÓRICO: 2012 – PRESENTE',
            'desc': 'A petição de falência em Nova York, a implosão das fábricas e a ironia de um aplicativo de US$ 1 bilhão.',
            'cover': 'producao/ep09/capas/capa_ato5.jpg',
            'time': '02:51 — 03:55',
            'scenes': [
                {
                    'num': '05',
                    'title': 'O Veredito do Códice',
                    'time': '02:51 — 03:55',
                    'cuts': [
                        {
                            'id': 'c5_a',
                            'title': 'A Petição de Falência Judicial (2012)',
                            'time': '02:51 — 03:00 (9.5s)',
                            'tag': 'DOCUMENTO JUDICIAL OFICIAL',
                            'flash': True,
                            'img': 'producao/ep09/imagens/c5_a.jpg',
                            'hud': 'NOVA YORK · 19 DE JANEIRO DE 2012 | EASTMAN KODAK CO. PROTOCOLA PEDIDO DE FALÊNCIA',
                            'motion': 'Ken Burns suave com Flash Fotográfico Forense (0.20s) cruzando o carimbo federal do Chapter 11',
                            'sfx': 'sfx_camera_shutter_click.mp3 + sfx_stamp_press_marking_document.mp3 + drone fúnebre 48Hz',
                            'narration': 'Em 19 de janeiro de 2012, após cento e vinte e quatro anos de história, a Eastman Kodak protocolou seu pedido de falência sob o Capítulo 11 em Nova York. As ações que um dia valeram noventa dólares agora eram cotadas a centavos de dólar.'
                        },
                        {
                            'id': 'c5_b',
                            'title': 'A Implosão dos Prédios de Rochester',
                            'time': '03:00 — 03:09 (9.0s)',
                            'tag': 'DEMOLIÇÃO INDUSTRIAL',
                            'flash': False,
                            'img': 'producao/ep09/imagens/c5_b.jpg',
                            'hud': 'ROCHESTER · 2015 | A DEMOLIÇÃO DOS GIGANTESCOS PRÉDIOS QUÍMICOS DA KODAK',
                            'motion': 'Ken Burns lento na fumaça e nas estruturas desabando com cantoneiras duplas 90°',
                            'sfx': 'Impacto distante de implosão + sfx_whoosh_medium_transition.mp3',
                            'narration': 'As gigantescas fábricas químicas de Rochester foram implodidas em nuvens de poeira. A cidade que um dia dependeu totalmente dos salários da companhia viu dezenas de milhares de trabalhadores perderem seus empregos e pensões.'
                        },
                        {
                            'id': 'c5_c',
                            'title': 'Split-Screen 50/50: Kodak vs. Instagram',
                            'time': '03:09 — 03:19 (9.5s)',
                            'tag': 'SPLIT-SCREEN 50/50',
                            'flash': True,
                            'img': 'producao/ep09/imagens/c5_c.jpg',
                            'hud': 'A IRONIA DO DESTINO · 2012 | KODAK FALE COM 145 MIL FUNCIONÁRIOS; INSTAGRAM VALE 1 BI COM 13 PESSOAS',
                            'motion': 'Tela dividida 50/50 com Flash Duplo Tecnológico (0.25s) conectando as duas eras',
                            'sfx': 'sfx_camera_shutter_click.mp3 + sfx_ui_alert_button_musical.mp3 digital',
                            'narration': 'O destino reservou a maior ironia de todas: no mesmo ano de 2012 em que a Kodak quebrava, um aplicativo de fotos digitais fundado por apenas treze pessoas chamado Instagram era comprado pelo Facebook por um bilhão de dólares.'
                        },
                        {
                            'id': 'c5_d',
                            'title': 'Obama Condecora Steve Sasson',
                            'time': '03:19 — 03:28 (9.0s)',
                            'tag': 'RECONHECIMENTO PRESIDENCIAL',
                            'flash': True,
                            'img': 'producao/ep09/imagens/c5_d.jpg',
                            'hud': 'CASA BRANCA · 2009 | BARACK OBAMA CONDECORA STEVE SASSON PELA INVENÇÃO DIGITAL',
                            'motion': 'Ken Burns na Medalha Nacional de Tecnologia sob Flashes Oficiais da Casa Branca (0.25s)',
                            'sfx': 'Flashes contínuos com sfx_camera_shutter_click.mp3 + sfx_boom_low_hit_sub.mp3 solene',
                            'narration': 'Steve Sasson recebeu a Medalha Nacional de Tecnologia das mãos do presidente dos Estados Unidos na Casa Branca. O mundo reconheceu sua genialidade — a sua própria empresa, no entanto, preferiu morrer a abraçá-la.'
                        },
                        {
                            'id': 'c5_e',
                            'title': 'Dossiê Encerrado & A Lição Suprema',
                            'time': '03:28 — 03:38 (10.0s)',
                            'tag': 'VEREDITO EDITORIAL',
                            'flash': True,
                            'img': 'producao/ep09/imagens/c5_e.jpg',
                            'hud': 'CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL | A AUDÁCIA DO MEDO: O VEREDITO EDITORIAL',
                            'motion': 'Ken Burns suave com Flash Solene de Conclusão (0.25s) sobre o carimbo confidencial',
                            'sfx': 'sfx_camera_shutter_click.mp3 + sfx_stamp_press_marking_document.mp3 + resolução harmônica grandiosa (65Hz / 130Hz)',
                            'narration': 'A lição do Códice Corporativo é implacável: no capitalismo moderno, o maior perigo não é errar ao inovar — é inventar o futuro e ter medo dele. Quem tem medo de canibalizar o próprio negócio será inevitavelmente devorado por outro.'
                        },
                        {
                            'id': 'c5_f',
                            'title': 'Tela Final Interativa (CTA Completo & Recomendações)',
                            'time': '03:38 — 03:55 (15.0s)',
                            'tag': 'TELA FINAL INTERATIVA',
                            'flash': False,
                            'img': 'producao/ep09/imagens/c5_f.jpg',
                            'hud': 'CÓDICE CORPORATIVO · CANAL OFICIAL | INSCREVA-SE E CONTINUE ASSISTINDO',
                            'motion': 'Exibição da tela de recomendações com molduras 16:9 para Ep 08 e Ep 02 com cantoneiras duplas 90°',
                            'sfx': 'Trilha ambiente resolutiva em fade-out suave + sfx_ui_alert_button_musical.mp3',
                            'narration': 'Se este dossiê revelou os bastidores ocultos de como o medo destruiu um império de cem anos, deixe o seu like neste vídeo. Comente abaixo o que você achou desta história: a Kodak mereceu a sua ruína? E inscreva-se no canal para acompanhar os próximos dossiês do poder. Continue assistindo às nossas investigações nas recomendações da tela.'
                        }
                    ]
                }
            ]
        }
    ]
}

def generate_html_document():
    acts_html = ""
    for act in EPISODE_DATA['acts']:
        scenes_html = ""
        for sc in act['scenes']:
            cuts_html = ""
            for cut in sc['cuts']:
                flash_badge = '<span class="flash-badge">⚡ FLASH KODAK</span>' if cut.get('flash') else ''
                cuts_html += f"""
                <div class="cut-card">
                    <div class="cut-preview">
                        <img class="cut-img" src="{cut['img']}" alt="{cut['id']}" onerror="this.src='https://placehold.co/1920x1080/1a1a24/ffc72c?text={cut['id']}';">
                        <span class="cut-badge">{cut['tag']}</span>
                        {flash_badge}
                        <span class="cut-time-badge">{cut['time']}</span>
                    </div>
                    <div class="cut-content">
                        <div class="cut-header">
                            <span class="cut-id">{cut['id'].upper()}</span>
                            <h4 class="cut-title">{cut['title']}</h4>
                        </div>
                        <div class="cut-hud">
                            <span class="hud-label">HUD / LOWER THIRD:</span>
                            <span class="hud-text">{cut['hud']}</span>
                        </div>
                        <div class="cut-specs">
                            <div class="spec-item"><span class="spec-label">MOVIMENTO & TRANSIÇÃO:</span> {cut['motion']}</div>
                            <div class="spec-item"><span class="spec-label">SOUND DESIGN:</span> {cut['sfx']}</div>
                        </div>
                        <div class="cut-narration">
                            <span class="narration-label">LOCUÇÃO NEURAL (PT-BR-ANTONIONEURAL):</span>
                            <p class="narration-text">"{cut['narration']}"</p>
                        </div>
                    </div>
                </div>
                """
            scenes_html += f"""
            <div class="scene-block">
                <div class="scene-header">
                    <span class="scene-number">CENA {sc['num']}</span>
                    <h3 class="scene-title">{sc['title']}</h3>
                    <span class="scene-time">{sc['time']}</span>
                </div>
                <div class="cuts-grid">
                    {cuts_html}
                </div>
            </div>
            """
        acts_html += f"""
        <div class="act-section" id="ato{act['num']}">
            <div class="act-banner">
                <img class="act-cover-img" src="{act['cover']}" alt="Capa Ato {act['num']}" onerror="this.src='https://placehold.co/1920x1080/0f141e/ffc72c?text=Capa+Ato+{act['num']}';">
                <div class="act-banner-overlay">
                    <div class="act-meta">
                        <span class="act-badge">ATO {act['num']}</span>
                        <span class="act-period">{act['period']}</span>
                    </div>
                    <h2 class="act-title">{act['title']}</h2>
                    <p class="act-desc">{act['desc']}</p>
                </div>
            </div>
            {scenes_html}
        </div>
        """

    html_content = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Códice Corporativo · Roteiro Técnico Visual · Episódio 09 (Kodak)</title>
    <style>
        @page {{
            size: A4 portrait;
            margin: 12mm 10mm 15mm 10mm;
            @bottom-right {{
                content: "Página " counter(page) " de " counter(pages);
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                font-size: 8pt;
                color: #94a3b8;
            }}
            @bottom-left {{
                content: "CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL";
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                font-size: 8pt;
                color: #e31837;
                font-weight: bold;
            }}
        }}

        body {{
            font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif;
            background-color: #080a0f;
            color: #e2e8f0;
            margin: 0;
            padding: 10px;
            font-size: 9pt;
            line-height: 1.35;
        }}

        /* HERO HEADER */
        .doc-header {{
            background: linear-gradient(135deg, #121824 0%, #080a0f 100%);
            border: 2px solid #ffc72c;
            border-radius: 8px;
            padding: 18px 24px;
            margin-bottom: 20px;
            page-break-after: avoid;
        }}

        .header-top {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 1px solid rgba(255, 199, 44, 0.4);
            padding-bottom: 10px;
            margin-bottom: 12px;
        }}

        .channel-brand {{
            font-size: 14pt;
            font-weight: 900;
            color: #ffc72c;
            letter-spacing: 1px;
        }}

        .confidential-stamp {{
            background: #e31837;
            color: #ffffff;
            font-size: 8pt;
            font-weight: 800;
            padding: 3px 8px;
            border-radius: 3px;
            letter-spacing: 1px;
        }}

        .hero-layout {{
            display: flex;
            gap: 20px;
            align-items: center;
        }}

        .hero-thumb {{
            width: 320px;
            height: 180px;
            object-fit: cover;
            border-radius: 6px;
            border: 2px solid #e31837;
            flex-shrink: 0;
        }}

        .hero-info {{
            flex-grow: 1;
        }}

        .meta-badge {{
            color: #ffc72c;
            font-weight: 700;
            font-size: 8pt;
            letter-spacing: 1.2px;
            margin-bottom: 4px;
        }}

        .doc-title {{
            font-size: 15pt;
            font-weight: 900;
            color: #ffffff;
            margin: 0 0 6px 0;
            line-height: 1.2;
        }}

        .doc-subtitle {{
            font-size: 9pt;
            color: #94a3b8;
            margin-bottom: 12px;
            line-height: 1.35;
        }}

        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(5, 1fr);
            gap: 8px;
        }}

        .stat-box {{
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 199, 44, 0.2);
            padding: 6px;
            border-radius: 4px;
            text-align: center;
        }}

        .stat-val {{
            font-weight: 800;
            font-size: 9.5pt;
            color: #ffc72c;
        }}

        .stat-lbl {{
            font-size: 6.5pt;
            color: #94a3b8;
            font-weight: 600;
            letter-spacing: 0.5px;
        }}

        /* ACT BANNER */
        .act-section {{
            margin-bottom: 25px;
            page-break-before: always;
        }}

        .act-section:first-of-type {{
            page-break-before: auto;
        }}

        .act-banner {{
            position: relative;
            border-radius: 6px;
            overflow: hidden;
            border: 2px solid #ffc72c;
            margin-bottom: 15px;
            background: #000;
        }}

        .act-cover-img {{
            width: 100%;
            height: 190px;
            object-fit: cover;
            display: block;
            opacity: 0.75;
        }}

        .act-banner-overlay {{
            position: absolute;
            bottom: 0;
            left: 0;
            right: 0;
            padding: 12px 18px;
            background: linear-gradient(0deg, rgba(8, 10, 15, 0.95) 0%, rgba(8, 10, 15, 0.4) 100%);
        }}

        .act-meta {{
            display: flex;
            gap: 10px;
            align-items: center;
            margin-bottom: 3px;
        }}

        .act-badge {{
            background: #e31837;
            color: #ffffff;
            font-size: 8pt;
            font-weight: 800;
            padding: 2px 6px;
            border-radius: 3px;
        }}

        .act-period {{
            color: #ffc72c;
            font-weight: 700;
            font-size: 8pt;
            letter-spacing: 0.8px;
        }}

        .act-title {{
            font-size: 14pt;
            font-weight: 900;
            color: #ffffff;
            margin: 2px 0;
        }}

        .act-desc {{
            font-size: 8.5pt;
            color: #cbd5e1;
            margin: 0;
        }}

        /* SCENE BLOCK */
        .scene-block {{
            margin-bottom: 15px;
            page-break-inside: avoid;
        }}

        .scene-header {{
            display: flex;
            align-items: center;
            gap: 8px;
            background: #121824;
            border-left: 4px solid #e31837;
            padding: 6px 12px;
            border-radius: 0 4px 4px 0;
            margin-bottom: 10px;
        }}

        .scene-number {{
            background: #ffc72c;
            color: #000000;
            font-weight: 800;
            font-size: 7.5pt;
            padding: 1px 5px;
            border-radius: 2px;
        }}

        .scene-title {{
            margin: 0;
            font-size: 10pt;
            font-weight: 800;
            color: #ffffff;
            flex-grow: 1;
        }}

        .scene-time {{
            font-size: 7.5pt;
            color: #94a3b8;
            font-weight: 600;
        }}

        /* CUTS GRID & CARD */
        .cuts-grid {{
            display: flex;
            flex-direction: column;
            gap: 12px;
        }}

        .cut-card {{
            display: flex;
            gap: 14px;
            background: #0f141e;
            border: 1px solid #1e293b;
            border-radius: 6px;
            padding: 10px;
            page-break-inside: avoid;
            position: relative;
            transition: transform 0.2s ease, border-color 0.2s ease;
        }}

        .cut-card:hover {{
            border-color: #ffc72c;
        }}

        .cut-preview {{
            position: relative;
            width: 240px;
            flex-shrink: 0;
            overflow: hidden;
            border-radius: 6px;
        }}

        .cut-img {{
            width: 100%;
            border-radius: 6px;
            border: 1px solid #334155;
            display: block;
        }}

        /* CAMERA FLASH STROBE ON HOVER */
        @keyframes cameraFlash {{
            0% {{ opacity: 0; }}
            15% {{ opacity: 0.95; background: #ffffff; }}
            100% {{ opacity: 0; }}
        }}

        .cut-preview:hover::after {{
            content: "";
            position: absolute;
            top: 0; left: 0; right: 0; bottom: 0;
            border-radius: 6px;
            animation: cameraFlash 0.35s ease-out forwards;
            pointer-events: none;
        }}

        .cut-badge {{
            position: absolute;
            top: 6px;
            left: 6px;
            background: rgba(0, 0, 0, 0.85);
            color: #ffc72c;
            border: 1px solid #ffc72c;
            font-size: 7pt;
            font-weight: 700;
            padding: 2px 6px;
            border-radius: 3px;
        }}

        .flash-badge {{
            position: absolute;
            top: 6px;
            right: 6px;
            background: #e31837;
            color: #ffffff;
            border: 1px solid #ffc72c;
            font-size: 6.5pt;
            font-weight: 800;
            padding: 2px 5px;
            border-radius: 3px;
            letter-spacing: 0.5px;
            box-shadow: 0 0 8px rgba(255, 199, 44, 0.6);
        }}

        .cut-time-badge {{
            position: absolute;
            bottom: 6px;
            right: 6px;
            background: rgba(0, 0, 0, 0.85);
            color: #ffffff;
            font-size: 7pt;
            padding: 2px 6px;
            border-radius: 3px;
        }}

        .cut-content {{
            flex-grow: 1;
            display: flex;
            flex-direction: column;
            gap: 6px;
        }}

        .cut-header {{
            display: flex;
            align-items: center;
            gap: 8px;
        }}

        .cut-id {{
            background: #e31837;
            color: #ffffff;
            font-weight: 800;
            font-size: 8pt;
            padding: 1px 6px;
            border-radius: 3px;
        }}

        .cut-title {{
            margin: 0;
            font-size: 11pt;
            color: #ffffff;
        }}

        .cut-hud {{
            background: rgba(0, 0, 0, 0.4);
            border-left: 2px solid #ffc72c;
            padding: 4px 8px;
            border-radius: 0 4px 4px 0;
            font-size: 8pt;
        }}

        .hud-label {{
            color: #ffc72c;
            font-weight: 700;
            margin-right: 4px;
        }}

        .hud-text {{
            color: #e2e8f0;
            font-family: monospace;
        }}

        .cut-specs {{
            display: flex;
            flex-direction: column;
            gap: 2px;
            background: rgba(15, 23, 42, 0.6);
            padding: 6px 8px;
            border-radius: 4px;
            font-size: 8pt;
        }}

        .spec-item {{
            color: #cbd5e1;
        }}

        .spec-label {{
            color: #94a3b8;
            font-weight: 700;
            font-size: 7.5pt;
        }}

        .cut-narration {{
            background: rgba(227, 24, 55, 0.1);
            border-left: 3px solid #ffc72c;
            padding: 8px 10px;
            border-radius: 0 6px 6px 0;
            margin-top: 4px;
        }}

        .narration-label {{
            display: block;
            font-size: 7pt;
            font-weight: 800;
            color: #ffc72c;
            letter-spacing: 0.8px;
            margin-bottom: 2px;
        }}

        .narration-text {{
            margin: 0;
            font-size: 9.5pt;
            color: #f8fafc;
            font-style: italic;
            line-height: 1.4;
        }}
    </style>
</head>
<body>

    <!-- HERO HEADER -->
    <div class="doc-header">
        <div class="header-top">
            <span class="channel-brand">🏛️ CÓDICE CORPORATIVO</span>
            <span class="confidential-stamp">ARQUIVO CONFIDENCIAL · CASO EASTMAN KODAK</span>
        </div>
        <div class="hero-layout">
            <img class="hero-thumb" src="{EPISODE_DATA['hero_image']}" alt="Thumbnail Oficial Ep 09" onerror="this.src='https://placehold.co/1920x1080/121824/ffc72c?text=Capa+Episodio+09';">
            <div class="hero-info">
                <div class="meta-badge">{EPISODE_DATA['meta_badge']}</div>
                <h1 class="doc-title">{EPISODE_DATA['title']}</h1>
                <div class="doc-subtitle">{EPISODE_DATA['subtitle']}</div>
                <div class="stats-grid">
                    <div class="stat-box">
                        <div class="stat-val">{EPISODE_DATA['stats']['duration']}</div>
                        <div class="stat-lbl">DURAÇÃO ESTIMADA</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-val">{EPISODE_DATA['stats']['acts']} ATOS</div>
                        <div class="stat-lbl">ESTRUTURA DRAMÁTICA</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-val">{EPISODE_DATA['stats']['scenes']} CENAS</div>
                        <div class="stat-lbl">DIVISÕES NARRATIVAS</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-val">{EPISODE_DATA['stats']['cuts']} CORTES</div>
                        <div class="stat-lbl">SHOTS INDIVIDUAIS</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-val">⚡ FLASH STROBE</div>
                        <div class="stat-lbl">TRANSIÇÃO KODAK</div>
                    </div>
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
    print("📄 Compilando Roteiro Visual em PDF com todas as 35 imagens e efeito Flash Kodak (Chrome Headless)...")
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
        print(f"🎉 PDF Visual Completo compilado com sucesso: {PDF_OUT.name} ({size_mb:.2f} MB)")
        return PDF_OUT
    return None

def main():
    html_p = generate_html_document()
    compile_pdf(html_p)

if __name__ == "__main__":
    main()
