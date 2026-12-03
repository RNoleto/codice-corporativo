"""
Atualização do Roteiro Técnico em Markdown · Episódio 08: Sony vs. Nintendo
Códice Corporativo
Reflete os 35 cortes com pacing de 8 a 10s máximo, os efeitos Typewriter Kinetic
nas falas e as indicações dos clipes de vídeo B-roll sem som.
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
ROTEIRO_PATH = BASE_DIR / "roteiros" / "roteiro-sony-vs-nintendo-playstation.md"

md_content = """# 🏛️ Códice Corporativo · Dossiê Investigativo Nº 08
# A TRAIÇÃO DE 1991: Como a Humilhação Pública da Nintendo Criou o PlayStation

**Canal:** Códice Corporativo (`@codicecorporativo`)  
**Formato:** Documentário Investigativo Cinematográfico (1080p, 24 fps)  
**Voz Principal:** Edge-TTS `pt-BR-AntonioNeural` (Tom investigativo, solene e implacável)  
**Mixagem Sonora:** Voz (1.0) | Trilha Drone Dinâmica 5 Estágios (0.16 - 0.18) | SFX Táticos Epidemic Sound (0.22 - 0.38)  
**Pacing Visual:** ⏱️ **8 a 10 segundos MÁXIMO por imagem/corte** (35 cortes visuais distintos sem repetição)  
**Efeito Especial de Citação:** ⌨️ **Typewriter Kinetic Typography** (quando uma fala for citada, o texto surge na tela como digitado em tempo real sobre a imagem do orador)  
**Inserção de B-Rolls:** 🎮 Clipes de vídeo de gameplay clássico da Nintendo e da Sony em 1080p 24fps com áudio 100% mudo  
**Identidade Cromática:** Azul Royal PlayStation (`#003791`), Vermelho Nintendo (`#E60012`), Dourado Hi-Vis (`#FFEA00`), Preto Tech (`#0B0F14`)  

---

## 📑 ESTRUTURA GERAL DOS ATOS (35 CORTES VISUAIS)

* **ATO I · O PACTO SECRETO & A ILUSÃO DO CD (00:00 — 00:54)**
  * *6 cortes (8.5 a 9.0s): O engenheiro Ken Kutaragi, o chip SPC700 do Super Nintendo, B-roll Super Mario World, Split-Screen Ohga vs Yamauchi e o protótipo Play Station.*
* **ATO II · A HUMILHAÇÃO PÚBLICA DE CHICAGO (00:54 — 02:04)**
  * *8 cortes (8.5 a 9.0s): A cláusula fatal de 1988, Howard Lincoln e Arakawa, a conexão holandesa com a Philips, anúncio triunfal da Sony na CES (09h), a coletiva traidora da Nintendo com citação digitada na tela, manchete de choque e a perda de honra (*mentsu*).*
* **ATO III · A SALA DE GUERRA EM TÓQUIO (02:04 — 03:07)**
  * *7 cortes (8.5 a 9.0s): A sede de Shinagawa, reunião do conselho senil, Kutaragi desafia os diretores com fala digitada (*"Vocês vão engolir o que a Nintendo fez?"*), ordem de guerra de Norio Ohga (*"Faça, Kutaragi. Derrote-os."*), B-roll da demo 3D do T-Rex (1994) e fundação da Sony Computer Entertainment.*
* **ATO IV · A GUERRA DOS CARTUCHOS VS. O PODER DO CD (03:07 — 04:10)**
  * *7 cortes (8.5 a 9.5s): A soberba de Yamauchi defendendo cartuchos com fala digitada, Split-Screen abismo de custos (Cartucho US$ 30 vs CD US$ 1,50), Hironobu Sakaguchi, B-roll cinematográfico de Final Fantasy VII em Midgar, Sega Saturn US$ 399 e B-roll real de Steve Race na E3 1995 com o golpe de "$ 299".*
* **ATO V · O IMPÉRIO DE 100 MILHÕES & A LIÇÃO DO CÓDICE (04:10 — 05:25)**
  * *8 cortes (8.5 a 13.0s): As filas em Akihabara em 3 de dezembro de 1994, B-roll Ridge Racer 3D no PS1, gráfico analítico do massacre (102M vs 32M), Kutaragi como líder na Time, renúncia de Yamauchi em 2002, Pasta Confidencial do Códice, veredito digitado na tela e Tela Final com cards recomendando outros vídeos no ar (Lamborghini vs Ferrari e o Hack do GTA 6).*

---

## 🎬 ROTEIRO TÉCNICO CENA A CENA

### 🏛️ ATO I · O PACTO SECRETO & A ILUSÃO DO CD (1988–1990)

#### Capa de Abertura do Ato I: `capa_ato1.jpg`
* **Visual:** Placa de circuito e microchips do SNES com cantoneiras douradas, logotipo oficial do Códice Corporativo centralizado no topo (`y = 65..165`), cabeçalho superior (`DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA`), badge central `ATO I · TRANSIÇÃO CAPITULAR` e título serifado *"O PACTO SECRETO: A ALIANÇA IMPROVÁVEL"*.
* **Áudio SFX:** `sfx_boom_washy_attack.mp3` + batimento harmônico em 65.4Hz.

#### Corte `c1_a` (9.0s) · Ken Kutaragi no Laboratório
* **Imagem:** `producao/ep08/imagens/c1_a.jpg` (Documentary Ambient Canvas · Face-First)
* **HUD / Lower Third:** `TÓQUIO, JAPÃO · 1988 | KEN KUTARAGI · ENGENHEIRO DE PESQUISA DA SONY`
* **Movimento:** Ken Burns Zoom In sutil (1.00 -> 1.05)
* **SFX:** `sfx_whoosh_medium_transition.mp3` (0.45s) + `sfx_boom_low_hit_sub.mp3` (0.75s)
* **Locução:**
  > No final dos anos oitenta, a Sony era o império indiscutível da eletrônica mundial, mas considerava os videogames um mero brinquedo infantil. Nos laboratórios secretos de Tóquio, no entanto, um jovem engenheiro chamado Ken Kutaragi enxergou o futuro muito antes de seus próprios chefes.

#### Corte `c1_b` (8.5s) · O Microchip de Áudio Sony SPC700
* **Imagem:** `producao/ep08/imagens/c1_b.jpg` (Macro Fotografia)
* **HUD / Lower Third:** `HARDWARE DE ÁUDIO · SONY SPC700 | O CHIP REVOLUCIONÁRIO DO SUPER FAMICOM`
* **Movimento:** Pan diagonal destacando conectores e a inscrição SONY no silício
* **SFX:** `sfx_boom_low_hit_sub.mp3` (1.20s)
* **Locução:**
  > Em segredo absoluto, Kutaragi projetou o processador de som que tornaria o Super Nintendo lendário. Quando a diretoria da Sony descobriu a consultoria para um concorrente, ele quase foi demitido sumariamente por insubordinação.

#### Corte `c1_c` (9.0s) · Super Nintendo & Super Mario World
* **Imagem / Vídeo:** `producao/ep08/imagens/c1_c.jpg` (B-roll Gameplay 16-bits sem som)
* **HUD / Lower Third:** `SUPER NINTENDO · 1990 | O FENÔMENO GLOBAL DOS 16-BITS DE QUIOTO`
* **Movimento:** Vídeo nostálgico fluindo com Documentary Canvas
* **SFX:** `sfx_whoosh_medium_transition.mp3` (0.30s)
* **Locução:**
  > O Super Nintendo conquistou o planeta com uma fidelidade acústica jamais ouvida. E por trás daquela melodia orquestrada nos lares de milhões de crianças, estava a tecnologia patenteada da Sony que Quioto precisava para vencer a Sega.

#### Corte `c1_d` (9.0s) · Split-Screen 50/50: Ohga vs. Yamauchi
* **Imagem:** `producao/ep08/imagens/c1_d.jpg` (Split-Screen Oficial 50%/50%)
* **HUD / Lower Third:** `ESQUERDA: NORIO OHGA (CEO SONY) | DIREITA: HIROSHI YAMAUCHI (PRESIDENTE NINTENDO)`
* **Movimento:** Drift horizontal sutil com linha de choque carmim e ouro
* **SFX:** `sfx_heartbeat_muffled_tension.mp3` (1.50s)
* **Locução:**
  > Foi o presidente da Sony, Norio Ohga, quem interveio pessoalmente. Ohga reconheceu a genialidade de Kutaragi e autorizou um acordo histórico com Hiroshi Yamauchi, o temido imperador de Quioto: a Sony forneceria o som, e em troca, desenvolveria o futuro leitor de CD do console.

#### Corte `c1_e` (8.5s) · O Protótipo Híbrido: Nintendo Play Station
* **Imagem:** `producao/ep08/imagens/c1_e.jpg` (Acervo Histórico Original)
* **HUD / Lower Third:** `PROTÓTIPO HISTÓRICO · 1989 | PROJETO "PLAY STATION" (DUAL DRIVE CD-ROM)`
* **Movimento:** Zoom Out revelando a carcaça física cinza
* **SFX:** `sfx_camera_shutter_click.mp3` (1.00s)
* **Locução:**
  > Nascia o projeto "Play Station". A máquina uniria o poder dos cartuchos da Nintendo à imensa capacidade de armazenamento dos discos ópticos da Sony. Mas nos contratos jurídicos assinados à meia-noite, escondia-se uma armadilha fatal.

#### Corte `c1_f` (8.5s) · Close Frontal: Sony & Nintendo no Mesmo Plástico
* **Imagem:** `producao/ep08/imagens/c1_f.jpg` (Macro Detalhe Forense)
* **HUD / Lower Third:** `DETALHE FORENSE · 1989 | A MARCA SONY GRAVADA SOBRE O DESIGN NINTENDO`
* **Movimento:** Pan lateral revelando as marcas Sony e Nintendo gravadas lado a lado
* **SFX:** `sfx_boom_low_hit_sub.mp3` (1.50s)
* **Locução:**
  > Para o mundo, era a fusão perfeita de dois titãs. Para Hiroshi Yamauchi, no entanto, aquele logotipo da Sony em relevo na sua carcaça logo se tornaria a maior ameaça à soberania de Quioto.

---

### 🏛️ ATO II · A HUMILHAÇÃO PÚBLICA DE CHICAGO (Junho 1991)

#### Capa de Abertura do Ato II: `capa_ato2.jpg`
* **Visual:** O centro de convenções McCormick Place em Chicago, cantoneiras douradas e badge `ATO II · TRANSIÇÃO CAPITULAR`.
* **Áudio SFX:** `sfx_boom_washy_attack.mp3` + murmúrios de imprensa.

#### Corte `c2_a` (8.5s) · O Contrato de 1988 & A Cláusula Fatal
* **Imagem:** `producao/ep08/imagens/c2_a.jpg` (Documento Forense com Marca-Texto)
* **HUD / Lower Third:** `ANÁLISE JURÍDICA · QUIOTO | A CLÁUSULA FATAL: DIREITOS MUNDIAIS DO SUPER DISC`
* **Movimento:** Traço animado de marca-texto amarelo sobre a cláusula 8.2 de licenciamento
* **SFX:** `sfx_paper_slide_handle_movement.mp3` (0.40s) + `sfx_marker_highlighter_drag.mp3` (1.80s)
* **Locução:**
  > Meses antes do lançamento, a diretoria jurídica da Nintendo percebeu o erro que havia cometido. Uma cláusula redigida por Kutaragi garantia à Sony o controle exclusivo sobre o licenciamento e a fabricação de qualquer software em disco.

#### Corte `c2_b` (8.5s) · Howard Lincoln & Minoru Arakawa
* **Imagem:** `producao/ep08/imagens/c2_b.jpg` (Documentary Ambient Canvas · Face-First)
* **HUD / Lower Third:** `REDMOND, WASHINGTON · MAIO DE 1991 | HOWARD LINCOLN (CHAIRMAN NINTENDO OF AMERICA)`
* **Movimento:** Zoom In solene no estrategista jurídico de Hiroshi Yamauchi
* **SFX:** `sfx_typewriter_vintage_typing.mp3` (1.20s)
* **Locução:**
  > Para Yamauchi, isso significava ceder o trono do seu império. Em vez de renegociar abertamente, ele ordenou uma emboscada internacional. Seus generais nos Estados Unidos, Howard Lincoln e Minoru Arakawa, foram convocados para uma missão confidencial.

#### Corte `c2_c` (8.5s) · A Conexão Holandesa: Sede da Philips
* **Imagem:** `producao/ep08/imagens/c2_c.jpg` (Console Philips CD-i)
* **HUD / Lower Third:** `EINDHOVEN, HOLANDA · 1991 | O PACTO SECRETO COM A MAIOR RIVAL DA SONY`
* **Movimento:** Pan vertical revelando o sistema Philips CD-i
* **SFX:** `sfx_heartbeat_muffled_tension.mp3` (1.00s)
* **Locução:**
  > Lincoln e Arakawa voaram em segredo absoluto para a Europa. Em reuniões fechadas em Eindhoven, selaram uma nova aliança pelas costas dos parceiros de Tóquio com a maior concorrente mundial da Sony: a holandesa Philips.

#### Corte `c2_d` (9.0s) · CES de Chicago · 2 de Junho de 1991 (09:00)
* **Imagem:** `producao/ep08/imagens/c2_d.jpg` (Estande da Feira)
* **HUD / Lower Third:** `CES CHICAGO · 2 DE JUNHO DE 1991 (09:00) | SONY APRESENTA O PLAY STATION AO MUNDO`
* **Movimento:** Pan cinematográfico capturando o estande triunfal da Sony
* **SFX:** `sfx_camera_shutter_click.mp3` (1.00s e 2.50s)
* **Locução:**
  > Na manhã de dois de junho de 1991, na Consumer Electronics Show de Chicago, a Sony subiu ao palco. Confiantes e sorridentes, os executivos de Tóquio anunciaram ao mundo o nascimento do Play Station, celebrando uma união eterna com a Nintendo.

#### Corte `c2_e` (8.5s) · A Calmaria Antes da Execução
* **Imagem:** `producao/ep08/imagens/c2_e.jpg` (Console sob Flashes)
* **HUD / Lower Third:** `MCCORMICK PLACE · CHICAGO | O PROTÓTIPO EXIBIDO SOB FLASHES DA IMPRENSA`
* **Movimento:** Zoom In lento no console Play Station cercado de repórteres
* **SFX:** `sfx_heartbeat_muffled_tension.mp3` (1.20s)
* **Locução:**
  > A imprensa mundial colocou a Sony na manchete dos cadernos de tecnologia. Mal sabiam eles que, a poucos metros daquele estande, a liderança da Nintendo preparava a guilhotina corporativa.

#### Corte `c2_f` (9.0s) · A Coletiva Traidora: Howard Lincoln
* **Imagem:** `producao/ep08/imagens/c2_f.jpg` (Typewriter Kinetic Typography)
* **HUD / Lower Third:** `3 DE JUNHO DE 1991 (09:00) | A COLETIVA TRAIDORA: NINTENDO ROMPE COM A SONY`
* **Movimento:** ⌨️ **Texto digitado na tela:** *"A Nintendo escolheu a Philips como parceira para desenvolver a tecnologia de CD."*
* **SFX:** `sfx_typewriter_vintage_typing.mp3` (0.0s - 3.5s) + `sfx_boom_low_hit_sub.mp3` (4.0s)
* **Locução:**
  > Vinte e quatro horas depois, no mesmo salão, Howard Lincoln subiu ao palco. E sem avisar a Sony, anunciou: 'A Nintendo escolheu a Philips como parceira para desenvolver a tecnologia de CD'. O contrato com a Sony estava rasgado em público.

#### Corte `c2_g` (8.5s) · Manchete de Choque: Chicago Tribune
* **Imagem:** `producao/ep08/imagens/c2_g.jpg` (Jornal de Época)
* **HUD / Lower Third:** `IMPRENSA MUNDIAL · 4 DE JUNHO DE 1991 | NINTENDO CHOCA A INDÚSTRIA NA CES`
* **Movimento:** Zoom In dramático na manchete de primeira página
* **SFX:** `sfx_paper_slide_handle_movement.mp3` (0.30s) + `sfx_boom_low_hit_sub.mp3` (2.00s)
* **Locução:**
  > Foi o maior tapa corporativo da história da tecnologia. Os jornais de Wall Street e Tóquio estamparam o choque. A Nintendo havia humilhado abertamente o maior conglomerado eletrônico do planeta diante de toda a imprensa mundial.

#### Corte `c2_h` (8.5s) · A Perda de Honra (Mentsu)
* **Imagem:** `producao/ep08/imagens/c2_h.jpg` (Executivos no Saguão)
* **HUD / Lower Third:** `SAGUÃO DA CES · CHICAGO | O SILÊNCIO ATÔNITO DOS EXECUTIVOS DA SONY`
* **Movimento:** Zoom Out melancólico capturando o isolamento dos executivos no salão
* **SFX:** `sfx_heartbeat_muffled_tension.mp3` (1.00s)
* **Locução:**
  > No código de honra japonês, quebrar um acordo em solo estrangeiro não foi apenas um litígio comercial. Foi uma perda pública de honra, um insulto deliberado que a liderança da Sony jamais esqueceria.

---

### 🏛️ ATO III · A SALA DE GUERRA EM TÓQUIO (1992–1993)

#### Capa de Abertura do Ato III: `capa_ato3.jpg`
* **Visual:** Fachada da sede corporativa da Sony em Shinagawa, cantoneiras douradas e badge do ato.
* **Áudio SFX:** `sfx_boom_washy_attack.mp3` + drone 48Hz com pulso tenso.

#### Corte `c3_a` (8.5s) · Sede da Sony em Gotenyama (Shinagawa)
* **Imagem:** `producao/ep08/imagens/c3_a.jpg` (Quartel-General Sony)
* **HUD / Lower Third:** `TÓQUIO, JAPÃO · 1992 | QUARTEL-GENERAL CORPORATIVO DA SONY`
* **Movimento:** Pan vertical revelando a torre imponente da sede de Shinagawa
* **SFX:** `sfx_whoosh_medium_transition.mp3` (0.45s)
* **Locução:**
  > De volta a Tóquio, o clima na sede da Sony era de velório e fúria. A diretoria tradicional queria se curvar, cancelar qualquer ambição no mercado de jogos e fingir que a traição de Chicago nunca havia acontecido.

#### Corte `c3_b` (8.5s) · A Reunião de Emergência do Conselho
* **Imagem:** `producao/ep08/imagens/c3_b.jpg` (Diretoria Senior)
* **HUD / Lower Third:** `SEDE DA SONY · SHINAGAWA | REUNIÃO DE EMERGÊNCIA DA DIRETORIA EXECUTIVA`
* **Movimento:** Pan horizontal nos semblantes rígidos dos diretores veteranos
* **SFX:** `sfx_boom_low_hit_sub.mp3` (1.20s)
* **Locução:**
  > Os diretores seniores exigiam a demissão imediata de Kutaragi por ter colocado o prestígio da empresa em risco. Para eles, a Sony pertencia ao mercado nobre de televisores e reprodutores de áudio, não ao submundo dos videogames.

#### Corte `c3_c` (8.5s) · A Revolução Gráfica dos 32 Bits
* **Imagem:** `producao/ep08/imagens/c3_c.jpg` (Estação SGI Onyx 3D)
* **HUD / Lower Third:** `LABORATÓRIO SONY · 1992 | ARQUITETURA DE 32 BITS & GRÁFICOS POLIGONAIS`
* **Movimento:** Zoom In nas estações de desenvolvimento 3D
* **SFX:** `sfx_ui_alert_button_musical.mp3` (1.00s)
* **Locução:**
  > Convocado ao centro da sala, Ken Kutaragi não se desculpou. Pelo contrário: ele colocou na mesa os projetos de uma arquitetura gráfica revolucionária de trinta e dois bits, capaz de renderizar polígonos tridimensionais em tempo real.

#### Corte `c3_d` (9.0s) · O Desafio aos Diretores: Ken Kutaragi
* **Imagem:** `producao/ep08/imagens/c3_d.jpg` (Typewriter Kinetic Typography)
* **HUD / Lower Third:** `KEN KUTARAGI · O DESAFIO AO CONSELHO | 'VAMOS ENGOLIR A HUMILHAÇÃO?'`
* **Movimento:** ⌨️ **Texto digitado na tela:** *"Vocês vão engolir o que a Nintendo fez conosco?"*
* **SFX:** `sfx_typewriter_vintage_typing.mp3` (0.0s - 3.2s) + `sfx_heartbeat_muffled_tension.mp3` (3.5s)
* **Locução:**
  > Kutaragi olhou nos olhos dos diretores mais velhos e disparou a frase que calou a sala: 'Nós vamos simplesmente engolir o que a Nintendo fez conosco e sair de cabeça baixa? Se vocês recuarem agora, a Sony será ridicularizada para sempre.'

#### Corte `c3_e` (9.0s) · A Ordem de Guerra de Norio Ohga
* **Imagem:** `producao/ep08/imagens/c3_e.jpg` (Typewriter Kinetic Typography)
* **HUD / Lower Third:** `NORIO OHGA (CEO SONY) | A ORDEM HISTÓRICA: 'FAÇA, KUTARAGI. DERROTE-OS.'`
* **Movimento:** ⌨️ **Texto digitado na tela:** *"Faça, Kutaragi. Derrote-os."*
* **SFX:** `sfx_boom_low_hit_sub.mp3` (2.00s) com decaimento sísmico
* **Locução:**
  > Norio Ohga bateu com a mão fechada na mesa de mogno. O CEO da Sony tomou a decisão definitiva: 'Se não podemos fazer com a Nintendo, faremos sozinhos. Vá em frente, Kutaragi. Construa a sua máquina e derrote-os.'

#### Corte `c3_f` (9.0s) · A Demo Tecnológica do T-Rex 3D (1994)
* **Imagem / Vídeo:** `producao/ep08/imagens/c3_f.jpg` (B-roll Demo 3D T-Rex sem som)
* **HUD / Lower Third:** `TÓQUIO · 1994 | A HISTÓRICA DEMO DO DINOSSAURO T-REX EM TEMPO REAL`
* **Movimento:** Imagem do T-Rex 3D renderizado em tempo real girando sob luzes
* **SFX:** `sfx_ui_alert_button_musical.mp3` (1.50s)
* **Locução:**
  > Em segredo, a equipe de Kutaragi criou a célebre demo do T-Rex tridimensional. Quando os executivos viram o dinossauro rugir na tela sem engasgos com iluminação dinâmica, perceberam que a era dos jogos bidimensionais havia acabado.

#### Corte `c3_g` (8.5s) · Fundação da Sony Computer Entertainment
* **Imagem:** `producao/ep08/imagens/c3_g.jpg` (Console PlayStation Cinza)
* **HUD / Lower Third:** `NOVEMBRO DE 1993 · TÓQUIO | CRIAÇÃO DA SONY COMPUTER ENTERTAINMENT (SCE)`
* **Movimento:** Zoom Out revelando a máquina PlayStation pronta para produção
* **SFX:** `sfx_boom_low_hit_sub.mp3` (1.50s)
* **Locução:**
  > Para proteger Kutaragi da burocracia corporativa, Ohga criou a Sony Computer Entertainment fora da sede principal. Não se tratava de criar um videogame qualquer; era uma cruzada de honra para destruir a hegemonia da Nintendo.

---

### 🏛️ ATO IV · A GUERRA DOS CARTUCHOS VS. O PODER DO CD (1994–1996)

#### Capa de Abertura do Ato IV: `capa_ato4.jpg`
* **Visual:** Imagem contrastante do Nintendo 64 e do disco de PlayStation, cantoneiras douradas e badge do ato.
* **Áudio SFX:** `sfx_boom_washy_attack.mp3` + sirene de alerta industrial.

#### Corte `c4_a` (8.5s) · Hiroshi Yamauchi & A Defesa dos Cartuchos
* **Imagem:** `producao/ep08/imagens/c4_a.jpg` (Documentary Ambient Canvas · Face-First)
* **HUD / Lower Third:** `QUIOTO · A DECISÃO DE YAMAUCHI | A PERMANÊNCIA NOS CARTUCHOS DE PLÁSTICO`
* **Movimento:** Zoom In lento nos óculos escuros e semblante inflexível de Yamauchi
* **SFX:** `sfx_camera_shutter_click.mp3` (1.20s)
* **Locução:**
  > Em Quioto, a Nintendo ria das movimentações da Sony. Confiando na liderança absoluta de mercado, Hiroshi Yamauchi insistia que os discos ópticos eram frágeis e tinham tempos de carregamento intoleráveis para jogos de ação.

#### Corte `c4_b` (9.0s) · A Declaração Arrogante de Yamauchi
* **Imagem:** `producao/ep08/imagens/c4_b.jpg` (Typewriter Kinetic Typography)
* **HUD / Lower Third:** `HIROSHI YAMAUCHI | 'OS CDS SÃO LENTOS DEMAIS. O FUTURO É O CARTUCHO.'`
* **Movimento:** ⌨️ **Texto digitado na tela:** *"Os CDs são lentos demais. O futuro continuará nos cartuchos de silício."*
* **SFX:** `sfx_typewriter_vintage_typing.mp3` (0.0s - 3.2s) + `sfx_boom_low_hit_sub.mp3` (3.8s)
* **Locução:**
  > Yamauchi declarou à imprensa japonesa: 'Os CDs são lentos demais para jogos rápidos. O futuro continuará nos cartuchos de silício.' Mal sabia ele que estava assinando a sentença de morte da liderança da sua empresa.

#### Corte `c4_c` (8.5s) · Split-Screen: Cartucho US$ 30 vs. CD US$ 1,50
* **Imagem:** `producao/ep08/imagens/c4_c.jpg` (Split-Screen Logística Industrial)
* **HUD / Lower Third:** `LOGÍSTICA INDUSTRIAL | CARTUCHO: US$ 30 (3 MESES) VS. CD: US$ 1,50 (7 DIAS)`
* **Movimento:** Comparativo 50/50 destacando a discrepância absurda de custos
* **SFX:** `sfx_paper_slide_handle_movement.mp3` (0.80s) + `sfx_boom_low_hit_sub.mp3` (2.00s)
* **Locução:**
  > Era um abismo econômico brutal. Fabricar um cartucho de silício da Nintendo custava trinta dólares e exigia encomendar com três meses de antecedência. Prensas de CD da Sony estampavam discos por apenas um dólar e meio em sete dias.

#### Corte `c4_d` (8.5s) · Hironobu Sakaguchi & A Equipe da Square
* **Imagem:** `producao/ep08/imagens/c4_d.jpg` (Criador de Final Fantasy)
* **HUD / Lower Third:** `TÓQUIO · ESTÚDIO SQUARESOFT | HIRONOBU SAKAGUCHI & OS LIMITES DO NINTENDO 64`
* **Movimento:** Zoom In no criador de Final Fantasy em reunião criativa
* **SFX:** `sfx_heartbeat_muffled_tension.mp3` (1.20s)
* **Locução:**
  > Para as produtoras independentes, essa margem era a diferença entre o lucro milionário e a falência. A lendária Squaresoft, joia da coroa da Nintendo, tentou colocar seu projeto cinematográfico no cartucho do N64 e percebeu que a conta não fechava.

#### Corte `c4_e` (9.5s) · A Fuga Histórica de Final Fantasy VII
* **Imagem / Vídeo:** `producao/ep08/imagens/c4_e.jpg` (B-roll FMV Midgar sem som)
* **HUD / Lower Third:** `FINAL FANTASY VII · 1997 | O GOLPE MORTAL NA HEGEMONIA DA NINTENDO`
* **Movimento:** Cena clássica em CG de Cloud descendo do trem com a espada Buster
* **SFX:** `sfx_ui_alert_button_musical.mp3` (1.00s) + `sfx_boom_low_hit_sub.mp3` (2.50s)
* **Locução:**
  > Em janeiro de 1996, a Square quebrou seu contrato com a Nintendo e assinou exclusividade com a Sony para lançar Final Fantasy VII em três CDs. Yamauchi ficou tão furioso que jurou banir a Square de Quioto para sempre. Mas o estrago estava feito.

#### Corte `c4_f` (8.5s) · Sega Saturn & O Preço de US$ 399
* **Imagem:** `producao/ep08/imagens/c4_f.jpg` (Console Sega Saturn)
* **HUD / Lower Third:** `E3 1995 · LOS ANGELES | SEGA ANUNCIA O SATURN DE SURPRESA POR US$ 399`
* **Movimento:** Pan no console Sega Saturn revelando a concorrência desesperada
* **SFX:** `sfx_whoosh_medium_transition.mp3` (0.45s)
* **Locução:**
  > Na primeira feira E3 de 1995 em Los Angeles, a Sega tentou atropelar o mercado anunciando o lançamento imediato do Saturn por quatrocentos dólares. Mal sabiam eles a resposta fulminante que a Sony havia preparado.

#### Corte `c4_g` (8.5s) · Steve Race e o Golpe Histórico: $299
* **Imagem / Vídeo:** `producao/ep08/imagens/c4_g.jpg` (Vídeo Real E3 1995 & Typewriter)
* **HUD / Lower Third:** `E3 1995 · PALCO SONY | STEVE RACE DIZ TRÊS PALAVRAS: '$ 299'`
* **Movimento:** ⌨️ Trecho real do vídeo de Steve Race dizendo e a tela digitando: *"$ 299"*
* **SFX:** `sfx_boom_low_hit_sub.mp3` (1.50s) no impacto do preço de 299 dólares
* **Locução:**
  > O presidente da Sony America, Steve Race, caminhou lentamente até o púlpito, pronunciou apenas três palavras no microfone: 'Duzentos e noventa e nove dólares', e desceu do palco. A plateia veio abaixo. Era o golpe de misericórdia.

---

### 🏛️ ATO V · O IMPÉRIO DE 100 MILHÕES & A LIÇÃO DO CÓDICE (1994–Presente)

#### Capa de Abertura do Ato V: `capa_ato5.jpg`
* **Visual:** O console PlayStation e multidões, cantoneiras douradas e badge do ato.
* **Áudio SFX:** `sfx_boom_washy_attack.mp3` + resolução harmônica solene.

#### Corte `c5_a` (8.5s) · Filas Quilométricas em Akihabara (1994)
* **Imagem:** `producao/ep08/imagens/c5_a.jpg` (Distrito Tecnológico de Tóquio)
* **HUD / Lower Third:** `3 DE DEZEMBRO DE 1994 | O FENÔMENO DAS FILAS EM AKIHABARA, TÓQUIO`
* **Movimento:** Pan cinematográfico sobre as multidões nas lojas de Tóquio
* **SFX:** `sfx_whoosh_medium_transition.mp3` (0.45s) + murmúrios de multidão
* **Locução:**
  > No dia três de dezembro de 1994, o PlayStation chegou às lojas de Tóquio. Em menos de vinte e quatro horas, as cem mil primeiras unidades esgotaram. Os videogames deixavam de ser brinquedos de nicho e se tornavam o epicentro da cultura pop mundial.

#### Corte `c5_b` (9.0s) · Ridge Racer: A Velocidade dos Polígonos
* **Imagem / Vídeo:** `producao/ep08/imagens/c5_b.jpg` (B-roll Gameplay 3D PS1 sem som)
* **HUD / Lower Third:** `RIDGE RACER · NAMCO (PS1) | A TRANSIÇÃO DEFINITIVA DO ARCADE PARA A SALA`
* **Movimento:** Corte dinâmico de gameplay de Ridge Racer acelerando em 3D
* **SFX:** `sfx_ui_alert_button_musical.mp3` (1.00s)
* **Locução:**
  > Com jogos como Ridge Racer e Tekken rodando com fluidez idêntica aos fliperamas nos lares de todo o mundo, a Sony conquistou uma geração inteira de adolescentes que agora tinham orgulho de jogar PlayStation.

#### Corte `c5_c` (9.0s) · O Massacre de Mercado: 102M vs 32M
* **Imagem:** `producao/ep08/imagens/c5_c.jpg` (Gráfico de Mercado 3D)
* **HUD / Lower Third:** `MASSACRE DE MERCADO · 5ª GERAÇÃO | PLAYSTATION: 102 MILHÕES DE UNIDADES`
* **Movimento:** Gráfico de barras analítico subindo com destaque dourado para a Sony
* **SFX:** `sfx_ui_alert_button_musical.mp3` (1.20s) + `sfx_boom_low_hit_sub.mp3` (2.50s)
* **Locução:**
  > O resultado foi um massacre industrial sem precedentes. O PlayStation quebrou a barreira histórica de cento e dois milhões de consoles vendidos, superando o Nintendo 64 por mais de três para um e dizimando o Sega Saturn.

#### Corte `c5_d` (8.5s) · Ken Kutaragi: O Pai do PlayStation
* **Imagem:** `producao/ep08/imagens/c5_d.jpg` (Documentary Ambient Canvas · Face-First)
* **HUD / Lower Third:** `REVISTA TIME · ANOS 2000 | KEN KUTARAGI: DE QUASE DEMITIDO A LÍDER DA SONY`
* **Movimento:** Zoom In solene no engenheiro eleito uma das mentes mais influentes do planeta
* **SFX:** `sfx_camera_shutter_click.mp3` (1.50s)
* **Locução:**
  > Ken Kutaragi, o homem que o conselho quase demitiu por audácia, foi alçado à presidência da divisão de entretenimento e transformou o PlayStation na marca mais valiosa e rentável de toda a existência corporativa da Sony.

#### Corte `c5_e` (8.5s) · A Capitulação de Quioto & Satoru Iwata
* **Imagem:** `producao/ep08/imagens/c5_e.jpg` (Sucessão de Comando na Nintendo)
* **HUD / Lower Third:** `QUIOTO · 2002 | HIROSHI YAMAUCHI RENUNCIA APÓS 53 ANOS NO COMANDO`
* **Movimento:** Zoom Out solene na transição de comando para Satoru Iwata
* **SFX:** `sfx_boom_low_hit_sub.mp3` (1.50s)
* **Locução:**
  > Em 2002, após cinquenta e três anos de reinado absoluto, Hiroshi Yamauchi renunciou ao comando da Nintendo. A traição de Chicago de 1991 foi o erro mais desastroso da história corporativa japonesa: ao tentar sabotar a Sony, Quioto gerou seu maior algoz.

#### Corte `c5_f` (8.5s) · Pasta Documental do Códice Selada
* **Imagem:** `producao/ep08/imagens/c5_f.jpg` (Pasta Forense Fechada)
* **HUD / Lower Third:** `CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL | DOSSIÊ Nº 08 ENCERRADO`
* **Movimento:** Enquadramento cinematográfico sobre a pasta de couro e o carimbo vermelho
* **SFX:** `sfx_paper_slide_handle_movement.mp3` (0.50s) + `sfx_stamp_press_marking_document.mp3` (2.00s)
* **Locução:**
  > O dossiê de hoje nos ensina que a soberba cega é sempre a mãe das derrotas mais humilhantes. No xadrez do poder corporativo, a arrogância diante de um parceiro estratégico é a rota mais rápida para a própria ruína.

#### Corte `c5_g` (9.0s) · O Veredito Final do Códice
* **Imagem:** `producao/ep08/imagens/c5_g.jpg` (Typewriter Kinetic Typography)
* **HUD / Lower Third:** `O VEREDITO SUPREMO DO CÓDICE | A LIÇÃO DA TRAIÇÃO DE CHICAGO`
* **Movimento:** ⌨️ **Texto digitado na tela:** *"Nunca humilhe publicamente um rival com honra ferida."*
* **SFX:** `sfx_typewriter_vintage_typing.mp3` (0.0s - 3.2s) + `sfx_boom_low_hit_sub.mp3` (3.8s)
* **Locução:**
  > Nunca humilhe publicamente um rival que possui tecnologia superior e honra ferida. Porque quando a honra de um império é ferida, ele não vai apenas competir com você: ele vai trabalhar dia e noite até aniquilar o seu monopólio.

#### Corte `c5_h` (13.0s) · Capa Oficial de Conclusão / Tela Final (YouTube End Screen)
* **Imagem:** `producao/ep08/imagens/c5_h.jpg` (End Screen Oficial com Vídeos Recomendados no Ar)
* **HUD / Lower Third:** `CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL | VÍDEOS RECOMENDADOS NA TELA`
* **Movimento:** Cards interativos 16:9 indicando os episódios de Lamborghini vs Ferrari e o Hack do GTA 6
* **SFX:** `sfx_ui_alert_button_musical.mp3` (1.00s e 4.00s)
* **Locução Neural Obrigatória (Regra 15):**
  > Curta este vídeo se esta investigação revelou os bastidores da criação do PlayStation para você. Comente abaixo dizendo o que achou da atitude de Hiroshi Yamauchi e se a Nintendo mereceu o massacre que sofreu. Inscreva-se no Códice Corporativo e continue assistindo aos nossos outros dossiês que já estão no ar clicando nos cards recomendados na sua tela: a vingança da Lamborghini contra a Ferrari ou a história do jovem que invadiu os servidores da dona do GTA. Até o próximo dossiê.

---

### 🎨 TABELA OFICIAL DE SOUND DESIGN & SFX EPIDEMIC SOUND (REGRA 22)

| Momento / Corte | Nome do Arquivo SFX | Volume | Efeito Narrativo |
| :--- | :--- | :---: | :--- |
| **Abertura dos Atos** | `sfx_boom_washy_attack.mp3` | 0.38 | Impacto cinematográfico de transição capitular em tela cheia |
| **Entrada de HUDs** | `sfx_whoosh_medium_transition.mp3` | 0.18 | Entrada suave com slide-in do cartão de identificação |
| **Trava de HUDs** | `sfx_boom_low_hit_sub.mp3` | 0.22 | Sub-bass boom de precisão na fixação do card na tela |
| **Contratos & Recortes** | `sfx_paper_slide_handle_movement.mp3` | 0.22 | Manuseio de contratos confidenciais e páginas de jornal |
| **Cláusula Fatal** | `sfx_marker_highlighter_drag.mp3` | 0.24 | Traço de marca-texto deslizando sobre o contrato do Super Disc |
| **Flashes de Imprensa** | `sfx_camera_shutter_click.mp3` | 0.20 | Coletivas de imprensa da CES de 1991 e E3 de 1995 |
| **Falas Digitadas** | `sfx_typewriter_vintage_typing.mp3` | 0.26 | Efeito de máquina de escrever nas citações cinemáticas |
| **Tensão e Confronto** | `sfx_heartbeat_muffled_tension.mp3` | 0.24 | Batimento cardíaco abafado nos momentos de choque |
| **Dossiê Encerrado** | `sfx_stamp_press_marking_document.mp3` | 0.30 | Carimbo físico avermelhado fechando o arquivo investigativo |
| **Botões & Telemetria** | `sfx_ui_alert_button_musical.mp3` | 0.22 | Ping tecnológico nos gráficos de faturamento e botões de CTA |
"""

with open(ROTEIRO_PATH, "w", encoding="utf-8") as f:
    f.write(md_content)

print(f"✓ Roteiro atualizado com sucesso em: {ROTEIRO_PATH}")
