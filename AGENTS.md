# 🏛️ Códice Corporativo · Diretrizes Operacionais dos Agentes (AGENTS.md)

Este arquivo define as regras obrigatórias e inegociáveis para qualquer agente ou automação que gere conteúdo, imagens ou vídeos para o canal Códice Corporativo:

## 1. ⏱️ Ritmo de Corte Dinâmico & Retenção (Pacing: 8 a 15s Máximo)
- **NUNCA manter uma imagem estática na tela por mais de 15 segundos.** É expressamente proibido manter uma única imagem durante toda uma cena de 30 a 60 segundos.
- Cada cena narrada DEVE ser subdividida em **2 a 4 cortes visuais distintos** (alternância de planos gerais, detalhes de peças/motores, retratos dos envolvidos, documentos técnicos e B-rolls de época).
- Cada corte deve possuir Ken Burns sutil (zoom in ou zoom out) para conferir dinamismo contínuo.

## 2. 👥 Regra de Duas Pessoas (Split-Screen Obrigatório)
- Quando a narração citar, comparar ou narrar um confronto entre duas personalidades (ex: Enzo Ferrari vs. Ferruccio Lamborghini, Giotto Bizzarrini & Gian Paolo Dallara, Frank Sinatra & Enzo Ferrari):
  - **É TERMINANTEMENTE PROIBIDO mostrar apenas uma das pessoas.**
  - **DEVE-SE UTILIZAR SPLIT-SCREEN OFICIAL** dividindo a tela verticalmente (50% / 50%) com linha divisória carmim/ouro, apresentando AMBOS os personagens simultaneamente, cada um com seu respectivo nome e função claramente identificados no rodapé de cada metade.
  - Alternativamente, aplicar corte cruzado rápido (Plano A por 6-8s, Plano B por 6-8s).

## 3. 🎨 Capas Capitulares Oficiais em Cada Ato (Arquivos & Vídeo)
- Cada ato DEVE possuir uma Capa Oficial de Transição Capitular:
  - Salva obrigatoriamente no repositório de assets: `assets/capas/epXX/capa_atoX.jpg` e em `producao/epXX/atoX/imagens/capa_atoX.jpg`.
  - Elementos obrigatórios: Imagem de arquivo de alta resolução ao fundo, cantoneiras táticas douradas/carmim (`draw_corner_brackets`), Logo Oficial centralizado no topo (`assets/logo/logo_capa_100.png`), cabeçalho superior (`DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA`), badge central (`ATO X · TRANSIÇÃO CAPITULAR`), título serifado do ato, subtítulo e ano do período histórico com sombra reforçada para legibilidade máxima.
  - No vídeo, a capa abre o ato com transição limpa e efeito sonoro de impacto.
  - **Hierarquia Vertical Rígida e Proibição Absoluta de Sobreposição (Zero Text Collision):**
    - É terminantemente proibido colar ou posicionar o logo oficial sobre o texto do cabeçalho ou sobre o badge capitular.
    - Cada elemento possui sua zona vertical exclusiva em 1080p, com respiro mínimo de 30px a 45px entre si:
      * **Zona 1 (y = 65 a 165):** Logo Oficial Circular (100x100px) centralizado em `x = (WIDTH - 100) // 2`.
      * *Respiro livre de 30px (y = 165 a 195).*
      * **Zona 2 (y = 195):** Cabeçalho `DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA` (tamanho 18 bold, cor âmbar `#FCA5A5`, `anchor="mm"`).
      * *Respiro livre de 40px a 50px.*
      * **Zona 3 (y = 245 a 295):** Badge do Ato `ATO X · TRANSIÇÃO CAPITULAR` (box 440x50px com contorno dourado).
      * *Respiro livre de 120px a 135px.*
      * **Zona 4 (y = 430):** Título Serifado do Ato (tamanho 42 bold serif, branco com sombra).
      * *Respiro livre de 50px a 60px.*
      * **Zona 5 (y = 515 a 525):** Subtítulo Investigativo (tamanho 22, cinza `#94A3B8`).
      * *Respiro livre de 110px.*
      * **Zona 6 (y = 640 a 695):** Barra de Período Histórico (box 400x55px com contorno carmim).
      * *Respiro livre de 240px.*
      * **Zona 7 (y = 950):** Rodapé Institucional `CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL`.

## 4. 👤 Enquadramento e Visibilidade de Rostos (Face-First Framing)
- Em fotos de pessoas e figuras históricas, o rosto, a cabeça e os olhos NUNCA devem ser cortados.
- NUNCA aplicar corte centralizado (`(new_h - target_h) // 2`) em retratos verticais.
- Usar sempre o **Documentary Ambient Canvas**: Imagem expandida e suavemente desfocada ao fundo (1920x1080) com a fotografia nítida em alta definição no primeiro plano, preservando seu enquadramento natural e visibilidade total do rosto com headroom adequado.

## 5. 🏷️ Títulos e HUDs Precisos por Imagem
- Cada imagem que entra na tela deve ter um HUD/Lower Third contextualizado exatamente com o que ela mostra (ex: nunca rotular um motor com o nome de uma pessoa, e nunca rotular uma fábrica com o nome de um carro).

## 6. 🚫 Proibição Absoluta de Barras Artificiais
- NUNCA adicionar faixas/barras pretas ou semitransparentes no topo ou na base do vídeo.
- Toda a área de 1920x1080 deve ser preenchida de forma limpa, sem poluição visual.

## 7. 🎧 Mixagem Sonora
- Locução neural em primeiro plano (1.0).
- Trilha ambiente contínua ao fundo calibrada em 0.16 a 0.18.

## 8. 🎬 Roteiro Visual Interativo Obrigatório (HTML Showcase)
- Em todo episódio planejado, roteirizado ou produzido, o assistente/squad DEVE gerar e manter automaticamente o arquivo de **Roteiro Visual Completo em HTML** na raiz do canal (ex: `a-guerra-do-cavalo-e-do-touro-ferrari-vs-lamborghini.html`).
- O arquivo deve conter: abas por ato, banners capitulares, showcase das capas capitulares oficiais, cards de cena com imagens reais do acervo ou split-screens 50/50, textos integrais de locução, sound design (SFX), HUDs exatos e notas de movimento Ken Burns.
- Esta geração é parte integrante e obrigatória da esteira (Skill `codice-producao`), não dependendo de solicitação manual do usuário.

## 9. 🔑 Isolamento Rigoroso de Escopos OAuth (YouTube Brand vs. Google Drive)
- **NUNCA** solicitar escopos de Google Drive (`https://www.googleapis.com/auth/drive`) junto com escopos de YouTube para Contas de Marca (Brand Account). Contas de Marca do YouTube causam erro `servicerestricted` no Google Drive.
- Manter tokens estritamente separados:
  - `token.json`: Exclusivo para YouTube (`youtube`, `youtube.upload`, `youtube.force-ssl`), autenticado com a Conta de Marca **Códice Corporativo** (`@codicecorporativo`, ID: `UCh0XXlS1_w84DDPtSw47ctQ`).
  - `token_drive.json`: Exclusivo para Google Drive (`drive`), autenticado com a conta Google principal para a pasta compartilhada.
- No fluxo OAuth do YouTube, usar sempre `prompt="select_account consent"` para permitir a seleção explícita da Conta de Marca.

## 10. 🎯 Miniaturas de Duelo & Confronto Arquetípico de Alto CTR (Mobile Feed Optimized)
- **Confronto Arquetípico Prioritário:** Quando o tema envolver uma figura que tentou imitar, superar ou rivalizar com um ícone mundial (ex: Elizabeth Holmes vs. Steve Jobs, Ferruccio Lamborghini vs. Enzo Ferrari, Adolf Dassler vs. Rudolf Dassler):
  - **É OBRIGATÓRIO priorizar a capa de confronto direto em Split-Screen polarizado (50%/50%).**
  - **Lado A (O Original / Criador / Gênio):** Iluminação fria (Azul Apple/Ciano ou Prateado), enquadramento imponente, badge de identificação do legado (`CRIOU O IPHONE` ou `O ORIGINAL`).
  - **Lado B (A Cópia / Farsa / Golpista):** Iluminação dramática (Vermelho Carmim/Sangue), olhar hipnótico ou semblante derrotado, badge da consequência (`11 ANOS DE PRISÃO` ou `CRIOU UMA FARSA`).
  - **Centro de Colisão:** Linha luminosa de choque dividindo as duas faces no centro da tela.
  - **Tipografia Central de Impacto Brutal:** Palavra A (Branco) + **VS** (Amarelo Hi-Vis `#FFEA00` 3D) + Palavra B (Vermelho Fogo 3D) — Ex: `GÊNIO VS GOLPISTA`.
- **Regras Tipográficas Gerais:** Amarelo Hi-Vis (`#FFEA00`) na linha 1 com contorno e sombra 3D preta de 7 a 10px, Branco Puro na linha 2. Badges de marca e tag superior `HISTÓRIA REAL`. Hook focado em curiosidade extrema. Zero caixas burocráticas ou poluição visual que reduzam o clique no celular.

## 11. ☁️ Backup de Credenciais e Segurança no GitHub
- Os arquivos `.env`, `client_secrets.json`, `token.json` e `token_drive.json` **NUNCA devem ser enviados ao GitHub** (protegidos no `.gitignore`).
- Sempre manter uma cópia segura e atualizada desses arquivos na pasta protegida `00_CREDENCIAIS_E_CHAVES_DE_ACESSO` no Google Drive do canal.

## 12. 💬 Canal Único de Comunicação
- Toda comunicação, notificações de status, revisões visuais e avisos ao usuário devem ocorrer **exclusivamente na janela de chat do assistente**.
- Não redirecionar nem depender do Discord, salvo solicitação explícita do usuário.

## 13. 🎯 Rigor de Alinhamento Semântico e Visibilidade Facial (Zero Imagens Genéricas)
- **Alinhamento Semântico Estrito:** Cada imagem em tela DEVE representar com exatidão factual o momento específico narrado no áudio:
  - Se a narração descreve a desmontagem/dissecação de um equipamento (ex: o Edison), a imagem DEVE mostrar o interior do equipamento aberto com seus componentes e fiação, NUNCA uma foto externa genérica ou caixa fechada.
  - Se a narração descreve uma reunião secreta entre duas personalidades (ex: Elizabeth Holmes e Rupert Murdoch), a imagem DEVE ilustrar o embate direto entre ambos na mesma cena.
  - Se a narração descreve laudos adulterados ou diagnósticos errados (HIV, câncer, potássio), a imagem DEVE retratar o documento médico alarmante ou o paciente em aflição com o laudo.
  - Se a narração descreve a matéria do jornal, DEVE mostrar a primeira página do jornal com a manchete legível.
  - Se a narração descreve inspeções ou batidas federais (FDA/CMS), DEVE mostrar os fiscais lacrando os equipamentos.
  - Se a narração descreve o banco dos réus, a ré/réu DEVE aparecer no tribunal com seu rosto e semblante completamente visíveis.
- **Visibilidade Facial Obrigatória em Cenas Humanas:** Quando a cena narrar a reação de uma pessoa (técnico, paciente, executivo, réu), o rosto, os olhos e as expressões NUNCA podem estar ocultos, cortados ou de costas. O enquadramento deve preservar cabeça e rosto íntegros com headroom adequado.
- **Enquadramento Integral de Objetos:** Objetos centrais (ex: Nanotainer, peça mecânica, frasco) devem ser exibidos 100% inteiros, sem cortes de borda.
- **Capa de Conclusão / CTA Temática:** A capa de encerramento do vídeo DEVE destacar a personagem central investigada em seu desfecho dramático, aliada ao selo do Códice Corporativo.

## 14. 🎬 Referência Obrigatória a Filmes e Séries (Pôster Oficial & Nome da Obra)
- Sempre que a narração, o roteiro ou o contexto histórico fizer alusão ou citar filmes, séries, documentários ou obras cinematográficas/streaming relacionados ao tema investigado (ex: *Lamborghini: O Homem por Trás da Lenda*, *The Dropout*, *Ford vs Ferrari*, *A Rede Social*):
  - **Uso Mandatório da Capa/Pôster Oficial:** DEVE-SE utilizar a imagem de capa/pôster oficial da produção em alta resolução, preservando a identidade visual da obra no Documentary Ambient Canvas. É expressamente proibido usar ilustrações genéricas de cinema, claquetes, câmeras ou salas de projeção.
  - **Identificação e Crédito Explícito (HUD / Lower Third):** O card ou corte visual deve conter de forma legível e destacada o **nome/título oficial da obra**, ano de lançamento e indicação de referência (ex: `FILME: LAMBORGHINI (2022) · REFERÊNCIA CINEMATOGRÁFICA` ou `SÉRIE: THE DROPOUT · REFERÊNCIA`).

## 15. 📢 Chamada para Ação Obrigatória (CTA Completo: Like, Comentário e Inscrição)
- **Obrigatoriedade em Todos os Roteiros e Vídeos:** É expressamente proibido encerrar qualquer episódio sem a tríade mandatória de chamada para ação de alta retenção e engajamento:
  1. **👍 Deixar o Like:** Convidar formalmente o espectador a curtir o vídeo caso a investigação tenha revelado novos bastidores ou insights valiosos.
  2. **💬 Comentar no Vídeo Dizendo o Que Achou:** Convocar explicitamente o público a **comentar no vídeo dizendo o que achou** da história, da decisão dos líderes ou do dilema ético/estratégico investigado.
  3. **🔔 Inscrever-se no Canal com Notificações:** Convidar o espectador a se inscrever no canal Códice Corporativo e ativar o sininho para não perder as próximas investigações semanais.
- **Locução Neural Mandatória (Áudio):** O texto narrado na cena final / encerramento do Ato V DEVE conter verbalmente a tríade completa integrada à narrativa. Exemplo: *"Curta este vídeo se ele trouxe novos fatos, comente abaixo o que você achou desta história e inscreva-se no Códice Corporativo para acompanhar os próximos dossiês do poder."*
- **Design Visual da Capa de Conclusão / CTA:** A imagem/card de encerramento do vídeo DEVE conter os botões visuais em destaque:
  - `[ 👍 DEIXE O SEU LIKE ]`
  - `[ 💬 COMENTE O QUE ACHOU ]`
  - `[ 🔔 INSCREVA-SE NO CANAL ]`
  - O gancho (teaser) do próximo episódio em pauta.
- **Conformidade em Toda a Esteira:** O Roteiro em Markdown, o PDF diagramado, o Showcase HTML, a descrição do YouTube e o Master MP4 devem refletir essa chamada completa na íntegra.

## 16. 🏛️ Uso Obrigatório do Logo Oficial do Canal (`assets/logo/logo_oficial.png`)
- O logotipo oficial do Códice Corporativo (Avatar Circular / Carimbo Confidencial) DEVE ser utilizado obrigatoriamente em todos os vídeos e entregáveis do canal:
  1. **Marca D'água Tática (Watermark):** Presente no canto superior direito de cada corte narrado do vídeo, dimensionado em 48x48px com transparência e elegância ao lado da identificação do canal e episódio (`CÓDICE CORPORATIVO · EP XX`).
  2. **Capas Capitulares Oficiais:** Posicionado no topo de abertura dos Atos I a V (`capa_ato1.jpg` a `capa_ato5.jpg`) centralizado com **100x100px** em `y = 65..165`, respeitando estritamente o respiro mínimo de 30px antes do cabeçalho de texto (`y = 195`). **NUNCA sobrepor o logo sobre o texto ou badge.**
  3. **Capa de Conclusão / Card de Encerramento (CTA):** Em destaque como o selo oficial da produtora no topo da tela final (`c5_f.jpg`), com 100x100px em `y = 55..155`, mantendo 50px de respiro livre antes do título principal (`y = 205`).
  4. **Dossiê Encerrado:** Carimbo de autenticidade documental sobre a pasta física (`c5_e.jpg`), com 120x120px em `y = 65..185`, mantendo 45px de respiro antes do cabeçalho (`y = 230`).
  5. **Showcase HTML & PDF Visual:** Cabeçalho editorial dos documentos de apresentação.

## 17. 🚀 Produção Audiovisual Avançada (Estilo Curioso Mercado & Documentário Premium)
1. **Marcador de Texto Animado (*Animated Highlighter*):**
   - Em recortes de jornal, documentos, laudos ou contratos (ex: manchetes do Wall Street Journal ou Financial Times), deve-se animar o traço de marca-texto translúcido (amarelo ouro `#FFEA00` ou vermelho carmim `#DC2626`) deslizando sobre o trecho em destaque em perfeita sincronia com a citação do narrador.
2. **Efeito Parallax 2.5D (Profundidade Multicamadas):**
   - Em retratos e fotos centrais no Documentary Ambient Canvas, aplicar movimento diferencial: o fundo desfocado se move em velocidade sutil de zoom (1.00x a 1.05x), enquanto a figura central em primeiro plano se move com deslocamento sutil (drift vertical/horizontal de 15 a 20px) e escala independente (1.00x a 1.02x), criando percepção de profundidade tridimensional real.
3. **Sound Design Ativo & SFX Pontuais Sincronizados:**
   - **Impactos Sub-Grave (*Sub-Bass Hits*):** Explosão de sub-grave (80Hz a 35Hz com decaimento exponencial) sincronizada no aparecimento de grandes números de faturamento, quantias bilionárias e no surgimento dos cards de HUD/Lower Third.
   - **Transições Cinematográficas (*Whooshes/Swooshes*):** Efeito de vento e passagem em cortes de cena e entradas de títulos.
   - **Texturas Físicas (*Paper & Typewriter*):** Som de papel batendo na mesa ao projetar recortes de imprensa e documentos confidenciais.
4. **Trilha Sonora Dinâmica por Ato (Dynamic Multi-Stage Score):**
   - É expressamente proibido usar um drone idêntico e monótono em todo o vídeo. A trilha deve variar dinamicamente em 5 estágios dramáticos conforme o arco narrativo dos Atos:
     * **Ato I (Intriga & Suspense):** Drone 52Hz/78Hz misterioso, sub-graves densos e atmosfera de conspiração.
     * **Ato II (Origem & Caos Criativo):** Modulação harmônica com pulso rítmico (LFO 1.2Hz), transmitindo energia, atrito e criação.
     * **Ato III (Aceleração, Guerra & Clímax):** Tensão máxima com batida rítmica acelerada (2.4Hz) e frequências agudas pulsantes (o ataque hostil / a crise no mercado).
     * **Ato IV (Capitulação & Derrota):** Tom menor soturno (48Hz/72Hz), desaceleração e peso de derrota / cerco governamental.
     * **Ato V (Triunfo & Império Bilionário):** Resolução harmônica grandiosa (65Hz/98Hz/130Hz), sensação de magnitude e veredito do conselho editorial.

## 18. 📅 Gestão de Grade, Agendamento e Seleção de Miniatura Oficial
1. **Registro Central de Publicações no `MEMORY.md`:**
   - Todo episódio produzido DEVE ter seu status atualizado na tabela do catálogo e sua data de lançamento/agendamento registrada na seção `## 📅 Sugestões de Agendamento & Grade de Publicação`.
2. **Processo de Curadoria e Seleção de Miniaturas:**
   - Sempre gerar variações A/B/C com apelos complementares (ex: *Confronto Direto*, *Curiosidade Extrema*, *Arte Vetorial / Estilizada* e *Arte Limpa*).
   - Enviar todas as opções para a pasta do episódio no Google Drive com links diretos compartilháveis.
   - Assim que o usuário aprovar/selecionar a opção desejada, promovê-la formalmente como a miniatura oficial (`thumbnail_epXX_youtube.jpg`), atualizar a capa dos documentos (Showcase HTML e PDF) e sincronizar imediatamente no Google Drive e no GitHub.

## 19. 🚫 Proibição Absoluta de Queimar HUDs ou Textos Estáticos na Base das Imagens (No Baked Lower Thirds)
- **Imagens Base 100% Limpas na Base:** As imagens salvas em `producao/epXX/imagens/` NUNCA devem ter barras, caixas ou textos de identificação queimados na base (funções como `add_hud` estático em imagens base são terminantemente proibidas).
- **HUD Exclusivamente Animado no Topo:** Todo HUD ou Lower Third contextual de cena deve ser gerado dinamicamente durante o processo de renderização de vídeo (`renderizar_video_completo.py`), entrando suavemente com slide-in a partir de `t = 0.5s`, segurando na tela e saindo com fade-out, sem qualquer texto estático fixo competindo na tela.

## 20. 📏 Alinhamento Milimétrico Mandatório da Marca D'água (Watermark Alignment Standard)
- O logotipo oficial circular do Códice Corporativo (`assets/logo/logo_wm_64.png` ou `logo_wm_48.png`) e o bloco de texto no canto superior direito DEVEM compartilhar rigorosamente o mesmo centro vertical (`cy = 35` em patch de altura 70px):
  - **Altura do Patch:** `wm_h = 70`, `wm_w = 490`.
  - **Logotipo Oficial:** 46x46 ou 48x48 posicionado em `y = 12` (`centro = 12 + 23 = 35`), posicionado a `x = wm_w - 58`. É expressamente proibido usar elipses ou formas genéricas no lugar do logotipo oficial.
  - **Texto com `anchor="rm"` em `x = wm_w - 70`:**
    - Linha 1: `CÓDICE CORPORATIVO` (fonte 18 bold, branco) em `y = 23`.
    - Linha 2: `DOSSIÊ DE INVESTIGAÇÃO · EP XX` (fonte 12 bold, na cor temática da empresa) em `y = 47`.
    - Centro médio exato do texto: `(23 + 47) / 2 = 35`, casando com perfeição absoluta com o centro do logotipo.
  - **Opacidade:** `0.80` a `0.85` com sombra de alto contraste para visibilidade cristalina em qualquer plano de fundo.

## 21. 🎨 Identidade Cromática do Tema Investigado (Thematic Color Integration)
- Em todo episódio, além das cores institucionais do Códice Corporativo (Carmim, Ouro, Âmbar), DEVE-SE incorporar a paleta visual característica da empresa investigada nos detalhes audiovisuais (contornos de HUD, cantoneiras táticas `draw_corner_brackets`, telemetry lines e na Linha 2 da marca d'água):
  - **Nvidia:** Verde Elétrico (`#76B900` / RGB `118, 185, 0`) e Fundo Charcoal Tech Black (`#0B0F14`).
  - **Ferrari:** Vermelho Corsa (`#DC2626`) e Amarelo Modena (`#FFEA00`).
  - **Apple:** Prata Tech e Azul Ciano (`#38BDF8`).
  - **Rockstar / Take-Two:** Laranja Hi-Vis / Amarelo Dourado e Preto Fosco.
  - **Theranos:** Azul Laboratorial e Vermelho Alerta.

## 22. 🎧 Catálogo Oficial Epidemic Sound & Sound Design de Estúdio
- É obrigatório o uso dos arquivos oficiais de áudio em `assets/sfx/`:
  - `sfx_whoosh_medium_transition.mp3` (entrada de HUDs e cortes rápidos).
  - `sfx_boom_low_hit_sub.mp3` (impactos sub-grave em revelações financeiras, travas de HUD e grandes números).
  - `sfx_boom_washy_attack.mp3` (abertura de Capas Capitulares Oficiais a cada Ato).
  - `sfx_paper_slide_handle_movement.mp3` (manuseio de documentos, laudos e recortes de jornal).
  - `sfx_marker_highlighter_drag.mp3` (efeito de marca-texto em evidências factuais).
  - `sfx_stamp_press_marking_document.mp3` (carimbos confidenciais e intimações judiciais).
  - `sfx_ui_alert_button_musical.mp3` (alertas pings tecnológicos em telemetria e botões de CTA).
  - `sfx_camera_shutter_click.mp3` (flashes de imprensa e fotos de vigilância).
  - `sfx_typewriter_vintage_typing.mp3` (documentos federais, contratos e relatórios do DOJ/FTC).
  - `sfx_heartbeat_muffled_tension.mp3` (batimento cardíaco abafado em momentos de conspiração e tensão máxima).

## 23. ⚡ Protocolo de Economia de Tokens, Motor Único e Pipeline em Lote
- **Escopo Focado por Conversa:** Trabalhar preferencialmente **1 episódio por conversa** (ou usar `/compact` ao trocar de bloco/episódio) e consultar `docs/MEMORY.md` / JSONs salvos como fonte de verdade em vez de depender de histórico longo.
- **Proibição de Scripts Duplicados por Episódio:** Não clonar renderizadores (~600+ linhas) ou uploaders por episódio. Usar motores compartilhados dirigidos por arquivo `.json` curto (~80–120 linhas):
  - **Preflight Único:** Rodar `python scripts/preflight_check.py` antes de iniciar produção ou publicação (valida FFmpeg, Drive e YouTube, restaurando `token.json` do Drive se necessário).
  - **Shorts Âncora Fullscreen 9:16:** Usar `scripts/renderizador_short_fullscreen.py --config <short.json>` (com imagens 100% fullscreen edge-to-edge, cache de overlays por beat e abordagem âncora de curiosidade sem resumir o final do episódio completo).
  - **Publicação Unificada:** Usar `python scripts/publish_episode.py --config <publish.json>` para envio Drive + agendamento YouTube em lote.
  - **Exploração Delegada:** Para inventários grandes de arquivos ou buscas amplas, delegar a subagente leve antes de poluir a janela principal.




