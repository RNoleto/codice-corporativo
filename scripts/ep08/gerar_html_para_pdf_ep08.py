"""
Gerador de HTML Completo para PDF & Showcase · Episódio 08: Sony vs. Nintendo
Códice Corporativo
Gera o Showcase Interativo HTML e o PDF diagramado com todas as 23 imagens reais/procedimentais,
timestamps precisos, notas de movimento Ken Burns, sound design, HUDs e locução integral.
"""

import sys
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep08"
HTML_OUT = BASE_DIR / "roteiro_visual_ep08_para_pdf.html"
PDF_OUT = BASE_DIR / "A_Traicao_Que_Criou_o_PlayStation_Roteiro_Visual.pdf"
SHOWCASE_HTML = BASE_DIR / "a-traicao-que-criou-o-playstation.html"

EPISODE_DATA = {   'acts': [   {   'cover': 'producao/ep08/capas/capa_ato1.jpg',
                    'desc': 'O engenheiro renegado Ken Kutaragi, o chip SPC700 do Super Nintendo e a aliança '
                            'improvável entre Tóquio e Quioto.',
                    'num': 1,
                    'period': 'PERÍODO HISTÓRICO: 1988 – 1990',
                    'scenes': [   {   'cuts': [   {   'hud': 'TÓQUIO, JAPÃO · 1988 | KEN KUTARAGI · ENGENHEIRO DE '
                                                             'PESQUISA DA SONY',
                                                      'id': 'c1_a',
                                                      'img': 'producao/ep08/imagens/c1_a.jpg',
                                                      'motion': 'Ken Burns Zoom In sutil (1.00 -> 1.05) focado no '
                                                                'olhar do jovem engenheiro',
                                                      'narration': 'No final dos anos oitenta, a Sony era o império '
                                                                   'indiscutível da eletrônica mundial, mas '
                                                                   'considerava os videogames um mero brinquedo '
                                                                   'infantil. Nos laboratórios secretos de Tóquio, no '
                                                                   'entanto, um jovem engenheiro chamado Ken Kutaragi '
                                                                   'enxergou o futuro muito antes de seus próprios '
                                                                   'chefes.',
                                                      'sfx': 'sfx_whoosh_medium_transition.mp3 (0.45s) + '
                                                             'sfx_boom_low_hit_sub.mp3 (0.75s)',
                                                      'tag': 'ACERVO HISTÓRICO · FACE-FIRST',
                                                      'time': '00:00 — 00:09 (9.0s)',
                                                      'title': 'Ken Kutaragi no Laboratório de Pesquisa'},
                                                  {   'hud': 'HARDWARE DE ÁUDIO · SONY SPC700 | O CHIP REVOLUCIONÁRIO '
                                                             'DO SUPER FAMICOM',
                                                      'id': 'c1_b',
                                                      'img': 'producao/ep08/imagens/c1_b.jpg',
                                                      'motion': 'Pan diagonal revelando conectores de cobre e a '
                                                                'inscrição SONY no silício',
                                                      'narration': 'Em segredo absoluto, Kutaragi projetou o '
                                                                   'processador de som que tornaria o Super Nintendo '
                                                                   'lendário. Quando a diretoria da Sony descobriu a '
                                                                   'consultoria para um concorrente, ele quase foi '
                                                                   'demitido sumariamente por insubordinação.',
                                                      'sfx': 'sfx_boom_low_hit_sub.mp3 (1.20s) no impacto da revelação '
                                                             'do chip secreto',
                                                      'tag': 'HARDWARE REVOLUCIONÁRIO',
                                                      'time': '00:09 — 00:18 (8.5s)',
                                                      'title': 'O Processador de Áudio Sony SPC700'},
                                                  {   'hud': 'SUPER NINTENDO · 1990 | O FENÔMENO GLOBAL DOS 16-BITS DE '
                                                             'QUIOTO',
                                                      'id': 'c1_c',
                                                      'img': 'producao/ep08/imagens/c1_c.jpg',
                                                      'motion': 'Corte de vídeo gameplay clássico em 1080p sem áudio '
                                                                'original com Documentary Canvas',
                                                      'narration': 'O Super Nintendo conquistou o planeta com uma '
                                                                   'fidelidade acústica jamais ouvida. E por trás '
                                                                   'daquela melodia orquestrada nos lares de milhões '
                                                                   'de crianças, estava a tecnologia patenteada da '
                                                                   'Sony que Quioto precisava para vencer a Sega.',
                                                      'sfx': 'sfx_whoosh_medium_transition.mp3 (0.30s)',
                                                      'tag': 'VÍDEO B-ROLL · GAMEPLAY 16-BITS',
                                                      'time': '00:18 — 00:27 (9.0s)',
                                                      'title': 'Super Nintendo & Super Mario World'},
                                                  {   'hud': 'ESQUERDA: NORIO OHGA (CEO SONY) | DIREITA: HIROSHI '
                                                             'YAMAUCHI (PRESIDENTE NINTENDO)',
                                                      'id': 'c1_d',
                                                      'img': 'producao/ep08/imagens/c1_d.jpg',
                                                      'motion': 'Drift horizontal sutil com linha divisória de choque '
                                                                'carmim e ouro',
                                                      'narration': 'Foi o presidente da Sony, Norio Ohga, quem '
                                                                   'interveio pessoalmente. Ohga reconheceu a '
                                                                   'genialidade de Kutaragi e autorizou um acordo '
                                                                   'histórico com Hiroshi Yamauchi, o temido imperador '
                                                                   'de Quioto: a Sony forneceria o som, e em troca, '
                                                                   'desenvolveria o futuro leitor de CD do console.',
                                                      'sfx': 'sfx_heartbeat_muffled_tension.mp3 (1.50s) marcando o '
                                                             'pacto entre as duas lendas',
                                                      'tag': 'DUELO ARQUETÍPICO 50/50',
                                                      'time': '00:27 — 00:36 (9.0s)',
                                                      'title': 'Split-Screen 50/50: Norio Ohga vs. Hiroshi Yamauchi'},
                                                  {   'hud': 'PROTÓTIPO HISTÓRICO · 1989 | PROJETO "PLAY STATION" '
                                                             '(DUAL DRIVE CD-ROM)',
                                                      'id': 'c1_e',
                                                      'img': 'producao/ep08/imagens/c1_e.jpg',
                                                      'motion': 'Zoom Out revelando o lendário console híbrido com '
                                                                'entrada para cartuchos e CD',
                                                      'narration': 'Nascia o projeto "Play Station". A máquina uniria '
                                                                   'o poder dos cartuchos da Nintendo à imensa '
                                                                   'capacidade de armazenamento dos discos ópticos da '
                                                                   'Sony. Mas nos contratos jurídicos assinados à '
                                                                   'meia-noite, escondia-se uma armadilha fatal.',
                                                      'sfx': 'sfx_camera_shutter_click.mp3 (1.00s)',
                                                      'tag': 'ACERVO HISTÓRICO ORIGINAL',
                                                      'time': '00:36 — 00:45 (8.5s)',
                                                      'title': 'O Protótipo Híbrido: Nintendo Play Station'},
                                                  {   'hud': 'DETALHE FORENSE · 1989 | A MARCA SONY GRAVADA SOBRE O '
                                                             'DESIGN NINTENDO',
                                                      'id': 'c1_f',
                                                      'img': 'producao/ep08/imagens/c1_f.jpg',
                                                      'motion': 'Pan lateral revelando as marcas Sony e Nintendo '
                                                                'gravadas lado a lado',
                                                      'narration': 'Para o mundo, era a fusão perfeita de dois titãs. '
                                                                   'Para Hiroshi Yamauchi, no entanto, aquele logotipo '
                                                                   'da Sony em relevo na sua carcaça logo se tornaria '
                                                                   'a maior ameaça à soberania de Quioto.',
                                                      'sfx': 'sfx_boom_low_hit_sub.mp3 (1.50s)',
                                                      'tag': 'MACRO DETALHE FORENSE',
                                                      'time': '00:45 — 00:54 (8.5s)',
                                                      'title': 'Close Frontal: Sony & Nintendo no Mesmo Plástico'}],
                                      'num': '01',
                                      'time': '00:00 — 00:54',
                                      'title': 'O Engenheiro Rebelde e o Chip Secreto'}],
                    'time': '00:00 — 00:54',
                    'title': 'O Pacto Secreto & A Ilusão do CD'},
                {   'cover': 'producao/ep08/capas/capa_ato2.jpg',
                    'desc': 'A CES de 1991, o anúncio triunfal da Sony às 9h, a coletiva traidora da Nintendo com a '
                            'Philips e o choque mundial da traição.',
                    'num': 2,
                    'period': 'PERÍODO HISTÓRICO: JUNHO DE 1991',
                    'scenes': [   {   'cuts': [   {   'hud': 'ANÁLISE JURÍDICA · QUIOTO | A CLÁUSULA FATAL: DIREITOS '
                                                             'MUNDIAIS DO SUPER DISC',
                                                      'id': 'c2_a',
                                                      'img': 'producao/ep08/imagens/c2_a.jpg',
                                                      'motion': 'Traço animado de marca-texto amarelo sobre a cláusula '
                                                                '8.2 de licenciamento da Sony',
                                                      'narration': 'Meses antes do lançamento, a diretoria jurídica da '
                                                                   'Nintendo percebeu o erro que havia cometido. Uma '
                                                                   'cláusula redigida por Kutaragi garantia à Sony o '
                                                                   'controle exclusivo sobre o licenciamento e a '
                                                                   'fabricação de qualquer software em disco.',
                                                      'sfx': 'sfx_paper_slide_handle_movement.mp3 (0.40s) + '
                                                             'sfx_marker_highlighter_drag.mp3 (1.80s)',
                                                      'tag': 'EVIDÊNCIA FORENSE · HIGHLIGHTER',
                                                      'time': '00:54 — 01:03 (8.5s)',
                                                      'title': 'O Contrato de 1988 & A Cláusula Fatal'},
                                                  {   'hud': 'REDMOND, WASHINGTON · MAIO DE 1991 | HOWARD LINCOLN '
                                                             '(CHAIRMAN NINTENDO OF AMERICA)',
                                                      'id': 'c2_b',
                                                      'img': 'producao/ep08/imagens/c2_b.jpg',
                                                      'motion': 'Zoom In solene no estrategista jurídico de Hiroshi '
                                                                'Yamauchi',
                                                      'narration': 'Para Yamauchi, isso significava ceder o trono do '
                                                                   'seu império. Em vez de renegociar abertamente, ele '
                                                                   'ordenou uma emboscada internacional. Seus generais '
                                                                   'nos Estados Unidos, Howard Lincoln e Minoru '
                                                                   'Arakawa, foram convocados para uma missão '
                                                                   'confidencial.',
                                                      'sfx': 'sfx_typewriter_vintage_typing.mp3 (1.20s)',
                                                      'tag': 'GABINETE EXECUTIVO NOA',
                                                      'time': '01:03 — 01:12 (8.5s)',
                                                      'title': 'Howard Lincoln & Minoru Arakawa'},
                                                  {   'hud': 'EINDHOVEN, HOLANDA · 1991 | O PACTO SECRETO COM A MAIOR '
                                                             'RIVAL DA SONY',
                                                      'id': 'c2_c',
                                                      'img': 'producao/ep08/imagens/c2_c.jpg',
                                                      'motion': 'Pan vertical revelando a tecnologia Philips CD-i',
                                                      'narration': 'Lincoln e Arakawa voaram em segredo absoluto para '
                                                                   'a Europa. Em reuniões fechadas em Eindhoven, '
                                                                   'selaram uma nova aliança pelas costas dos '
                                                                   'parceiros de Tóquio com a maior concorrente '
                                                                   'mundial da Sony: a holandesa Philips.',
                                                      'sfx': 'sfx_heartbeat_muffled_tension.mp3 (1.00s)',
                                                      'tag': 'ALIANÇA SECRETA NA EUROPA',
                                                      'time': '01:12 — 01:20 (8.5s)',
                                                      'title': 'A Conexão Holandesa: Sede da Philips'},
                                                  {   'hud': 'CES CHICAGO · 2 DE JUNHO DE 1991 (09:00) | SONY '
                                                             'APRESENTA O PLAY STATION AO MUNDO',
                                                      'id': 'c2_d',
                                                      'img': 'producao/ep08/imagens/c2_d.jpg',
                                                      'motion': 'Pan cinematográfico capturando o estande triunfal da '
                                                                'Sony',
                                                      'narration': 'Na manhã de dois de junho de 1991, na Consumer '
                                                                   'Electronics Show de Chicago, a Sony subiu ao '
                                                                   'palco. Confiantes e sorridentes, os executivos de '
                                                                   'Tóquio anunciaram ao mundo o nascimento do Play '
                                                                   'Station, celebrando uma união eterna com a '
                                                                   'Nintendo.',
                                                      'sfx': 'sfx_camera_shutter_click.mp3 (1.00s e 2.50s)',
                                                      'tag': 'O ANÚNCIO DA ILUSÃO (09:00)',
                                                      'time': '01:20 — 01:29 (9.0s)',
                                                      'title': 'CES de Chicago · 2 de Junho de 1991'},
                                                  {   'hud': 'MCCORMICK PLACE · CHICAGO | O PROTÓTIPO EXIBIDO SOB '
                                                             'FLASHES DA IMPRENSA',
                                                      'id': 'c2_e',
                                                      'img': 'producao/ep08/imagens/c2_e.jpg',
                                                      'motion': 'Zoom In lento no console Play Station cercado de '
                                                                'repórteres',
                                                      'narration': 'A imprensa mundial colocou a Sony na manchete dos '
                                                                   'cadernos de tecnologia. Mal sabiam eles que, a '
                                                                   'poucos metros daquele estande, a liderança da '
                                                                   'Nintendo preparava a guilhotina corporativa.',
                                                      'sfx': 'sfx_heartbeat_muffled_tension.mp3 (1.20s)',
                                                      'tag': 'BASTIDORES DA CONVENÇÃO',
                                                      'time': '01:29 — 01:38 (8.5s)',
                                                      'title': 'A Calmaria Antes da Execução'},
                                                  {   'hud': '3 DE JUNHO DE 1991 (09:00) | A COLETIVA TRAIDORA: '
                                                             'NINTENDO ROMPE COM A SONY',
                                                      'id': 'c2_f',
                                                      'img': 'producao/ep08/imagens/c2_f.jpg',
                                                      'motion': 'Texto da fala oficial digitado na tela caractere por '
                                                                'caractere sobre a imagem do orador',
                                                      'narration': 'Vinte e quatro horas depois, no mesmo salão, '
                                                                   'Howard Lincoln subiu ao palco. E sem avisar a '
                                                                   "Sony, anunciou: 'A Nintendo escolheu a Philips "
                                                                   'como parceira para desenvolver a tecnologia de '
                                                                   "CD'. O contrato com a Sony estava rasgado em "
                                                                   'público.',
                                                      'sfx': 'sfx_typewriter_vintage_typing.mp3 (0.0s - 3.5s) + '
                                                             'sfx_boom_low_hit_sub.mp3 (4.0s)',
                                                      'tag': 'FALA ANIMADA · TYPEWRITER KINETIC',
                                                      'time': '01:38 — 01:47 (9.0s)',
                                                      'title': 'A Coletiva Traidora: Howard Lincoln'},
                                                  {   'hud': 'IMPRENSA MUNDIAL · 4 DE JUNHO DE 1991 | NINTENDO CHOCA A '
                                                             'INDÚSTRIA NA CES',
                                                      'id': 'c2_g',
                                                      'img': 'producao/ep08/imagens/c2_g.jpg',
                                                      'motion': 'Zoom In dramático na manchete de primeira página do '
                                                                'jornal de Chicago',
                                                      'narration': 'Foi o maior tapa corporativo da história da '
                                                                   'tecnologia. Os jornais de Wall Street e Tóquio '
                                                                   'estamparam o choque. A Nintendo havia humilhado '
                                                                   'abertamente o maior conglomerado eletrônico do '
                                                                   'planeta diante de toda a imprensa mundial.',
                                                      'sfx': 'sfx_paper_slide_handle_movement.mp3 (0.30s) + '
                                                             'sfx_boom_low_hit_sub.mp3 (2.00s)',
                                                      'tag': 'REPERCUSSÃO INTERNACIONAL',
                                                      'time': '01:47 — 01:56 (8.5s)',
                                                      'title': 'Manchete de Choque: Chicago Tribune'},
                                                  {   'hud': 'SAGUÃO DA CES · CHICAGO | O SILÊNCIO ATÔNITO DOS '
                                                             'EXECUTIVOS DA SONY',
                                                      'id': 'c2_h',
                                                      'img': 'producao/ep08/imagens/c2_h.jpg',
                                                      'motion': 'Zoom Out melancólico capturando o isolamento dos '
                                                                'executivos no salão',
                                                      'narration': 'No código de honra japonês, quebrar um acordo em '
                                                                   'solo estrangeiro não foi apenas um litígio '
                                                                   'comercial. Foi uma perda pública de honra, um '
                                                                   'insulto deliberado que a liderança da Sony jamais '
                                                                   'esqueceria.',
                                                      'sfx': 'sfx_heartbeat_muffled_tension.mp3 (1.00s)',
                                                      'tag': 'DESONRA CORPORATIVA',
                                                      'time': '01:56 — 02:04 (8.5s)',
                                                      'title': 'A Perda de Honra (Mentsu)'}],
                                      'num': '02',
                                      'time': '00:54 — 02:04',
                                      'title': 'A Emboscada na Feira de Eletrônicos'}],
                    'time': '00:54 — 02:04',
                    'title': 'A Humilhação Pública de Chicago'},
                {   'cover': 'producao/ep08/capas/capa_ato3.jpg',
                    'desc': 'A fúria de Kutaragi, o desafio ao conselho e a ordem de guerra de Norio Ohga.',
                    'num': 3,
                    'period': 'PERÍODO HISTÓRICO: 1992 – 1993',
                    'scenes': [   {   'cuts': [   {   'hud': 'TÓQUIO, JAPÃO · 1992 | QUARTEL-GENERAL CORPORATIVO DA '
                                                             'SONY',
                                                      'id': 'c3_a',
                                                      'img': 'producao/ep08/imagens/c3_a.jpg',
                                                      'motion': 'Pan vertical revelando a torre imponente da sede de '
                                                                'Shinagawa',
                                                      'narration': 'De volta a Tóquio, o clima na sede da Sony era de '
                                                                   'velório e fúria. A diretoria tradicional queria se '
                                                                   'curvar, cancelar qualquer ambição no mercado de '
                                                                   'jogos e fingir que a traição de Chicago nunca '
                                                                   'havia acontecido.',
                                                      'sfx': 'sfx_whoosh_medium_transition.mp3 (0.45s)',
                                                      'tag': 'QUARTEL-GENERAL EM TÓQUIO',
                                                      'time': '02:04 — 02:13 (8.5s)',
                                                      'title': 'Sede da Sony em Gotenyama (Shinagawa)'},
                                                  {   'hud': 'SEDE DA SONY · SHINAGAWA | REUNIÃO DE EMERGÊNCIA DA '
                                                             'DIRETORIA EXECUTIVA',
                                                      'id': 'c3_b',
                                                      'img': 'producao/ep08/imagens/c3_b.jpg',
                                                      'motion': 'Pan horizontal nos semblantes rígidos dos diretores '
                                                                'veteranos',
                                                      'narration': 'Os diretores seniores exigiam a demissão imediata '
                                                                   'de Kutaragi por ter colocado o prestígio da '
                                                                   'empresa em risco. Para eles, a Sony pertencia ao '
                                                                   'mercado nobre de televisores e reprodutores de '
                                                                   'áudio, não ao submundo dos videogames.',
                                                      'sfx': 'sfx_boom_low_hit_sub.mp3 (1.20s)',
                                                      'tag': 'CONFLITO NO CONSELHO SENIOR',
                                                      'time': '02:13 — 02:22 (8.5s)',
                                                      'title': 'A Reunião de Emergência do Conselho'},
                                                  {   'hud': 'LABORATÓRIO SONY · 1992 | ARQUITETURA DE 32 BITS & '
                                                             'GRÁFICOS POLIGONAIS',
                                                      'id': 'c3_c',
                                                      'img': 'producao/ep08/imagens/c3_c.jpg',
                                                      'motion': 'Zoom In nas estações de desenvolvimento 3D',
                                                      'narration': 'Convocado ao centro da sala, Ken Kutaragi não se '
                                                                   'desculpou. Pelo contrário: ele colocou na mesa os '
                                                                   'projetos de uma arquitetura gráfica revolucionária '
                                                                   'de trinta e dois bits, capaz de renderizar '
                                                                   'polígonos tridimensionais em tempo real.',
                                                      'sfx': 'sfx_ui_alert_button_musical.mp3 (1.00s)',
                                                      'tag': 'ESTAÇÃO SILICON GRAPHICS 3D',
                                                      'time': '02:22 — 02:31 (8.5s)',
                                                      'title': 'A Revolução Gráfica dos 32 Bits'},
                                                  {   'hud': "KEN KUTARAGI · O DESAFIO AO CONSELHO | 'VAMOS ENGOLIR A "
                                                             "HUMILHAÇÃO?'",
                                                      'id': 'c3_d',
                                                      'img': 'producao/ep08/imagens/c3_d.jpg',
                                                      'motion': 'Texto da fala desafiadora digitado na tela em caixa '
                                                                'com cantoneiras douradas',
                                                      'narration': 'Kutaragi olhou nos olhos dos diretores mais velhos '
                                                                   "e disparou a frase que calou a sala: 'Nós vamos "
                                                                   'simplesmente engolir o que a Nintendo fez conosco '
                                                                   'e sair de cabeça baixa? Se vocês recuarem agora, a '
                                                                   "Sony será ridicularizada para sempre.'",
                                                      'sfx': 'sfx_typewriter_vintage_typing.mp3 (0.0s - 3.2s) + '
                                                             'sfx_heartbeat_muffled_tension.mp3 (3.5s)',
                                                      'tag': 'FALA ANIMADA · TYPEWRITER KINETIC',
                                                      'time': '02:31 — 02:40 (9.0s)',
                                                      'title': 'O Desafio aos Diretores: Ken Kutaragi'},
                                                  {   'hud': "NORIO OHGA (CEO SONY) | A ORDEM HISTÓRICA: 'FAÇA, "
                                                             "KUTARAGI. DERROTE-OS.'",
                                                      'id': 'c3_e',
                                                      'img': 'producao/ep08/imagens/c3_e.jpg',
                                                      'motion': 'Ordem de guerra de Ohga digitada em letras carmim e '
                                                                'ouro sobre seu retrato solene',
                                                      'narration': 'Norio Ohga bateu com a mão fechada na mesa de '
                                                                   'mogno. O CEO da Sony tomou a decisão definitiva: '
                                                                   "'Se não podemos fazer com a Nintendo, faremos "
                                                                   'sozinhos. Vá em frente, Kutaragi. Construa a sua '
                                                                   "máquina e derrote-os.'",
                                                      'sfx': 'sfx_boom_low_hit_sub.mp3 (2.00s) com decaimento sísmico',
                                                      'tag': 'FALA ANIMADA · TYPEWRITER KINETIC',
                                                      'time': '02:40 — 02:49 (9.0s)',
                                                      'title': 'A Ordem de Guerra de Norio Ohga'},
                                                  {   'hud': 'TÓQUIO · 1994 | A HISTÓRICA DEMO DO DINOSSAURO T-REX EM '
                                                             'TEMPO REAL',
                                                      'id': 'c3_f',
                                                      'img': 'producao/ep08/imagens/c3_f.jpg',
                                                      'motion': 'Vídeo/imagem da cabeça do T-Rex poligonal em tempo '
                                                                'real girando sob luzes dinâmicas',
                                                      'narration': 'Em segredo, a equipe de Kutaragi criou a célebre '
                                                                   'demo do T-Rex tridimensional. Quando os executivos '
                                                                   'viram o dinossauro rugir na tela sem engasgos com '
                                                                   'iluminação dinâmica, perceberam que a era dos '
                                                                   'jogos bidimensionais havia acabado.',
                                                      'sfx': 'sfx_ui_alert_button_musical.mp3 (1.50s)',
                                                      'tag': 'VÍDEO B-ROLL · MARCO HISTÓRICO 3D',
                                                      'time': '02:49 — 02:58 (9.0s)',
                                                      'title': 'A Demo Tecnológica do T-Rex 3D (1994)'},
                                                  {   'hud': 'NOVEMBRO DE 1993 · TÓQUIO | CRIAÇÃO DA SONY COMPUTER '
                                                             'ENTERTAINMENT (SCE)',
                                                      'id': 'c3_g',
                                                      'img': 'producao/ep08/imagens/c3_g.jpg',
                                                      'motion': 'Zoom Out revelando a máquina PlayStation cinza pronta '
                                                                'para produção',
                                                      'narration': 'Para proteger Kutaragi da burocracia corporativa, '
                                                                   'Ohga criou a Sony Computer Entertainment fora da '
                                                                   'sede principal. Não se tratava de criar um '
                                                                   'videogame qualquer; era uma cruzada de honra para '
                                                                   'destruir a hegemonia da Nintendo.',
                                                      'sfx': 'sfx_boom_low_hit_sub.mp3 (1.50s)',
                                                      'tag': 'A CRIAÇÃO DA DIVISÃO DE GUERRA',
                                                      'time': '02:58 — 03:07 (8.5s)',
                                                      'title': 'Fundação da Sony Computer Entertainment'}],
                                      'num': '03',
                                      'time': '02:04 — 03:07',
                                      'title': 'A Decisão de Guerra do Conselho'}],
                    'time': '02:04 — 03:07',
                    'title': 'A Sala de Guerra em Tóquio'},
                {   'cover': 'producao/ep08/capas/capa_ato4.jpg',
                    'desc': 'A soberba de Yamauchi e a deserção histórica de Final Fantasy VII.',
                    'num': 4,
                    'period': 'PERÍODO HISTÓRICO: 1994 – 1996',
                    'scenes': [   {   'cuts': [   {   'hud': 'QUIOTO · A DECISÃO DE YAMAUCHI | A PERMANÊNCIA NOS '
                                                             'CARTUCHOS DE PLÁSTICO',
                                                      'id': 'c4_a',
                                                      'img': 'producao/ep08/imagens/c4_a.jpg',
                                                      'motion': 'Zoom In lento nos óculos escuros e semblante '
                                                                'inflexível de Yamauchi',
                                                      'narration': 'Em Quioto, a Nintendo ria das movimentações da '
                                                                   'Sony. Confiando na liderança absoluta de mercado, '
                                                                   'Hiroshi Yamauchi insistia que os discos ópticos '
                                                                   'eram frágeis e tinham tempos de carregamento '
                                                                   'intoleráveis para jogos de ação.',
                                                      'sfx': 'sfx_camera_shutter_click.mp3 (1.20s)',
                                                      'tag': 'SOBERBA EM QUIOTO',
                                                      'time': '03:07 — 03:16 (8.5s)',
                                                      'title': 'Hiroshi Yamauchi & A Defesa dos Cartuchos'},
                                                  {   'hud': "HIROSHI YAMAUCHI | 'OS CDS SÃO LENTOS DEMAIS. O FUTURO É "
                                                             "O CARTUCHO.'",
                                                      'id': 'c4_b',
                                                      'img': 'producao/ep08/imagens/c4_b.jpg',
                                                      'motion': 'Declaração de Yamauchi digitada na tela sobre seu '
                                                                'retrato com cantoneiras carmim',
                                                      'narration': "Yamauchi declarou à imprensa japonesa: 'Os CDs são "
                                                                   'lentos demais para jogos rápidos. O futuro '
                                                                   "continuará nos cartuchos de silício.' Mal sabia "
                                                                   'ele que estava assinando a sentença de morte da '
                                                                   'liderança da sua empresa.',
                                                      'sfx': 'sfx_typewriter_vintage_typing.mp3 (0.0s - 3.2s) + '
                                                             'sfx_boom_low_hit_sub.mp3 (3.8s)',
                                                      'tag': 'FALA ANIMADA · TYPEWRITER KINETIC',
                                                      'time': '03:16 — 03:25 (9.0s)',
                                                      'title': 'A Declaração Arrogante de Yamauchi'},
                                                  {   'hud': 'LOGÍSTICA INDUSTRIAL | CARTUCHO: US$ 30 (3 MESES) VS. '
                                                             'CD: US$ 1,50 (7 DIAS)',
                                                      'id': 'c4_c',
                                                      'img': 'producao/ep08/imagens/c4_c.jpg',
                                                      'motion': 'Comparativo 50/50 destacando a discrepância absurda '
                                                                'de custos de produção',
                                                      'narration': 'Era um abismo econômico brutal. Fabricar um '
                                                                   'cartucho de silício da Nintendo custava trinta '
                                                                   'dólares e exigia encomendar com três meses de '
                                                                   'antecedência. Prensas de CD da Sony estampavam '
                                                                   'discos por apenas um dólar e meio em sete dias.',
                                                      'sfx': 'sfx_paper_slide_handle_movement.mp3 (0.80s) + '
                                                             'sfx_boom_low_hit_sub.mp3 (2.00s)',
                                                      'tag': 'O ABISMO INDUSTRIAL',
                                                      'time': '03:25 — 03:34 (8.5s)',
                                                      'title': 'Split-Screen: Cartucho US$ 30 vs. CD US$ 1,50'},
                                                  {   'hud': 'TÓQUIO · ESTÚDIO SQUARESOFT | HIRONOBU SAKAGUCHI & OS '
                                                             'LIMITES DO NINTENDO 64',
                                                      'id': 'c4_d',
                                                      'img': 'producao/ep08/imagens/c4_d.jpg',
                                                      'motion': 'Zoom In no criador de Final Fantasy em reunião '
                                                                'criativa',
                                                      'narration': 'Para as produtoras independentes, essa margem era '
                                                                   'a diferença entre o lucro milionário e a falência. '
                                                                   'A lendária Squaresoft, joia da coroa da Nintendo, '
                                                                   'tentou colocar seu projeto cinematográfico no '
                                                                   'cartucho do N64 e percebeu que a conta não '
                                                                   'fechava.',
                                                      'sfx': 'sfx_heartbeat_muffled_tension.mp3 (1.20s)',
                                                      'tag': 'A REBELIÃO DOS ESTÚDIOS',
                                                      'time': '03:34 — 03:43 (8.5s)',
                                                      'title': 'Hironobu Sakaguchi & A Equipe da Square'},
                                                  {   'hud': 'FINAL FANTASY VII · 1997 | O GOLPE MORTAL NA HEGEMONIA '
                                                             'DA NINTENDO',
                                                      'id': 'c4_e',
                                                      'img': 'producao/ep08/imagens/c4_e.jpg',
                                                      'motion': 'Corte de vídeo FMV de abertura com Cloud descendo do '
                                                                'trem com a Buster Sword',
                                                      'narration': 'Em janeiro de 1996, a Square quebrou seu contrato '
                                                                   'com a Nintendo e assinou exclusividade com a Sony '
                                                                   'para lançar Final Fantasy VII em três CDs. '
                                                                   'Yamauchi ficou tão furioso que jurou banir a '
                                                                   'Square de Quioto para sempre. Mas o estrago estava '
                                                                   'feito.',
                                                      'sfx': 'sfx_ui_alert_button_musical.mp3 (1.00s) + '
                                                             'sfx_boom_low_hit_sub.mp3 (2.50s)',
                                                      'tag': 'VÍDEO B-ROLL · CINEMÁTICA MIDGAR',
                                                      'time': '03:43 — 03:52 (9.5s)',
                                                      'title': 'A Fuga Histórica de Final Fantasy VII'},
                                                  {   'hud': 'E3 1995 · LOS ANGELES | SEGA ANUNCIA O SATURN DE '
                                                             'SURPRESA POR US$ 399',
                                                      'id': 'c4_f',
                                                      'img': 'producao/ep08/imagens/c4_f.jpg',
                                                      'motion': 'Pan no console Sega Saturn revelando a concorrência '
                                                                'desesperada',
                                                      'narration': 'Na primeira feira E3 de 1995 em Los Angeles, a '
                                                                   'Sega tentou atropelar o mercado anunciando o '
                                                                   'lançamento imediato do Saturn por quatrocentos '
                                                                   'dólares. Mal sabiam eles a resposta fulminante que '
                                                                   'a Sony havia preparado.',
                                                      'sfx': 'sfx_whoosh_medium_transition.mp3 (0.45s)',
                                                      'tag': 'A EMBOSCADA NA E3 DE 1995',
                                                      'time': '03:52 — 04:01 (8.5s)',
                                                      'title': 'Sega Saturn & O Preço de US$ 399'},
                                                  {   'hud': "E3 1995 · PALCO SONY | STEVE RACE DIZ TRÊS PALAVRAS: '$ "
                                                             "299'",
                                                      'id': 'c4_g',
                                                      'img': 'producao/ep08/imagens/c4_g.jpg',
                                                      'motion': 'Trecho real de vídeo de Steve Race ao microfone '
                                                                "dizendo e a tela digitando: '$ 299'",
                                                      'narration': 'O presidente da Sony America, Steve Race, caminhou '
                                                                   'lentamente até o púlpito, pronunciou apenas três '
                                                                   "palavras no microfone: 'Duzentos e noventa e nove "
                                                                   "dólares', e desceu do palco. A plateia veio "
                                                                   'abaixo. Era o golpe de misericórdia.',
                                                      'sfx': 'sfx_boom_low_hit_sub.mp3 (1.50s) no impacto do preço de '
                                                             '299 dólares',
                                                      'tag': 'VÍDEO B-ROLL & TYPEWRITER KINETIC',
                                                      'time': '04:01 — 04:10 (8.5s)',
                                                      'title': 'Steve Race e o Golpe Histórico: $299'}],
                                      'num': '04',
                                      'time': '03:07 — 04:10',
                                      'title': 'A Falha Estratégica dos Cartuchos'}],
                    'time': '03:07 — 04:10',
                    'title': 'A Guerra dos Cartuchos vs. O Poder do CD'},
                {   'cover': 'producao/ep08/capas/capa_ato5.jpg',
                    'desc': 'O lançamento avassalador, a queda da dinastia e a lição suprema do Códice.',
                    'num': 5,
                    'period': 'PERÍODO HISTÓRICO: 1994 – PRESENTE',
                    'scenes': [   {   'cuts': [   {   'hud': '3 DE DEZEMBRO DE 1994 | O FENÔMENO DAS FILAS EM '
                                                             'AKIHABARA, TÓQUIO',
                                                      'id': 'c5_a',
                                                      'img': 'producao/ep08/imagens/c5_a.jpg',
                                                      'motion': 'Pan cinematográfico sobre as multidões nas lojas de '
                                                                'Tóquio',
                                                      'narration': 'No dia três de dezembro de 1994, o PlayStation '
                                                                   'chegou às lojas de Tóquio. Em menos de vinte e '
                                                                   'quatro horas, as cem mil primeiras unidades '
                                                                   'esgotaram. Os videogames deixavam de ser '
                                                                   'brinquedos de nicho e se tornavam o epicentro da '
                                                                   'cultura pop mundial.',
                                                      'sfx': 'sfx_whoosh_medium_transition.mp3 (0.45s) + murmúrios de '
                                                             'multidão',
                                                      'tag': 'LANÇAMENTO HISTÓRICO · JAPÃO',
                                                      'time': '04:10 — 04:19 (8.5s)',
                                                      'title': 'Filas Quilométricas em Akihabara (1994)'},
                                                  {   'hud': 'RIDGE RACER · NAMCO (PS1) | A TRANSIÇÃO DEFINITIVA DO '
                                                             'ARCADE PARA A SALA',
                                                      'id': 'c5_b',
                                                      'img': 'producao/ep08/imagens/c5_b.jpg',
                                                      'motion': 'Corte dinâmico de gameplay de Ridge Racer acelerando '
                                                                'em 3D',
                                                      'narration': 'Com jogos como Ridge Racer e Tekken rodando com '
                                                                   'fluidez idêntica aos fliperamas nos lares de todo '
                                                                   'o mundo, a Sony conquistou uma geração inteira de '
                                                                   'adolescentes que agora tinham orgulho de jogar '
                                                                   'PlayStation.',
                                                      'sfx': 'sfx_ui_alert_button_musical.mp3 (1.00s)',
                                                      'tag': 'VÍDEO B-ROLL · PS1 ARCADE 3D',
                                                      'time': '04:19 — 04:28 (9.0s)',
                                                      'title': 'Ridge Racer: A Velocidade dos Polígonos'},
                                                  {   'hud': 'MASSACRE DE MERCADO · 5ª GERAÇÃO | PLAYSTATION: 102 '
                                                             'MILHÕES DE UNIDADES',
                                                      'id': 'c5_c',
                                                      'img': 'producao/ep08/imagens/c5_c.jpg',
                                                      'motion': 'Gráfico de barras analítico subindo com destaque '
                                                                'dourado para a Sony',
                                                      'narration': 'O resultado foi um massacre industrial sem '
                                                                   'precedentes. O PlayStation quebrou a barreira '
                                                                   'histórica de cento e dois milhões de consoles '
                                                                   'vendidos, superando o Nintendo 64 por mais de três '
                                                                   'para um e dizimando o Sega Saturn.',
                                                      'sfx': 'sfx_ui_alert_button_musical.mp3 (1.20s) + '
                                                             'sfx_boom_low_hit_sub.mp3 (2.50s)',
                                                      'tag': 'AUDITORIA DE WALL STREET',
                                                      'time': '04:28 — 04:37 (9.0s)',
                                                      'title': 'O Massacre de Mercado: 102M vs 32M'},
                                                  {   'hud': 'REVISTA TIME · ANOS 2000 | KEN KUTARAGI: DE QUASE '
                                                             'DEMITIDO A LÍDER DA SONY',
                                                      'id': 'c5_d',
                                                      'img': 'producao/ep08/imagens/c5_d.jpg',
                                                      'motion': 'Zoom In solene no engenheiro eleito uma das mentes '
                                                                'mais influentes do planeta',
                                                      'narration': 'Ken Kutaragi, o homem que o conselho quase demitiu '
                                                                   'por audácia, foi alçado à presidência da divisão '
                                                                   'de entretenimento e transformou o PlayStation na '
                                                                   'marca mais valiosa e rentável de toda a existência '
                                                                   'corporativa da Sony.',
                                                      'sfx': 'sfx_camera_shutter_click.mp3 (1.50s)',
                                                      'tag': 'RECONHECIMENTO GLOBAL TIME 100',
                                                      'time': '04:37 — 04:46 (8.5s)',
                                                      'title': 'Ken Kutaragi: O Pai do PlayStation'},
                                                  {   'hud': 'QUIOTO · 2002 | HIROSHI YAMAUCHI RENUNCIA APÓS 53 ANOS '
                                                             'NO COMANDO',
                                                      'id': 'c5_e',
                                                      'img': 'producao/ep08/imagens/c5_e.jpg',
                                                      'motion': 'Zoom Out solene na transição de comando para Satoru '
                                                                'Iwata',
                                                      'narration': 'Em 2002, após cinquenta e três anos de reinado '
                                                                   'absoluto, Hiroshi Yamauchi renunciou ao comando da '
                                                                   'Nintendo. A traição de Chicago de 1991 foi o erro '
                                                                   'mais desastroso da história corporativa japonesa: '
                                                                   'ao tentar sabotar a Sony, Quioto gerou seu maior '
                                                                   'algoz.',
                                                      'sfx': 'sfx_boom_low_hit_sub.mp3 (1.50s)',
                                                      'tag': 'O FIM DA DINASTIA YAMAUCHI',
                                                      'time': '04:46 — 04:55 (8.5s)',
                                                      'title': 'A Capitulação de Quioto & Satoru Iwata'},
                                                  {   'hud': 'CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL | DOSSIÊ Nº 08 '
                                                             'ENCERRADO',
                                                      'id': 'c5_f',
                                                      'img': 'producao/ep08/imagens/c5_f.jpg',
                                                      'motion': 'Enquadramento cinematográfico sobre a pasta de couro '
                                                                'e o carimbo vermelho',
                                                      'narration': 'O dossiê de hoje nos ensina que a soberba cega é '
                                                                   'sempre a mãe das derrotas mais humilhantes. No '
                                                                   'xadrez do poder corporativo, a arrogância diante '
                                                                   'de um parceiro estratégico é a rota mais rápida '
                                                                   'para a própria ruína.',
                                                      'sfx': 'sfx_paper_slide_handle_movement.mp3 (0.50s) + '
                                                             'sfx_stamp_press_marking_document.mp3 (2.00s)',
                                                      'tag': 'ARQUIVO CONFIDENCIAL SELADO',
                                                      'time': '04:55 — 05:03 (8.5s)',
                                                      'title': 'Pasta Documental do Códice Selada'},
                                                  {   'hud': 'O VEREDITO SUPREMO DO CÓDICE | A LIÇÃO DA TRAIÇÃO DE '
                                                             'CHICAGO',
                                                      'id': 'c5_g',
                                                      'img': 'producao/ep08/imagens/c5_g.jpg',
                                                      'motion': 'Máxima investigativa digitada na tela em letras '
                                                                'douradas sobre a pasta do arquivo',
                                                      'narration': 'Nunca humilhe publicamente um rival que possui '
                                                                   'tecnologia superior e honra ferida. Porque quando '
                                                                   'a honra de um império é ferida, ele não vai apenas '
                                                                   'competir com você: ele vai trabalhar dia e noite '
                                                                   'até aniquilar o seu monopólio.',
                                                      'sfx': 'sfx_typewriter_vintage_typing.mp3 (0.0s - 3.2s) + '
                                                             'sfx_boom_low_hit_sub.mp3 (3.8s)',
                                                      'tag': 'VEREDITO · TYPEWRITER KINETIC',
                                                      'time': '05:03 — 05:12 (9.0s)',
                                                      'title': 'O Veredito Final do Códice'},
                                                  {   'hud': 'CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL | VÍDEOS '
                                                             'RECOMENDADOS NA TELA',
                                                      'id': 'c5_h',
                                                      'img': 'producao/ep08/imagens/c5_h.jpg',
                                                      'motion': 'Cards interativos 16:9 indicando os episódios de '
                                                                'Lamborghini vs Ferrari e o Hack do GTA 6',
                                                      'narration': 'Curta este vídeo se esta investigação revelou os '
                                                                   'bastidores da criação do PlayStation para você. '
                                                                   'Comente abaixo dizendo o que achou da atitude de '
                                                                   'Hiroshi Yamauchi e se a Nintendo mereceu o '
                                                                   'massacre que sofreu. Inscreva-se no Códice '
                                                                   'Corporativo e continue assistindo aos nossos '
                                                                   'outros dossiês que já estão no ar clicando nos '
                                                                   'cards recomendados na sua tela: a vingança da '
                                                                   'Lamborghini contra a Ferrari ou a história do '
                                                                   'jovem que invadiu os servidores da dona do GTA. '
                                                                   'Até o próximo dossiê.',
                                                      'sfx': 'sfx_ui_alert_button_musical.mp3 (1.00s e 4.00s)',
                                                      'tag': 'END SCREEN & VÍDEOS NO AR',
                                                      'time': '05:12 — 05:25 (13.0s)',
                                                      'title': 'Capa Oficial de Conclusão / Tela Final (YouTube End '
                                                               'Screen)'}],
                                      'num': '05',
                                      'time': '04:10 — 05:25',
                                      'title': 'O Triunfo de Kutaragi e o Veredito'}],
                    'time': '04:10 — 05:25',
                    'title': 'O Império de 100 Milhões & A Lição do Códice'}],
    'conclusion_image': 'producao/ep08/imagens/c5_h.jpg',
    'hero_image': 'producao/ep08/capas/capa_ato1.jpg',
    'meta_badge': 'DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA · EPISÓDIO 08',
    'stats': {'acts': 5, 'cuts': 35, 'duration': '5m 25s', 'pacing': '8 a 10s Máximo', 'scenes': 15},
    'subtitle': 'Como a Humilhação Pública da Nintendo Criou o PlayStation',
    'title': 'A Traição de 1991: Sony vs. Nintendo'}

def generate_html_document():
    print("🎨 Gerando HTML Showcase Interativo & Documento A4 diagramado...")

    acts_html = ""
    for act in EPISODE_DATA["acts"]:
        scenes_html = ""
        for sc in act["scenes"]:
            cuts_html = ""
            for cut in sc["cuts"]:
                cuts_html += f"""
                <div class="cut-card">
                    <div class="cut-image-container">
                        <img class="cut-img" src="{cut['img']}" alt="{cut['title']}" onerror="this.src='https://placehold.co/1920x1080/003791/ffffff?text=Acervo+Ep08+{cut['id']}';">
                        <div class="cut-badge">{cut['tag']}</div>
                        <div class="cut-time-badge">{cut['time']}</div>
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
                            <div class="spec-item"><span class="spec-label">CINEMATOGRAFIA:</span> {cut['motion']}</div>
                            <div class="spec-item"><span class="spec-label">SOUND DESIGN (SFX):</span> {cut['sfx']}</div>
                        </div>
                        <div class="cut-narration">
                            <span class="narration-label">LOCUÇÃO NEURAL:</span>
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
                    <span class="scene-time">⏱️ {sc['time']}</span>
                </div>
                <div class="cuts-grid">
                    {cuts_html}
                </div>
            </div>
            """

        acts_html += f"""
        <div class="act-section" id="ato{act['num']}">
            <div class="act-banner">
                <div class="act-cover-mini">
                    <img src="{act['cover']}" alt="Capa Oficial Ato {act['num']}" onerror="this.src='https://placehold.co/1920x1080/003791/ffea00?text=Capa+Oficial+Ato+{act['num']}';">
                    <div class="cover-tag">CAPA OFICIAL CAPITULAR</div>
                </div>
                <div class="act-banner-info">
                    <div class="act-meta">
                        <span class="act-badge">ATO {act['num']}</span>
                        <span class="act-period">{act['period']}</span>
                        <span class="act-time">⏱️ {act['time']}</span>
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
    <title>Dossiê Visual · A Traição de 1991 (Sony vs Nintendo) · Códice Corporativo</title>
    <style>
        @page {{
            size: A4 portrait;
            margin: 12mm 10mm 12mm 10mm;
            @bottom-right {{
                content: counter(page) " / " counter(pages);
                font-family: 'Segoe UI', Arial, sans-serif;
                font-size: 8pt;
                color: #64748b;
            }}
            @bottom-left {{
                content: "Códice Corporativo · Episódio 08 · A Traição de 1991 (Sony vs Nintendo)";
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
            background: linear-gradient(135deg, #001a44 0%, #0d1117 60%, #200508 100%);
            border: 2px solid #00439c;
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
            border-bottom: 1px solid rgba(0, 67, 156, 0.4);
            padding-bottom: 8px;
        }}
        
        .channel-brand {{
            font-size: 13pt;
            font-weight: 800;
            color: #ffea00;
            letter-spacing: 1.5px;
        }}
        
        .confidential-stamp {{
            background: rgba(220, 38, 38, 0.2);
            border: 1px solid #dc2626;
            color: #fca5a5;
            padding: 3px 10px;
            border-radius: 4px;
            font-weight: 700;
            font-size: 8pt;
            letter-spacing: 1px;
        }}
        
        .hero-layout {{
            display: flex;
            gap: 20px;
            align-items: center;
        }}
        
        .hero-thumb {{
            width: 260px;
            border-radius: 8px;
            border: 2px solid #00439c;
            box-shadow: 0 10px 25px rgba(0, 67, 156, 0.3);
            flex-shrink: 0;
        }}
        
        .hero-info {{
            flex-grow: 1;
        }}
        
        .meta-badge {{
            color: #38bdf8;
            font-size: 8.5pt;
            font-weight: 700;
            letter-spacing: 1.2px;
            margin-bottom: 4px;
        }}
        
        .doc-title {{
            font-family: 'Georgia', serif;
            font-size: 20pt;
            color: #ffffff;
            margin: 0 0 4px 0;
            line-height: 1.2;
        }}
        
        .doc-subtitle {{
            font-size: 11.5pt;
            color: #ffea00;
            font-weight: 600;
            margin: 0 0 14px 0;
        }}
        
        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(5, 1fr);
            gap: 10px;
            background: rgba(0, 0, 0, 0.5);
            padding: 10px 14px;
            border-radius: 6px;
            border: 1px solid #1e293b;
        }}
        
        .stat-box {{
            text-align: center;
        }}
        
        .stat-val {{
            font-size: 11pt;
            font-weight: 800;
            color: #ffffff;
        }}
        
        .stat-lbl {{
            font-size: 7pt;
            color: #94a3b8;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }}
        
        /* ACTS */
        .act-section {{
            margin-bottom: 26px;
        }}
        
        .act-banner {{
            display: flex;
            gap: 16px;
            background: linear-gradient(90deg, #0f172a 0%, #1e1b4b 100%);
            border: 1px solid #00439c;
            border-left: 6px solid #00439c;
            border-radius: 8px;
            padding: 12px 16px;
            margin-bottom: 16px;
            align-items: center;
            page-break-after: avoid;
        }}
        
        .act-cover-mini {{
            width: 140px;
            position: relative;
            flex-shrink: 0;
            border-radius: 6px;
            overflow: hidden;
            border: 1px solid #00439c;
        }}
        
        .act-cover-mini img {{
            width: 100%;
            display: block;
        }}
        
        .cover-tag {{
            position: absolute;
            bottom: 0;
            left: 0;
            right: 0;
            background: rgba(0, 0, 0, 0.85);
            color: #ffea00;
            font-size: 6pt;
            font-weight: 700;
            text-align: center;
            padding: 1px 0;
        }}
        
        .act-banner-info {{
            flex-grow: 1;
        }}
        
        .act-meta {{
            display: flex;
            gap: 10px;
            margin-bottom: 6px;
        }}
        
        .act-badge {{
            background: #00439c;
            color: #ffffff;
            padding: 2px 8px;
            border-radius: 4px;
            font-weight: 800;
            font-size: 8.5pt;
        }}
        
        .act-period, .act-time {{
            background: rgba(255, 255, 255, 0.1);
            color: #cbd5e1;
            padding: 2px 8px;
            border-radius: 4px;
            font-size: 8pt;
        }}
        
        .act-title {{
            font-family: 'Georgia', serif;
            font-size: 15pt;
            color: #ffffff;
            margin: 0 0 6px 0;
        }}
        
        .act-desc {{
            color: #94a3b8;
            margin: 0;
            font-size: 9pt;
        }}
        
        /* SCENES */
        .scene-block {{
            margin-bottom: 20px;
        }}
        
        .scene-header {{
            display: flex;
            align-items: center;
            gap: 10px;
            background: #111827;
            padding: 6px 12px;
            border-radius: 6px;
            border-left: 4px solid #38bdf8;
            margin-bottom: 12px;
            page-break-after: avoid;
        }}
        
        .scene-number {{
            background: #38bdf8;
            color: #07090e;
            font-weight: 800;
            font-size: 8pt;
            padding: 1px 6px;
            border-radius: 3px;
        }}
        
        .scene-title {{
            margin: 0;
            font-size: 11pt;
            color: #ffffff;
            flex-grow: 1;
        }}
        
        .scene-time {{
            color: #94a3b8;
            font-size: 8.5pt;
        }}
        
        /* CUT CARDS */
        .cuts-grid {{
            display: flex;
            flex-direction: column;
            gap: 14px;
        }}
        
        .cut-card {{
            display: flex;
            gap: 16px;
            background: #0f172a;
            border: 1px solid #1e293b;
            border-radius: 8px;
            padding: 12px;
            page-break-inside: avoid;
        }}
        
        .cut-image-container {{
            width: 280px;
            flex-shrink: 0;
            position: relative;
        }}
        
        .cut-img {{
            width: 100%;
            border-radius: 6px;
            border: 1px solid #334155;
            display: block;
        }}
        
        .cut-badge {{
            position: absolute;
            top: 6px;
            left: 6px;
            background: rgba(0, 0, 0, 0.85);
            color: #ffea00;
            border: 1px solid #ffea00;
            font-size: 7pt;
            font-weight: 700;
            padding: 2px 6px;
            border-radius: 3px;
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
            background: #00439c;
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
            border-left: 2px solid #00439c;
            padding: 4px 8px;
            border-radius: 0 4px 4px 0;
            font-size: 8pt;
        }}
        
        .hud-label {{
            color: #38bdf8;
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
            background: rgba(0, 67, 156, 0.1);
            border-left: 3px solid #ffea00;
            padding: 8px 10px;
            border-radius: 0 6px 6px 0;
            margin-top: 4px;
        }}
        
        .narration-label {{
            display: block;
            font-size: 7pt;
            font-weight: 800;
            color: #ffea00;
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
            <span class="confidential-stamp">ARQUIVO CONFIDENCIAL · CASO SONY VS NINTENDO</span>
        </div>
        <div class="hero-layout">
            <img class="hero-thumb" src="{EPISODE_DATA['hero_image']}" alt="Thumbnail Oficial Ep 08" onerror="this.src='https://placehold.co/1920x1080/003791/ffea00?text=Capa+Episodio+08';">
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
                        <div class="stat-val">{EPISODE_DATA['stats']['pacing']}</div>
                        <div class="stat-lbl">RITMO DE CORTE</div>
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
    print("📄 Compilando Roteiro Visual em PDF com todas as 23 imagens (Chrome Headless)...")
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
