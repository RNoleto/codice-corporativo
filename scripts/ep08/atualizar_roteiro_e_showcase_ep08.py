"""
Atualização do Roteiro Técnico, Showcase HTML e PDF Diagramado · Episódio 08 (Sony vs. Nintendo)
Códice Corporativo
Aplica os novos requisitos do usuário:
1. Pacing estritamente entre 8 e 10 segundos por imagem (35 cortes visuais distintos sem repetição).
2. Falas citadas com efeito Typewriter Kinetic Typography (texto surgindo na tela como digitado).
3. B-rolls de vídeo de jogos da Nintendo e Sony mapeados sem som.
4. Compilação do HTML showcase e PDF diagramado com todas as 35 imagens reais incorporadas.
"""

import sys
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep08"
IMG_DIR = EP_DIR / "imagens"

# 1. Definição Completa dos 35 Cortes do Episódio 08
EPISODE_DATA = {
    "title": "A Traição de 1991: Sony vs. Nintendo",
    "subtitle": "Como a Humilhação Pública da Nintendo Criou o PlayStation",
    "meta_badge": "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA · EPISÓDIO 08",
    "hero_image": "producao/ep08/capas/capa_ato1.jpg",
    "conclusion_image": "producao/ep08/imagens/c5_h.jpg",
    "stats": {
        "duration": "5m 25s",
        "acts": 5,
        "scenes": 15,
        "cuts": 35,
        "pacing": "8 a 10s Máximo"
    },
    "acts": [
        {
            "num": 1,
            "title": "O Pacto Secreto & A Ilusão do CD",
            "period": "PERÍODO HISTÓRICO: 1988 – 1990",
            "time": "00:00 — 00:54",
            "cover": "producao/ep08/capas/capa_ato1.jpg",
            "desc": "O engenheiro renegado Ken Kutaragi, o chip SPC700 do Super Nintendo e a aliança improvável entre Tóquio e Quioto.",
            "scenes": [
                {
                    "num": "01",
                    "title": "O Engenheiro Rebelde e o Chip Secreto",
                    "time": "00:00 — 00:54",
                    "cuts": [
                        {
                            "id": "c1_a",
                            "img": "producao/ep08/imagens/c1_a.jpg",
                            "time": "00:00 — 00:09 (9.0s)",
                            "title": "Ken Kutaragi no Laboratório de Pesquisa",
                            "tag": "ACERVO HISTÓRICO · FACE-FIRST",
                            "hud": "TÓQUIO, JAPÃO · 1988 | KEN KUTARAGI · ENGENHEIRO DE PESQUISA DA SONY",
                            "motion": "Ken Burns Zoom In sutil (1.00 -> 1.05) focado no olhar do jovem engenheiro",
                            "sfx": "sfx_whoosh_medium_transition.mp3 (0.45s) + sfx_boom_low_hit_sub.mp3 (0.75s)",
                            "narration": "No final dos anos oitenta, a Sony era o império indiscutível da eletrônica mundial, mas considerava os videogames um mero brinquedo infantil. Nos laboratórios secretos de Tóquio, no entanto, um jovem engenheiro chamado Ken Kutaragi enxergou o futuro muito antes de seus próprios chefes."
                        },
                        {
                            "id": "c1_b",
                            "img": "producao/ep08/imagens/c1_b.jpg",
                            "time": "00:09 — 00:18 (8.5s)",
                            "title": "O Processador de Áudio Sony SPC700",
                            "tag": "HARDWARE REVOLUCIONÁRIO",
                            "hud": "HARDWARE DE ÁUDIO · SONY SPC700 | O CHIP REVOLUCIONÁRIO DO SUPER FAMICOM",
                            "motion": "Pan diagonal revelando conectores de cobre e a inscrição SONY no silício",
                            "sfx": "sfx_boom_low_hit_sub.mp3 (1.20s) no impacto da revelação do chip secreto",
                            "narration": "Em segredo absoluto, Kutaragi projetou o processador de som que tornaria o Super Nintendo lendário. Quando a diretoria da Sony descobriu a consultoria para um concorrente, ele quase foi demitido sumariamente por insubordinação."
                        },
                        {
                            "id": "c1_c",
                            "img": "producao/ep08/imagens/c1_c.jpg",
                            "time": "00:18 — 00:27 (9.0s)",
                            "title": "Super Nintendo & Super Mario World",
                            "tag": "VÍDEO B-ROLL · GAMEPLAY 16-BITS",
                            "hud": "SUPER NINTENDO · 1990 | O FENÔMENO GLOBAL DOS 16-BITS DE QUIOTO",
                            "motion": "Corte de vídeo gameplay clássico em 1080p sem áudio original com Documentary Canvas",
                            "sfx": "sfx_whoosh_medium_transition.mp3 (0.30s)",
                            "narration": "O Super Nintendo conquistou o planeta com uma fidelidade acústica jamais ouvida. E por trás daquela melodia orquestrada nos lares de milhões de crianças, estava a tecnologia patenteada da Sony que Quioto precisava para vencer a Sega."
                        },
                        {
                            "id": "c1_d",
                            "img": "producao/ep08/imagens/c1_d.jpg",
                            "time": "00:27 — 00:36 (9.0s)",
                            "title": "Split-Screen 50/50: Norio Ohga vs. Hiroshi Yamauchi",
                            "tag": "DUELO ARQUETÍPICO 50/50",
                            "hud": "ESQUERDA: NORIO OHGA (CEO SONY) | DIREITA: HIROSHI YAMAUCHI (PRESIDENTE NINTENDO)",
                            "motion": "Drift horizontal sutil com linha divisória de choque carmim e ouro",
                            "sfx": "sfx_heartbeat_muffled_tension.mp3 (1.50s) marcando o pacto entre as duas lendas",
                            "narration": "Foi o presidente da Sony, Norio Ohga, quem interveio pessoalmente. Ohga reconheceu a genialidade de Kutaragi e autorizou um acordo histórico com Hiroshi Yamauchi, o temido imperador de Quioto: a Sony forneceria o som, e em troca, desenvolveria o futuro leitor de CD do console."
                        },
                        {
                            "id": "c1_e",
                            "img": "producao/ep08/imagens/c1_e.jpg",
                            "time": "00:36 — 00:45 (8.5s)",
                            "title": "O Protótipo Híbrido: Nintendo Play Station",
                            "tag": "ACERVO HISTÓRICO ORIGINAL",
                            "hud": "PROTÓTIPO HISTÓRICO · 1989 | PROJETO \"PLAY STATION\" (DUAL DRIVE CD-ROM)",
                            "motion": "Zoom Out revelando o lendário console híbrido com entrada para cartuchos e CD",
                            "sfx": "sfx_camera_shutter_click.mp3 (1.00s)",
                            "narration": "Nascia o projeto \"Play Station\". A máquina uniria o poder dos cartuchos da Nintendo à imensa capacidade de armazenamento dos discos ópticos da Sony. Mas nos contratos jurídicos assinados à meia-noite, escondia-se uma armadilha fatal."
                        },
                        {
                            "id": "c1_f",
                            "img": "producao/ep08/imagens/c1_f.jpg",
                            "time": "00:45 — 00:54 (8.5s)",
                            "title": "Close Frontal: Sony & Nintendo no Mesmo Plástico",
                            "tag": "MACRO DETALHE FORENSE",
                            "hud": "DETALHE FORENSE · 1989 | A MARCA SONY GRAVADA SOBRE O DESIGN NINTENDO",
                            "motion": "Pan lateral revelando as marcas Sony e Nintendo gravadas lado a lado",
                            "sfx": "sfx_boom_low_hit_sub.mp3 (1.50s)",
                            "narration": "Para o mundo, era a fusão perfeita de dois titãs. Para Hiroshi Yamauchi, no entanto, aquele logotipo da Sony em relevo na sua carcaça logo se tornaria a maior ameaça à soberania de Quioto."
                        }
                    ]
                }
            ]
        },
        {
            "num": 2,
            "title": "A Humilhação Pública de Chicago",
            "period": "PERÍODO HISTÓRICO: JUNHO DE 1991",
            "time": "00:54 — 02:04",
            "cover": "producao/ep08/capas/capa_ato2.jpg",
            "desc": "A CES de 1991, o anúncio triunfal da Sony às 9h, a coletiva traidora da Nintendo com a Philips e o choque mundial da traição.",
            "scenes": [
                {
                    "num": "02",
                    "title": "A Emboscada na Feira de Eletrônicos",
                    "time": "00:54 — 02:04",
                    "cuts": [
                        {
                            "id": "c2_a",
                            "img": "producao/ep08/imagens/c2_a.jpg",
                            "time": "00:54 — 01:03 (8.5s)",
                            "title": "O Contrato de 1988 & A Cláusula Fatal",
                            "tag": "EVIDÊNCIA FORENSE · HIGHLIGHTER",
                            "hud": "ANÁLISE JURÍDICA · QUIOTO | A CLÁUSULA FATAL: DIREITOS MUNDIAIS DO SUPER DISC",
                            "motion": "Traço animado de marca-texto amarelo sobre a cláusula 8.2 de licenciamento da Sony",
                            "sfx": "sfx_paper_slide_handle_movement.mp3 (0.40s) + sfx_marker_highlighter_drag.mp3 (1.80s)",
                            "narration": "Meses antes do lançamento, a diretoria jurídica da Nintendo percebeu o erro que havia cometido. Uma cláusula redigida por Kutaragi garantia à Sony o controle exclusivo sobre o licenciamento e a fabricação de qualquer software em disco."
                        },
                        {
                            "id": "c2_b",
                            "img": "producao/ep08/imagens/c2_b.jpg",
                            "time": "01:03 — 01:12 (8.5s)",
                            "title": "Howard Lincoln & Minoru Arakawa",
                            "tag": "GABINETE EXECUTIVO NOA",
                            "hud": "REDMOND, WASHINGTON · MAIO DE 1991 | HOWARD LINCOLN (CHAIRMAN NINTENDO OF AMERICA)",
                            "motion": "Zoom In solene no estrategista jurídico de Hiroshi Yamauchi",
                            "sfx": "sfx_typewriter_vintage_typing.mp3 (1.20s)",
                            "narration": "Para Yamauchi, isso significava ceder o trono do seu império. Em vez de renegociar abertamente, ele ordenou uma emboscada internacional. Seus generais nos Estados Unidos, Howard Lincoln e Minoru Arakawa, foram convocados para uma missão confidencial."
                        },
                        {
                            "id": "c2_c",
                            "img": "producao/ep08/imagens/c2_c.jpg",
                            "time": "01:12 — 01:20 (8.5s)",
                            "title": "A Conexão Holandesa: Sede da Philips",
                            "tag": "ALIANÇA SECRETA NA EUROPA",
                            "hud": "EINDHOVEN, HOLANDA · 1991 | O PACTO SECRETO COM A MAIOR RIVAL DA SONY",
                            "motion": "Pan vertical revelando a tecnologia Philips CD-i",
                            "sfx": "sfx_heartbeat_muffled_tension.mp3 (1.00s)",
                            "narration": "Lincoln e Arakawa voaram em segredo absoluto para a Europa. Em reuniões fechadas em Eindhoven, selaram uma nova aliança pelas costas dos parceiros de Tóquio com a maior concorrente mundial da Sony: a holandesa Philips."
                        },
                        {
                            "id": "c2_d",
                            "img": "producao/ep08/imagens/c2_d.jpg",
                            "time": "01:20 — 01:29 (9.0s)",
                            "title": "CES de Chicago · 2 de Junho de 1991",
                            "tag": "O ANÚNCIO DA ILUSÃO (09:00)",
                            "hud": "CES CHICAGO · 2 DE JUNHO DE 1991 (09:00) | SONY APRESENTA O PLAY STATION AO MUNDO",
                            "motion": "Pan cinematográfico capturando o estande triunfal da Sony",
                            "sfx": "sfx_camera_shutter_click.mp3 (1.00s e 2.50s)",
                            "narration": "Na manhã de dois de junho de 1991, na Consumer Electronics Show de Chicago, a Sony subiu ao palco. Confiantes e sorridentes, os executivos de Tóquio anunciaram ao mundo o nascimento do Play Station, celebrando uma união eterna com a Nintendo."
                        },
                        {
                            "id": "c2_e",
                            "img": "producao/ep08/imagens/c2_e.jpg",
                            "time": "01:29 — 01:38 (8.5s)",
                            "title": "A Calmaria Antes da Execução",
                            "tag": "BASTIDORES DA CONVENÇÃO",
                            "hud": "MCCORMICK PLACE · CHICAGO | O PROTÓTIPO EXIBIDO SOB FLASHES DA IMPRENSA",
                            "motion": "Zoom In lento no console Play Station cercado de repórteres",
                            "sfx": "sfx_heartbeat_muffled_tension.mp3 (1.20s)",
                            "narration": "A imprensa mundial colocou a Sony na manchete dos cadernos de tecnologia. Mal sabiam eles que, a poucos metros daquele estande, a liderança da Nintendo preparava a guilhotina corporativa."
                        },
                        {
                            "id": "c2_f",
                            "img": "producao/ep08/imagens/c2_f.jpg",
                            "time": "01:38 — 01:47 (9.0s)",
                            "title": "A Coletiva Traidora: Howard Lincoln",
                            "tag": "FALA ANIMADA · TYPEWRITER KINETIC",
                            "hud": "3 DE JUNHO DE 1991 (09:00) | A COLETIVA TRAIDORA: NINTENDO ROMPE COM A SONY",
                            "motion": "Texto da fala oficial digitado na tela caractere por caractere sobre a imagem do orador",
                            "sfx": "sfx_typewriter_vintage_typing.mp3 (0.0s - 3.5s) + sfx_boom_low_hit_sub.mp3 (4.0s)",
                            "narration": "Vinte e quatro horas depois, no mesmo salão, Howard Lincoln subiu ao palco. E sem avisar a Sony, anunciou: 'A Nintendo escolheu a Philips como parceira para desenvolver a tecnologia de CD'. O contrato com a Sony estava rasgado em público."
                        },
                        {
                            "id": "c2_g",
                            "img": "producao/ep08/imagens/c2_g.jpg",
                            "time": "01:47 — 01:56 (8.5s)",
                            "title": "Manchete de Choque: Chicago Tribune",
                            "tag": "REPERCUSSÃO INTERNACIONAL",
                            "hud": "IMPRENSA MUNDIAL · 4 DE JUNHO DE 1991 | NINTENDO CHOCA A INDÚSTRIA NA CES",
                            "motion": "Zoom In dramático na manchete de primeira página do jornal de Chicago",
                            "sfx": "sfx_paper_slide_handle_movement.mp3 (0.30s) + sfx_boom_low_hit_sub.mp3 (2.00s)",
                            "narration": "Foi o maior tapa corporativo da história da tecnologia. Os jornais de Wall Street e Tóquio estamparam o choque. A Nintendo havia humilhado abertamente o maior conglomerado eletrônico do planeta diante de toda a imprensa mundial."
                        },
                        {
                            "id": "c2_h",
                            "img": "producao/ep08/imagens/c2_h.jpg",
                            "time": "01:56 — 02:04 (8.5s)",
                            "title": "A Perda de Honra (Mentsu)",
                            "tag": "DESONRA CORPORATIVA",
                            "hud": "SAGUÃO DA CES · CHICAGO | O SILÊNCIO ATÔNITO DOS EXECUTIVOS DA SONY",
                            "motion": "Zoom Out melancólico capturando o isolamento dos executivos no salão",
                            "sfx": "sfx_heartbeat_muffled_tension.mp3 (1.00s)",
                            "narration": "No código de honra japonês, quebrar um acordo em solo estrangeiro não foi apenas um litígio comercial. Foi uma perda pública de honra, um insulto deliberado que a liderança da Sony jamais esqueceria."
                        }
                    ]
                }
            ]
        },
        {
            "num": 3,
            "title": "A Sala de Guerra em Tóquio",
            "period": "PERÍODO HISTÓRICO: 1992 – 1993",
            "time": "02:04 — 03:07",
            "cover": "producao/ep08/capas/capa_ato3.jpg",
            "desc": "A fúria de Kutaragi, o desafio ao conselho e a ordem de guerra de Norio Ohga.",
            "scenes": [
                {
                    "num": "03",
                    "title": "A Decisão de Guerra do Conselho",
                    "time": "02:04 — 03:07",
                    "cuts": [
                        {
                            "id": "c3_a",
                            "img": "producao/ep08/imagens/c3_a.jpg",
                            "time": "02:04 — 02:13 (8.5s)",
                            "title": "Sede da Sony em Gotenyama (Shinagawa)",
                            "tag": "QUARTEL-GENERAL EM TÓQUIO",
                            "hud": "TÓQUIO, JAPÃO · 1992 | QUARTEL-GENERAL CORPORATIVO DA SONY",
                            "motion": "Pan vertical revelando a torre imponente da sede de Shinagawa",
                            "sfx": "sfx_whoosh_medium_transition.mp3 (0.45s)",
                            "narration": "De volta a Tóquio, o clima na sede da Sony era de velório e fúria. A diretoria tradicional queria se curvar, cancelar qualquer ambição no mercado de jogos e fingir que a traição de Chicago nunca havia acontecido."
                        },
                        {
                            "id": "c3_b",
                            "img": "producao/ep08/imagens/c3_b.jpg",
                            "time": "02:13 — 02:22 (8.5s)",
                            "title": "A Reunião de Emergência do Conselho",
                            "tag": "CONFLITO NO CONSELHO SENIOR",
                            "hud": "SEDE DA SONY · SHINAGAWA | REUNIÃO DE EMERGÊNCIA DA DIRETORIA EXECUTIVA",
                            "motion": "Pan horizontal nos semblantes rígidos dos diretores veteranos",
                            "sfx": "sfx_boom_low_hit_sub.mp3 (1.20s)",
                            "narration": "Os diretores seniores exigiam a demissão imediata de Kutaragi por ter colocado o prestígio da empresa em risco. Para eles, a Sony pertencia ao mercado nobre de televisores e reprodutores de áudio, não ao submundo dos videogames."
                        },
                        {
                            "id": "c3_c",
                            "img": "producao/ep08/imagens/c3_c.jpg",
                            "time": "02:22 — 02:31 (8.5s)",
                            "title": "A Revolução Gráfica dos 32 Bits",
                            "tag": "ESTAÇÃO SILICON GRAPHICS 3D",
                            "hud": "LABORATÓRIO SONY · 1992 | ARQUITETURA DE 32 BITS & GRÁFICOS POLIGONAIS",
                            "motion": "Zoom In nas estações de desenvolvimento 3D",
                            "sfx": "sfx_ui_alert_button_musical.mp3 (1.00s)",
                            "narration": "Convocado ao centro da sala, Ken Kutaragi não se desculpou. Pelo contrário: ele colocou na mesa os projetos de uma arquitetura gráfica revolucionária de trinta e dois bits, capaz de renderizar polígonos tridimensionais em tempo real."
                        },
                        {
                            "id": "c3_d",
                            "img": "producao/ep08/imagens/c3_d.jpg",
                            "time": "02:31 — 02:40 (9.0s)",
                            "title": "O Desafio aos Diretores: Ken Kutaragi",
                            "tag": "FALA ANIMADA · TYPEWRITER KINETIC",
                            "hud": "KEN KUTARAGI · O DESAFIO AO CONSELHO | 'VAMOS ENGOLIR A HUMILHAÇÃO?'",
                            "motion": "Texto da fala desafiadora digitado na tela em caixa com cantoneiras douradas",
                            "sfx": "sfx_typewriter_vintage_typing.mp3 (0.0s - 3.2s) + sfx_heartbeat_muffled_tension.mp3 (3.5s)",
                            "narration": "Kutaragi olhou nos olhos dos diretores mais velhos e disparou a frase que calou a sala: 'Nós vamos simplesmente engolir o que a Nintendo fez conosco e sair de cabeça baixa? Se vocês recuarem agora, a Sony será ridicularizada para sempre.'"
                        },
                        {
                            "id": "c3_e",
                            "img": "producao/ep08/imagens/c3_e.jpg",
                            "time": "02:40 — 02:49 (9.0s)",
                            "title": "A Ordem de Guerra de Norio Ohga",
                            "tag": "FALA ANIMADA · TYPEWRITER KINETIC",
                            "hud": "NORIO OHGA (CEO SONY) | A ORDEM HISTÓRICA: 'FAÇA, KUTARAGI. DERROTE-OS.'",
                            "motion": "Ordem de guerra de Ohga digitada em letras carmim e ouro sobre seu retrato solene",
                            "sfx": "sfx_boom_low_hit_sub.mp3 (2.00s) com decaimento sísmico",
                            "narration": "Norio Ohga bateu com a mão fechada na mesa de mogno. O CEO da Sony tomou a decisão definitiva: 'Se não podemos fazer com a Nintendo, faremos sozinhos. Vá em frente, Kutaragi. Construa a sua máquina e derrote-os.'"
                        },
                        {
                            "id": "c3_f",
                            "img": "producao/ep08/imagens/c3_f.jpg",
                            "time": "02:49 — 02:58 (9.0s)",
                            "title": "A Demo Tecnológica do T-Rex 3D (1994)",
                            "tag": "VÍDEO B-ROLL · MARCO HISTÓRICO 3D",
                            "hud": "TÓQUIO · 1994 | A HISTÓRICA DEMO DO DINOSSAURO T-REX EM TEMPO REAL",
                            "motion": "Vídeo/imagem da cabeça do T-Rex poligonal em tempo real girando sob luzes dinâmicas",
                            "sfx": "sfx_ui_alert_button_musical.mp3 (1.50s)",
                            "narration": "Em segredo, a equipe de Kutaragi criou a célebre demo do T-Rex tridimensional. Quando os executivos viram o dinossauro rugir na tela sem engasgos com iluminação dinâmica, perceberam que a era dos jogos bidimensionais havia acabado."
                        },
                        {
                            "id": "c3_g",
                            "img": "producao/ep08/imagens/c3_g.jpg",
                            "time": "02:58 — 03:07 (8.5s)",
                            "title": "Fundação da Sony Computer Entertainment",
                            "tag": "A CRIAÇÃO DA DIVISÃO DE GUERRA",
                            "hud": "NOVEMBRO DE 1993 · TÓQUIO | CRIAÇÃO DA SONY COMPUTER ENTERTAINMENT (SCE)",
                            "motion": "Zoom Out revelando a máquina PlayStation cinza pronta para produção",
                            "sfx": "sfx_boom_low_hit_sub.mp3 (1.50s)",
                            "narration": "Para proteger Kutaragi da burocracia corporativa, Ohga criou a Sony Computer Entertainment fora da sede principal. Não se tratava de criar um videogame qualquer; era uma cruzada de honra para destruir a hegemonia da Nintendo."
                        }
                    ]
                }
            ]
        },
        {
            "num": 4,
            "title": "A Guerra dos Cartuchos vs. O Poder do CD",
            "period": "PERÍODO HISTÓRICO: 1994 – 1996",
            "time": "03:07 — 04:10",
            "cover": "producao/ep08/capas/capa_ato4.jpg",
            "desc": "A soberba de Yamauchi e a deserção histórica de Final Fantasy VII.",
            "scenes": [
                {
                    "num": "04",
                    "title": "A Falha Estratégica dos Cartuchos",
                    "time": "03:07 — 04:10",
                    "cuts": [
                        {
                            "id": "c4_a",
                            "img": "producao/ep08/imagens/c4_a.jpg",
                            "time": "03:07 — 03:16 (8.5s)",
                            "title": "Hiroshi Yamauchi & A Defesa dos Cartuchos",
                            "tag": "SOBERBA EM QUIOTO",
                            "hud": "QUIOTO · A DECISÃO DE YAMAUCHI | A PERMANÊNCIA NOS CARTUCHOS DE PLÁSTICO",
                            "motion": "Zoom In lento nos óculos escuros e semblante inflexível de Yamauchi",
                            "sfx": "sfx_camera_shutter_click.mp3 (1.20s)",
                            "narration": "Em Quioto, a Nintendo ria das movimentações da Sony. Confiando na liderança absoluta de mercado, Hiroshi Yamauchi insistia que os discos ópticos eram frágeis e tinham tempos de carregamento intoleráveis para jogos de ação."
                        },
                        {
                            "id": "c4_b",
                            "img": "producao/ep08/imagens/c4_b.jpg",
                            "time": "03:16 — 03:25 (9.0s)",
                            "title": "A Declaração Arrogante de Yamauchi",
                            "tag": "FALA ANIMADA · TYPEWRITER KINETIC",
                            "hud": "HIROSHI YAMAUCHI | 'OS CDS SÃO LENTOS DEMAIS. O FUTURO É O CARTUCHO.'",
                            "motion": "Declaração de Yamauchi digitada na tela sobre seu retrato com cantoneiras carmim",
                            "sfx": "sfx_typewriter_vintage_typing.mp3 (0.0s - 3.2s) + sfx_boom_low_hit_sub.mp3 (3.8s)",
                            "narration": "Yamauchi declarou à imprensa japonesa: 'Os CDs são lentos demais para jogos rápidos. O futuro continuará nos cartuchos de silício.' Mal sabia ele que estava assinando a sentença de morte da liderança da sua empresa."
                        },
                        {
                            "id": "c4_c",
                            "img": "producao/ep08/imagens/c4_c.jpg",
                            "time": "03:25 — 03:34 (8.5s)",
                            "title": "Split-Screen: Cartucho US$ 30 vs. CD US$ 1,50",
                            "tag": "O ABISMO INDUSTRIAL",
                            "hud": "LOGÍSTICA INDUSTRIAL | CARTUCHO: US$ 30 (3 MESES) VS. CD: US$ 1,50 (7 DIAS)",
                            "motion": "Comparativo 50/50 destacando a discrepância absurda de custos de produção",
                            "sfx": "sfx_paper_slide_handle_movement.mp3 (0.80s) + sfx_boom_low_hit_sub.mp3 (2.00s)",
                            "narration": "Era um abismo econômico brutal. Fabricar um cartucho de silício da Nintendo custava trinta dólares e exigia encomendar com três meses de antecedência. Prensas de CD da Sony estampavam discos por apenas um dólar e meio em sete dias."
                        },
                        {
                            "id": "c4_d",
                            "img": "producao/ep08/imagens/c4_d.jpg",
                            "time": "03:34 — 03:43 (8.5s)",
                            "title": "Hironobu Sakaguchi & A Equipe da Square",
                            "tag": "A REBELIÃO DOS ESTÚDIOS",
                            "hud": "TÓQUIO · ESTÚDIO SQUARESOFT | HIRONOBU SAKAGUCHI & OS LIMITES DO NINTENDO 64",
                            "motion": "Zoom In no criador de Final Fantasy em reunião criativa",
                            "sfx": "sfx_heartbeat_muffled_tension.mp3 (1.20s)",
                            "narration": "Para as produtoras independentes, essa margem era a diferença entre o lucro milionário e a falência. A lendária Squaresoft, joia da coroa da Nintendo, tentou colocar seu projeto cinematográfico no cartucho do N64 e percebeu que a conta não fechava."
                        },
                        {
                            "id": "c4_e",
                            "img": "producao/ep08/imagens/c4_e.jpg",
                            "time": "03:43 — 03:52 (9.5s)",
                            "title": "A Fuga Histórica de Final Fantasy VII",
                            "tag": "VÍDEO B-ROLL · CINEMÁTICA MIDGAR",
                            "hud": "FINAL FANTASY VII · 1997 | O GOLPE MORTAL NA HEGEMONIA DA NINTENDO",
                            "motion": "Corte de vídeo FMV de abertura com Cloud descendo do trem com a Buster Sword",
                            "sfx": "sfx_ui_alert_button_musical.mp3 (1.00s) + sfx_boom_low_hit_sub.mp3 (2.50s)",
                            "narration": "Em janeiro de 1996, a Square quebrou seu contrato com a Nintendo e assinou exclusividade com a Sony para lançar Final Fantasy VII em três CDs. Yamauchi ficou tão furioso que jurou banir a Square de Quioto para sempre. Mas o estrago estava feito."
                        },
                        {
                            "id": "c4_f",
                            "img": "producao/ep08/imagens/c4_f.jpg",
                            "time": "03:52 — 04:01 (8.5s)",
                            "title": "Sega Saturn & O Preço de US$ 399",
                            "tag": "A EMBOSCADA NA E3 DE 1995",
                            "hud": "E3 1995 · LOS ANGELES | SEGA ANUNCIA O SATURN DE SURPRESA POR US$ 399",
                            "motion": "Pan no console Sega Saturn revelando a concorrência desesperada",
                            "sfx": "sfx_whoosh_medium_transition.mp3 (0.45s)",
                            "narration": "Na primeira feira E3 de 1995 em Los Angeles, a Sega tentou atropelar o mercado anunciando o lançamento imediato do Saturn por quatrocentos dólares. Mal sabiam eles a resposta fulminante que a Sony havia preparado."
                        },
                        {
                            "id": "c4_g",
                            "img": "producao/ep08/imagens/c4_g.jpg",
                            "time": "04:01 — 04:10 (8.5s)",
                            "title": "Steve Race e o Golpe Histórico: $299",
                            "tag": "VÍDEO B-ROLL & TYPEWRITER KINETIC",
                            "hud": "E3 1995 · PALCO SONY | STEVE RACE DIZ TRÊS PALAVRAS: '$ 299'",
                            "motion": "Trecho real de vídeo de Steve Race ao microfone dizendo e a tela digitando: '$ 299'",
                            "sfx": "sfx_boom_low_hit_sub.mp3 (1.50s) no impacto do preço de 299 dólares",
                            "narration": "O presidente da Sony America, Steve Race, caminhou lentamente até o púlpito, pronunciou apenas três palavras no microfone: 'Duzentos e noventa e nove dólares', e desceu do palco. A plateia veio abaixo. Era o golpe de misericórdia."
                        }
                    ]
                }
            ]
        },
        {
            "num": 5,
            "title": "O Império de 100 Milhões & A Lição do Códice",
            "period": "PERÍODO HISTÓRICO: 1994 – PRESENTE",
            "time": "04:10 — 05:25",
            "cover": "producao/ep08/capas/capa_ato5.jpg",
            "desc": "O lançamento avassalador, a queda da dinastia e a lição suprema do Códice.",
            "scenes": [
                {
                    "num": "05",
                    "title": "O Triunfo de Kutaragi e o Veredito",
                    "time": "04:10 — 05:25",
                    "cuts": [
                        {
                            "id": "c5_a",
                            "img": "producao/ep08/imagens/c5_a.jpg",
                            "time": "04:10 — 04:19 (8.5s)",
                            "title": "Filas Quilométricas em Akihabara (1994)",
                            "tag": "LANÇAMENTO HISTÓRICO · JAPÃO",
                            "hud": "3 DE DEZEMBRO DE 1994 | O FENÔMENO DAS FILAS EM AKIHABARA, TÓQUIO",
                            "motion": "Pan cinematográfico sobre as multidões nas lojas de Tóquio",
                            "sfx": "sfx_whoosh_medium_transition.mp3 (0.45s) + murmúrios de multidão",
                            "narration": "No dia três de dezembro de 1994, o PlayStation chegou às lojas de Tóquio. Em menos de vinte e quatro horas, as cem mil primeiras unidades esgotaram. Os videogames deixavam de ser brinquedos de nicho e se tornavam o epicentro da cultura pop mundial."
                        },
                        {
                            "id": "c5_b",
                            "img": "producao/ep08/imagens/c5_b.jpg",
                            "time": "04:19 — 04:28 (9.0s)",
                            "title": "Ridge Racer: A Velocidade dos Polígonos",
                            "tag": "VÍDEO B-ROLL · PS1 ARCADE 3D",
                            "hud": "RIDGE RACER · NAMCO (PS1) | A TRANSIÇÃO DEFINITIVA DO ARCADE PARA A SALA",
                            "motion": "Corte dinâmico de gameplay de Ridge Racer acelerando em 3D",
                            "sfx": "sfx_ui_alert_button_musical.mp3 (1.00s)",
                            "narration": "Com jogos como Ridge Racer e Tekken rodando com fluidez idêntica aos fliperamas nos lares de todo o mundo, a Sony conquistou uma geração inteira de adolescentes que agora tinham orgulho de jogar PlayStation."
                        },
                        {
                            "id": "c5_c",
                            "img": "producao/ep08/imagens/c5_c.jpg",
                            "time": "04:28 — 04:37 (9.0s)",
                            "title": "O Massacre de Mercado: 102M vs 32M",
                            "tag": "AUDITORIA DE WALL STREET",
                            "hud": "MASSACRE DE MERCADO · 5ª GERAÇÃO | PLAYSTATION: 102 MILHÕES DE UNIDADES",
                            "motion": "Gráfico de barras analítico subindo com destaque dourado para a Sony",
                            "sfx": "sfx_ui_alert_button_musical.mp3 (1.20s) + sfx_boom_low_hit_sub.mp3 (2.50s)",
                            "narration": "O resultado foi um massacre industrial sem precedentes. O PlayStation quebrou a barreira histórica de cento e dois milhões de consoles vendidos, superando o Nintendo 64 por mais de três para um e dizimando o Sega Saturn."
                        },
                        {
                            "id": "c5_d",
                            "img": "producao/ep08/imagens/c5_d.jpg",
                            "time": "04:37 — 04:46 (8.5s)",
                            "title": "Ken Kutaragi: O Pai do PlayStation",
                            "tag": "RECONHECIMENTO GLOBAL TIME 100",
                            "hud": "REVISTA TIME · ANOS 2000 | KEN KUTARAGI: DE QUASE DEMITIDO A LÍDER DA SONY",
                            "motion": "Zoom In solene no engenheiro eleito uma das mentes mais influentes do planeta",
                            "sfx": "sfx_camera_shutter_click.mp3 (1.50s)",
                            "narration": "Ken Kutaragi, o homem que o conselho quase demitiu por audácia, foi alçado à presidência da divisão de entretenimento e transformou o PlayStation na marca mais valiosa e rentável de toda a existência corporativa da Sony."
                        },
                        {
                            "id": "c5_e",
                            "img": "producao/ep08/imagens/c5_e.jpg",
                            "time": "04:46 — 04:55 (8.5s)",
                            "title": "A Capitulação de Quioto & Satoru Iwata",
                            "tag": "O FIM DA DINASTIA YAMAUCHI",
                            "hud": "QUIOTO · 2002 | HIROSHI YAMAUCHI RENUNCIA APÓS 53 ANOS NO COMANDO",
                            "motion": "Zoom Out solene na transição de comando para Satoru Iwata",
                            "sfx": "sfx_boom_low_hit_sub.mp3 (1.50s)",
                            "narration": "Em 2002, após cinquenta e três anos de reinado absoluto, Hiroshi Yamauchi renunciou ao comando da Nintendo. A traição de Chicago de 1991 foi o erro mais desastroso da história corporativa japonesa: ao tentar sabotar a Sony, Quioto gerou seu maior algoz."
                        },
                        {
                            "id": "c5_f",
                            "img": "producao/ep08/imagens/c5_f.jpg",
                            "time": "04:55 — 05:03 (8.5s)",
                            "title": "Pasta Documental do Códice Selada",
                            "tag": "ARQUIVO CONFIDENCIAL SELADO",
                            "hud": "CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL | DOSSIÊ Nº 08 ENCERRADO",
                            "motion": "Enquadramento cinematográfico sobre a pasta de couro e o carimbo vermelho",
                            "sfx": "sfx_paper_slide_handle_movement.mp3 (0.50s) + sfx_stamp_press_marking_document.mp3 (2.00s)",
                            "narration": "O dossiê de hoje nos ensina que a soberba cega é sempre a mãe das derrotas mais humilhantes. No xadrez do poder corporativo, a arrogância diante de um parceiro estratégico é a rota mais rápida para a própria ruína."
                        },
                        {
                            "id": "c5_g",
                            "img": "producao/ep08/imagens/c5_g.jpg",
                            "time": "05:03 — 05:12 (9.0s)",
                            "title": "O Veredito Final do Códice",
                            "tag": "VEREDITO · TYPEWRITER KINETIC",
                            "hud": "O VEREDITO SUPREMO DO CÓDICE | A LIÇÃO DA TRAIÇÃO DE CHICAGO",
                            "motion": "Máxima investigativa digitada na tela em letras douradas sobre a pasta do arquivo",
                            "sfx": "sfx_typewriter_vintage_typing.mp3 (0.0s - 3.2s) + sfx_boom_low_hit_sub.mp3 (3.8s)",
                            "narration": "Nunca humilhe publicamente um rival que possui tecnologia superior e honra ferida. Porque quando a honra de um império é ferida, ele não vai apenas competir com você: ele vai trabalhar dia e noite até aniquilar o seu monopólio."
                        },
                        {
                            "id": "c5_h",
                            "img": "producao/ep08/imagens/c5_h.jpg",
                            "time": "05:12 — 05:25 (13.0s)",
                            "title": "Capa Oficial de Conclusão / Tela Final (YouTube End Screen)",
                            "tag": "END SCREEN & VÍDEOS NO AR",
                            "hud": "CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL | VÍDEOS RECOMENDADOS NA TELA",
                            "motion": "Cards interativos 16:9 indicando os episódios de Lamborghini vs Ferrari e o Hack do GTA 6",
                            "sfx": "sfx_ui_alert_button_musical.mp3 (1.00s e 4.00s)",
                            "narration": "Curta este vídeo se esta investigação revelou os bastidores da criação do PlayStation para você. Comente abaixo dizendo o que achou da atitude de Hiroshi Yamauchi e se a Nintendo mereceu o massacre que sofreu. Inscreva-se no Códice Corporativo e continue assistindo aos nossos outros dossiês que já estão no ar clicando nos cards recomendados na sua tela: a vingança da Lamborghini contra a Ferrari ou a história do jovem que invadiu os servidores da dona do GTA. Até o próximo dossiê."
                        }
                    ]
                }
            ]
        }
    ]
}

def main():
    print("=======================================================")
    print("🔄 ATUALIZANDO SCRIPT GERADOR DE HTML E PDF (EP 08)")
    print("=======================================================")
    
    # Atualizar scripts/ep08/gerar_html_para_pdf_ep08.py com EPISODE_DATA atualizado
    gen_script = BASE_DIR / "scripts" / "ep08" / "gerar_html_para_pdf_ep08.py"
    
    # Ler o script atual e substituir a seção EPISODE_DATA
    with open(gen_script, "r", encoding="utf-8") as f:
        content = f.read()
        
    start_idx = content.find("EPISODE_DATA = {")
    end_idx = content.find("def generate_html_document():")
    
    if start_idx != -1 and end_idx != -1:
        import pprint
        new_data_str = "EPISODE_DATA = " + pprint.pformat(EPISODE_DATA, indent=4, width=120) + "\n\n"
        updated_content = content[:start_idx] + new_data_str + content[end_idx:]
        with open(gen_script, "w", encoding="utf-8") as f:
            f.write(updated_content)
        print("✓ Script gerar_html_para_pdf_ep08.py atualizado com os 35 cortes e novo pacing!")
    else:
        print("⚠️ Não foi possível localizar o bloco EPISODE_DATA no script existente.")

    # Executar a compilação do HTML e do PDF
    print("\n📄 Executando compilação do Showcase HTML e PDF Diagramado...")
    res = subprocess.run([sys.executable, str(gen_script)], capture_output=True, text=True)
    print(res.stdout)
    if res.stderr:
        print("Avisos/Erros:", res.stderr)

if __name__ == "__main__":
    main()
