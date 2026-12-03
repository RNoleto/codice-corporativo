"""
Gerador de HTML Completo para PDF & Showcase Interativo · Episódio 10: A Dinastia Gucci
Códice Corporativo
Gera o Showcase Interativo HTML autossuficiente e o PDF diagramado com todas as 32 imagens forenses em alta resolução,
cantoneiras duplas 90° rigorosamente simétricas (ouro #FFC72C e carmim #E31837), transições de Flash Fotográfico,
sound design pericial, HUDs alinhados cena a cena, e a tríade obrigatória de CTA.
"""

import sys
import os
import base64
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent
CODICE_DIR = BASE_DIR / "codice-corporativo"
EP10_DIR = CODICE_DIR / "episodios" / "ep10_a_dinastia_gucci"

HTML_SHOWCASE_ROOT = BASE_DIR / "a-dinastia-gucci-luxo-paranoia-e-sangue.html"
HTML_SHOWCASE_EP = EP10_DIR / "showcase" / "02_Showcase_Interativo_Ep10.html"
PDF_OUT_EP = EP10_DIR / "pdf" / "01_Roteiro_Visual_Diagramado_Ep10.pdf"
PDF_OUT_ROOT = BASE_DIR / "A_Dinastia_Gucci_Roteiro_Visual_Ep10.pdf"

EPISODE_DATA = {
    'title': 'A Dinastia Gucci: Luxo, Paranoia e Sangue',
    'subtitle': 'Como a família mais elegante do mundo se destruiu por dentro até quatro tiros em Milão.',
    'meta_badge': 'DOCUMENTÁRIO FORENSE · EPISÓDIO 10 · CÓDICE CORPORATIVO',
    'hero_image': 'producao/ep10/capas/hero_gucci.jpg',
    'stats': {
        'duration': '15m 45s',
        'acts': 5,
        'scenes': 15,
        'cuts': 25,
        'pacing': '8.0s — 10.0s (Retenção Máxima)',
        'flash_fx': '⚡ Flash Fotográfico & Shutter SFX'
    },
    'acts': [
        {
            'num': 1,
            'title': 'O Couro e a Forja',
            'period': 'PERÍODO HISTÓRICO: 1897 – 1953',
            'desc': 'Da portaria do The Savoy Hotel em Londres à fundação da bottega toscana, a criação da Bolsa Bamboo e o veneno da discórdia familiar.',
            'cover': 'producao/ep10/capas/capa_ato1.jpg',
            'time': '00:00 — 03:09',
            'scenes': [
                {
                    'num': '01',
                    'title': 'O Hook In Medias Res & O Segredo do Savoy',
                    'time': '00:00 — 01:21',
                    'cuts': [
                        {
                            'id': 'C1_A',
                            'title': 'Guccio Gucci no The Savoy Hotel',
                            'time': '00:00 — 00:09 (9.0s)',
                            'tag': 'GÊNESE DOCUMENTADA // EVIDÊNCIA #01-A',
                            'flash': True,
                            'img': 'producao/ep10/imagens/c1_a.jpg',
                            'hud': 'LONDRES (UK) · THE SAVOY HOTEL (51°30\'36"N 0°07\'13"W) | GUCCIO GUCCI OBSERVA A ARISTOCRACIA BRITÂNICA',
                            'sujeito': 'GUCCIO GUCCI (16 ANOS) · MENSAGEIRO & LAVADOR DE PRATOS // OBSERVADOR DA ARISTOCRACIA',
                            'motion': 'Ken Burns Face-First lento com Flash Fotográfico de Revelação (0.25s) e cantoneiras duplas 90°',
                            'sfx': 'sfx_boom_low_hit_sub.mp3 (0.8s) + sfx_whoosh_heavy_cinematic.mp3 + sfx_camera_shutter_click.mp3',
                            'bgm': 'drone_tension_52hz_sub.mp3 (-16dB contínuo)',
                            'narration': 'Em 1897, um jovem italiano de dezesseis anos lavava pratos e carregava baús de couro nos corredores de mármore do luxuoso Hotel Savoy, em Londres. Seu nome era Guccio Gucci. Ali, observando a aristocracia britânica, ele compreendeu o maior segredo do capitalismo moderno: o luxo não é um produto; é um passaporte de poder.'
                        },
                        {
                            'id': 'C1_B',
                            'title': 'A Primeira Bottega na Via della Vigna Nuova',
                            'time': '00:09 — 00:18 (9.0s)',
                            'tag': 'REGISTRO COMERCIAL ATIVO // EVIDÊNCIA #01-B',
                            'flash': True,
                            'img': 'producao/ep10/imagens/c1_b.jpg',
                            'hud': 'FLORENÇA (ITÁLIA) · VIA DELLA VIGNA NUOVA (43°46\'18"N 11°15\'06"E) | OFICINA ARTESANAL DE SELARIA E MALAS',
                            'sujeito': 'CASA GUCCI (SEDE FUNDACIONAL) · OFICINA ARTESANAL DE SELARIA PARA A CAVALARIA TOSCANA',
                            'motion': 'Pan lateral suave com Flash Fotográfico Histórico (0.20s) e cantoneiras duplas 90°',
                            'sfx': 'sfx_camera_shutter_click.mp3 + sfx_hit_sub_accent.mp3 (0.50s) + sfx_whoosh_medium_transition.mp3',
                            'bgm': 'drone_ambient_warm_tension.mp3 (-18dB)',
                            'narration': 'Ao retornar à sua terra natal em 1921, Guccio abriu sua primeira oficina na Via della Vigna Nuova. Ele não começou vendendo moda; vendia selas, arreios e malas para nobres cavaleiros toscanos. Cada costura era executada à mão por mestres artesãos que herdaram séculos de tradição.'
                        },
                        {
                            'id': 'C1_C',
                            'title': 'A Escassez de Guerra e o Padrão Diamante',
                            'time': '00:18 — 00:27 (9.0s)',
                            'tag': 'PATENTE TÊXTIL HOMOLOGADA // EVIDÊNCIA #01-C',
                            'flash': True,
                            'img': 'producao/ep10/imagens/c1_c.jpg',
                            'hud': 'SCANDICCI / FLORENÇA · CURTUME E TEAR GUCCI | EMBARGO FASCISTA CRIA O PADRÃO DIAMANTE',
                            'sujeito': 'PADRÃO DIAMANTE (JUTA E CÂNHAMO) · PRIMEIRO MONOGRAMA DA MARCA',
                            'motion': 'Zoom In dramático com Flash Duplo Têxtil (0.25s) revelando a trama entrelaçada',
                            'sfx': 'sfx_paper_slide_fast.mp3 (0.3s) + sfx_riser_tension_swell.mp3 (1.10s) + sfx_camera_shutter_click.mp3',
                            'bgm': 'drone_tension_strings_rise.mp3 (-15dB)',
                            'narration': 'Quando a Liga das Nações impôs sanções contra a Itália e o couro se tornou quase inalcançável, Guccio teve uma sacada genial: teceu linho, juta e cânhamo estampados com pequenos losangos interligados. Nascia o padrão Diamante — o primeiro monograma clássico da marca.'
                        }
                    ]
                },
                {
                    'num': '02',
                    'title': 'A Invenção da Bolsa Bamboo & O Pecado Original',
                    'time': '01:21 — 03:09',
                    'cuts': [
                        {
                            'id': 'C1_D',
                            'title': 'A Invenção da Bolsa Bamboo',
                            'time': '00:27 — 00:36 (9.0s)',
                            'tag': 'DESIGN CLÁSSICO PERPÉTUO // EVIDÊNCIA #01-D',
                            'flash': True,
                            'img': 'producao/ep10/imagens/c1_d.jpg',
                            'hud': 'FLORENÇA · OFICINA DE EXPERIMENTAÇÃO TÉRMICA | CURVATURA TÉRMICA DE VARAS JAPONESAS',
                            'sujeito': 'A BOLSA BAMBOO (MODELO 1947) · ÍCONE DO LUXO PÓS-GUERRA',
                            'motion': 'Ken Burns nos relevos polidos do bambu com Flash Fotográfico de Moda (0.25s)',
                            'sfx': 'sfx_hit_metallic_accent.mp3 + sfx_boom_low_hit_sub.mp3 (0.75s) + sfx_camera_shutter_click.mp3',
                            'bgm': 'drone_tension_52hz_sub.mp3 (-16dB)',
                            'narration': 'Com a Itália destruída após a Segunda Guerra e os metais severamente racionados, os mestres de Florença usaram varas de bambu importadas do Japão e, curvando-as sob maçaricos artesanais, moldaram a alça da lendária Bolsa Bamboo. Uma obra de arte que transformou a marca em fenômeno global.'
                        },
                        {
                            'id': 'C1_E',
                            'title': 'O Patriarca e a Semente da Discórdia',
                            'time': '00:36 — 00:45 (9.0s)',
                            'tag': 'FALECIMENTO EM JANEIRO/1953 // EVIDÊNCIA #01-E',
                            'flash': True,
                            'img': 'producao/ep10/imagens/c1_e.jpg',
                            'hud': 'MILÃO / FLORENÇA · RESIDÊNCIA DA FAMÍLIA GUCCI | RETRATO DO PATRIARCA GUCCIO GUCCI (1881–1953)',
                            'sujeito': 'GUCCIO GUCCI · PATRIARCA FUNDADOR // CRIADOR DA DISPUTA ENTRE OS FILHOS',
                            'motion': 'Ken Burns Face-First no olhar severo do patriarca com cantoneiras duplas 90°',
                            'sfx': 'sfx_heartbeat_muffled_tension.mp3 + sfx_boom_low_hit_sub.mp3 (1.20s) + sfx_camera_shutter_click.mp3',
                            'bgm': 'drone_tension_deep_pulse.mp3 (-14dB crescendo)',
                            'narration': 'Mas o velho Guccio era um pai impiedoso. Para garantir que seus filhos fossem predadores no comércio, colocou Aldo, Rodolfo e Vasco para competirem ferozmente entre si desde a infância. Ele acreditava que o conflito os tornaria invencíveis; mal sabia que havia selado a destruição de seu próprio império.'
                        }
                    ]
                }
            ]
        },
        {
            'num': 2,
            'title': 'O Império da 5ª Avenida',
            'period': 'PERÍODO HISTÓRICO: 1953 – 1980',
            'desc': 'A conquista dos Estados Unidos por Aldo Gucci, o mocassim Horsebit em Wall Street, o Jet Set de Jackie Kennedy e o lenço Flora de Grace Kelly.',
            'cover': 'producao/ep10/capas/capa_ato2.jpg',
            'time': '03:09 — 06:18',
            'scenes': [
                {
                    'num': '03',
                    'title': 'A Conquista de Manhattan e o Uniforme de Wall Street',
                    'time': '03:09 — 04:30',
                    'cuts': [
                        {
                            'id': 'C2_A',
                            'title': 'Aldo Gucci e a Invasão de Manhattan',
                            'time': '00:45 — 00:54 (9.0s)',
                            'tag': 'PRIMEIRA LOJA ITALIANA NOS EUA // EVIDÊNCIA #02-A',
                            'flash': True,
                            'img': 'producao/ep10/imagens/c2_a.jpg',
                            'hud': 'NOVA YORK (EUA) · 58TH ST & 5TH AVE (40°45\'49"N 73°58\'19"W) | ALDO GUCCI ABRE A 5ª AVENIDA',
                            'sujeito': 'ALDO GUCCI (DIRETOR EXECUTIVO) · CONQUISTADOR DO MERCADO AMERICANO',
                            'motion': 'Ken Burns Face-First de Aldo Gucci sob a vitrine de Manhattan com Flash Paparazzi (0.20s)',
                            'sfx': 'sfx_camera_shutter_click.mp3 + sfx_cash_register_vintage.mp3 + sfx_boom_low_hit_sub.mp3 (0.8s)',
                            'bgm': 'drone_sub_tension_jazz_cues.mp3 (-17dB)',
                            'narration': 'Duas semanas antes da morte do pai em 1953, Aldo Gucci desafiou a proibição da família e inaugurou a primeira loja em Nova York. Foi a primeira grife de luxo italiana a desembarcar na América. Aldo era um gênio de marketing implacável: ele convenceu os bilionários da 5ª Avenida de que a elegância absoluta vinha da Toscana.'
                        },
                        {
                            'id': 'C2_B',
                            'title': 'O Mocassim Horsebit e o Duplo GG',
                            'time': '00:54 — 01:03 (9.0s)',
                            'tag': 'ACERVO PERMANENTE DO MUSEU MOMA // EVIDÊNCIA #02-B',
                            'flash': True,
                            'img': 'producao/ep10/imagens/c2_b.jpg',
                            'hud': 'NOVA YORK · WALL STREET & MOMA COLLECTION | O MOCASSIM COM FREIO DOURADO E O MONOGRAMA GG',
                            'sujeito': 'MOCASSIM HORSEBIT & MONOGRAMA GG · UNIFORME NÃO-OFICIAL DE WALL STREET',
                            'motion': 'Zoom In de precisão nas fivelas de metal dourado e monograma duplo G',
                            'sfx': 'sfx_hit_metallic_accent.mp3 + sfx_boom_sub_impact.mp3 (0.65s) + sfx_camera_shutter_click.mp3',
                            'bgm': 'drone_tension_steady_60hz.mp3 (-16dB)',
                            'narration': 'Em 1953, Aldo criou o sapato que viraria o uniforme de Wall Street: o mocassim com freio de cavalo dourado. E para imortalizar o pai, desenhou o monograma definitivo: as duas letras G entrelaçadas. Usar Gucci tornou-se a senha silenciosa do poder financeiro internacional.'
                        }
                    ]
                },
                {
                    'num': '04',
                    'title': 'Jackie Kennedy, Grace Kelly & A Fratura Oculta',
                    'time': '04:30 — 06:18',
                    'cuts': [
                        {
                            'id': 'C2_C',
                            'title': 'Jackie Kennedy e o Apogeu do Jet Set',
                            'time': '01:03 — 01:12 (9.0s)',
                            'tag': 'REGISTRO DE IMPRENSA INTERNACIONAL // EVIDÊNCIA #02-C',
                            'flash': True,
                            'img': 'producao/ep10/imagens/c2_c.jpg',
                            'hud': 'ILHA DE CAPRI (ITÁLIA) & CASA BRANCA | JACKIE KENNEDY CONSAGRA A BOLSA "THE JACKIE"',
                            'sujeito': 'JACQUELINE KENNEDY · ÍCONE DE ESTILO GLOBAL // INSPIRADORA DA BOLSA OFICIAL',
                            'motion': 'Ken Burns na fotografia de Jackie com Flash Strobe de Paparazzi múltiplos (0.25s)',
                            'sfx': 'sfx_camera_shutter_click.mp3 contínuo + sfx_whoosh_medium_transition.mp3',
                            'bgm': 'drone_tension_pulse_dark.mp3 (-16dB)',
                            'narration': 'Quando a primeira-dama Jacqueline Kennedy foi fotografada pelas ruas de Capri protegendo-se dos fotógrafos com sua bolsa de ombro Gucci, a loucura foi imediata. A marca rebatizou o modelo como "The Jackie". Quem carregava aquela peça pertencia à realeza invisível do planeta.'
                        },
                        {
                            'id': 'C2_D',
                            'title': 'O Lenço Flora de Grace Kelly',
                            'time': '01:12 — 01:21 (9.0s)',
                            'tag': 'OBRA DE ARTE EM SEDA PURA // EVIDÊNCIA #02-D',
                            'flash': True,
                            'img': 'producao/ep10/imagens/c2_d.jpg',
                            'hud': 'MILÃO (VIA MONTE NAPOLEONE) & PALÁCIO DE MÔNACO | ESTAMPA FLORA COM 43 ESPÉCIES BOTÂNICAS',
                            'sujeito': 'PRINCESA GRACE KELLY & VITTORIO ACCORNERO · ENCOMENDA REAL EXCLUSIVA DE RODOLFO GUCCI',
                            'motion': 'Pan suave pelas ilustrações botânicas com Flash Suave de Seda (0.20s)',
                            'sfx': 'sfx_gentle_harp_glissando.mp3 + sfx_whoosh_soft_silk.mp3 (0.35s) + sfx_camera_shutter_click.mp3',
                            'bgm': 'drone_strings_harmony_subtle.mp3 (-17dB)',
                            'narration': 'Em 1966, a Princesa Grace Kelly entrou na boutique de Milão. Rodolfo Gucci insistiu em lhe dar um presente inestimável. Ao saber que ela desejava um lenço floral, chamou às pressas o artista Vittorio Accornero. Nascia a icônica estampa Flora: quarenta e três espécies de flores em seda pura.'
                        },
                        {
                            'id': 'C2_E',
                            'title': 'Rodolfo Gucci: O Ator que Desprezava o Comércio',
                            'time': '01:21 — 01:30 (9.0s)',
                            'tag': 'SPLIT-SCREEN 50/50: ALDO VS RODOLFO // EVIDÊNCIA #02-E',
                            'flash': False,
                            'img': 'producao/ep10/imagens/c2_e.jpg',
                            'hud': 'MILÃO · VILLA PRIVADA & ESTÚDIOS | 50% ALDO GUCCI VS 50% RODOLFO GUCCI: A DIVISÃO QUE PARALISOU A MARCA',
                            'sujeito': 'RODOLFO GUCCI (MAURIZIO D’ANCORA) · CO-PROPRIETÁRIO (50% DAS AÇÕES)',
                            'motion': 'Split-Screen 50/50 com linha divisória carmim/dourada #E31837 e Ken Burns em ambos os lados',
                            'sfx': 'sfx_tension_rise_strings.mp3 + sfx_boom_low_hit_sub.mp3 (1.00s) + sfx_whoosh_heavy_cinematic.mp3',
                            'bgm': 'drone_tension_52hz_sub.mp3 (-14dB crescendo)',
                            'narration': 'Mas nos bastidores, o ódio borbulhava. Rodolfo, ex-galã de cinema mudo, detestava a expansão agressiva do irmão Aldo, chamando-a de vulgarização barata. Quando o terceiro irmão, Vasco, morreu em 1974, as ações foram divididas rigidamente: cinquenta por cento para Aldo e cinquenta para Rodolfo. A guerra civil estava armada.'
                        }
                    ]
                }
            ]
        },
        {
            'num': 3,
            'title': 'O Filho que Traiu o Pai',
            'period': 'PERÍODO HISTÓRICO: 1980 – 1986',
            'desc': 'A rebelião estilística de Paolo Gucci, o sangue na sala de reunião, a delação ao fisco americano e o patriarca de 81 anos algemado.',
            'cover': 'producao/ep10/capas/capa_ato3.jpg',
            'time': '06:18 — 09:27',
            'scenes': [
                {
                    'num': '05',
                    'title': 'A Rebelião de Paolo & A Porrada em Florença',
                    'time': '06:18 — 07:45',
                    'cuts': [
                        {
                            'id': 'C3_A',
                            'title': 'Paolo Gucci e a Rebelião do Design',
                            'time': '01:30 — 01:39 (9.0s)',
                            'tag': 'DEMITIDO E BANIDO DO CONSELHO // EVIDÊNCIA #03-A',
                            'flash': True,
                            'img': 'producao/ep10/imagens/c3_a.jpg',
                            'hud': 'FLORENÇA / ROMA · OFICINAS DA VIA CONDOTTI | PAOLO GUCCI: O HERDEIRO REBELDE DA LINHA PRÓPRIA',
                            'sujeito': 'PAOLO GUCCI (FILHO DE ALDO) · VICE-PRESIDENTE DE DESIGN',
                            'motion': 'Ken Burns Face-First em Paolo com Flash de Tensão (0.20s) e cantoneiras 90°',
                            'sfx': 'sfx_paper_slide_fast.mp3 + sfx_boom_low_hit_sub.mp3 (0.8s) + sfx_camera_shutter_click.mp3',
                            'bgm': 'drone_dark_industrial_sub.mp3 (-16dB)',
                            'narration': 'Na terceira geração, o vulcão entrou em erupção. Paolo Gucci, filho de Aldo e talentoso diretor de estilo, queria modernizar a marca e criar uma linha acessível: "Paolo Gucci". Para o pai e o tio, aquilo era traição de sangue e uma profanação inaceitável contra o templo do luxo.'
                        },
                        {
                            'id': 'C3_B',
                            'title': 'A Briga com Sangue na Diretoria de Florença',
                            'time': '01:39 — 01:48 (9.0s)',
                            'tag': 'BOLETIM DE OCORRÊNCIA POLICIAL // EVIDÊNCIA #03-B',
                            'flash': False,
                            'img': 'producao/ep10/imagens/c3_b.jpg',
                            'hud': 'FLORENÇA · SALA DO CONSELHO DE ADMINISTRAÇÃO | AGRESSÃO FÍSICA COM LESÃO CORPORAL GRAVE',
                            'sujeito': 'ALDO, RODOLFO, MAURIZIO & PAOLO GUCCI · CONFRONTO FÍSICO COM CINZEIRO DESPEDAÇADO',
                            'motion': 'Zoom In tenso na ata do conselho e marcas de confronto com bordas carmim',
                            'sfx': 'sfx_glass_shatter.mp3 (cinzeiro despedaçado) + sfx_boom_low_hit_sub.mp3 (1.20s)',
                            'bgm': 'drone_heartbeat_accelerated_tension.mp3 (-15dB)',
                            'narration': 'Em maio de 1982, numa reunião fechada em Florença, os insultos deram lugar à pancadaria. Paolo foi agredido fisicamente pelo próprio pai e pelos primos. Ele deixou o edifício histórico com o rosto ensanguentado e um gravador partido na mão, jurando vingança pública perante as câmeras de TV.'
                        }
                    ]
                },
                {
                    'num': '06',
                    'title': 'O Golpe do IRS & O Patriarca na Penitenciária',
                    'time': '07:45 — 09:27',
                    'cuts': [
                        {
                            'id': 'C3_C',
                            'title': 'As Fitas Secretas e o Golpe do IRS',
                            'time': '01:48 — 01:57 (9.0s)',
                            'tag': 'MICROFILMES E FITAS CLANDESTINAS // EVIDÊNCIA #03-C',
                            'flash': False,
                            'img': 'producao/ep10/imagens/c3_c.jpg',
                            'hud': 'MANHATTAN (NOVA YORK) · PROCURADOR FEDERAL | DELAÇÃO DE SONEGAÇÃO FISCAL DE US$ 7 MILHÕES',
                            'sujeito': 'RECEITA FEDERAL AMERICANA (IRS) & PAOLO GUCCI · ENTREGA DE ESCUTAS E BALANÇOS OFFSHORE',
                            'motion': 'Mesa forense investigativa com tachas, marcador amarelo neon e fitas magnéticas',
                            'sfx': 'sfx_tape_recorder_rewind.mp3 + bipe de escuta telefônica + sfx_boom_low_hit_sub.mp3 (0.9s)',
                            'bgm': 'drone_sub_electronic_paranoia.mp3 (-16dB)',
                            'narration': 'A vingança de Paolo foi fria e calculada. Munido de escutas telefônicas clandestinas que gravara durante anos e balanços de empresas fantasmas no Panamá e em Hong Kong, ele caminhou até o quartel-general da Receita Federal Americana e delatou seu próprio pai por sonegação de sete milhões de dólares.'
                        },
                        {
                            'id': 'C3_D',
                            'title': 'Aldo Gucci Algemado aos 81 Anos',
                            'time': '01:57 — 02:06 (9.0s)',
                            'tag': 'PENA: 1 ANO E 1 DIA DE CADEIA // EVIDÊNCIA #03-D',
                            'flash': True,
                            'img': 'producao/ep10/imagens/c3_d.jpg',
                            'hud': 'NOVA YORK · TRIBUNAL DISTRITAL DO SUL DE NOVA YORK | O MAGNATA DE 81 ANOS CONDENADO À PRISÃO',
                            'sujeito': 'ALDO GUCCI (RÉU CONDENADO) · FRAUDE FISCAL FEDERAL E EVASÃO DE DIVISAS',
                            'motion': 'Ken Burns Face-First solene sob Flashes Forenses e martelo de juiz com cantoneiras 90°',
                            'sfx': 'sfx_gavel_strike_court.mp3 + sfx_camera_shutter_click.mp3 + sfx_boom_low_hit_sub.mp3 (1.10s)',
                            'bgm': 'drone_tension_solemn_strings.mp3 (-15dB)',
                            'narration': 'Em setembro de 1986, o homem que construíra o império de luxo mais sofisticado do planeta ouviu o juiz federal em Manhattan proferir a sentença: culpado. Aos 81 anos de idade, Aldo Gucci foi algemado e condenado a um ano e um dia de prisão federal.'
                        },
                        {
                            'id': 'C3_E',
                            'title': 'O Patriarca no Presídio de Eglin',
                            'time': '02:06 — 02:15 (9.0s)',
                            'tag': 'DETENTO FED-REG #12093-054 // EVIDÊNCIA #03-E',
                            'flash': True,
                            'img': 'producao/ep10/imagens/c3_e.jpg',
                            'hud': 'FLÓRIDA (EUA) · EGLIN FEDERAL PRISON CAMP | DO TOPO DO MUNDO À FAXINA PRISIONAL',
                            'sujeito': 'ALDO GUCCI (DETENTO #12093-054) · CUMPRIMENTO DE PENA EM REGIME FECHADO',
                            'motion': 'Ken Burns lento nos portões da penitenciária federal com cantoneiras duplas 90°',
                            'sfx': 'sfx_prison_gate_slam.mp3 (portão metálico) + sfx_boom_low_hit_sub.mp3 (1.20s)',
                            'bgm': 'drone_cello_mournful_sub.mp3 (-16dB)',
                            'narration': 'No presídio federal, o octogenário limpava refeitórios e lavava pratos, exatamente como seu pai fizera no Savoy oitenta anos antes. Ao cruzar os portões, Aldo desabafou com amargura: "Não guardo ódio do governo dos Estados Unidos. Culpo a ganância desmedida do meu próprio sangue".'
                        }
                    ]
                }
            ]
        },
        {
            'num': 4,
            'title': 'O Último Golpe de Maurizio',
            'period': 'PERÍODO HISTÓRICO: 1986 – 1993',
            'desc': 'A ascensão de Maurizio Gucci e Patrizia Reggiani, a assinatura forjada, a fuga para a Suíça, a megalomania do iate Créole e a expulsão pela Investcorp.',
            'cover': 'producao/ep10/capas/capa_ato4.jpg',
            'time': '09:27 — 12:36',
            'scenes': [
                {
                    'num': '07',
                    'title': 'O Matrimônio da Ambição & A Fuga Alpina',
                    'time': '09:27 — 11:00',
                    'cuts': [
                        {
                            'id': 'C4_A',
                            'title': 'O Casamento com Patrizia Reggiani',
                            'time': '02:15 — 02:24 (9.0s)',
                            'tag': 'UNIÃO CONSUMADA // EVIDÊNCIA #04-A',
                            'flash': True,
                            'img': 'producao/ep10/imagens/c4_a.jpg',
                            'hud': 'MILÃO · IGREJA DE SANTA MARIA DELLA PACE | O MATRIMÔNIO CONTESTADO PELO PATRIARCA RODOLFO',
                            'sujeito': 'MAURIZIO GUCCI & PATRIZIA REGGIANI · ALIANÇA DE PODER E AMBIÇÃO',
                            'motion': 'Ken Burns nos noivos com Flash de Casamento de Elite (0.25s) e cantoneiras 90°',
                            'sfx': 'sfx_camera_shutter_click.mp3 + badalo de sino antigo + sfx_boom_low_hit_sub.mp3 (0.70s)',
                            'bgm': 'drone_tension_organ_church.mp3 (-17dB)',
                            'narration': 'Com a morte de Rodolfo em 1983, cinquenta por cento das ações passaram para seu único herdeiro: Maurizio Gucci. Ao seu lado estava sua esposa, a ambiciosa Patrizia Reggiani — a quem o falecido sogro sempre chamara de "uma oportunista vulgar". Agora, o casal tinha as chaves do império.'
                        },
                        {
                            'id': 'C4_B',
                            'title': 'A Assinatura Forjada e a Fuga para a Suíça',
                            'time': '02:24 — 02:33 (9.0s)',
                            'tag': 'MANDADO DE PRISÃO EXPEDIDO // EVIDÊNCIA #04-B',
                            'flash': False,
                            'img': 'producao/ep10/imagens/c4_b.jpg',
                            'hud': 'FRONTEIRA ITÁLIA-SUÍÇA (ST. MORITZ · ALPES SUÍÇOS) | ASSINATURA FORJADA E FUGA DE MOTOCICLETA',
                            'sujeito': 'MAURIZIO GUCCI (FORAGIDO DA JUSTIÇA) · FRAUDE PERICIAL EM CERTIFICADOS DE AÇÕES',
                            'motion': 'Pan rápido nas curvas alpinas com sirenes e luzes estroboscópicas de perseguição policial',
                            'sfx': 'sfx_police_siren_distant.mp3 + sfx_motorcycle_engine_rev.mp3 + sfx_boom_low_hit_sub.mp3 (0.9s)',
                            'bgm': 'drone_sub_pursuit_tension.mp3 (-14dB)',
                            'narration': 'Para não pagar quarenta por cento de imposto de herança, a assinatura de Rodolfo foi falsificada nas ações. Quando a polícia fiscal italiana bateu à sua porta com mandado de prisão, Maurizio subiu em sua motocicleta e fugiu pelas curvas dos Alpes até a Suíça como foragido internacional.'
                        }
                    ]
                },
                {
                    'num': '08',
                    'title': 'O Iate Créole & A Expulsão Compulsória',
                    'time': '11:00 — 12:36',
                    'cuts': [
                        {
                            'id': 'C4_C',
                            'title': 'O Megalômano a Bordo do Créole',
                            'time': '02:33 — 02:42 (9.0s)',
                            'tag': 'DILAPIDAÇÃO DE CAIXA DA EMPRESA // EVIDÊNCIA #04-C',
                            'flash': True,
                            'img': 'producao/ep10/imagens/c4_c.jpg',
                            'hud': 'MAR MEDITERRÂNEO (MÔNACO & SAINT-TROPEZ) | MAURIZIO REFORMA O MAIOR VELEIRO DE MADEIRA DO MUNDO',
                            'sujeito': 'MAURIZIO GUCCI & MEGA-IATE CRÉOLE · GASTOS ASTRONÔMICOS EM MEIO AO PREJUÍZO',
                            'motion': 'Ken Burns no casco do iate Créole com Flash de Revista de Luxo (0.25s)',
                            'sfx': 'sfx_ocean_wind_waves.mp3 + sfx_camera_shutter_click.mp3 + sfx_boom_low_hit_sub.mp3 (0.75s)',
                            'bgm': 'drone_tension_sub_low.mp3 (-16dB)',
                            'narration': 'Absolvido por tecnicalidade e aliado ao fundo árabe Investcorp, Maurizio expulsou os primos e assumiu o trono. Mas sua gestão foi um delírio megalômano: gastou fortunas reformando o iate Créole, o maior veleiro privado do mundo, comprando jatos e palácios enquanto as lojas acumulavam prejuízos astronômicos.'
                        },
                        {
                            'id': 'C4_D',
                            'title': 'A Intervenção da Investcorp',
                            'time': '02:42 — 02:51 (9.0s)',
                            'tag': 'ULTIMATO DE FALÊNCIA // EVIDÊNCIA #04-D',
                            'flash': False,
                            'img': 'producao/ep10/imagens/c4_d.jpg',
                            'hud': 'LONDRES & MILÃO · SALAS DE DIRETORIA BANCÁRIA | BANQUEIROS ÁRABES EXIGEM A VENDA FORÇADA',
                            'sujeito': 'FUNDO ÁRABE INVESTCORP · RESGATE DE DÍVIDAS DE US$ 40 MILHÕES',
                            'motion': 'Zoom In dramático nos balanços no vermelho e contrato de venda compulsória',
                            'sfx': 'batida seca de punho na mesa + sfx_whoosh_heavy_cinematic.mp3 + sfx_boom_low_hit_sub.mp3 (1.00s)',
                            'bgm': 'drone_tension_strings_rise.mp3 (-15dB crescendo)',
                            'narration': 'Em 1993, a Gucci devia mais de quarenta milhões de dólares e não conseguia honrar o pagamento dos artesãos em Florença. Os banqueiros da Investcorp colocaram um ultimato brutal na mesa de Maurizio: assine a venda compulsória de sua fatia ou declaramos a falência pública da marca amanhã.'
                        },
                        {
                            'id': 'C4_E',
                            'title': 'A Expulsão Total da Família Gucci',
                            'time': '02:51 — 03:00 (9.0s)',
                            'tag': 'EXTINÇÃO DO CLÃ NA EMPRESA // EVIDÊNCIA #04-E',
                            'flash': True,
                            'img': 'producao/ep10/imagens/c4_e.jpg',
                            'hud': 'MILÃO · SEDE CORPORATIVA | VENDA POR US$ 120 MILHÕES: NENHUM HERDEIRO RESTA',
                            'sujeito': 'MAURIZIO GUCCI (ÚLTIMO HERDEIRO) · VENDA DE 100% DO CONTROLE ACIONÁRIO',
                            'motion': 'Ken Burns no carimbo de venda definitiva com Flash Solene (0.25s) e cantoneiras 90°',
                            'sfx': 'sfx_paper_slide_fast.mp3 + sfx_camera_shutter_click.mp3 + sfx_boom_low_hit_sub.mp3 (1.40s)',
                            'bgm': 'drone_vacuum_heavy_sub.mp3 (-14dB)',
                            'narration': 'Maurizio capitulou e vendeu suas ações por cento e vinte milhões de dólares. Pela primeira vez em setenta e dois anos de história, nenhum centavo e nenhum herdeiro com o sobrenome Gucci pertencia à Casa Gucci. A dinastia havia sido completamente varrida da própria empresa.'
                        }
                    ]
                }
            ]
        },
        {
            'num': 5,
            'title': 'Quatro Tiros na Via Palestro',
            'period': 'PERÍODO HISTÓRICO: 1994 – 1998',
            'desc': 'A manhã chuvosa de 27 de março de 1995, a execução de Maurizio, o diário com a palavra "PARADEISOS", a prisão da Viúva Negra e a ressurreição por Tom Ford.',
            'cover': 'producao/ep10/capas/capa_ato5.jpg',
            'time': '12:36 — 15:45',
            'scenes': [
                {
                    'num': '09',
                    'title': 'A Execução Fria na Via Palestro 20',
                    'time': '12:36 — 14:00',
                    'cuts': [
                        {
                            'id': 'C5_A',
                            'title': 'A Manhã Chuvosa na Via Palestro 20',
                            'time': '03:00 — 03:09 (9.0s)',
                            'tag': 'LOCAL DO CRIME ISOLADO // EVIDÊNCIA #05-A',
                            'flash': False,
                            'img': 'producao/ep10/imagens/c5_a.jpg',
                            'hud': 'MILÃO · VIA PALESTRO, 20 (45°28\'14"N 9°11\'58"E) | OS ÚLTIMOS PASSOS DE MAURIZIO GUCCI',
                            'sujeito': 'MAURIZIO GUCCI (ALVO DA EMBOSCADA) · CHEGADA AO ESCRITÓRIO SOB CHUVA',
                            'motion': 'Câmera lenta na fachada do edifício sob chuva fina e passos silenciosos',
                            'sfx': 'sfx_rain_gentle_ambience.mp3 + passos sobre paralelepípedo + sfx_hit_sub_accent.mp3',
                            'bgm': 'sfx_rain_gentle_ambience.mp3 (-16dB) + drone_sub_creepy_ambient.mp3',
                            'narration': 'Às oito e meia da manhã de vinte e sete de março de 1995, Maurizio Gucci desceu de seu carro e subiu os degraus de mármore de seu escritório na elegante Via Palestro, em Milão. O herdeiro despojado não desconfiava que cada segundo de sua rotina estava milimetricamente cronometrado.'
                        },
                        {
                            'id': 'C5_B',
                            'title': 'Os Quatro Disparos Balísticos',
                            'time': '03:09 — 03:18 (9.0s)',
                            'tag': 'HOMICÍDIO CONSUMADO // EVIDÊNCIA #05-B',
                            'flash': False,
                            'img': 'producao/ep10/imagens/c5_b.jpg',
                            'hud': 'MILÃO · HALL DE ENTRADA DA VIA PALESTRO 20 | 4 TIROS DE PISTOLA CALIBRE .32 SILENCIADA',
                            'sujeito': 'BENEDETTO CERAULO (PISTOLEIRO DE ALUGUEL) · AUTOR DOS DISPAROS BALÍSTICOS FATAIS',
                            'motion': 'Flash vermelho de impacto de tiros com vácuo total de áudio (silêncio absoluto)',
                            'sfx': 'sfx_gunshot_silenced.mp3 (4 tiros) + sfx_heartbeat_flatline.mp3 + sfx_boom_low_hit_sub.mp3 (1.50s)',
                            'bgm': 'PAUSA DE BGM (Vácuo total de música)',
                            'narration': 'Um homem com sobretudo bege surgiu por trás. Sem proferir uma única sílaba, disparou quatro vezes com uma pistola silenciada: três tiros nas costas e o golpe fatal na têmpora. Maurizio desabou sem vida nos braços do porteiro Giuseppe Onorato. O último herdeiro estava morto.'
                        }
                    ]
                },
                {
                    'num': '10',
                    'title': 'PARADEISOS, O Julgamento do Século & A Renascença',
                    'time': '14:00 — 15:45',
                    'cuts': [
                        {
                            'id': 'C5_C',
                            'title': 'O Diário Cartier: PARADEISOS',
                            'time': '03:18 — 03:27 (9.0s)',
                            'tag': 'PEÇA APREENDIDA PELA POLÍCIA FORENSE // EVIDÊNCIA #05-C',
                            'flash': True,
                            'img': 'producao/ep10/imagens/c5_c.jpg',
                            'hud': 'MILÃO · MANSÃO DE PATRIZIA REGGIANI | O DIÁRIO DOURADO CARTIER COM A PALAVRA "PARADEISOS"',
                            'sujeito': 'PATRIZIA REGGIANI (MANDANTE DO CRIME) · CONFISSÃO SIMBÓLICA NO DIA DO HOMICÍDIO',
                            'motion': 'Ken Burns na caligrafia do diário Cartier com Flash Forense de Perícia (0.25s)',
                            'sfx': 'sfx_fountain_pen_scratch.mp3 (pena tinteiro) + sfx_camera_shutter_click.mp3 + sfx_boom_low_hit_sub.mp3 (0.8s)',
                            'bgm': 'drone_sub_creepy_ambient.mp3 (-16dB)',
                            'narration': 'Naquela mesma manhã, consumida pelo rancor do divórcio e apavorada com a ideia de que Maurizio se casasse com outra mulher, Patrizia Reggiani abriu seu diário dourado da Cartier. Na página do dia vinte e sete de março, escreveu uma única palavra em grego: PARADEISOS. Paraíso.'
                        },
                        {
                            'id': 'C5_D',
                            'title': 'A Queda da "Viúva Negra" no Tribunal',
                            'time': '03:27 — 03:36 (9.0s)',
                            'tag': 'CONDENADA A 29 ANOS DE RECLUSÃO // EVIDÊNCIA #05-D',
                            'flash': True,
                            'img': 'producao/ep10/imagens/c5_d.jpg',
                            'hud': 'MILÃO · CORTE DE ASSISAS DE MILÃO | "A VIÚVA NEGRA" É CONDENADA A 29 ANOS DE RECLUSÃO',
                            'sujeito': 'PATRIZIA REGGIANI & PINA AURIEMMA (VISTAS NO BANCO DOS RÉUS) · JULGAMENTO DO SÉCULO',
                            'motion': 'Ken Burns Face-First no semblante frio de Patrizia sob Flashes da Imprensa Mundial',
                            'sfx': 'sfx_gavel_strike_court.mp3 + sfx_camera_shutter_click.mp3 múltiplo + sfx_boom_low_hit_sub.mp3 (1.10s)',
                            'bgm': 'drone_tension_solemn_dark.mp3 (-15dB)',
                            'narration': 'Dois anos depois, a polícia desvendou o complô: Patrizia contratara um assassino de aluguel por meio de sua vidente pessoal, Pina Auriemma. Apelidada pela imprensa de "A Viúva Negra", foi condenada a vinte e nove anos de prisão. Cumpriu quase duas décadas na penitenciária de San Vittore sem derramar uma única lágrima.'
                        },
                        {
                            'id': 'C5_E',
                            'title': 'A Ressurreição com Tom Ford e o Epílogo',
                            'time': '03:36 — 03:45 (9.0s)',
                            'tag': 'IMPÉRIO GLOBAL DE US$ 10 BILHÕES // EVIDÊNCIA #05-E',
                            'flash': True,
                            'img': 'producao/ep10/imagens/c5_e.jpg',
                            'hud': 'MILÃO · PASSARELA INTERNACIONAL | TOM FORD E DOMENICO DE SOLE RECRIAM O IMPÉRIO GLOBAL',
                            'sujeito': 'TOM FORD & DOMENICO DE SOLE · DIRETOR CRIATIVO & CEO // REVOLUÇÃO DO LUXO MODERNO',
                            'motion': 'Ken Burns na passarela sob Flashes Deslumbrantes de Moda e cantoneiras 90°',
                            'sfx': 'sfx_camera_shutter_click.mp3 + aplausos retumbantes + sfx_orchestral_crescendo_grand.mp3',
                            'bgm': 'sfx_orchestral_crescendo_grand.mp3 (-14dB) + resolução harmônica solene',
                            'narration': 'Ironicamente, livre do veneno e da ganância de seus próprios herdeiros, a Casa Gucci renasceu das cinzas. Sob a genialidade provocadora de Tom Ford e a gestão de Domenico De Sole, transformou-se no titã bilionário mais desejado do planeta. A família destruiu a si mesma, mas o nome sobreviveu para a eternidade.'
                        },
                        {
                            'id': 'C5_F',
                            'title': 'Tela Final Interativa (CTA Completo & Recomendações)',
                            'time': '03:45 — 04:05 (20.0s)',
                            'tag': 'TELA FINAL OFICIAL // TRÍADE DE RETENÇÃO & RECOMENDAÇÕES',
                            'flash': False,
                            'img': 'producao/ep10/imagens/c5_f.jpg',
                            'hud': 'CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL | A DINASTIA GUCCI: VEREDITO & RECOMENDAÇÕES',
                            'sujeito': 'CÓDICE CORPORATIVO (CANAL OFICIAL) · TRÍADE COMPLETA DE RETENÇÃO FORENSE',
                            'motion': 'Molduras 16:9 dinâmicas com cantoneiras duplas 90° para Ep 08 e Ep 09 e selo oficial central',
                            'sfx': 'sfx_stamp_press_marking_document.mp3 + sfx_ui_alert_button_musical.mp3 + fade out suave',
                            'bgm': 'trilha ambiente solene de encerramento em fade out (-18dB)',
                            'narration': 'Se este dossiê revelou a sombria anatomia de como o luxo e a ganância destruíram a mais célebre família de Florença, deixe o seu like neste vídeo. Comente abaixo o que você achou desta história: a ambição cega ou a maldição do patriarca selou o destino dos Gucci? E inscreva-se no canal Códice Corporativo ativando as notificações para não perder os próximos dossiês do poder. Continue assistindo aos nossos episódios recomendados na tela.'
                        }
                    ]
                }
            ]
        }
    ]
}

def img_to_base64(path_str):
    """Lê uma imagem local e converte para data URL base64 para total autonomia e portabilidade."""
    p = Path(path_str)
    if not p.is_absolute():
        p = BASE_DIR / p
    if p.exists():
        mime = "image/jpeg"
        if p.suffix.lower() == ".png":
            mime = "image/png"
        data = base64.b64encode(p.read_bytes()).decode("utf-8")
        return f"data:{mime};base64,{data}"
    return f"https://placehold.co/1920x1080/080a0f/ffc72c?text={p.stem}"

def generate_html():
    print("🎨 Gerando Roteiro Visual Interativo em HTML com novos elementos do canal...")
    hero_img_b64 = img_to_base64(EPISODE_DATA['hero_image'])

    acts_html = ""
    for act in EPISODE_DATA['acts']:
        act_cover_b64 = img_to_base64(act['cover'])
        scenes_html = ""
        for scene in act['scenes']:
            cuts_html = ""
            for cut in scene['cuts']:
                cut_img_b64 = img_to_base64(cut['img'])
                flash_badge = '<span class="flash-badge">⚡ FLASH FOTOGRÁFICO</span>' if cut['flash'] else ''
                split_class = ' split-card' if 'SPLIT-SCREEN' in cut.get('tag', '') else ''
                
                cuts_html += f"""
                <div class="cut-card{split_class}" id="{cut['id'].lower()}">
                    <div class="cut-preview">
                        <!-- Cantoneiras táticas 90° simétricas duplas (Amarelo Kodak e Carmim) -->
                        <div class="bracket-tl"></div>
                        <div class="bracket-tr"></div>
                        <div class="bracket-bl"></div>
                        <div class="bracket-br"></div>
                        
                        <img class="cut-img" src="{cut_img_b64}" alt="{cut['id']}">
                        <span class="cut-badge">{cut['tag']}</span>
                        {flash_badge}
                        <span class="cut-time-badge">{cut['time']}</span>
                    </div>
                    <div class="cut-content">
                        <div class="cut-header">
                            <span class="cut-id">{cut['id']}</span>
                            <h4 class="cut-title">{cut['title']}</h4>
                        </div>
                        <div class="cut-hud">
                            <span class="hud-label">HUD / LOWER THIRD:</span>
                            <span class="hud-text">{cut['hud']}</span>
                        </div>
                        <div class="cut-specs">
                            <div class="spec-item"><span class="spec-label">SUJEITO & PERÍCIA:</span> {cut.get('sujeito', 'Investigação Códice')}</div>
                            <div class="spec-item"><span class="spec-label">MOVIMENTO & TRANSIÇÃO:</span> {cut['motion']}</div>
                            <div class="spec-item"><span class="spec-label">SOUND DESIGN (SFX/BGM):</span> {cut['sfx']} | <em>{cut['bgm']}</em></div>
                        </div>
                        <div class="cut-narration">
                            <div class="narration-head">
                                <span class="narration-label">LOCUÇÃO NEURAL (PT-BR-ANTONIONEURAL):</span>
                                <button class="btn-copy" onclick="navigator.clipboard.writeText('{cut['narration'].replace("'", "\\'")}')">Copiar Texto</button>
                            </div>
                            <p class="narration-text">"{cut['narration']}"</p>
                        </div>
                    </div>
                </div>
                """
            scenes_html += f"""
            <div class="scene-block">
                <div class="scene-header">
                    <span class="scene-number">CENA {scene['num']}</span>
                    <h3 class="scene-title">{scene['title']}</h3>
                    <span class="scene-time">{scene['time']}</span>
                </div>
                <div class="cuts-grid">
                    {cuts_html}
                </div>
            </div>
            """
        
        acts_html += f"""
        <div class="act-section" id="ato{act['num']}">
            <div class="act-banner">
                <div class="bracket-tl banner-b"></div>
                <div class="bracket-tr banner-b"></div>
                <div class="bracket-bl banner-b"></div>
                <div class="bracket-br banner-b"></div>
                <img class="act-cover-img" src="{act_cover_b64}" alt="Capa Ato {act['num']}">
                <div class="act-banner-overlay">
                    <div class="act-meta">
                        <span class="act-badge">ATO {act['num']}</span>
                        <span class="act-period">{act['period']}</span>
                        <span class="act-timestamp">⏱️ {act['time']}</span>
                    </div>
                    <h2 class="act-title">{act['title']}</h2>
                    <p class="act-desc">{act['desc']}</p>
                </div>
            </div>
            {scenes_html}
        </div>
        """

    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Códice Corporativo · Roteiro Técnico Visual · Episódio 10 (A Dinastia Gucci)</title>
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
                content: "CÓDICE CORPORATIVO · DOSSIÊ CONFIDENCIAL EP 10";
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                font-size: 8pt;
                color: #e31837;
                font-weight: bold;
            }}
        }}

        :root {{
            --bg-color: #080a0f;
            --surface-color: #0f141e;
            --surface-elevated: #161e2e;
            --primary-gold: #ffc72c;
            --forensic-red: #e31837;
            --text-main: #f8fafc;
            --text-muted: #94a3b8;
            --border-dim: #1e293b;
        }}

        * {{
            box-sizing: border-box;
        }}

        body {{
            font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif;
            background-color: var(--bg-color);
            color: #e2e8f0;
            margin: 0;
            padding: 12px;
            font-size: 9pt;
            line-height: 1.35;
        }}

        /* HERO HEADER */
        .doc-header {{
            background: linear-gradient(135deg, #141b29 0%, #080a0f 100%);
            border: 2px solid var(--primary-gold);
            border-radius: 8px;
            padding: 18px 24px;
            margin-bottom: 20px;
            position: relative;
            box-shadow: 0 10px 30px rgba(0,0,0,0.7);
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
            color: var(--primary-gold);
            letter-spacing: 1px;
            display: flex;
            align-items: center;
            gap: 8px;
        }}

        .confidential-stamp {{
            background: var(--forensic-red);
            color: #ffffff;
            font-size: 8pt;
            font-weight: 800;
            padding: 4px 10px;
            border-radius: 3px;
            letter-spacing: 1.2px;
            box-shadow: 0 0 10px rgba(227, 24, 55, 0.5);
        }}

        .hero-layout {{
            display: flex;
            gap: 22px;
            align-items: center;
        }}

        .hero-thumb-wrapper {{
            position: relative;
            width: 320px;
            height: 180px;
            flex-shrink: 0;
        }}

        .hero-thumb {{
            width: 100%;
            height: 100%;
            object-fit: cover;
            border-radius: 6px;
            border: 2px solid var(--forensic-red);
            display: block;
        }}

        .hero-info {{
            flex-grow: 1;
        }}

        .meta-badge {{
            color: var(--primary-gold);
            font-weight: 800;
            font-size: 8.5pt;
            letter-spacing: 1.2px;
            margin-bottom: 4px;
        }}

        .doc-title {{
            font-size: 16pt;
            font-weight: 900;
            color: #ffffff;
            margin: 0 0 6px 0;
            line-height: 1.2;
            letter-spacing: -0.3px;
        }}

        .doc-subtitle {{
            font-size: 9.5pt;
            color: var(--text-muted);
            margin-bottom: 14px;
            line-height: 1.4;
        }}

        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(5, 1fr);
            gap: 8px;
        }}

        .stat-box {{
            background: rgba(255, 255, 255, 0.04);
            border: 1px solid rgba(255, 199, 44, 0.25);
            padding: 7px 5px;
            border-radius: 4px;
            text-align: center;
        }}

        .stat-val {{
            font-weight: 800;
            font-size: 10pt;
            color: var(--primary-gold);
        }}

        .stat-lbl {{
            font-size: 6.5pt;
            color: var(--text-muted);
            font-weight: 700;
            letter-spacing: 0.5px;
            margin-top: 2px;
        }}

        /* NAVIGATION BAR INTERATIVA */
        .interactive-bar {{
            display: flex;
            gap: 10px;
            background: var(--surface-color);
            border: 1px solid var(--border-dim);
            padding: 8px 12px;
            border-radius: 6px;
            margin-bottom: 18px;
            align-items: center;
            overflow-x: auto;
        }}

        .bar-label {{
            font-weight: 800;
            color: var(--primary-gold);
            font-size: 7.5pt;
            letter-spacing: 0.8px;
            white-space: nowrap;
        }}

        .nav-btn {{
            background: var(--surface-elevated);
            color: var(--text-muted);
            border: 1px solid var(--border-dim);
            padding: 5px 12px;
            border-radius: 4px;
            font-size: 8pt;
            font-weight: 700;
            cursor: pointer;
            transition: all 0.2s ease;
            white-space: nowrap;
            text-decoration: none;
        }}

        .nav-btn:hover, .nav-btn.active {{
            background: var(--forensic-red);
            color: #ffffff;
            border-color: var(--primary-gold);
        }}

        /* CANTONEIRAS DUPLAS 90° TÁTICAS (RIGOROSAMENTE SIMÉTRICAS) */
        .bracket-tl, .bracket-tr, .bracket-bl, .bracket-br {{
            position: absolute;
            width: 14px;
            height: 14px;
            pointer-events: none;
            z-index: 5;
        }}

        .bracket-tl {{
            top: 4px;
            left: 4px;
            border-top: 2.5px solid var(--primary-gold);
            border-left: 2.5px solid var(--primary-gold);
            box-shadow: inset 1.5px 1.5px 0 var(--forensic-red);
        }}

        .bracket-tr {{
            top: 4px;
            right: 4px;
            border-top: 2.5px solid var(--primary-gold);
            border-right: 2.5px solid var(--primary-gold);
            box-shadow: inset -1.5px 1.5px 0 var(--forensic-red);
        }}

        .bracket-bl {{
            bottom: 4px;
            left: 4px;
            border-bottom: 2.5px solid var(--primary-gold);
            border-left: 2.5px solid var(--primary-gold);
            box-shadow: inset 1.5px -1.5px 0 var(--forensic-red);
        }}

        .bracket-br {{
            bottom: 4px;
            right: 4px;
            border-bottom: 2.5px solid var(--primary-gold);
            border-right: 2.5px solid var(--primary-gold);
            box-shadow: inset -1.5px -1.5px 0 var(--forensic-red);
        }}

        .banner-b.bracket-tl {{ top: 8px; left: 8px; width: 22px; height: 22px; border-width: 3px; }}
        .banner-b.bracket-tr {{ top: 8px; right: 8px; width: 22px; height: 22px; border-width: 3px; }}
        .banner-b.bracket-bl {{ bottom: 8px; left: 8px; width: 22px; height: 22px; border-width: 3px; }}
        .banner-b.bracket-br {{ bottom: 8px; right: 8px; width: 22px; height: 22px; border-width: 3px; }}

        /* ACT BANNER */
        .act-section {{
            margin-bottom: 26px;
            page-break-before: always;
        }}

        .act-section:first-of-type {{
            page-break-before: auto;
        }}

        .act-banner {{
            position: relative;
            border-radius: 6px;
            overflow: hidden;
            border: 2px solid var(--primary-gold);
            margin-bottom: 16px;
            background: #000;
        }}

        .act-cover-img {{
            width: 100%;
            height: 200px;
            object-fit: cover;
            display: block;
            opacity: 0.8;
            filter: contrast(1.05);
        }}

        .act-banner-overlay {{
            position: absolute;
            bottom: 0;
            left: 0;
            right: 0;
            padding: 14px 20px;
            background: linear-gradient(0deg, rgba(8, 10, 15, 0.98) 0%, rgba(8, 10, 15, 0.4) 100%);
        }}

        .act-meta {{
            display: flex;
            gap: 12px;
            align-items: center;
            margin-bottom: 4px;
        }}

        .act-badge {{
            background: var(--forensic-red);
            color: #ffffff;
            font-size: 8pt;
            font-weight: 800;
            padding: 2px 7px;
            border-radius: 3px;
            letter-spacing: 0.8px;
        }}

        .act-period {{
            color: var(--primary-gold);
            font-weight: 700;
            font-size: 8pt;
            letter-spacing: 0.8px;
        }}

        .act-timestamp {{
            color: #94a3b8;
            font-size: 7.5pt;
            font-family: monospace;
        }}

        .act-title {{
            font-size: 15pt;
            font-weight: 900;
            color: #ffffff;
            margin: 2px 0 4px 0;
            letter-spacing: -0.2px;
        }}

        .act-desc {{
            font-size: 9pt;
            color: #cbd5e1;
            margin: 0;
            line-height: 1.35;
        }}

        /* SCENE BLOCK */
        .scene-block {{
            margin-bottom: 18px;
            page-break-inside: avoid;
        }}

        .scene-header {{
            display: flex;
            align-items: center;
            gap: 10px;
            background: #141b29;
            border-left: 4px solid var(--forensic-red);
            padding: 7px 14px;
            border-radius: 0 4px 4px 0;
            margin-bottom: 12px;
        }}

        .scene-number {{
            background: var(--primary-gold);
            color: #000000;
            font-weight: 900;
            font-size: 7.5pt;
            padding: 2px 6px;
            border-radius: 2px;
        }}

        .scene-title {{
            margin: 0;
            font-size: 10.5pt;
            font-weight: 800;
            color: #ffffff;
            flex-grow: 1;
        }}

        .scene-time {{
            font-size: 7.5pt;
            color: var(--text-muted);
            font-weight: 600;
            font-family: monospace;
        }}

        /* CUTS GRID & CARD */
        .cuts-grid {{
            display: flex;
            flex-direction: column;
            gap: 14px;
        }}

        .cut-card {{
            display: flex;
            gap: 16px;
            background: var(--surface-color);
            border: 1px solid var(--border-dim);
            border-radius: 6px;
            padding: 12px;
            page-break-inside: avoid;
            position: relative;
            transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
        }}

        .cut-card:hover {{
            border-color: var(--primary-gold);
            box-shadow: 0 4px 20px rgba(255, 199, 44, 0.15);
        }}

        .split-card {{
            border-left: 3px solid var(--primary-gold);
        }}

        .cut-preview {{
            position: relative;
            width: 250px;
            flex-shrink: 0;
            overflow: hidden;
            border-radius: 6px;
            background: #000000;
        }}

        .cut-img {{
            width: 100%;
            height: 142px;
            object-fit: cover;
            border-radius: 6px;
            border: 1px solid #334155;
            display: block;
            transition: transform 0.3s ease;
        }}

        .cut-card:hover .cut-img {{
            transform: scale(1.02);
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
            z-index: 10;
        }}

        .cut-badge {{
            position: absolute;
            top: 7px;
            left: 7px;
            background: rgba(0, 0, 0, 0.88);
            color: var(--primary-gold);
            border: 1px solid var(--primary-gold);
            font-size: 6.5pt;
            font-weight: 800;
            padding: 2px 6px;
            border-radius: 3px;
            letter-spacing: 0.5px;
            z-index: 6;
        }}

        .flash-badge {{
            position: absolute;
            top: 7px;
            right: 7px;
            background: var(--forensic-red);
            color: #ffffff;
            border: 1px solid var(--primary-gold);
            font-size: 6.5pt;
            font-weight: 800;
            padding: 2px 5px;
            border-radius: 3px;
            letter-spacing: 0.5px;
            box-shadow: 0 0 8px rgba(255, 199, 44, 0.6);
            z-index: 6;
        }}

        .cut-time-badge {{
            position: absolute;
            bottom: 7px;
            right: 7px;
            background: rgba(0, 0, 0, 0.88);
            color: #ffffff;
            font-size: 7pt;
            font-family: monospace;
            padding: 2px 6px;
            border-radius: 3px;
            z-index: 6;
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
            background: var(--forensic-red);
            color: #ffffff;
            font-weight: 900;
            font-size: 8pt;
            padding: 1px 7px;
            border-radius: 3px;
            letter-spacing: 0.5px;
        }}

        .cut-title {{
            margin: 0;
            font-size: 11pt;
            font-weight: 800;
            color: #ffffff;
        }}

        .cut-hud {{
            background: rgba(0, 0, 0, 0.55);
            border-left: 2px solid var(--primary-gold);
            padding: 5px 9px;
            border-radius: 0 4px 4px 0;
            font-size: 8pt;
        }}

        .hud-label {{
            color: var(--primary-gold);
            font-weight: 800;
            margin-right: 4px;
            font-size: 7pt;
        }}

        .hud-text {{
            color: #e2e8f0;
            font-family: 'Consolas', monospace;
            font-size: 7.8pt;
        }}

        .cut-specs {{
            display: flex;
            flex-direction: column;
            gap: 2.5px;
            background: rgba(15, 23, 42, 0.65);
            padding: 6px 9px;
            border-radius: 4px;
            font-size: 8pt;
            border: 1px solid rgba(255, 255, 255, 0.05);
        }}

        .spec-item {{
            color: #cbd5e1;
            line-height: 1.35;
        }}

        .spec-label {{
            color: var(--text-muted);
            font-weight: 700;
            font-size: 7.5pt;
            margin-right: 3px;
        }}

        .cut-narration {{
            background: rgba(227, 24, 55, 0.09);
            border-left: 3px solid var(--primary-gold);
            padding: 8px 12px;
            border-radius: 0 6px 6px 0;
            margin-top: 4px;
        }}

        .narration-head {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 3px;
        }}

        .narration-label {{
            font-size: 7pt;
            font-weight: 800;
            color: var(--primary-gold);
            letter-spacing: 0.8px;
        }}

        .btn-copy {{
            background: rgba(255, 199, 44, 0.15);
            border: 1px solid rgba(255, 199, 44, 0.4);
            color: var(--primary-gold);
            border-radius: 3px;
            font-size: 6.5pt;
            padding: 2px 6px;
            cursor: pointer;
            transition: all 0.2s;
        }}

        .btn-copy:hover {{
            background: var(--primary-gold);
            color: #000;
        }}

        .narration-text {{
            margin: 0;
            font-size: 9.5pt;
            color: #f8fafc;
            font-style: italic;
            line-height: 1.45;
        }}

        /* CTA BOX FINAL & RECOMENDAÇÕES */
        .cta-container {{
            background: linear-gradient(135deg, #161e2e 0%, #0b0f17 100%);
            border: 2px solid var(--primary-gold);
            border-radius: 8px;
            padding: 20px;
            margin-top: 25px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.8);
            page-break-inside: avoid;
        }}

        .cta-header {{
            text-align: center;
            border-bottom: 1px solid rgba(255, 199, 44, 0.3);
            padding-bottom: 12px;
            margin-bottom: 16px;
        }}

        .cta-title {{
            font-size: 14pt;
            font-weight: 900;
            color: #ffffff;
            margin: 0 0 4px 0;
        }}

        .cta-subtitle {{
            font-size: 8.5pt;
            color: var(--text-muted);
            margin: 0;
        }}

        .cta-buttons-grid {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 12px;
            margin-bottom: 20px;
        }}

        .cta-action-card {{
            background: rgba(0, 0, 0, 0.4);
            border: 1px solid var(--border-dim);
            padding: 12px;
            border-radius: 6px;
            text-align: center;
            border-top: 3px solid var(--forensic-red);
        }}

        .cta-btn-icon {{
            font-size: 16pt;
            margin-bottom: 4px;
        }}

        .cta-btn-title {{
            font-size: 9pt;
            font-weight: 800;
            color: var(--primary-gold);
            margin-bottom: 2px;
        }}

        .cta-btn-desc {{
            font-size: 7.5pt;
            color: #cbd5e1;
            margin: 0;
        }}

        .endscreen-slots {{
            display: grid;
            grid-template-columns: 1fr 120px 1fr;
            gap: 14px;
            align-items: center;
            background: rgba(0, 0, 0, 0.5);
            padding: 14px;
            border-radius: 6px;
            border: 1px dashed rgba(255, 199, 44, 0.3);
        }}

        .slot-card {{
            background: #111622;
            border: 1px solid var(--border-dim);
            padding: 10px;
            border-radius: 4px;
            text-align: center;
        }}

        .slot-tag {{
            font-size: 6.5pt;
            font-weight: 800;
            color: var(--forensic-red);
            margin-bottom: 4px;
            display: block;
        }}

        .slot-title {{
            font-size: 8.5pt;
            font-weight: 800;
            color: #ffffff;
            margin: 0 0 4px 0;
        }}

        .slot-meta {{
            font-size: 7pt;
            color: var(--primary-gold);
            font-family: monospace;
        }}

        .slot-circle {{
            width: 90px;
            height: 90px;
            border-radius: 50%;
            border: 2px solid var(--primary-gold);
            background: #080a0f;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            margin: 0 auto;
            box-shadow: 0 0 15px rgba(255, 199, 44, 0.4);
        }}

        .slot-circle span {{
            font-size: 6.5pt;
            font-weight: 800;
            color: var(--primary-gold);
            text-align: center;
        }}

        @media (max-width: 768px) {{
            .hero-layout {{ flex-direction: column; }}
            .hero-thumb-wrapper {{ width: 100%; height: auto; }}
            .cut-card {{ flex-direction: column; }}
            .cut-preview {{ width: 100%; }}
            .stats-grid {{ grid-template-columns: repeat(2, 1fr); }}
            .cta-buttons-grid {{ grid-template-columns: 1fr; }}
            .endscreen-slots {{ grid-template-columns: 1fr; }}
        }}
    </style>
</head>
<body>

    <!-- HERO HEADER -->
    <div class="doc-header">
        <div class="header-top">
            <span class="channel-brand">🏛️ CÓDICE CORPORATIVO</span>
            <span class="confidential-stamp">ARQUIVO CONFIDENCIAL · CASO GUCCI (EP 10)</span>
        </div>
        <div class="hero-layout">
            <div class="hero-thumb-wrapper">
                <div class="bracket-tl banner-b"></div>
                <div class="bracket-tr banner-b"></div>
                <div class="bracket-bl banner-b"></div>
                <div class="bracket-br banner-b"></div>
                <img class="hero-thumb" src="{hero_img_b64}" alt="Capa Oficial Ep 10">
            </div>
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
                        <div class="stat-lbl">ESTRUTURA FORENSE</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-val">{EPISODE_DATA['stats']['scenes']} CENAS</div>
                        <div class="stat-lbl">DIVISÕES NARRATIVAS</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-val">{EPISODE_DATA['stats']['cuts']} SHOTS</div>
                        <div class="stat-lbl">CORTES DINÂMICOS</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-val">⚡ FLASH STROBE</div>
                        <div class="stat-lbl">CANTONEIRAS 90°</div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- INTERACTIVE NAV BAR -->
    <div class="interactive-bar">
        <span class="bar-label">NAVEGAÇÃO RÁPIDA:</span>
        <a href="#ato1" class="nav-btn">Ato 1 (1897-1953)</a>
        <a href="#ato2" class="nav-btn">Ato 2 (1953-1980)</a>
        <a href="#ato3" class="nav-btn">Ato 3 (1980-1986)</a>
        <a href="#ato4" class="nav-btn">Ato 4 (1986-1993)</a>
        <a href="#ato5" class="nav-btn">Ato 5 (1994-1998)</a>
        <a href="#cta-final" class="nav-btn">Tela Final & CTA</a>
    </div>

    <!-- ACTS & SCENES -->
    <div class="acts-wrapper">
        {acts_html}
    </div>

    <!-- CTA & END SCREEN -->
    <div class="cta-container" id="cta-final">
        <div class="cta-header">
            <h3 class="cta-title">🎯 TELA FINAL OFICIAL & DIRETRIZES DE ENCERRAMENTO</h3>
            <p class="cta-subtitle">Tríade mandatória de retenção e slots de recomendação do YouTube</p>
        </div>
        
        <div class="cta-buttons-grid">
            <div class="cta-action-card">
                <div class="cta-btn-icon">👍</div>
                <div class="cta-btn-title">DEIXE O SEU LIKE</div>
                <p class="cta-btn-desc">Para impulsionar a revelação dos bastidores do poder corporativo.</p>
            </div>
            <div class="cta-action-card">
                <div class="cta-btn-icon">💬</div>
                <div class="cta-btn-title">COMENTE O QUE ACHOU</div>
                <p class="cta-btn-desc">Veredito do público: a ambição ou a maldição de Guccio destruiu a família?</p>
            </div>
            <div class="cta-action-card">
                <div class="cta-btn-icon">🔔</div>
                <div class="cta-btn-title">INSCREVA-SE NO CANAL</div>
                <p class="cta-btn-desc">Ative as notificações para receber os próximos dossiês semanais.</p>
            </div>
        </div>

        <div class="endscreen-slots">
            <div class="slot-card">
                <span class="slot-tag">SLOT 1 (ESQUERDA · 16:9)</span>
                <div class="slot-title">Episódio 08: Sony vs Nintendo</div>
                <div class="slot-meta">A Traição de 1991 · PlayStation</div>
            </div>
            <div class="slot-circle">
                <span>CÓDICE<br>INSCRIÇÃO<br>OFICIAL</span>
            </div>
            <div class="slot-card">
                <span class="slot-tag">SLOT 2 (DIREITA · 16:9)</span>
                <div class="slot-title">Episódio 09: A Morte da Kodak</div>
                <div class="slot-meta">A Invenção Proibida · Câmera Digital</div>
            </div>
        </div>
    </div>

</body>
</html>
"""
    # Write to local destination files
    with open(HTML_SHOWCASE_ROOT, "w", encoding="utf-8") as f:
        f.write(html)
    with open(HTML_SHOWCASE_EP, "w", encoding="utf-8") as f:
        f.write(html)
        
    print(f"✓ HTML Showcase gerado na raiz: {HTML_SHOWCASE_ROOT}")
    print(f"✓ HTML Showcase salvo no episódio: {HTML_SHOWCASE_EP}")
    return HTML_SHOWCASE_EP

def compile_pdf(html_path):
    print("📄 Compilando Roteiro Visual em PDF com Chrome Headless (todas as imagens e cantoneiras 90°)...")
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
        f"--print-to-pdf={PDF_OUT_EP}",
        str(html_path.resolve())
    ]
    subprocess.run(cmd, check=True)
    
    # Also copy to root PDF
    if PDF_OUT_EP.exists():
        import shutil
        shutil.copy2(PDF_OUT_EP, PDF_OUT_ROOT)
        size_mb = PDF_OUT_EP.stat().st_size / (1024 * 1024)
        print(f"🎉 PDF compilado com sucesso: {PDF_OUT_EP.name} ({size_mb:.2f} MB)")
        print(f"✓ PDF copiado para a raiz: {PDF_OUT_ROOT.name}")
        return PDF_OUT_EP
    return None

def main():
    html_p = generate_html()
    compile_pdf(html_p)

if __name__ == "__main__":
    main()
