"""
Gerador de HTML Completo para PDF & Showcase · Episódio 07: EA vs. Take-Two
Códice Corporativo
Gera o Showcase Interativo HTML e o PDF diagramado com todas as 28 imagens reais/procedimentais,
timestamps precisos, notas de movimento Ken Burns, sound design, HUDs e locução integral.
"""

import sys
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
EP_DIR = BASE_DIR / "producao" / "ep07"
HTML_OUT = BASE_DIR / "roteiro_visual_ep07_para_pdf.html"
PDF_OUT = BASE_DIR / "A_Recusa_de_2_Bilhoes_EA_vs_Take_Two_Roteiro_Visual.pdf"
SHOWCASE_HTML = BASE_DIR / "a-recusa-de-2-bilhoes-ea-vs-take-two.html"

EPISODE_DATA = {
    "title": "A Recusa de 2 Bilhões",
    "subtitle": "Como a Dona do GTA Humilhou a EA e Criou um Império de 30 Bilhões",
    "meta_badge": "DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA · EPISÓDIO 07",
    "hero_image": "thumbnail_ep07_youtube.jpg",
    "conclusion_image": "producao/ep07/imagens/c5_f.jpg",
    "stats": {
        "duration": "8m 45s",
        "acts": 5,
        "scenes": 12,
        "cuts": 25,
        "pacing": "8 a 15s"
    },
    "acts": [
        {
            "num": 1,
            "title": "O Cerco Predatório & A Oferta Hostil",
            "period": "PERÍODO HISTÓRICO: FEVEREIRO DE 2008",
            "time": "00:00 — 01:45",
            "cover": "producao/ep07/capas/capa_ato1.jpg",
            "desc": "A oferta pública hostil da Electronic Arts para comprar a Take-Two Interactive nas vésperas do lançamento mundial de GTA IV.",
            "scenes": [
                {
                    "num": "01",
                    "title": "A Carta Confidencial de Wall Street",
                    "time": "00:00 — 01:45",
                    "cuts": [
                        {
                            "id": "c1_a",
                            "img": "producao/ep07/imagens/c1_a.jpg",
                            "time": "00:00 — 00:25 (25s)",
                            "title": "A Ofensiva de Redwood City",
                            "tag": "INVESTIGAÇÃO CORPORATIVA",
                            "hud": "REDWOOD CITY, CALIFÓRNIA · FEVEREIRO DE 2008 | JOHN RICCITIELLO · CEO DA ELECTRONIC ARTS",
                            "motion": "Zoom In lento no palco da conferência sob iluminação corporativa fria",
                            "sfx": "Zumbido grave de mercado de capitais e som de flash de imprensa",
                            "narration": "Em fevereiro de 2008, os corredores de Wall Street foram sacudidos por uma das manobras mais agressivas da história do entretenimento. John Riccitiello, o recém-empossado líder da Electronic Arts, colocou sobre a mesa uma carta confidencial que mudaria os rumos da indústria para sempre."
                        },
                        {
                            "id": "c1_b",
                            "img": "producao/ep07/imagens/c1_b.jpg",
                            "time": "00:25 — 00:55 (30s)",
                            "title": "Duelo Arquetípico 50/50: Predador vs. Criador",
                            "tag": "CONFRONTO ARQUETÍPICO",
                            "hud": "ESQUERDA: JOHN RICCITIELLO (EA) | DIREITA: STRAUSS ZELNICK (TAKE-TWO)",
                            "motion": "Pan lateral sutil cruzando a linha de colisão luminosa no centro",
                            "sfx": "Faíscas elétricas de alta voltagem e pulso metálico tenso",
                            "narration": "A EA oferecia quase dois bilhões de dólares em dinheiro vivo para comprar integralmente a Take-Two Interactive. O plano parecia infalível: engolir a concorrente antes que ela colocasse nas lojas o produto mais aguardado da década."
                        },
                        {
                            "id": "c1_c",
                            "img": "producao/ep07/imagens/c1_c.jpg",
                            "time": "00:55 — 01:20 (25s)",
                            "title": "O Pregão da NYSE em Pânico",
                            "tag": "WALL STREET 2008",
                            "hud": "WALL STREET · VOLATILIDADE DE MERCADO | OFERTA: US$ 25,74 POR AÇÃO (+64% DE PRÊMIO)",
                            "motion": "Zoom Out revelando os monitores CRT e a fúria dos corretores de ações",
                            "sfx": "Vozes sobrepostas de corretores e som contínuo de teletipo",
                            "narration": "Com um prêmio de sessenta e quatro por cento sobre o valor de mercado, Riccitiello acreditava que os acionistas da Take-Two entrariam em pânico e forçariam a venda imediata. Ele só não contava com uma coisa: a mente fria do homem que estava no comando."
                        },
                        {
                            "id": "c1_d",
                            "img": "producao/ep07/imagens/c1_d.jpg",
                            "time": "01:20 — 01:45 (25s)",
                            "title": "A Determinação de Strauss Zelnick",
                            "tag": "LIDERANÇA DE FERRO",
                            "hud": "NOVA YORK · SEDE DA TAKE-TWO | STRAUSS ZELNICK · PRESIDENTE EXECUTIVO",
                            "motion": "Zoom In lento no olhar focado e postura implacável de Zelnick",
                            "sfx": "Batida seca orquestral de decisão",
                            "narration": "Strauss Zelnick não era um desenvolvedor de jogos; era um tubarão do setor financeiro e veterano de Hollywood. Ele olhou para a oferta bilionária da EA, leu as entrelinhas e respondeu com uma única palavra: não."
                        }
                    ]
                }
            ]
        },
        {
            "num": 2,
            "title": "A Máquina de Caos & A Cultura Rebelde",
            "period": "PERÍODO HISTÓRICO: 1998 – 2008",
            "time": "01:45 — 03:30",
            "cover": "producao/ep07/capas/capa_ato2.jpg",
            "desc": "A gênese da Rockstar Games com os irmãos Sam e Dan Houser e o contraste feroz contra o modelo burocrático da EA.",
            "scenes": [
                {
                    "num": "02",
                    "title": "Os Irmãos Houser e o Choque Cultural",
                    "time": "01:45 — 03:30",
                    "cuts": [
                        {
                            "id": "c2_a",
                            "img": "producao/ep07/imagens/c2_a.jpg",
                            "time": "01:45 — 02:10 (25s)",
                            "title": "Os Fundadores Rebeldes da Rockstar",
                            "tag": "GÊNIOS DO ENTRETENIMENTO",
                            "hud": "SOHO, LONDRES / NOVA YORK | SAM & DAN HOUSER · FUNDADORES DA ROCKSTAR GAMES",
                            "motion": "Zoom In dramático nos semblantes rebeldes de Sam e Dan Houser",
                            "sfx": "Som de sirene de polícia de Liberty City distante e riff de guitarra",
                            "narration": "Para entender o tamanho do blefe da EA, é preciso voltar ao coração da Take-Two: a Rockstar Games. Fundada pelos irmãos Sam e Dan Houser, a produtora não criava simples jogos; criava terremotos culturais que aterrorizavam políticos e quebravam todos os recordes de vendas."
                        },
                        {
                            "id": "c2_b",
                            "img": "producao/ep07/imagens/c2_b.jpg",
                            "time": "02:10 — 02:35 (25s)",
                            "title": "A Fábrica de Obras-Primas (Rockstar North)",
                            "tag": "AUTONOMIA CRIATIVA",
                            "hud": "EDIMBURGO, ESCÓCIA · ROCKSTAR NORTH | O BASTIÃO DO DESENVOLVIMENTO",
                            "motion": "Pan horizontal revelando a sede escocesa da Rockstar North",
                            "sfx": "Ruído de servidores e ventilação de renderizadores 3D",
                            "narration": "Grand Theft Auto III, Vice City e San Andreas haviam redefinido a indústria global do entretenimento. Mas a Rockstar Games funcionava sob um código de lealdade criativa feroz: os desenvolvedores odiavam a burocracia corporativa e trabalhavam sob autonomia quase militar."
                        },
                        {
                            "id": "c2_c",
                            "img": "producao/ep07/imagens/c2_c.jpg",
                            "time": "02:35 — 03:00 (25s)",
                            "title": "O Rolo Compressor da Electronic Arts",
                            "tag": "MODELO INDUSTRIAL",
                            "hud": "MODELO INDUSTRIAL CORPORATIVO · EA | PRODUÇÃO EM ESCALA VS. AUTONOMIA CRIATIVA",
                            "motion": "Zoom Out mostrando os prédios espelhados da EA em Redwood City",
                            "sfx": "Passos em carpete corporativo e som mecânico de carimbos",
                            "narration": "A Electronic Arts, por outro lado, era vista no setor como um rolo compressor corporativo. Comprar concorrentes, absorver suas equipes e padronizar processos era a especialidade da casa. E era exatamente isso que Sam Houser jamais permitiria."
                        },
                        {
                            "id": "c2_d",
                            "img": "producao/ep07/imagens/c2_d.jpg",
                            "time": "03:00 — 03:30 (30s)",
                            "title": "A Espera Por Grand Theft Auto IV",
                            "tag": "O PROJETO HISTÓRICO",
                            "hud": "LIBERTY CITY · ABRIL DE 2008 | O PROJETO MAIS AMBICIOSO DO ENTRETENIMENTO",
                            "motion": "Zoom In lento destacando a arte oficial e o olhar de Niko Bellic",
                            "sfx": "Grave pulsante urbano e sirenes noturnas",
                            "narration": "E em 2008, o estúdio estava prestes a entregar sua obra-prima: Grand Theft Auto IV. Três anos de trabalho brutal, cem milhões de dólares de orçamento e uma expectativa nunca antes vista no planeta. A EA sabia exatamente disso."
                        }
                    ]
                }
            ]
        },
        {
            "num": 3,
            "title": "A Guerra dos 180 Dias & O Blefe de Wall Street",
            "period": "PERÍODO HISTÓRICO: MARÇO – ABRIL DE 2008",
            "time": "03:30 — 05:30",
            "cover": "producao/ep07/capas/capa_ato3.jpg",
            "desc": "A investida hostil pública de US$ 26/ação e o lançamento bombástico de GTA IV arrecadando US$ 500 milhões em 7 dias.",
            "scenes": [
                {
                    "num": "03",
                    "title": "Ultimatos Públicos e o Recorde do Guinness",
                    "time": "03:30 — 05:30",
                    "cuts": [
                        {
                            "id": "c3_a",
                            "img": "producao/ep07/imagens/c3_a.jpg",
                            "time": "03:30 — 03:50 (20s)",
                            "title": "O Ultimato de John Riccitiello na CNBC",
                            "tag": "OFENSIVA PÚBLICA",
                            "hud": "CNBC TELEVISION · MARÇO DE 2008 | A INVESTIDA HOSTIL DIRETAMENTE AOS ACIONISTAS",
                            "motion": "Zoom In na expressão tensa de Riccitiello em rede nacional",
                            "sfx": "Alerta sonoro de breaking news financeira",
                            "narration": "Quando Strauss Zelnick rejeitou a investida privada, John Riccitiello partiu para a agressão aberta. A EA lançou uma OPA Hostil: contornou a diretoria e foi direto à imprensa e aos acionistas minoritários, oferecendo vinte e seis dólares por ação."
                        },
                        {
                            "id": "c3_b",
                            "img": "producao/ep07/imagens/c3_b.jpg",
                            "time": "03:50 — 04:15 (25s)",
                            "title": "Mesa Investigativa Forense de Imprensa",
                            "tag": "DOCUMENTAÇÃO FORENSE",
                            "hud": "DOCUMENTAÇÃO FORENSE DE IMPRENSA | THE WALL STREET JOURNAL & FINANCIAL TIMES",
                            "motion": "Pan cinematográfico sobre as manchetes do WSJ, FT e teletipo Bloomberg",
                            "sfx": "Som de folheio de jornal e batida de carimbo 'EVIDENCE'",
                            "narration": "As manchetes dos principais jornais de negócios estampavam o ultimato: a EA dava prazos curtos para a rendição. O objetivo era fechar o negócio antes do dia vinte e nove de abril de 2008 — data marcada para a estreia de GTA IV nas lojas."
                        },
                        {
                            "id": "c3_c",
                            "img": "producao/ep07/imagens/c3_c.jpg",
                            "time": "04:15 — 04:40 (25s)",
                            "title": "A Declaração Histórica de Zelnick",
                            "tag": "RESPOSTA ESTRATÉGICA",
                            "hud": "WALL STREET INVESTOR CALL | A RESPOSTA OFICIAL DA DIRETORIA DA TAKE-TWO",
                            "motion": "Zoom In sutil no semblante determinado de Zelnick",
                            "sfx": "Tom solene de conferência telefônica",
                            "narration": "A resposta de Zelnick entrou para os anais da estratégia empresarial. Ele foi a público e declarou: a oferta da EA não é apenas insuficiente; ela é deliberadamente oportunista. Eles querem roubar o valor de GTA IV do bolso dos nossos acionistas."
                        },
                        {
                            "id": "c3_d",
                            "img": "producao/ep07/imagens/c3_d.jpg",
                            "time": "04:40 — 05:05 (25s)",
                            "title": "Filas Quilométricas: 29 de Abril de 2008",
                            "tag": "RECORDE POPULAR",
                            "hud": "29 DE ABRIL DE 2008 · LANÇAMENTO MUNDIAL | GRAND THEFT AUTO IV QUEBRA RECORDES",
                            "motion": "Pan lateral pelas multidões dobrando quarteirões nas lojas GameStop",
                            "sfx": "Ruído de multidão comemorando e contagem regressiva",
                            "narration": "No dia vinte e nove de abril, o mundo parou. Em apenas vinte e quatro horas, GTA IV arrecadou trezentos e dez milhões de dólares. Em sete dias, meio bilhão de dólares entraram nos cofres da Take-Two, quebrando o recorde mundial do Guinness Book como o maior lançamento da história da cultura pop."
                        },
                        {
                            "id": "c3_e",
                            "img": "producao/ep07/imagens/c3_e.jpg",
                            "time": "05:05 — 05:30 (25s)",
                            "title": "O Colapso da Tese da Electronic Arts",
                            "tag": "BALANÇO FINANCEIRO",
                            "hud": "BALANÇO FINANCEIRO DO PRIMEIRO TRIMESTRE | 6 MILHÕES DE CÓPIAS EM UMA SEMANA",
                            "motion": "Zoom Out revelando os números monumentais de vendas e o Guinness Record",
                            "sfx": "Acorde orquestral estrondoso de vitória",
                            "narration": "A matemática havia mudado brutalmente. Com o caixa explodindo e o sucesso estrondoso de crítica e público, nenhum acionista da Take-Two tinha qualquer motivo para entregar a companhia pelo preço de banana que a EA insistia em pagar."
                        }
                    ]
                }
            ]
        },
        {
            "num": 4,
            "title": "A Retirada Humilhante & A Investigação Antitruste",
            "period": "PERÍODO HISTÓRICO: MAIO – SETEMBRO DE 2008",
            "time": "05:30 — 07:15",
            "cover": "producao/ep07/capas/capa_ato4.jpg",
            "desc": "A ameaça de demissão de Sam Houser, a investigação da FTC e o recuo total de John Riccitiello.",
            "scenes": [
                {
                    "num": "04",
                    "title": "A Derrota Pública de Redwood City",
                    "time": "05:30 — 07:15",
                    "cuts": [
                        {
                            "id": "c4_a",
                            "img": "producao/ep07/imagens/c4_a.jpg",
                            "time": "05:30 — 05:55 (25s)",
                            "title": "A Investigação Antitruste da FTC",
                            "tag": "INTERVENÇÃO FEDERAL",
                            "hud": "WASHINGTON, D.C. · INVESTIGAÇÃO ANTITRUSTE | AÇÃO DA FTC SOBRE MONOPÓLIO NOS GAMES",
                            "motion": "Tilt-Up imponente na fachada monumental da Federal Trade Commission",
                            "sfx": "Batida seca de martelo judicial",
                            "narration": "Para piorar o pesadelo da EA, Strauss Zelnick acionou as autoridades federais. A Comissão Federal de Comércio abriu uma investigação antitruste: se a dona de Madden e FIFA comprasse a dona de GTA, criaria um monopólio predatório sobre o mercado ocidental."
                        },
                        {
                            "id": "c4_b",
                            "img": "producao/ep07/imagens/c4_b.jpg",
                            "time": "05:55 — 06:20 (25s)",
                            "title": "O Blefe Reverso dos Irmãos Houser",
                            "tag": "AMEAÇA DE RUPTURA",
                            "hud": "AMEAÇA DE RUPTURA INTERNA · ROCKSTAR GAMES | 'SEM A EQUIPE, A EA COMPRA APENAS UM LOGO'",
                            "motion": "Zoom In tenso no olhar decidido dos irmãos Houser",
                            "sfx": "Drone tenso subgrave com ruído de batimentos cardíacos",
                            "narration": "O golpe de misericórdia veio dos bastidores. Sam Houser deixou claro para o conselho: se a Electronic Arts assumisse o controle, ele e os principais diretores criativos deixariam a Take-Two no dia seguinte. A EA estaria comprando um casulo vazio."
                        },
                        {
                            "id": "c4_c",
                            "img": "producao/ep07/imagens/c4_c.jpg",
                            "time": "06:20 — 06:45 (25s)",
                            "title": "A Capitulação de Riccitiello",
                            "tag": "RECUO TOTAL",
                            "hud": "SETEMBRO DE 2008 · COMUNICADO OFICIAL | A CAPITULAÇÃO DEFINITIVA DA ELECTRONIC ARTS",
                            "motion": "Zoom In lento no semblante derrotado de Riccitiello",
                            "sfx": "Sussurros de jornalistas e estática de microfones",
                            "narration": "Em setembro de 2008, exatamente sete meses após o início da ofensiva, a Electronic Arts recolheu suas bandeiras. John Riccitiello anunciou o cancelamento definitivo de todas as ofertas. A gigante do setor havia sido derrotada publicamente."
                        },
                        {
                            "id": "c4_d",
                            "img": "producao/ep07/imagens/c4_d.jpg",
                            "time": "06:45 — 07:15 (30s)",
                            "title": "Split-Screen: Independência vs. Queda",
                            "tag": "DESFECHO DA BATALHA",
                            "hud": "ESQUERDA: AUTONOMIA PRESERVADA | DIREITA: QUEDA NAS AÇÕES DA EA (-40%)",
                            "motion": "Pan suave celebrando a vitória estratégica de Zelnick",
                            "sfx": "Acorde triunfal com resíduo de tensão",
                            "narration": "Zelnick não apenas salvou a independência da Take-Two, como preservou a integridade da Rockstar Games. O homem que Wall Street achava que se renderia ao primeiro bilhão acabava de dar uma aula magistral de liderança e sangue frio."
                        }
                    ]
                }
            ]
        },
        {
            "num": 5,
            "title": "O Império de 30 Bilhões & O Veredito Histórico",
            "period": "PERÍODO HISTÓRICO: 2013 – PRESENTE",
            "time": "07:15 — 08:45",
            "cover": "producao/ep07/capas/capa_ato5.jpg",
            "desc": "O lançamento de GTA V, a avaliação de US$ 30 bilhões, o filme The Gamechangers da BBC e o encerramento do caso.",
            "scenes": [
                {
                    "num": "05",
                    "title": "A Vitória do Tempo e a Chamada Final",
                    "time": "07:15 — 08:45",
                    "cuts": [
                        {
                            "id": "c5_a",
                            "img": "producao/ep07/imagens/c5_a.jpg",
                            "time": "07:15 — 07:35 (20s)",
                            "title": "GTA V: US$ 1 Bilhão em 72 Horas",
                            "tag": "O MAIOR PRODUTO DA HISTÓRIA",
                            "hud": "SETEMBRO DE 2013 · GRAND THEFT AUTO V | O MAIOR PRODUTO COMERCIAL DA HISTÓRIA HUMANA",
                            "motion": "Zoom In triunfal na arte monumental de Michael, Franklin e Trevor",
                            "sfx": "Som de helicóptero sobrevoando Los Santos e batida hipnotizante",
                            "narration": "O tempo se encarregou de provar o tamanho da visão de Strauss Zelnick. Cinco anos após a recusa, a Take-Two lançou Grand Theft Auto V. O jogo bateu um bilhão de dólares em apenas três dias e se tornou o produto de entretenimento mais lucrativo de toda a história da humanidade."
                        },
                        {
                            "id": "c5_b",
                            "img": "producao/ep07/imagens/c5_b.jpg",
                            "time": "07:35 — 07:55 (20s)",
                            "title": "A Take-Two Avaliada em US$ 30 Bilhões",
                            "tag": "EVOLUÇÃO PATRIMONIAL",
                            "hud": "VALOR DE MERCADO ATUAL | TAKE-TWO: US$ 30+ BILHÕES (A RECUSA DE US$ 2B VALEU A PENA)",
                            "motion": "Zoom Out revelando o gráfico de crescimento patrimonial de 1400%",
                            "sfx": "Sintetizador dourado épico de prosperidade",
                            "narration": "Se tivesse aceitado a oferta da EA em 2008, os acionistas teriam dividido dois bilhões de dólares. Hoje, a Take-Two vale mais de trinta bilhões, mantém franquias lendárias como Red Dead Redemption e NBA 2K, e prepara o lançamento que irá sacudir o planeta mais uma vez: Grand Theft Auto VI."
                        },
                        {
                            "id": "c5_c",
                            "img": "producao/ep07/imagens/c5_c.jpg",
                            "time": "07:55 — 08:10 (15s)",
                            "title": "O Destino dos Líderes",
                            "tag": "VEREDITO DO MERCADO",
                            "hud": "O DESTINO DOS LÍDERES | O PREÇO DA SOBERBA CORPORATIVA EM WALL STREET",
                            "motion": "Pan vertical comparando o ocaso de Riccitiello e o auge de Zelnick",
                            "sfx": "Drone sombrio revelando o custo do erro",
                            "narration": "Já a Electronic Arts passou os anos seguintes enfrentando crises de imagem, reformulações executivas e a demissão do próprio Riccitiello. No jogo implacável dos negócios, a arrogância sempre cobra juros altíssimos."
                        },
                        {
                            "id": "c5_d",
                            "img": "producao/ep07/imagens/c5_d.jpg",
                            "time": "08:10 — 08:25 (15s)",
                            "title": "The Gamechangers (2015 · BBC)",
                            "tag": "REFERÊNCIA CINEMATOGRÁFICA",
                            "hud": "FILME / DOCUDRAMA: THE GAMECHANGERS (2015 · BBC) | REFERÊNCIA CINEMATOGRÁFICA",
                            "motion": "Zoom In sutil no pôster oficial estrelado por Daniel Radcliffe com folga para HUD",
                            "sfx": "Acorde cinematográfico clássico de trilha sonora de filme",
                            "narration": "Para quem deseja mergulhar na mente rebelde por trás dessa revolução, o docudrama britânico 'The Gamechangers', estrelado por Daniel Radcliffe, retrata com precisão a obsessão criativa e os conflitos que forjaram a identidade inegociável da Rockstar Games."
                        },
                        {
                            "id": "c5_e",
                            "img": "producao/ep07/imagens/c5_e.jpg",
                            "time": "08:25 — 08:40 (15s)",
                            "title": "Fechamento do Caso: Take-Two vs. EA",
                            "tag": "DOSSIÊ ENCERRADO",
                            "hud": "DOSSIÊ CONCLUÍDO · CÓDICE CORPORATIVO | O PODER DA RECUSA ESTRATÉGICA",
                            "motion": "Zoom Out solene revelando o dossiê lacrado sobre a mesa de mogno",
                            "sfx": "Batida de carimbo vermelho com eco seco",
                            "narration": "Se este dossiê revelou a você os bastidores de poder que poucos conheciam, deixe o seu like agora mesmo. Comente aqui embaixo o que você achou da recusa corajosa da Take-Two: você teria vendido por dois bilhões ou teria resistido como eles fizeram? E não se esqueça de se inscrever no Códice Corporativo, ativando as notificações para não perder nenhuma das nossas investigações semanais."
                        },
                        {
                            "id": "c5_f",
                            "img": "producao/ep07/imagens/c5_f.jpg",
                            "time": "08:40 — 08:45 (5s)",
                            "title": "Card Final de Engajamento & Próximo Episódio",
                            "tag": "CHAMADA FINAL & TEASER",
                            "hud": "CÓDICE CORPORATIVO · INVESTIGAÇÕES DO PODER | PRÓXIMO EPISÓDIO NO RADAR",
                            "motion": "Estático com pulso dourado suave no centro",
                            "sfx": "Acorde de encerramento e eco distante de sintetizador",
                            "narration": "Até o próximo dossiê."
                        }
                    ]
                }
            ]
        }
    ]
}

def generate_html_document():
    acts_html = ""
    for act in EPISODE_DATA["acts"]:
        act_scenes_html = ""
        for scene in act["scenes"]:
            cuts_html = ""
            for cut in scene["cuts"]:
                cuts_html += f"""
                <div class="cut-card">
                    <div class="cut-image-container">
                        <img src="{cut['img']}" alt="{cut['title']}" class="cut-img">
                        <span class="cut-badge">{cut['tag']}</span>
                        <span class="cut-time-badge">{cut['time']}</span>
                    </div>
                    <div class="cut-content">
                        <div class="cut-header">
                            <span class="cut-id">{cut['id'].upper()}</span>
                            <h4 class="cut-title">{cut['title']}</h4>
                        </div>
                        <div class="cut-hud">
                            <span class="hud-label">HUD / LOWER THIRD:</span>
                            <code>{cut['hud']}</code>
                        </div>
                        <div class="cut-specs">
                            <div class="spec-item">
                                <span class="spec-label">🎥 MOVIMENTO:</span> {cut['motion']}
                            </div>
                            <div class="spec-item">
                                <span class="spec-label">🎧 SOUND DESIGN:</span> {cut['sfx']}
                            </div>
                        </div>
                        <div class="cut-narration">
                            <span class="narration-label">🎙️ LOCUÇÃO NEURAL (pt-BR-AntonioNeural):</span>
                            <p class="narration-text">"{cut['narration']}"</p>
                        </div>
                    </div>
                </div>
                """
            
            act_scenes_html += f"""
            <div class="scene-block">
                <div class="scene-header">
                    <span class="scene-number">CENA {scene['num']}</span>
                    <h3 class="scene-title">{scene['title']}</h3>
                    <span class="scene-time">⏱️ {scene['time']}</span>
                </div>
                <div class="cuts-grid">
                    {cuts_html}
                </div>
            </div>
            """

        acts_html += f"""
        <div class="act-section" id="ato{act['num']}">
            <div class="act-banner">
                <div class="act-cover-wrapper">
                    <img src="{act['cover']}" alt="Capa Ato {act['num']}" class="act-cover-img">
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
            <div class="act-scenes-wrapper">
                {act_scenes_html}
            </div>
        </div>
        """

    html_content = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Dossiê Visual · A Recusa de 2 Bilhões (EA vs Take-Two) · Códice Corporativo</title>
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
                content: "Códice Corporativo · Episódio 07 · A Recusa de 2 Bilhões (EA vs Take-Two)";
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
            background: linear-gradient(135deg, #1a150a 0%, #0d1117 60%, #1a0a0f 100%);
            border: 2px solid #ffea00;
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
            border-bottom: 1px solid rgba(255, 234, 0, 0.3);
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
        
        .hero-img {{
            width: 380px;
            border-radius: 8px;
            border: 2px solid #ffea00;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.7);
        }}
        
        .hero-text h1 {{
            font-family: 'Georgia', serif;
            font-size: 26pt;
            color: #ffffff;
            margin: 0 0 6px 0;
            line-height: 1.15;
        }}
        
        .hero-subtitle {{
            font-size: 13pt;
            color: #94a3b8;
            margin: 0 0 14px 0;
            font-weight: 400;
        }}
        
        .stats-bar {{
            display: flex;
            gap: 12px;
            flex-wrap: wrap;
            background: rgba(0, 0, 0, 0.5);
            padding: 8px 14px;
            border-radius: 6px;
            border: 1px solid #334155;
            font-size: 9pt;
        }}
        
        .stat-item strong {{
            color: #ffea00;
        }}
        
        /* ACTS */
        .act-section {{
            margin-bottom: 28px;
            page-break-before: always;
        }}
        
        .act-banner {{
            display: flex;
            gap: 18px;
            background: linear-gradient(90deg, #161c28 0%, #0d1117 100%);
            border-left: 6px solid #ffea00;
            border-radius: 8px;
            padding: 14px;
            margin-bottom: 16px;
            align-items: center;
            page-break-after: avoid;
        }}
        
        .act-cover-wrapper {{
            width: 220px;
            flex-shrink: 0;
        }}
        
        .act-cover-img {{
            width: 100%;
            border-radius: 6px;
            border: 1px solid #ffea00;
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
            background: #ffea00;
            color: #07090e;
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
            font-size: 16pt;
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
            background: #ffea00;
            color: #07090e;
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
            border-left: 2px solid #ffea00;
            padding: 4px 8px;
            border-radius: 0 4px 4px 0;
            font-size: 8pt;
        }}
        
        .hud-label {{
            color: #ffea00;
            font-weight: 700;
            margin-right: 4px;
        }}
        
        .cut-hud code {{
            color: #e2e8f0;
            font-family: 'Consolas', monospace;
        }}
        
        .cut-specs {{
            display: flex;
            flex-direction: column;
            gap: 3px;
            background: #090d16;
            padding: 6px 8px;
            border-radius: 4px;
            font-size: 8pt;
            color: #94a3b8;
        }}
        
        .spec-label {{
            color: #cbd5e1;
            font-weight: 700;
        }}
        
        .cut-narration {{
            background: rgba(255, 234, 0, 0.05);
            border: 1px solid rgba(255, 234, 0, 0.2);
            border-radius: 4px;
            padding: 8px 10px;
            margin-top: 2px;
        }}
        
        .narration-label {{
            display: block;
            font-size: 7.5pt;
            font-weight: 800;
            color: #ffea00;
            margin-bottom: 3px;
            letter-spacing: 0.5px;
        }}
        
        .narration-text {{
            margin: 0;
            font-size: 9.5pt;
            color: #f8fafc;
            line-height: 1.4;
            font-style: italic;
        }}
    </style>
</head>
<body>

    <!-- HERO HEADER -->
    <div class="doc-header">
        <div class="header-top">
            <span class="channel-brand">🏛️ CÓDICE CORPORATIVO</span>
            <span class="confidential-stamp">ARQUIVO CONFIDENCIAL DESCLASSIFICADO</span>
        </div>
        <div class="hero-layout">
            <img src="{EPISODE_DATA['hero_image']}" alt="Capa Oficial" class="hero-img">
            <div class="hero-text">
                <h1>{EPISODE_DATA['title']}</h1>
                <p class="hero-subtitle">{EPISODE_DATA['subtitle']}</p>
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
        print(f"🎉 PDF Visual Completo compilado com sucesso: {PDF_OUT.name} ({size_mb:.2f} MB)")
        return PDF_OUT
    return None

def main():
    html_p = generate_html_document()
    compile_pdf(html_p)

if __name__ == "__main__":
    main()
