"""
Roteiro Visual Master & Nova Identidade Visual Forense · Episódio 11: A Dinastia Gucci
Códice Corporativo · Padrão Mesa Investigativa Forense & Benchmark Global
"""

import os
import sys
import json
import base64
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "episodios" / "ep10_a_dinastia_gucci"
IMG_DIR = EP_DIR / "imagens"
CAPAS_DIR = EP_DIR / "capas"
PDF_DIR = EP_DIR / "pdf"
SHOWCASE_DIR = EP_DIR / "showcase"
HTML_OUT = SHOWCASE_DIR / "roteiro_visual_ep10_forense.html"
ROOT_HTML_OUT = BASE_DIR / "a-dinastia-gucci-luxo-paranoia-e-sangue.html"
PDF_OUT = PDF_DIR / "A_Dinastia_Gucci_Roteiro_Visual_Master.pdf"

OUTRO_IMG = BASE_DIR / "assets" / "identidade" / "tela_final_outro_oficial_youtube_1080p.jpg"
MESA_MASTER_IMG = BASE_DIR / "assets" / "identidade" / "capa_dossie_mesa_forense_master.jpg"

def image_to_base64(path):
    if not path.exists():
        return ""
    ext = path.suffix.lower()
    mime = "image/jpeg" if ext in [".jpg", ".jpeg"] else "image/png"
    encoded = base64.b64encode(path.read_bytes()).decode("utf-8")
    return f"data:{mime};base64,{encoded}"

print("🖼️ Carregando imagens em Base64 para compilação 100% autônoma...")
IMAGES_B64 = {}
for act in range(1, 6):
    for cut in ['a', 'b', 'c', 'd', 'e']:
        code = f"c{act}_{cut}"
        p = IMG_DIR / f"{code}.jpg"
        if p.exists():
            IMAGES_B64[code] = image_to_base64(p)

COVERS_B64 = {}
for act in range(1, 6):
    p = CAPAS_DIR / f"capa_ato{act}.jpg"
    if p.exists():
        COVERS_B64[f"capa_ato{act}"] = image_to_base64(p)

OUTRO_B64 = image_to_base64(OUTRO_IMG)
MESA_MASTER_B64 = image_to_base64(MESA_MASTER_IMG)

EPISODE_DATA = {
    'title': 'A Dinastia Gucci: Luxo, Paranoia e Sangue',
    'subtitle': 'Como a família mais elegante do mundo se destruiu por dentro até quatro tiros em Milão.',
    'stats': {
        'duration': '15m 45s',
        'acts': '5 ATOS DRAMÁTICOS',
        'scenes': '15 CENAS NARRADAS',
        'cuts': '25 SHOTS EXCLUSIVOS',
        'pacing': '8 a 10s Máximo (Regra dos 3-5s)'
    },
    'acts': [
        {
            'num': 1,
            'title': 'O Couro e a Forja',
            'period': '1897 – 1953',
            'time': '⏱️ 00:00 — 03:09',
            'cover': 'capa_ato1',
            'desc': 'Da portaria do The Savoy Hotel em Londres à fundação da bottega toscana, a criação da Bolsa Bamboo e o veneno da discórdia familiar.',
            'scenes': [
                {
                    'num': 1,
                    'title': 'O Hook In Medias Res & O Segredo do Savoy',
                    'time': '⏱️ 00:00 — 01:21',
                    'cuts': [
                        {
                            'id': 'c1_a',
                            'title': 'Guccio Gucci no The Savoy Hotel',
                            'badge': 'ACERVO HISTÓRICO · LONDRES 1897',
                            'time': '00:00 — 00:09 (9.0s)',
                            'sujeito': 'GUCCIO GUCCI (16 ANOS)',
                            'papel': 'MENSAGEIRO & LAVADOR DE PRATOS // OBSERVADOR DA ARISTOCRACIA',
                            'local': 'LONDRES (UK) · THE SAVOY HOTEL (51°30\'36"N 0°07\'13"W)',
                            'status': 'GÊNESE DOCUMENTADA // EVIDÊNCIA #01-A',
                            'cinema': 'Ken Burns Zoom In suave (1.00 -> 1.06) com foco nos baús de viagem vitorianos e no piso de mármore refletivo + 2.5D Parallax Depth Map.',
                            'bgm': 'drone_tension_52hz_sub.mp3 (-16dB contínuo)',
                            'trans': 'sfx_whoosh_heavy_cinematic.mp3 (0.35s)',
                            'tatil': 'sfx_paper_slide_fast.mp3 (0.25s) + tilintar sutil de prataria de hotel',
                            'impacto': 'sfx_boom_low_hit_sub.mp3 (0.80s) no surgimento da inscrição Savoy',
                            'pausa': 'Pausa de silêncio de 0.2s antes da primeira palavra da narração',
                            'narration': 'Em 1897, um jovem italiano de dezesseis anos lavava pratos e carregava baús de couro nos corredores de mármore do luxuoso Hotel Savoy, em Londres. Seu nome era Guccio Gucci. Ali, observando a aristocracia britânica, ele compreendeu o maior segredo do capitalismo moderno: o luxo não é um produto; é um passaporte de poder.'
                        },
                        {
                            'id': 'c1_b',
                            'title': 'A Primeira Bottega na Via della Vigna Nuova',
                            'badge': 'FLORENÇA HISTÓRICA · 1921',
                            'time': '00:09 — 00:18 (9.0s)',
                            'sujeito': 'CASA GUCCI (SEDE FUNDACIONAL)',
                            'papel': 'OFICINA ARTESANAL DE SELARIA E MALAS PARA A CAVALARIA TOSCANA',
                            'local': 'FLORENÇA (ITÁLIA) · VIA DELLA VIGNA NUOVA (43°46\'18"N 11°15\'06"E)',
                            'status': 'REGISTRO COMERCIAL ATIVO // EVIDÊNCIA #01-B',
                            'cinema': 'Pan horizontal com desfoque de borda cinematográfico revelando a fachada da primeira oficina florentina e o brasão em ferro fundido.',
                            'bgm': 'drone_ambient_warm_tension.mp3 (-18dB)',
                            'trans': 'sfx_whoosh_medium_transition.mp3 (0.25s)',
                            'tatil': 'sfx_camera_shutter_click.mp3 (0.45s) + martelo soando sobre couro toscano',
                            'impacto': 'sfx_hit_sub_accent.mp3 (0.50s) no congelamento da fachada de 1921',
                            'pausa': 'Sem vácuo sonoro (fluxo contínuo de storytelling artesanal)',
                            'narration': 'Ao retornar à sua terra natal em 1921, Guccio abriu sua primeira oficina na Via della Vigna Nuova. Ele não começou vendendo moda; vendia selas, arreios e malas para nobres cavaleiros toscanos. Cada costura era executada à mão por mestres artesãos que herdaram séculos de tradição.'
                        },
                        {
                            'id': 'c1_c',
                            'title': 'A Escassez de Guerra e o Padrão Diamante',
                            'badge': 'INOVAÇÃO MATERIAL · 1935',
                            'time': '00:18 — 00:27 (9.0s)',
                            'sujeito': 'PADRÃO DIAMANTE (JUTA E CÂNHAMO)',
                            'papel': 'RESPOSTA AO EMBARGO ECONÔMICO FASCISTA // PRIMEIRO MONOGRAMA',
                            'local': 'SCANDICCI / FLORENÇA · CURTUME E TEAR GUCCI',
                            'status': 'PATENTE TÊXTIL HOMOLOGADA // EVIDÊNCIA #01-C',
                            'cinema': 'Zoom Out dramático revelando a trama do tecido vintage sobreposta a recortes de jornais de 1935 com o selo CONFIDENCIAL.',
                            'bgm': 'drone_tension_strings_rise.mp3 (-15dB)',
                            'trans': 'sfx_whoosh_medium_transition.mp3 (0.30s)',
                            'tatil': 'sfx_paper_slide_fast.mp3 (0.30s) + estalo seco de carimbo oficial',
                            'impacto': 'sfx_riser_tension_swell.mp3 (1.10s) na entrada da textura geométrica',
                            'pausa': 'Pausa de 0.3s antes da frase "o padrão Diamante"',
                            'narration': 'Quando a Liga das Nações impôs sanções contra a Itália e o couro se tornou quase inalcançável, Guccio teve uma sacada genial: teceu linho, juta e cânhamo estampados com pequenos losangos interligados. Nascia o padrão Diamante — o primeiro monograma clássico da marca.'
                        }
                    ]
                },
                {
                    'num': 2,
                    'title': 'A Invenção da Bolsa Bamboo & O Pecado Original',
                    'time': '⏱️ 01:21 — 03:09',
                    'cuts': [
                        {
                            'id': 'c1_d',
                            'title': 'A Invenção da Bolsa Bamboo',
                            'badge': 'DESIGN REVOLUCIONÁRIO · 1947',
                            'time': '00:27 — 00:36 (9.0s)',
                            'sujeito': 'A BOLSA BAMBOO (MODELO 1947)',
                            'papel': 'CURVATURA TÉRMICA DE VARAS JAPONESAS // ÍCONE DO LUXO PÓS-GUERRA',
                            'local': 'FLORENÇA · OFICINA DE EXPERIMENTAÇÃO TÉRMICA',
                            'status': 'DESIGN CLÁSSICO PERPÉTUO // EVIDÊNCIA #01-D',
                            'cinema': 'Macro close-up em ângulo de 45 graus destacando a textura do bambu envernizado sobre o couro cru com iluminação golden rim light.',
                            'bgm': 'drone_tension_52hz_sub.mp3 (-16dB)',
                            'trans': 'sfx_whoosh_medium_transition.mp3 (0.25s)',
                            'tatil': 'sfx_hit_metallic_accent.mp3 (0.60s) ressoando no brilho da ferragem',
                            'impacto': 'sfx_boom_low_hit_sub.mp3 (0.75s) na revelação da curvatura no maçarico',
                            'pausa': 'Micro-vácuo de 0.2s marcando a transição do artesanal para o global',
                            'narration': 'Com a Itália destruída após a Segunda Guerra e os metais severamente racionados, os mestres de Florença usaram varas de bambu importadas do Japão e, curvando-as sob maçaricos artesanais, moldaram a alça da lendária Bolsa Bamboo. Uma obra de arte que transformou a marca em fenômeno global.'
                        },
                        {
                            'id': 'c1_e',
                            'title': 'O Patriarca e a Semente da Discórdia',
                            'badge': 'RETRATO DO PATRIARCA · 1940',
                            'time': '00:36 — 00:45 (9.0s)',
                            'sujeito': 'GUCCIO GUCCI (1881–1953)',
                            'papel': 'PATRIARCA FUNDADOR // CRIADOR DA DISPUTA SANGUINÁRIA ENTRE FILHOS',
                            'local': 'MILÃO / FLORENÇA · RESIDÊNCIA DA FAMÍLIA GUCCI',
                            'status': 'FALECIMENTO EM JANEIRO/1953 // EVIDÊNCIA #01-E',
                            'cinema': 'Slow Zoom In centrado no olhar rígido de Guccio Gucci, com dessaturação gradual do fundo e vinheta escura progressiva.',
                            'bgm': 'drone_tension_deep_pulse.mp3 (-14dB com batimento)',
                            'trans': 'sfx_whoosh_heavy_cinematic.mp3 (0.40s)',
                            'tatil': 'sfx_heartbeat_muffled_tension.mp3 (3 batidas cardíacas abafadas a cada 1.5s)',
                            'impacto': 'sfx_boom_low_hit_sub.mp3 (1.20s) no fechamento sombrio do Ato 1',
                            'pausa': 'Pausa de 0.4s de vácuo sonoro absoluto antes da virada para Nova York',
                            'narration': 'Mas o velho Guccio era um pai impiedoso. Para garantir que seus filhos fossem predadores no comércio, colocou Aldo, Rodolfo e Vasco para competirem ferozmente entre si desde a infância. Ele acreditava que o conflito os tornaria invencíveis; mal sabia que havia selado a destruição de seu próprio império.'
                        }
                    ]
                }
            ]
        },
        {
            'num': 2,
            'title': 'O Império da 5ª Avenida',
            'period': '1953 – 1980',
            'time': '⏱️ 03:09 — 06:18',
            'cover': 'capa_ato2',
            'desc': 'A conquista dos Estados Unidos por Aldo Gucci, o mocassim Horsebit em Wall Street, o Jet Set de Jackie Kennedy e o lenço Flora de Grace Kelly.',
            'scenes': [
                {
                    'num': 3,
                    'title': 'A Conquista de Manhattan e o Uniforme de Wall Street',
                    'time': '⏱️ 03:09 — 04:30',
                    'cuts': [
                        {
                            'id': 'c2_a',
                            'title': 'Aldo Gucci e a Invasão de Manhattan',
                            'badge': 'EXPANSÃO GLOBAL · 1953',
                            'time': '00:45 — 00:54 (9.0s)',
                            'sujeito': 'ALDO GUCCI (DIRETOR EXECUTIVO)',
                            'papel': 'CONQUISTADOR DO MERCADO NORTE-AMERICANO // GÊNIO DO LUXO',
                            'local': 'NOVA YORK (EUA) · 58TH ST & 5TH AVE (40°45\'49"N 73°58\'19"W)',
                            'status': 'PRIMEIRA LOJA ITALIANA NOS EUA // EVIDÊNCIA #02-A',
                            'cinema': 'Pan vertical partindo do asfalto molhado de Manhattan até a fachada dourada da 5ª Avenida, com Aldo Gucci descendo de limusine.',
                            'bgm': 'drone_sub_tension_jazz_cues.mp3 (-17dB)',
                            'trans': 'sfx_whoosh_medium_transition.mp3 (0.30s)',
                            'tatil': 'sfx_cash_register_vintage.mp3 (0.50s) + buzinas de táxis de época',
                            'impacto': 'sfx_boom_low_hit_sub.mp3 (0.80s) no brilho da placa da 5ª Avenida',
                            'pausa': 'Pausa de 0.2s antes de "Aldo desafiou a proibição"',
                            'narration': 'Duas semanas antes da morte do pai em 1953, Aldo Gucci desafiou a proibição da família e inaugurou a primeira loja em Nova York. Foi a primeira grife de luxo italiana a desembarcar na América. Aldo era um gênio de marketing implacável: ele convenceu os bilionários da 5ª Avenida de que a elegância absoluta vinha da Toscana.'
                        },
                        {
                            'id': 'c2_b',
                            'title': 'O Mocassim Horsebit e o Duplo GG',
                            'badge': 'ÍCONE DE STATUS · 1953-1960',
                            'time': '00:54 — 01:03 (9.0s)',
                            'sujeito': 'MOCASSIM HORSEBIT & MONOGRAMA GG',
                            'papel': 'UNIFORME NÃO-OFICIAL DE WALL STREET // PATENTE DE FREIO DOURADO',
                            'local': 'NOVA YORK · WALL STREET & MOMA COLLECTION',
                            'status': 'ACERVO PERMANENTE DO MUSEU MOMA // EVIDÊNCIA #02-B',
                            'cinema': 'Drift macro horizontal percorrendo a fivela dourada de freio de montaria e o couro toscano escovado com profundidade de campo rasa.',
                            'bgm': 'drone_tension_steady_60hz.mp3 (-16dB)',
                            'trans': 'sfx_whoosh_medium_transition.mp3 (0.25s)',
                            'tatil': 'sfx_hit_metallic_accent.mp3 (0.70s) do freio de cavalo dourado',
                            'impacto': 'sfx_boom_sub_impact.mp3 (0.65s) no encaixe das duas letras GG',
                            'pausa': 'Pausa de 0.3s antes de "a senha silenciosa do poder"',
                            'narration': 'Em 1953, Aldo criou o sapato que viraria o uniforme de Wall Street: o mocassim com freio de cavalo dourado. E para imortalizar o pai, desenhou o monograma definitivo: as duas letras G entrelaçadas. Usar Gucci tornou-se a senha silenciosa do poder financeiro internacional.'
                        }
                    ]
                },
                {
                    'num': 4,
                    'title': 'Jackie Kennedy, Grace Kelly & A Fratura Oculta',
                    'time': '⏱️ 04:30 — 06:18',
                    'cuts': [
                        {
                            'id': 'c2_c',
                            'title': 'Jackie Kennedy e o Apogeu do Jet Set',
                            'badge': 'CULTURA POP & JET SET · 1961',
                            'time': '01:03 — 01:12 (9.0s)',
                            'sujeito': 'JACQUELINE KENNEDY (PRIMEIRA-DAMA EUA)',
                            'papel': 'ÍCONE DE ESTILO GLOBAL // INSPIRADORA DA BOLSA "THE JACKIE"',
                            'local': 'ILHA DE CAPRI (ITÁLIA) & CASA BRANCA (WASHINGTON DC)',
                            'status': 'REGISTRO DE IMPRENSA INTERNACIONAL // EVIDÊNCIA #02-C',
                            'cinema': 'Efeito de filme 35mm preto e branco com flashes estroboscópicos simulando o cerco de paparazzi a Jackie Kennedy nas ruas de Capri.',
                            'bgm': 'drone_tension_pulse_dark.mp3 (-16dB)',
                            'trans': 'sfx_whoosh_medium_transition.mp3 (0.20s)',
                            'tatil': 'sfx_camera_shutter_click.mp3 em rajada rápida de 4 disparos analógicos',
                            'impacto': 'sfx_boom_low_hit_sub.mp3 (0.80s) na imagem da bolsa em tela cheia',
                            'pausa': 'Micro-silêncio de 0.2s após a tempestade de flashes',
                            'narration': 'Quando a primeira-dama Jacqueline Kennedy foi fotografada pelas ruas de Capri protegendo-se dos fotógrafos com sua bolsa de ombro Gucci, a loucura foi imediata. A marca rebatizou o modelo como "The Jackie". Quem carregava aquela peça pertencia à realeza invisível do planeta.'
                        },
                        {
                            'id': 'c2_d',
                            'title': 'O Lenço Flora de Grace Kelly',
                            'badge': 'ALTA COSTURA REAL · 1966',
                            'time': '01:12 — 01:21 (9.0s)',
                            'sujeito': 'PRINCESA GRACE KELLY & VITTORIO ACCORNERO',
                            'papel': 'ENCOMENDA REAL EXCLUSIVA DE RODOLFO GUCCI // ESTAMPA FLORAL EM SEDA',
                            'local': 'MILÃO (VIA MONTE NAPOLEONE) & PALÁCIO DE MÔNACO',
                            'status': 'OBRA DE ARTE EM SEDA PURA // EVIDÊNCIA #02-D',
                            'cinema': 'Slow Zoom Out revelando a pintura policromática botânica do ilustrador Vittorio Accornero sobre a seda pura esvoaçante.',
                            'bgm': 'drone_strings_harmony_subtle.mp3 (-18dB)',
                            'trans': 'sfx_whoosh_soft_silk.mp3 (0.35s)',
                            'tatil': 'sfx_gentle_harp_glissando.mp3 + arpejo delicado de piano',
                            'impacto': 'sfx_hit_sub_accent.mp3 suave na revelação das 43 flores',
                            'pausa': 'Sem vácuo sonoro (transição de requinte aristocrático)',
                            'narration': 'Em 1966, a Princesa Grace Kelly entrou na boutique de Milão. Rodolfo Gucci insistiu em lhe dar um presente inestimável. Ao saber que ela desejava um lenço floral, chamou às pressas o artista Vittorio Accornero. Nascia a icônica estampa Flora: quarenta e três espécies de flores em seda pura.'
                        },
                        {
                            'id': 'c2_e',
                            'title': 'Rodolfo Gucci: O Ator que Desprezava o Comércio',
                            'badge': 'TENSÃO FAMILIAR · 1970',
                            'time': '01:21 — 01:30 (9.0s)',
                            'sujeito': 'RODOLFO GUCCI (PSEUDÔNIMO: MAURIZIO D’ANCORA)',
                            'papel': 'EX-GALÃ DO CINEMA MUDO // CO-PROPRIETÁRIO (50% DAS AÇÕES)',
                            'local': 'MILÃO · VILLA PRIVADA & ESTÚDIOS CINEMATOGRÁFICOS',
                            'status': 'FALECIDO EM MAIO/1983 // EVIDÊNCIA #02-E',
                            'cinema': 'Split-screen 50/50: Esquerda (Aldo sorrindo cercado de dólares em Nova York); Direita (Rodolfo melancólico em preto e branco em Milão).',
                            'bgm': 'drone_tension_52hz_sub.mp3 (-14dB crescendo)',
                            'trans': 'sfx_whoosh_heavy_cinematic.mp3 (0.30s)',
                            'tatil': 'sfx_tension_rise_strings.mp3 com interrupção súbita',
                            'impacto': 'sfx_boom_low_hit_sub.mp3 (1.00s) seco no exato instante da divisão 50/50',
                            'pausa': 'Pausa de silêncio de 0.4s antes da frase "A guerra civil estava armada"',
                            'narration': 'Mas nos bastidores, o ódio borbulhava. Rodolfo, ex-galã de cinema mudo, detestava a expansão agressiva do irmão Aldo, chamando-a de vulgarização barata. Quando o terceiro irmão, Vasco, morreu em 1974, as ações foram divididas rigidamente: cinquenta por cento para Aldo e cinquenta para Rodolfo. A guerra civil estava armada.'
                        }
                    ]
                }
            ]
        },
        {
            'num': 3,
            'title': 'O Filho que Traiu o Pai',
            'period': '1980 – 1986',
            'time': '⏱️ 06:18 — 09:27',
            'cover': 'capa_ato3',
            'desc': 'A rebelião estilística de Paolo Gucci, o sangue na sala de reunião, a delação ao fisco americano e o patriarca de 81 anos algemado.',
            'scenes': [
                {
                    'num': 5,
                    'title': 'A Rebelião de Paolo & A Porrada em Florença',
                    'time': '⏱️ 06:18 — 07:45',
                    'cuts': [
                        {
                            'id': 'c3_a',
                            'title': 'Paolo Gucci e a Rebelião do Design',
                            'badge': 'CONFLITO DE HERDEIROS · 1980',
                            'time': '01:30 — 01:39 (9.0s)',
                            'sujeito': 'PAOLO GUCCI (FILHO DE ALDO)',
                            'papel': 'VICE-PRESIDENTE DE DESIGN // HERDEIRO REBELDE DA MARCA PRÓPRIA',
                            'local': 'FLORENÇA / ROMA · OFICINAS DE CRIAÇÃO DA VIA CONDOTTI',
                            'status': 'DEMITIDO E BANIDO DO CONSELHO // EVIDÊNCIA #03-A',
                            'cinema': 'Zoom In dramático nas mãos de Paolo rasgando croquis tradicionais e desenhando a linha rebelde com cores berrantes dos anos 80.',
                            'bgm': 'drone_dark_industrial_sub.mp3 (-16dB)',
                            'trans': 'sfx_whoosh_medium_transition.mp3 (0.30s)',
                            'tatil': 'sfx_paper_slide_fast.mp3 (som nítido de papel sendo rasgado)',
                            'impacto': 'sfx_boom_low_hit_sub.mp3 (0.80s) na entrada do logotipo PAOLO GUCCI',
                            'pausa': 'Pausa de 0.2s antes de "Para o pai e o tio, aquilo era traição"',
                            'narration': 'Na terceira geração, o vulcão entrou em erupção. Paolo Gucci, filho de Aldo e talentoso diretor de estilo, queria modernizar a marca e criar uma linha acessível: "Paolo Gucci". Para o pai e o tio, aquilo era traição de sangue e uma profanação inaceitável contra o templo do luxo.'
                        },
                        {
                            'id': 'c3_b',
                            'title': 'A Briga com Sangue na Diretoria de Florença',
                            'badge': 'VIOLÊNCIA CORPORATIVA · 1982',
                            'time': '01:39 — 01:48 (9.0s)',
                            'sujeito': 'ALDO, RODOLFO, MAURIZIO & PAOLO GUCCI',
                            'papel': 'CONFRONTO FÍSICO COM LESÃO CORPORAL EM REUNIÃO DE ACIONISTAS',
                            'local': 'FLORENÇA · SALA DO CONSELHO DE ADMINISTRAÇÃO',
                            'status': 'BOLETIM DE OCORRÊNCIA POLICIAL // EVIDÊNCIA #03-B',
                            'cinema': 'Tremor de câmera estilo documental forense com vinheta avermelhada pulsante nos cantos da tela e manchas sobre a mesa de mogno.',
                            'bgm': 'drone_heartbeat_accelerated_tension.mp3 (-13dB)',
                            'trans': 'sfx_whoosh_heavy_cinematic.mp3 (0.20s)',
                            'tatil': 'sfx_glass_shatter.mp3 (cinzeiro de cristal partindo na mesa) + impacto corporal',
                            'impacto': 'sfx_boom_low_hit_sub.mp3 (1.20s) no rosto ensanguentado de Paolo',
                            'pausa': 'Pausa total de 0.3s antes da jura de vingança',
                            'narration': 'Em maio de 1982, numa reunião fechada em Florença, os insultos deram lugar à pancadaria. Paolo foi agredido fisicamente pelo próprio pai e pelos primos. Ele deixou o edifício histórico com o rosto ensanguentado e um gravador partido na mão, jurando vingança pública perante as câmeras de TV.'
                        }
                    ]
                },
                {
                    'num': 6,
                    'title': 'O Golpe do IRS & O Patriarca na Penitenciária',
                    'time': '⏱️ 07:45 — 09:27',
                    'cuts': [
                        {
                            'id': 'c3_c',
                            'title': 'As Fitas Secretas e o Golpe do IRS',
                            'badge': 'DELAÇÃO PREMIADA · 1984',
                            'time': '01:48 — 01:57 (9.0s)',
                            'sujeito': 'RECEITA FEDERAL AMERICANA (IRS)',
                            'papel': 'INVESTIGAÇÃO DE SONEGAÇÃO FISCAL DE US$ 7 MILHÕES (ALDO GUCCI)',
                            'local': 'MANHATTAN (NOVA YORK) · GABINETE DO PROCURADOR FEDERAL',
                            'status': 'MICROFILMES E FITAS CLANDESTINAS // EVIDÊNCIA #03-C',
                            'cinema': 'Movimento de rotação sobre fita cassete girando em close-up extremo com ondas sonoras digitais verdes oscilando sobre os microfilmes.',
                            'bgm': 'drone_sub_electronic_paranoia.mp3 (-16dB)',
                            'trans': 'sfx_tape_recorder_rewind.mp3 (0.60s)',
                            'tatil': 'bipe eletrônico de escuta telefônica + sfx_paper_slide_fast.mp3 de pastas',
                            'impacto': 'sfx_boom_low_hit_sub.mp3 (0.90s) no carimbo "INTERNAL REVENUE SERVICE"',
                            'pausa': 'Pausa de 0.2s antes de "delatou seu próprio pai"',
                            'narration': 'A vingança de Paolo foi fria e calculada. Munido de escutas telefônicas clandestinas que gravara durante anos e balanços de empresas fantasmas no Panamá e em Hong Kong, ele caminhou até o quartel-general da Receita Federal Americana e delatou seu próprio pai por sonegação de sete milhões de dólares.'
                        },
                        {
                            'id': 'c3_d',
                            'title': 'Aldo Gucci Algemado aos 81 Anos',
                            'badge': 'CONDENAÇÃO HISTÓRICA · 1986',
                            'time': '01:57 — 02:06 (9.0s)',
                            'sujeito': 'ALDO GUCCI (RÉU / CONDENADO)',
                            'papel': 'CONDENADO POR EVASÃO DE DIVISAS E FRAUDE FISCAL FEDERAL',
                            'local': 'NOVA YORK · TRIBUNAL DISTRITAL DO SUL DE NOVA YORK',
                            'status': 'PENA: 1 ANO E 1 DIA DE CADEIA // EVIDÊNCIA #03-D',
                            'cinema': 'Slow Motion documental focando nas algemas prateadas fechando sobre o pulso do patriarca de 81 anos vestindo terno risca de giz impecável.',
                            'bgm': 'drone_tension_solemn_strings.mp3 (-15dB)',
                            'trans': 'sfx_whoosh_medium_transition.mp3 (0.25s)',
                            'tatil': 'sfx_gavel_strike_court.mp3 (martelada seca de tribunal com reverberação fria)',
                            'impacto': 'sfx_boom_low_hit_sub.mp3 (1.10s) na palavra "CULPADO"',
                            'pausa': 'Pausa dramática de silêncio de 0.4s após o golpe do martelo',
                            'narration': 'Em setembro de 1986, o homem que construíra o império de luxo mais sofisticado do planeta ouviu o juiz federal em Manhattan proferir a sentença: culpado. Aos 81 anos de idade, Aldo Gucci foi algemado e condenado a um ano e um dia de prisão federal.'
                        },
                        {
                            'id': 'c3_e',
                            'title': 'O Patriarca no Presídio de Eglin',
                            'badge': 'HUMILHAÇÃO FINAL · 1986',
                            'time': '02:06 — 02:15 (9.0s)',
                            'sujeito': 'DETENTO FED-REG #12093-054 (ALDO GUCCI)',
                            'papel': 'CUMPRIMENTO DE PENA EM REGIME FECHADO // FAXINA DE ALOJAMENTOS',
                            'local': 'FLÓRIDA (EUA) · EGLIN FEDERAL PRISON CAMP',
                            'status': 'PENA EXTINTA POR CUMPRIMENTO // EVIDÊNCIA #03-E',
                            'cinema': 'Zoom Out melancólico partindo da grade de ferro da cela até revelar a vastidão do pátio prisional sob o céu plúmbeo da Flórida.',
                            'bgm': 'drone_cello_mournful_sub.mp3 (-16dB)',
                            'trans': 'sfx_whoosh_heavy_cinematic.mp3 (0.35s)',
                            'tatil': 'sfx_prison_gate_slam.mp3 (som metálico estrondoso de portão carcerário fechando)',
                            'impacto': 'sfx_boom_low_hit_sub.mp3 (1.20s) profundo e ecoante',
                            'pausa': 'Pausa de 0.3s antes da frase do patriarca sobre "o meu próprio sangue"',
                            'narration': 'No presídio federal, o octogenário limpava refeitórios e lavava pratos, exatamente como seu pai fizera no Savoy oitenta anos antes. Ao cruzar os portões, Aldo desabafou com amargura: "Não guardo ódio do governo dos Estados Unidos. Culpo a ganância desmedida do meu próprio sangue".'
                        }
                    ]
                }
            ]
        },
        {
            'num': 4,
            'title': 'O Último Golpe de Maurizio',
            'period': '1986 – 1993',
            'time': '⏱️ 09:27 — 12:36',
            'cover': 'capa_ato4',
            'desc': 'A ascensão de Maurizio Gucci e Patrizia Reggiani, a assinatura forjada, a fuga para a Suíça, a megalomania do iate Créole e a expulsão pela Investcorp.',
            'scenes': [
                {
                    'num': 7,
                    'title': 'O Matrimônio da Ambição & A Fuga Alpina',
                    'time': '⏱️ 09:27 — 11:00',
                    'cuts': [
                        {
                            'id': 'c4_a',
                            'title': 'O Casamento com Patrizia Reggiani',
                            'badge': 'MATRIMÔNIO PROIBIDO · 1972',
                            'time': '02:15 — 02:24 (9.0s)',
                            'sujeito': 'MAURIZIO GUCCI & PATRIZIA REGGIANI',
                            'papel': 'CASAMENTO CONTESTADO PELO PATRIARCA RODOLFO // ALIANÇA DE PODER',
                            'local': 'MILÃO · IGREJA DE SANTA MARIA DELLA PACE',
                            'status': 'UNIÃO CONSUMADA // EVIDÊNCIA #04-A',
                            'cinema': 'Pan vertical partindo da cauda de renda do vestido de noiva até o sorriso triunfante de Patrizia Reggiani ao lado de um jovem e tímido Maurizio.',
                            'bgm': 'drone_tension_organ_church.mp3 (-17dB)',
                            'trans': 'sfx_whoosh_medium_transition.mp3 (0.25s)',
                            'tatil': 'badalo abafado de sino antigo + sfx_camera_shutter_click.mp3',
                            'impacto': 'sfx_boom_low_hit_sub.mp3 (0.70s) no close-up do olhar de Patrizia',
                            'pausa': 'Pausa de 0.2s antes de "Agora, o casal tinha as chaves do império"',
                            'narration': 'Com a morte de Rodolfo em 1983, cinquenta por cento das ações passaram para seu único herdeiro: Maurizio Gucci. Ao seu lado estava sua esposa, a ambiciosa Patrizia Reggiani — a quem o falecido sogro sempre chamara de "uma oportunista vulgar". Agora, o casal tinha as chaves do império.'
                        },
                        {
                            'id': 'c4_b',
                            'title': 'A Assinatura Forjada e a Fuga para a Suíça',
                            'badge': 'FRAUDE PERICIAL · 1987',
                            'time': '02:24 — 02:33 (9.0s)',
                            'sujeito': 'MAURIZIO GUCCI (FORAGIDO DA JUSTIÇA)',
                            'papel': 'FRAUDE EM CERTIFICADOS DE AÇÕES // EVASÃO FISCAL SUCESSÓRIA',
                            'local': 'FRONTEIRA ITÁLIA-SUÍÇA (ST. MORITZ · ALPES SUÍÇOS)',
                            'status': 'MANDADO DE PRISÃO EXPEDIDO // EVIDÊNCIA #04-B',
                            'cinema': 'Drift dinâmico sobre laudo grafotécnico com assinatura em vermelho-sangue, alternando com mapa alpino traçando a rota para St. Moritz.',
                            'bgm': 'drone_sub_pursuit_tension.mp3 (-14dB)',
                            'trans': 'sfx_police_siren_distant.mp3 (0.80s)',
                            'tatil': 'sfx_motorcycle_engine_rev.mp3 acelerando no cascalho alpino',
                            'impacto': 'sfx_boom_low_hit_sub.mp3 (0.90s) no carimbo "MANDATO DI CATTURA"',
                            'pausa': 'Pausa de 0.2s antes de "como foragido internacional"',
                            'narration': 'Para não pagar quarenta por cento de imposto de herança, a assinatura de Rodolfo foi falsificada nas ações. Quando a polícia fiscal italiana bateu à sua porta com mandado de prisão, Maurizio subiu em sua motocicleta e fugiu pelas curvas dos Alpes até a Suíça como foragido internacional.'
                        }
                    ]
                },
                {
                    'num': 8,
                    'title': 'O Iate Créole & A Expulsão Compulsória',
                    'time': '⏱️ 11:00 — 12:36',
                    'cuts': [
                        {
                            'id': 'c4_c',
                            'title': 'O Megalômano a Bordo do Créole',
                            'badge': 'DILAPIDAÇÃO BILIONÁRIA · 1989',
                            'time': '02:33 — 02:42 (9.0s)',
                            'sujeito': 'MAURIZIO GUCCI & MEGA-IATE CRÉOLE',
                            'papel': 'COMPRA E REFORMA DO MAIOR VELEIRO PRIVADO DE MADEIRA DO MUNDO',
                            'local': 'MAR MEDITERRÂNEO (MÔNACO, SAINT-TROPEZ, PORTO CERVO)',
                            'status': 'DILAPIDAÇÃO DE CAIXA DA EMPRESA // EVIDÊNCIA #04-C',
                            'cinema': 'Slow Motion aéreo com o mega-iate cortando as águas azuis-turquesa do Mediterrâneo, velas pretas infladas e taças de champanhe no convés.',
                            'bgm': 'drone_tension_sub_low.mp3 (-16dB)',
                            'trans': 'sfx_whoosh_medium_transition.mp3 (0.25s)',
                            'tatil': 'sfx_ocean_wind_waves.mp3 + sfx_champagne_cork_pop.mp3 (0.35s)',
                            'impacto': 'sfx_boom_low_hit_sub.mp3 (0.75s) contrastando luxo com dívida',
                            'pausa': 'Micro-vácuo de 0.2s antes de "enquanto a fábrica sangrava"',
                            'narration': 'Absolvido por tecnicalidade e aliado ao fundo árabe Investcorp, Maurizio expulsou os primos e assumiu o trono. Mas sua gestão foi um delírio megalômano: gastou fortunas reformando o iate Créole, o maior veleiro privado do mundo, comprando jatos e palácios enquanto as lojas acumulavam prejuízos astronômicos.'
                        },
                        {
                            'id': 'c4_d',
                            'title': 'A Intervenção da Investcorp',
                            'badge': 'COLAPSO FINANCEIRO · 1991-1993',
                            'time': '02:42 — 02:51 (9.0s)',
                            'sujeito': 'FUNDO ÁRABE INVESTCORP (BAHREIN / LONDRES)',
                            'papel': 'INTERVENÇÃO DE BANQUEIROS // RESGATE DE DÍVIDAS DE US$ 40 MILHÕES',
                            'local': 'LONDRES & MILÃO · SALAS DE DIRETORIA BANCÁRIA',
                            'status': 'ULTIMATO DE FALÊNCIA // EVIDÊNCIA #04-D',
                            'cinema': 'Pan horizontal tenso sobre balanços contábeis com números em queda livre e carimbos de "DEFAULT" estampados em vermelho sobre a mesa de reuniões.',
                            'bgm': 'drone_tension_strings_rise.mp3 (-15dB acelerando)',
                            'trans': 'sfx_whoosh_heavy_cinematic.mp3 (0.30s)',
                            'tatil': 'batida seca de punho na mesa de madeira + queda de caneta',
                            'impacto': 'sfx_boom_low_hit_sub.mp3 (1.00s) na exigência "assine a venda"',
                            'pausa': 'Pausa de silêncio de 0.3s antes da capitulação',
                            'narration': 'Em 1993, a Gucci devia mais de quarenta milhões de dólares e não conseguia honrar o pagamento dos artesãos em Florença. Os banqueiros da Investcorp colocaram um ultimato brutal na mesa de Maurizio: assine a venda compulsória de sua fatia ou declaramos a falência pública da marca amanhã.'
                        },
                        {
                            'id': 'c4_e',
                            'title': 'A Expulsão Total da Família Gucci',
                            'badge': 'FIM DA DINASTIA · SET/1993',
                            'time': '02:51 — 03:00 (9.0s)',
                            'sujeito': 'MAURIZIO GUCCI (ÚLTIMO HERDEIRO)',
                            'papel': 'VENDA DE 100% DA PARTICIPAÇÃO ACIONÁRIA // EXTINÇÃO DO CONTROLE',
                            'local': 'MILÃO · SEDE CORPORATIVA DA GUCCI',
                            'status': 'EXTINÇÃO DO CLÃ NA EMPRESA // EVIDÊNCIA #04-E',
                            'cinema': 'Zoom Out progressivo mostrando a imensa mesa executiva de diretoria totalmente deserta, com uma caneta solitária e folhas de contrato assinadas.',
                            'bgm': 'drone_vacuum_heavy_sub.mp3 (-14dB)',
                            'trans': 'sfx_whoosh_medium_transition.mp3 (0.35s)',
                            'tatil': 'sfx_paper_slide_fast.mp3 (folha virando) + som de porta pesada batendo',
                            'impacto': 'sfx_boom_low_hit_sub.mp3 (1.40s) grave e ressoante',
                            'pausa': 'Pausa de 0.5s de silêncio sepulcral fechando o Ato 4',
                            'narration': 'Maurizio capitulou e vendeu suas ações por cento e vinte milhões de dólares. Pela primeira vez em setenta e dois anos de história, nenhum centavo e nenhum herdeiro com o sobrenome Gucci pertencia à Casa Gucci. A dinastia havia sido completamente varrida da própria empresa.'
                        }
                    ]
                }
            ]
        },
        {
            'num': 5,
            'title': 'Quatro Tiros na Via Palestro',
            'period': '1994 – 1998',
            'time': '⏱️ 12:36 — 15:45',
            'cover': 'capa_ato5',
            'desc': 'A manhã chuvosa de 27 de março de 1995, a execução de Maurizio, o diário com a palavra "PARADEISOS", a prisão da Viúva Negra e a ressurreição por Tom Ford.',
            'scenes': [
                {
                    'num': 9,
                    'title': 'A Execução Fria na Via Palestro 20',
                    'time': '⏱️ 12:36 — 14:00',
                    'cuts': [
                        {
                            'id': 'c5_a',
                            'title': 'A Manhã Chuvosa na Via Palestro 20',
                            'badge': 'CENA DO CRIME · 27/03/1995',
                            'time': '03:00 — 03:09 (9.0s)',
                            'sujeito': 'MAURIZIO GUCCI (ALVO DA EMBOSCADA)',
                            'papel': 'VÍTIMA FATAL DE HOMICÍDIO ENCOMENDADO // CHEGADA AO ESCRITÓRIO',
                            'local': 'MILÃO · VIA PALESTRO, 20 (45°28\'14"N 9°11\'58"E)',
                            'status': 'LOCAL DO CRIME ISOLADO // EVIDÊNCIA #05-A',
                            'cinema': 'Pan vertical ascendente lento sob chuva cinzenta milanesa acompanhando os passos de Maurizio Gucci subindo os degraus de pedra do pórtico.',
                            'bgm': 'sfx_rain_gentle_ambience.mp3 (-16dB) + drone 52Hz fúnebre',
                            'trans': 'sfx_whoosh_medium_transition.mp3 (0.20s)',
                            'tatil': 'passos ritmados sobre paralelepípedos úmidos + farfalhar de sobretudo',
                            'impacto': 'sfx_hit_sub_accent.mp3 abafado no toque da maçaneta',
                            'pausa': 'Micro-pausa de 0.2s antes de "cada segundo estava cronometrado"',
                            'narration': 'Às oito e meia da manhã de vinte e sete de março de 1995, Maurizio Gucci desceu de seu carro e subiu os degraus de mármore de seu escritório na elegante Via Palestro, em Milão. O herdeiro despojado não desconfiava que cada segundo de sua rotina estava milimetricamente cronometrado.'
                        },
                        {
                            'id': 'c5_b',
                            'title': 'Os Quatro Disparos Balísticos',
                            'badge': 'EXECUÇÃO BALÍSTICA · 1995',
                            'time': '03:09 — 03:18 (9.0s)',
                            'sujeito': 'BENEDETTO CERAULO (PISTOLEIRO DE ALUGUEL)',
                            'papel': 'AUTOR DOS DISPAROS BALÍSTICOS DE PISTOLA CALIBRE .32 SILENCIADA',
                            'local': 'MILÃO · HALL DE ENTRADA DO EDIFÍCIO DA VIA PALESTRO 20',
                            'status': 'HOMICÍDIO CONSUMADO // EVIDÊNCIA #05-B',
                            'cinema': 'Quatro cortes ultra-rápidos (flashes em branco) intercalados com a visão subjetiva do atirador, terminando em poça de sangue sobre o mármore.',
                            'bgm': 'PAUSA DE BGM (Vácuo total de música)',
                            'trans': 'sfx_whoosh_heavy_cinematic.mp3 (0.15s)',
                            'tatil': 'sfx_gunshot_silenced.mp3 (4 disparos secos com clique metálico de ejeção)',
                            'impacto': 'sfx_heartbeat_flatline.mp3 + sfx_boom_low_hit_sub.mp3 (1.50s) devastador',
                            'pausa': 'Silêncio total absoluto de 0.5s após o último disparo na têmpora',
                            'narration': 'Um homem com sobretudo bege surgiu por trás. Sem proferir uma única sílaba, disparou quatro vezes com uma pistola silenciada: três tiros nas costas e o golpe fatal na têmpora. Maurizio desabou sem vida nos braços do porteiro Giuseppe Onorato. O último herdeiro estava morto.'
                        }
                    ]
                },
                {
                    'num': 10,
                    'title': 'PARADEISOS, O Julgamento do Século & A Renascença',
                    'time': '⏱️ 14:00 — 15:45',
                    'cuts': [
                        {
                            'id': 'c5_c',
                            'title': 'O Diário Cartier: PARADEISOS',
                            'badge': 'PROVA PERICIAL · 1995',
                            'time': '03:18 — 03:27 (9.0s)',
                            'sujeito': 'PATRIZIA REGGIANI (MANDANTE DO CRIME)',
                            'papel': 'CONFISSÃO SIMBÓLICA MANUSCRITA NO DIA EXATO DO HOMICÍDIO',
                            'local': 'MILÃO · MANSÃO DE PATRIZIA REGGIANI',
                            'status': 'PEÇA APREENDIDA PELA POLÍCIA FORENSE // EVIDÊNCIA #05-C',
                            'cinema': 'Macro extremo no papel acetinado do diário Cartier com a tinta preta fresca da caneta tinteiro escrevendo a palavra grega PARADEISOS.',
                            'bgm': 'drone_sub_creepy_ambient.mp3 (-16dB)',
                            'trans': 'sfx_whoosh_soft_whisper.mp3 (0.30s)',
                            'tatil': 'sfx_fountain_pen_scratch.mp3 (atrito hiper-realista da ponta de ouro no papel)',
                            'impacto': 'sfx_boom_low_hit_sub.mp3 (0.80s) no ponto final da palavra PARADEISOS',
                            'pausa': 'Pausa de 0.3s antes da tradução "Paraíso"',
                            'narration': 'Naquela mesma manhã, consumida pelo rancor do divórcio e apavorada com a ideia de que Maurizio se casasse com outra mulher, Patrizia Reggiani abriu seu diário dourado da Cartier. Na página do dia vinte e sete de março, escreveu uma única palavra em grego: PARADEISOS. Paraíso.'
                        },
                        {
                            'id': 'c5_d',
                            'title': 'A Queda da "Viúva Negra" no Tribunal',
                            'badge': 'JULGAMENTO DO SÉCULO · 1998',
                            'time': '03:27 — 03:36 (9.0s)',
                            'sujeito': 'PATRIZIA REGGIANI & PINA AURIEMMA (CARTOMANTE)',
                            'papel': 'RÉ MANDANTE CONDENADA POR HOMICÍDIO QUALIFICADO',
                            'local': 'MILÃO · CORTE DE ASSISAS DE MILÃO',
                            'status': 'CONDENADA A 29 ANOS DE RECLUSÃO // EVIDÊNCIA #05-D',
                            'cinema': 'Drift horizontal pelo banco dos réus focando no olhar impassível e frio de Patrizia sob óculos escuros e casaco de visom, cercada por carabinieri.',
                            'bgm': 'drone_tension_solemn_dark.mp3 (-15dB)',
                            'trans': 'sfx_whoosh_medium_transition.mp3 (0.25s)',
                            'tatil': 'sfx_gavel_strike_court.mp3 + murmúrio tenso de dezenas de repórteres',
                            'impacto': 'sfx_boom_low_hit_sub.mp3 (1.10s) na leitura dos 29 anos de cadeia',
                            'pausa': 'Pausa de 0.2s antes de "sem derramar uma única lágrima"',
                            'narration': 'Dois anos depois, a polícia desvendou o complô: Patrizia contratara um assassino de aluguel por meio de sua vidente pessoal, Pina Auriemma. Apelidada pela imprensa de "A Viúva Negra", foi condenada a vinte e nove anos de prisão. Cumpriu quase duas décadas na penitenciária de San Vittore sem derramar uma única lágrima.'
                        },
                        {
                            'id': 'c5_e',
                            'title': 'A Ressurreição com Tom Ford e o Epílogo',
                            'badge': 'O RENASCIMENTO DO LUXO · 1995-1998',
                            'time': '03:36 — 03:45 (9.0s)',
                            'sujeito': 'TOM FORD & DOMENICO DE SOLE',
                            'papel': 'DIRETOR CRIATIVO & CEO // REVOLUÇÃO DO PORNO-CHIC E RENASCENÇA',
                            'local': 'MILÃO · PASSARELA INTERNACIONAL DA SEMANA DE MODA',
                            'status': 'IMPÉRIO GLOBAL DE US$ 10 BILHÕES // EVIDÊNCIA #05-E',
                            'cinema': 'Zoom Out majestoso sobre a passarela escura de Milão iluminada por holofotes dourados, modelos desfilando o Porno-Chic e Tom Ford ovacionado.',
                            'bgm': 'sfx_orchestral_crescendo_grand.mp3 (crescendo orquestral majestoso triunfal)',
                            'trans': 'sfx_whoosh_heavy_cinematic.mp3 (0.35s)',
                            'tatil': 'aplausos retumbantes e assobios da plateia internacional da moda',
                            'impacto': 'sfx_boom_low_hit_sub.mp3 (1.20s) glorioso e triunfante',
                            'pausa': 'Pausa de 0.3s antes da epígrafe final: "o nome sobreviveu para a eternidade"',
                            'narration': 'Ironicamente, livre do veneno e da ganância de seus próprios herdeiros, a Casa Gucci renasceu das cinzas. Sob a genialidade provocadora de Tom Ford e a gestão de Domenico De Sole, transformou-se no titã bilionário mais desejado do planeta. A família destruiu a si mesma, mas o nome sobreviveu para a eternidade.'
                        }
                    ]
                }
            ]
        }
    ]
}

def generate_html():
    print("📝 Montando documento HTML com a NOVA IDENTIDADE VISUAL FORENSE...")

    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<title>Roteiro Visual Forense · Ep 10: A Dinastia Gucci</title>
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800;900&family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600;700&display=swap');
    
    @page {{
        size: A4 portrait;
        margin: 8mm 10mm 10mm 10mm;
        @bottom-right {{
            content: "Códice Corporativo // Dossiê Pericial Nº 010";
            font-family: 'JetBrains Mono', monospace;
            font-size: 7pt;
            color: #64748b;
        }}
    }}
    
    * {{
        box-sizing: border-box;
        -webkit-print-color-adjust: exact !important;
        print-color-adjust: exact !important;
    }}
    
    body {{
        background-color: #070709;
        color: #e2e8f0;
        font-family: 'Inter', sans-serif;
        margin: 0;
        padding: 0;
        font-size: 8.8pt;
        line-height: 1.38;
    }}

    /* STICKY NAV TABS (INTERATIVIDADE WEB & MOBILE) */
    .nav-tabs-wrapper {{
        position: sticky;
        top: 0;
        z-index: 1000;
        background: rgba(7, 9, 14, 0.95);
        backdrop-filter: blur(12px);
        border-bottom: 1.5px solid rgba(212, 175, 55, 0.35);
        padding: 8px 14px;
        margin-bottom: 20px;
    }}
    .nav-tabs-container {{
        max-width: 1200px;
        margin: 0 auto;
        display: flex;
        gap: 8px;
        overflow-x: auto;
        scrollbar-width: none;
    }}
    .nav-tabs-container::-webkit-scrollbar {{
        display: none;
    }}
    .nav-tab-btn {{
        background: #101622;
        border: 1px solid rgba(212, 175, 55, 0.3);
        color: #94a3b8;
        font-family: 'JetBrains Mono', monospace;
        font-size: 7.5pt;
        font-weight: 600;
        padding: 6px 14px;
        border-radius: 4px;
        cursor: pointer;
        white-space: nowrap;
        transition: all 0.2s ease;
    }}
    .nav-tab-btn:hover {{
        background: #1e293b;
        color: #ffea00;
        border-color: #ffea00;
    }}
    .nav-tab-btn.active {{
        background: #b91c1c;
        color: #ffffff;
        border-color: #ef4444;
        box-shadow: 0 0 10px rgba(220, 38, 38, 0.5);
    }}
    @media print {{
        .no-print {{
            display: none !important;
        }}
        .act-section, .conclusion-section {{
            display: block !important;
        }}
    }}
    
    /* HERO HEADER FORENSE */
    .doc-header {{
        background: radial-gradient(circle at 50% 0%, #151a26 0%, #070709 90%);
        border: 1px solid rgba(212, 175, 55, 0.4);
        border-radius: 6px;
        padding: 16px 20px;
        margin-bottom: 20px;
        position: relative;
    }}
    
    .header-top {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        border-bottom: 1px solid rgba(220, 38, 38, 0.4);
        padding-bottom: 8px;
        margin-bottom: 12px;
    }}
    
    .channel-brand {{
        font-family: 'Cinzel', serif;
        font-size: 11pt;
        font-weight: 800;
        color: #d4af37;
        letter-spacing: 2px;
        display: flex;
        align-items: center;
        gap: 6px;
    }}
    
    .confidential-stamp {{
        background: rgba(220, 38, 38, 0.18);
        border: 1px solid #dc2626;
        color: #fca5a5;
        font-family: 'JetBrains Mono', monospace;
        font-size: 7.2pt;
        font-weight: 700;
        padding: 3px 10px;
        border-radius: 3px;
        letter-spacing: 1px;
    }}
    
    .hero-layout {{
        display: flex;
        gap: 18px;
        align-items: center;
    }}
    
    .hero-thumb {{
        width: 250px;
        height: 140px;
        border-radius: 4px;
        border: 2px solid #d4af37;
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.7);
        object-fit: cover;
        flex-shrink: 0;
    }}
    
    .hero-info {{
        flex-grow: 1;
    }}
    
    .meta-badge {{
        color: #38bdf8;
        font-family: 'JetBrains Mono', monospace;
        font-size: 7.5pt;
        font-weight: 700;
        letter-spacing: 1.2px;
        margin-bottom: 3px;
    }}
    
    .doc-title {{
        font-family: 'Cinzel', serif;
        font-size: 17pt;
        color: #ffffff;
        margin: 0 0 4px 0;
        line-height: 1.15;
    }}
    
    .doc-subtitle {{
        font-size: 9.5pt;
        color: #ffea00;
        font-weight: 600;
        margin: 0 0 10px 0;
    }}
    
    .stats-grid {{
        display: grid;
        grid-template-columns: repeat(5, 1fr);
        gap: 6px;
        background: rgba(10, 14, 22, 0.85);
        padding: 8px 10px;
        border-radius: 4px;
        border: 1px solid #1e293b;
    }}
    
    .stat-box {{
        text-align: center;
    }}
    
    .stat-val {{
        font-size: 9pt;
        font-weight: 800;
        color: #d4af37;
    }}
    
    .stat-lbl {{
        font-size: 6.2pt;
        color: #94a3b8;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }}
    
    /* ACT BANNERS MESA FORENSE */
    .act-section {{
        page-break-before: always;
        margin-bottom: 22px;
    }}
    
    .act-banner {{
        background: linear-gradient(90deg, #101522 0%, #070709 100%);
        border: 1px solid rgba(212, 175, 55, 0.4);
        border-left: 5px solid #dc2626;
        border-radius: 6px;
        padding: 10px 14px;
        display: flex;
        gap: 16px;
        align-items: center;
        margin-bottom: 14px;
        page-break-after: avoid;
    }}
    
    .act-cover-mini {{
        width: 280px;
        height: 158px;
        flex-shrink: 0;
        position: relative;
        border-radius: 4px;
        overflow: hidden;
        border: 1.5px solid #d4af37;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.7);
    }}
    
    .act-cover-mini img {{
        width: 100%;
        height: 100%;
        object-fit: cover;
        display: block;
    }}
    
    .cover-tag {{
        position: absolute;
        bottom: 0;
        left: 0;
        right: 0;
        background: rgba(8, 10, 15, 0.92);
        color: #ffea00;
        font-family: 'JetBrains Mono', monospace;
        font-size: 6.5pt;
        font-weight: 700;
        text-align: center;
        padding: 3px 0;
        letter-spacing: 0.5px;
        border-top: 1px solid rgba(212, 175, 55, 0.5);
    }}
    
    .act-banner-info {{
        flex-grow: 1;
    }}
    
    .act-meta {{
        display: flex;
        gap: 8px;
        align-items: center;
        margin-bottom: 3px;
    }}
    
    .act-badge {{
        background: #dc2626;
        color: #ffffff;
        padding: 2px 8px;
        border-radius: 3px;
        font-weight: 800;
        font-size: 7.2pt;
        letter-spacing: 1px;
    }}
    
    .act-period, .act-time {{
        background: rgba(255, 255, 255, 0.08);
        color: #cbd5e1;
        padding: 2px 8px;
        border-radius: 3px;
        font-size: 7.2pt;
    }}
    
    .act-title {{
        font-family: 'Cinzel', serif;
        font-size: 13pt;
        color: #ffffff;
        margin: 0 0 3px 0;
    }}
    
    .act-desc {{
        color: #94a3b8;
        margin: 0;
        font-size: 8pt;
    }}
    
    /* SCENE HEADERS */
    .scene-block {{
        margin-bottom: 14px;
    }}
    
    .scene-header {{
        display: flex;
        align-items: center;
        gap: 8px;
        background: #0d121c;
        padding: 5px 10px;
        border-radius: 4px;
        border-left: 3px solid #38bdf8;
        margin-bottom: 10px;
        page-break-after: avoid;
    }}
    
    .scene-number {{
        background: #38bdf8;
        color: #070709;
        font-family: 'JetBrains Mono', monospace;
        font-weight: 800;
        font-size: 7pt;
        padding: 1px 6px;
        border-radius: 2px;
    }}
    
    .scene-title {{
        margin: 0;
        font-size: 9pt;
        color: #ffffff;
        flex-grow: 1;
    }}
    
    .scene-time {{
        color: #94a3b8;
        font-family: 'JetBrains Mono', monospace;
        font-size: 7.5pt;
    }}
    
    /* CUT CARDS FORENSES */
    .cuts-grid {{
        display: flex;
        flex-direction: column;
        gap: 12px;
    }}
    
    .cut-card {{
        display: flex;
        gap: 14px;
        background: rgba(13, 18, 28, 0.95);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 6px;
        padding: 10px 12px;
        page-break-inside: avoid;
        position: relative;
    }}
    
    .cut-image-container {{
        width: 250px;
        height: 141px;
        flex-shrink: 0;
        position: relative;
        border-radius: 4px;
        overflow: hidden;
        border: 1px solid rgba(212, 175, 55, 0.4);
        background: #000;
    }}
    
    .cut-img {{
        width: 100%;
        height: 100%;
        object-fit: cover;
        display: block;
    }}
    
    .cut-badge {{
        position: absolute;
        top: 4px;
        left: 4px;
        background: rgba(7, 9, 14, 0.92);
        color: #ffea00;
        border: 1px solid #ffea00;
        font-family: 'JetBrains Mono', monospace;
        font-size: 6.2pt;
        font-weight: 700;
        padding: 2px 6px;
        border-radius: 2px;
        text-transform: uppercase;
    }}
    
    .cut-time-badge {{
        position: absolute;
        bottom: 4px;
        right: 4px;
        background: rgba(0, 0, 0, 0.9);
        color: #10b981;
        border: 1px solid #10b981;
        font-family: 'JetBrains Mono', monospace;
        font-size: 6.2pt;
        font-weight: 700;
        padding: 2px 6px;
        border-radius: 2px;
    }}
    
    .cut-content {{
        flex-grow: 1;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        gap: 4px;
    }}
    
    .cut-header {{
        display: flex;
        align-items: center;
        gap: 8px;
    }}
    
    .cut-id {{
        background: #1e293b;
        border: 1px solid #d4af37;
        color: #d4af37;
        font-family: 'JetBrains Mono', monospace;
        font-weight: 800;
        font-size: 7.2pt;
        padding: 1px 6px;
        border-radius: 2px;
    }}
    
    .cut-title {{
        margin: 0;
        font-size: 9.2pt;
        color: #ffffff;
        font-weight: 700;
    }}
    
    /* NOVO LOWER-THIRD FORENSE INVESTIGATIVO */
    .forensic-hud {{
        background: rgba(7, 10, 16, 0.85);
        border: 1px solid rgba(212, 175, 55, 0.3);
        border-left: 3px solid #dc2626;
        border-radius: 3px;
        padding: 5px 8px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 6.8pt;
        display: flex;
        flex-direction: column;
        gap: 2px;
    }}
    
    .hud-row-top {{
        display: flex;
        justify-content: space-between;
        border-bottom: 1px solid rgba(255, 255, 255, 0.08);
        padding-bottom: 2px;
        margin-bottom: 2px;
    }}
    
    .hud-sujeito {{
        color: #ffea00;
        font-weight: 700;
        font-size: 7.2pt;
    }}
    
    .hud-status {{
        color: #10b981;
        font-weight: 700;
    }}
    
    .hud-papel {{
        color: #38bdf8;
    }}
    
    .hud-local {{
        color: #94a3b8;
    }}
    
    /* ESPECIFICAÇÃO DE SOUND DESIGN EM 5 CAMADAS */
    .sound-design-box {{
        background: rgba(220, 38, 38, 0.08);
        border: 1px solid rgba(220, 38, 38, 0.25);
        border-radius: 3px;
        padding: 5px 8px;
        font-size: 6.8pt;
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 3px 8px;
    }}
    
    .sfx-item {{
        color: #cbd5e1;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }}
    
    .sfx-lbl {{
        color: #fca5a5;
        font-weight: 700;
        font-family: 'JetBrains Mono', monospace;
    }}
    
    .cut-narration {{
        background: rgba(0, 0, 0, 0.5);
        border-left: 3px solid #ffea00;
        padding: 5px 9px;
        border-radius: 0 4px 4px 0;
        margin-top: 2px;
    }}
    
    .narration-label {{
        display: block;
        font-family: 'JetBrains Mono', monospace;
        font-size: 6.2pt;
        font-weight: 800;
        color: #ffea00;
        letter-spacing: 0.8px;
        margin-bottom: 1px;
    }}
    
    .narration-text {{
        margin: 0;
        font-size: 8.2pt;
        color: #f8fafc;
        font-style: italic;
        line-height: 1.35;
    }}

    /* OUTRO & METADADOS */
    .outro-page {{
        page-break-before: always;
        background: radial-gradient(circle at 50% 0%, #151a26 0%, #070709 90%);
        border: 1px solid rgba(212, 175, 55, 0.4);
        border-radius: 6px;
        padding: 20px;
    }}

    .outro-title {{
        font-family: 'Cinzel', serif;
        font-size: 15pt;
        color: #d4af37;
        margin: 0 0 14px 0;
        border-bottom: 1px solid rgba(212, 175, 55, 0.3);
        padding-bottom: 6px;
    }}

    .outro-layout {{
        display: grid;
        grid-template-columns: 360px 1fr;
        gap: 20px;
        align-items: center;
        margin-bottom: 20px;
    }}

    .outro-img-box {{
        border: 2px solid #d4af37;
        border-radius: 4px;
        overflow: hidden;
    }}

    .outro-img-box img {{
        width: 100%;
        display: block;
    }}
</style>
</head>
<body>

    <!-- HERO HEADER -->
    <div class="doc-header">
        <div class="header-top">
            <span class="channel-brand">🏛️ CÓDICE CORPORATIVO</span>
            <span class="confidential-stamp">DOSSIÊ PERICIAL // ARQUIVO 010 · CASO DINASTIA GUCCI</span>
        </div>
        <div class="hero-layout">
            <img class="hero-thumb" src="{MESA_MASTER_B64}" alt="Capa Oficial Mesa Forense">
            <div class="hero-info">
                <div class="meta-badge">SISTEMA INVESTIGATIVO FORENSE // ROTEIRO VISUAL MASTER · EPISÓDIO 10</div>
                <h1 class="doc-title">{EPISODE_DATA['title']}</h1>
                <div class="doc-subtitle">{EPISODE_DATA['subtitle']}</div>
                <div class="stats-grid">
                    <div class="stat-box">
                        <div class="stat-val">{EPISODE_DATA['stats']['duration']}</div>
                        <div class="stat-lbl">DURAÇÃO ESTIMADA</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-val">{EPISODE_DATA['stats']['acts']}</div>
                        <div class="stat-lbl">ESTRUTURA VIRAL</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-val">{EPISODE_DATA['stats']['scenes']}</div>
                        <div class="stat-lbl">DIVISÕES NARRATIVAS</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-val">{EPISODE_DATA['stats']['cuts']}</div>
                        <div class="stat-lbl">SHOTS EXCLUSIVOS</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-val">{EPISODE_DATA['stats']['pacing']}</div>
                        <div class="stat-lbl">RITMO DE RETENÇÃO</div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- STICKY NAV TABS (INTERATIVIDADE WEB & MOBILE) -->
    <div class="nav-tabs-wrapper no-print">
        <div class="nav-tabs-container">
            <button class="nav-tab-btn active" onclick="filterAct('all')">👁️ Visão Geral Forense</button>
            <button class="nav-tab-btn" onclick="filterAct('ato1')">Ato 1 (1897–1953)</button>
            <button class="nav-tab-btn" onclick="filterAct('ato2')">Ato 2 (1953–1980)</button>
            <button class="nav-tab-btn" onclick="filterAct('ato3')">Ato 3 (1980–1986)</button>
            <button class="nav-tab-btn" onclick="filterAct('ato4')">Ato 4 (1986–1993)</button>
            <button class="nav-tab-btn" onclick="filterAct('ato5')">Ato 5 (1994–1998)</button>
            <button class="nav-tab-btn" onclick="filterAct('embalagem')">📦 Dossiê & YouTube</button>
        </div>
    </div>
"""

    for act in EPISODE_DATA['acts']:
        cover_b64 = COVERS_B64.get(act['cover'], '')
        html += f"""
    <!-- ATO {act['num']} -->
    <div class="act-section" id="ato{act['num']}">
        <div class="act-banner">
            <div class="act-cover-mini">
                <img src="{cover_b64}" alt="Capa Oficial Ato {act['num']}">
                <div class="cover-tag">MESA FORENSE · ATO {act['num']}</div>
            </div>
            <div class="act-banner-info">
                <div class="act-meta">
                    <span class="act-badge">ATO {act['num']}</span>
                    <span class="act-period">PERÍODO: {act['period']}</span>
                    <span class="act-time">{act['time']}</span>
                </div>
                <h2 class="act-title">{act['title']}</h2>
                <p class="act-desc">{act['desc']}</p>
            </div>
        </div>
"""
        for sc in act['scenes']:
            html += f"""
        <div class="scene-block">
            <div class="scene-header">
                <span class="scene-number">CENA {sc['num']:02d}</span>
                <h3 class="scene-title">{sc['title']}</h3>
                <span class="scene-time">{sc['time']}</span>
            </div>
            <div class="cuts-grid">
"""
            for cut in sc['cuts']:
                img_b64 = IMAGES_B64.get(cut['id'], '')
                html += f"""
                <div class="cut-card">
                    <div class="cut-image-container">
                        <img class="cut-img" src="{img_b64}" alt="{cut['title']}">
                        <div class="cut-badge">{cut['badge']}</div>
                        <div class="cut-time-badge">{cut['time']}</div>
                    </div>
                    <div class="cut-content">
                        <div class="cut-header">
                            <span class="cut-id">{cut['id'].upper()}</span>
                            <h4 class="cut-title">{cut['title']}</h4>
                        </div>
                        
                        <!-- NOVO HUD FORENSE INVESTIGATIVO -->
                        <div class="forensic-hud">
                            <div class="hud-row-top">
                                <span class="hud-sujeito">SUJEITO: {cut['sujeito']}</span>
                                <span class="hud-status">● {cut['status']}</span>
                            </div>
                            <div class="hud-papel">FUNÇÃO: {cut['papel']}</div>
                            <div class="hud-local">LOCALIZAÇÃO PERICIAL: {cut['local']}</div>
                        </div>
                        
                        <!-- SOUND DESIGN EM 5 CAMADAS -->
                        <div class="sound-design-box">
                            <div class="sfx-item"><span class="sfx-lbl">BGM:</span> {cut['bgm']}</div>
                            <div class="sfx-item"><span class="sfx-lbl">TRANSIÇÃO:</span> {cut['trans']}</div>
                            <div class="sfx-item"><span class="sfx-lbl">TÁTIL/SINC:</span> {cut['tatil']}</div>
                            <div class="sfx-item"><span class="sfx-lbl">SUB-BASS:</span> {cut['impacto']}</div>
                        </div>
                        
                        <div class="cut-narration">
                            <span class="narration-label">LOCUÇÃO INTEGRAL (TEMPO: {cut['time']}):</span>
                            <p class="narration-text">"{cut['narration']}"</p>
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
"""

    # PÁGINA FINAL COM A TELA FINAL OUTRO OFICIAL
    html += f"""
    <!-- OUTRO OFICIAL & ESPECIFICAÇÃO DE FECHAMENTO -->
    <div class="outro-page conclusion-section">
        <h2 class="outro-title">🎯 TELA FINAL OFICIAL (OUTRO) & DIRETRIZES DE ENCERRAMENTO</h2>
        
        <div class="outro-layout">
            <div class="outro-img-box">
                <img src="{OUTRO_B64}" alt="Tela Final Outro Oficial">
            </div>
            <div style="font-size: 7.8pt; color: #cbd5e1; line-height: 1.45;">
                <strong style="color: #d4af37; font-size: 8.5pt;">ESTRUTURA DE RETENÇÃO NA TELA FINAL (ÚLTIMOS 20s):</strong><br>
                • <strong>Slot 1 (Esquerda - 16:9):</strong> Próximo Dossiê Recomendado (*Episódio 08: Sony vs Nintendo*).<br>
                • <strong>Slot 2 (Direita - 16:9):</strong> Melhor para o Espectador (Algoritmo do YouTube).<br>
                • <strong>Slot 3 (Centro - Círculo):</strong> Botão Oficial de Inscrição no Códice Corporativo.<br>
                • <strong>Tríade de CTA Narrada:</strong> "Se você quer entender os segredos sujos do poder, inscreva-se no canal, comente seu veredito e deixe seu like."
            </div>
        </div>

        <div style="background: rgba(10, 14, 22, 0.9); border: 1px solid rgba(212, 175, 55, 0.3); border-radius: 4px; padding: 12px; font-size: 7.8pt; color: #cbd5e1;">
            <strong style="color: #ffea00;">TÍTULOS TESTADOS A/B PARA O FEED DO YOUTUBE (CTR > 11%):</strong><br>
            1. <strong>A DINASTIA DE SANGUE: Como a Família Mais Rica da Itália Se Destruiu Por Dentro (A Queda da Gucci)</strong><br>
            2. <strong>LUXO, TRAIÇÃO E QUATRO TIROS: A Guerra Famíliar que Custou a Vida do Herdeiro da Gucci</strong><br>
            3. <strong>A VINGANÇA DA VIÚVA NEGRA: O Crime que Chocou o Império Gucci</strong>
        </div>
    </div>

<script>
function filterAct(actId) {{
    document.querySelectorAll('.nav-tab-btn').forEach(btn => btn.classList.remove('active'));
    if (window.event && window.event.target) {{
        window.event.target.classList.add('active');
    }}
    
    if (actId === 'all') {{
        document.querySelectorAll('.act-section, .conclusion-section').forEach(el => el.style.display = 'block');
    }} else if (actId === 'embalagem') {{
        document.querySelectorAll('.act-section').forEach(el => el.style.display = 'none');
        document.querySelector('.conclusion-section').style.display = 'block';
    }} else {{
        document.querySelectorAll('.act-section').forEach(el => {{
            if (el.id === actId) {{
                el.style.display = 'block';
            }} else {{
                el.style.display = 'none';
            }}
        }});
        document.querySelector('.conclusion-section').style.display = 'none';
    }}
}}
</script>
</body>
</html>
"""

    with open(HTML_OUT, "w", encoding="utf-8") as f:
        f.write(html)
    with open(ROOT_HTML_OUT, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"✓ HTML Forense gerado com sucesso: {HTML_OUT.name} ({HTML_OUT.stat().st_size // 1024} KB)")
    print(f"✓ Cópia raiz sincronizada: {ROOT_HTML_OUT.name}")
    return HTML_OUT

def compile_pdf(html_path):
    print("🖨️ Compilando PDF gráfico em alta resolução com Chrome Headless...")
    browser_candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"
    ]
    browser_exe = None
    for p in browser_candidates:
        if Path(p).exists():
            browser_exe = p
            break
            
    if not browser_exe:
        print("❌ Navegador não encontrado.")
        return None

    cmd = [
        browser_exe,
        "--headless",
        "--disable-gpu",
        "--no-pdf-header-footer",
        "--allow-file-access-from-files",
        f"--print-to-pdf={PDF_OUT}",
        str(html_path.resolve())
    ]
    subprocess.run(cmd, check=True)
    if PDF_OUT.exists():
        size_mb = PDF_OUT.stat().st_size / (1024 * 1024)
        print(f"✓ PDF Master compilado com sucesso: {PDF_OUT.name} ({size_mb:.2f} MB)")
        return PDF_OUT
    return None

def upload_to_drive(html_file, pdf_file):
    print("☁️ Enviando Roteiro Visual (HTML + PDF) para o Google Drive oficial...")
    sys.path.append(str(BASE_DIR / "tools"))
    from google_drive_manager import GoogleDriveManager
    
    mgr = GoogleDriveManager()
    mgr.authenticate()
    root_id, _ = mgr.get_root_folder()
    
    ep_folder_name = "Episódio 10 - A Dinastia Gucci"
    ep_id, _ = mgr.get_or_create_folder(ep_folder_name, parent_id=root_id)
    html_sub_id, _ = mgr.get_or_create_folder("01_ROTEIRO_VISUAL_HTML", parent_id=ep_id)
    pdf_sub_id, _ = mgr.get_or_create_folder("02_ROTEIRO_VISUAL_PDF", parent_id=ep_id)
    
    # 1. Upload HTML Interativo
    custom_html_name = "A_Dinastia_Gucci_Roteiro_Visual_Interativo.html"
    print(f"⬆️  Enviando Roteiro HTML para o Drive: {custom_html_name}...")
    resp_html = mgr.upload_file(html_file, html_sub_id, custom_name=custom_html_name)
    html_id = resp_html['id']
    try:
        mgr.service.permissions().create(
            fileId=html_id,
            body={'role': 'reader', 'type': 'anyone'}
        ).execute()
        print("✓ Permissão pública liberada para Roteiro HTML.")
    except Exception as e:
        print(f"[Aviso]: {e}")
    html_link = resp_html.get('webViewLink') or f"https://drive.google.com/file/d/{html_id}/view?usp=sharing"

    # 2. Upload PDF Master
    pdf_link = None
    if pdf_file and Path(pdf_file).exists():
        custom_pdf_name = "A_Dinastia_Gucci_Roteiro_Visual_Master_Forense.pdf"
        print(f"⬆️  Enviando PDF Master para o Drive: {custom_pdf_name}...")
        resp_pdf = mgr.upload_file(pdf_file, pdf_sub_id, custom_name=custom_pdf_name)
        pdf_id = resp_pdf['id']
        try:
            mgr.service.permissions().create(
                fileId=pdf_id,
                body={'role': 'reader', 'type': 'anyone'}
            ).execute()
            print("✓ Permissão pública liberada para PDF Master.")
        except Exception as e:
            print(f"[Aviso]: {e}")
        pdf_link = resp_pdf.get('webViewLink') or f"https://drive.google.com/file/d/{pdf_id}/view?usp=sharing"
        
    return html_link, pdf_link

def main():
    html_p = generate_html()
    pdf_p = compile_pdf(html_p)
    html_link, pdf_link = upload_to_drive(html_p, pdf_p)
    print("\n=======================================================")
    print(f"LINK OFICIAL DO ROTEIRO HTML (INTERATIVO): {html_link}")
    if pdf_link:
        print(f"LINK OFICIAL DO PDF MASTER FORENSE: {pdf_link}")
    print("=======================================================")

if __name__ == "__main__":
    main()
