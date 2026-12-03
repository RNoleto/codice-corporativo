---
name: codice-producao
description: >-
  Pipeline audiovisual de produção e esteira de publicação para o canal Códice Corporativo.
  Cobre geração de roteiros visuais interativos em HTML e PDF, síntese neural Edge-TTS, renderização Ken Burns 1080p24,
  Documentary Ambient Canvas (Face-First com headroom seguro para HUD), montagem tática de mesa investigativa de recortes
  de jornal e documentos forenses, thumbnails de duelo arquetípico 50/50 em alta conversão, split-screens, trilha drone binaural
  contínua, isolamento rigoroso de OAuth YouTube Brand Account vs Google Drive, e backup hierárquico na nuvem.
---

# 🏛️ Esteira de Produção & Publicação · Códice Corporativo

Este runbook documenta todas as diretrizes operacionais, procedimentos técnicos, arquitetura audiovisual e soluções de contorno para a esteira completa do canal **Códice Corporativo**.

> [!TIP]
> **Skills Modulares Especializadas (Progressive Disclosure):**
> Esta esteira é subdividida em 4 sub-skills modulares focadas para máxima precisão e economia de contexto:
> * 📜 **[`codice-roteiro`](file:///C:/Users/95661913249/Documents/Pessoal/youtube/codice-corporativo/.agents/skills/codice-roteiro/SKILL.md):** Estrutura de 5 Atos, ganchos de retenção nos primeiros 10s, pacing de 8-15s, confronto arquetípico e tríade obrigatória de CTA no Ato V.
> * 🎨 **[`codice-visual`](file:///C:/Users/95661913249/Documents/Pessoal/youtube/codice-corporativo/.agents/skills/codice-visual/SKILL.md):** Documentary Ambient Canvas, Face-First Framing, Capas Capitulares Zero Collision, Mesas Forenses com recortes de jornal envelhecidos, Showcase HTML e PDF diagramado A4.
> * 🎬 **[`codice-audiovisual`](file:///C:/Users/95661913249/Documents/Pessoal/youtube/codice-corporativo/.agents/skills/codice-audiovisual/SKILL.md):** Síntese Edge-TTS `pt-BR-AntonioNeural`, Sound Design procedural em 5 estágios (52Hz a 130Hz), SFX sincronizados, renderização Ken Burns 1080p24 e Shorts verticais 9:16.
> * 🚀 **[`codice-distribuicao`](file:///C:/Users/95661913249/Documents/Pessoal/youtube/codice-corporativo/.agents/skills/codice-distribuicao/SKILL.md):** Miniaturas de Duelo 50/50 de alto CTR, isolamento rigoroso de escopos OAuth (Brand Account vs Drive), empacotamento na nuvem e agendamento no YouTube.

---

## 1. 👥 Enquadramento, Pacing e Composição Visual
- **Pacing de Retenção Dinâmico (8 a 15s Máximo):**
  - **NUNCA manter uma imagem estática na tela por mais de 15 segundos.** É expressamente proibido manter uma única imagem durante toda uma cena de 30 a 60 segundos.
  - Cada cena narrada DEVE ser subdividida em **2 a 4 cortes visuais distintos** (alternância de planos gerais, detalhes técnicos/motores/chips, retratos dos envolvidos, documentos de arquivo e B-rolls de época).
  - Cada corte deve possuir Ken Burns sutil (zoom in lento de 1.0 para 1.08 ou zoom out suave) para conferir dinamismo e tensão contínua.

- **Regra de Duas Pessoas (Split-Screen Obrigatório 50%/50%):**
  - Quando a narração citar, comparar ou narrar um confronto entre duas personalidades (ex: *Enzo Ferrari vs. Ferruccio Lamborghini*, *Steve Jobs vs. Elizabeth Holmes*, *Jensen Huang vs. Alice Huang*):
    - **É TERMINANTEMENTE PROIBIDO mostrar apenas uma das pessoas.**
    - **DEVE-SE UTILIZAR SPLIT-SCREEN OFICIAL** dividindo a tela verticalmente (50% / 50%) com linha divisória carmim/ouro (`#EAB308` / `#991B1B`), apresentando AMBOS os personagens simultaneamente.
    - Cada metade deve conter seu respectivo nome e função claramente identificados no rodapé (Lower Third calibrado).
    - Alternativamente, aplicar corte cruzado rápido (Plano A por 6-8s, Plano B por 6-8s).

- **Documentary Ambient Canvas (Face-First Framing):**
  - Em fotografias históricas e retratos verticais, o rosto, a cabeça e os olhos NUNCA devem ser cortados.
  - NUNCA aplicar corte centralizado cego (`(new_h - target_h) // 2`) em retratos verticais.
  - **Padrão Oficial:** Imagem expandida e suavemente desfocada ao fundo (1920x1080, blur gaussiano com raio 25 e leve vinheta escura) com a fotografia nítida em alta definição no primeiro plano, preservando seu enquadramento natural e visibilidade total do rosto com headroom adequado.

- **Capas Capitulares de Transição em Cada Ato:**
  - Cada ato abre obrigatoriamente com uma Capa Oficial de Transição Capitular:
    - Salva no repositório de assets: `assets/capas/epXX/capa_atoX.jpg` e em `producao/epXX/atoX/imagens/capa_atoX.jpg`.
    - Elementos visuais obrigatórios: Imagem de arquivo de alta resolução ao fundo, cantoneiras táticas douradas (`draw_corner_brackets`), Logo Oficial centralizado no topo (`assets/logo/logo_capa_100.png`), cabeçalho superior (`DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA`), badge central (`ATO X · TRANSIÇÃO CAPITULAR`), título serifado do ato, subtítulo e ano do período histórico com sombra reforçada para legibilidade máxima.
    - No vídeo, a capa abre o ato com transição limpa e efeito sonoro (SFX) de impacto.
    - **Hierarquia Vertical Rígida e Proibição Absoluta de Sobreposição (Zero Text Collision):**
      - É expressamente proibido colar o logo sobre o texto do cabeçalho ou sobre o badge capitular.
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

- **Proibição Absoluta de Barras Artificiais:**
  - NUNCA adicionar faixas/barras pretas ou semitransparentes no topo ou na base do vídeo.
  - Toda a área de 1920x1080 deve ser preenchida de forma limpa, sem poluição visual.

- **Títulos e HUDs Precisos por Imagem:**
  - Cada imagem que entra na tela deve ter um HUD/Lower Third contextualizado exatamente com o que ela mostra (ex: nunca rotular um motor com o nome de uma pessoa, e nunca rotular uma fábrica com o nome de um carro).

---

## 2. 📰 Composição Tática de Mesa Investigativa / Recortes de Imprensa Realista
- **Cenário Forense Autêntico:**
  - Sempre que a narrativa citar matérias de jornal, denúncias da imprensa, vazamento de documentos confidenciais ou laudos (ex: *The Wall Street Journal*, *Financial Times*, *The Washington Post*, *The New York Times*, *Bloomberg*), DEVE-SE compor uma cena forense de mesa investigativa (`gerar_recortes_jornal.py`).
  - **Fundo:** Textura de madeira escura envelhecida com iluminação direcional (spotlight focalizado central e vinheta dramática nas bordas).
  - **Papéis Reais:**
    - Papel jornal clássico cinza/pardo levemente amarelado com vinco central e dobras.
    - Papel salmão característico do *Financial Times* com textura e sombreamento de relevo.
  - **Elementos Táticos:**
    - Tachas metálicas (push pins) prateadas ou douradas nos cantos dos recortes.
    - Fita adesiva translúcida/amarelada (scotch tape) fixando cantos de relatórios.
    - Marcador de texto amarelo neon semi-transparente (`RGBA(255, 235, 59, 110)`) destacando palavras-chave factuais da manchete.
    - Carimbos táticos vermelhos (`CLASSIFIED`, `EVIDENCE`, `DO NOT COPY`, `CONFIDENTIAL`) aplicados com leve rotação angular (-6° a +6°) e textura carimbada.
  - **Controle Tipográfico e Margens Seguras:**
    - Usar fontes de imprensa clássica serifada (*Times New Roman*, *Georgia*, *Garamond*).
    - Calcular rigorosamente a largura das colunas e quebras de linha (`max_chars_per_line`) com margem mínima de segurança de 40px em relação à borda do papel, impedindo terminantemente que o último caractere seja cortado.

---

## 3. 📐 Área de Segurança Vertical para Documentos & Capas de Revista (Safe Margin HUD Clearance)
- **Problema de Sobreposição:** Em telas com documentos verticais, livros ou capas de revistas (*TIME*, *Forbes*), o cartão animado de Lower Third / HUD (localizado entre `y = 940` e `y = 1040`) pode cobrir a manchete inferior, subtítulo ou rodapé da publicação.
- **Solução Padronizada em `make_documentary_canvas`:**
  - Ao centralizar documentos verticais ou capas no Documentary Canvas:
    ```python
    # Limitar altura máxima para garantir folga de segurança inferior
    max_h = HEIGHT - 180  # 900px máximo em 1080p
    pad_top = 35          # Deslocamento vertical superior suave
    ```
  - Isso posiciona a base do documento central estritamente acima de `y = 900`, mantendo pelo menos 40px de respiro totalmente livre antes do início do HUD, preservando a visibilidade integral de manchetes, créditos e rodapés da revista.

---

## 4. 🎯 Rigor de Alinhamento Semântico e Visibilidade Facial (Zero Imagens Genéricas)
- **Fidelidade Narrativa Absoluta:**
  - Cada imagem em tela DEVE representar com exatidão factual o momento específico narrado no áudio:
    - Se a narração descreve a desmontagem/dissecação de um equipamento, a imagem DEVE mostrar o interior do equipamento aberto com seus componentes e fiação, NUNCA uma caixa fechada.
    - Se a narração descreve uma reunião secreta entre duas personalidades, a imagem DEVE ilustrar o embate direto entre ambos na mesma cena.
    - Se a narração descreve laudos adulterados ou diagnósticos errados, a imagem DEVE retratar o documento médico alarmante ou o paciente em aflição com o laudo.
    - Se a narração descreve a matéria do jornal, DEVE mostrar a primeira página do jornal com a manchete legível.
    - Se a narração descreve inspeções federais (FDA/CMS/FBI), DEVE mostrar os fiscais lacrando os equipamentos ou coletando provas.
    - Se a narração descreve o banco dos réus, a ré/réu DEVE aparecer no tribunal com seu rosto e semblante completamente visíveis.
- **Visibilidade Facial Obrigatória em Cenas Humanas:**
  - Quando a cena narrar a reação de uma pessoa (técnico, paciente, executivo, delator, réu), o rosto, os olhos e as expressões NUNCA podem estar ocultos, cortados ou de costas. O enquadramento deve preservar cabeça e rosto íntegros com headroom adequado.
- **Enquadramento Integral de Objetos:**
  - Objetos centrais (ex: chips, GPUs, tubos de ensaio, peças de motor) devem ser exibidos 100% inteiros, sem cortes de borda.
- **Capa de Conclusão / CTA Temática:**
  - A capa de encerramento do vídeo DEVE destacar a personagem central investigada em seu desfecho dramático, aliada ao selo do Códice Corporativo.

---

## 5. 🎬 Referência Obrigatória a Filmes e Séries (Pôster Oficial & Nome da Obra)
- Sempre que a narração, o roteiro ou o contexto histórico fizer alusão ou citar filmes, séries, documentários ou obras cinematográficas/streaming relacionados ao tema investigado (ex: *Lamborghini: O Homem por Trás da Lenda*, *The Dropout*, *Ford vs Ferrari*, *A Rede Social*, *A Guerra dos Dados*):
  - **Uso Mandatório da Capa/Pôster Oficial:** DEVE-SE utilizar a imagem de capa/pôster oficial da produção em alta resolução, preservando a identidade visual da obra no Documentary Ambient Canvas. É expressamente proibido usar ilustrações genéricas de cinema, claquetes, câmeras ou salas de projeção.
  - **Identificação e Crédito Explícito (HUD / Lower Third):** O card ou corte visual deve conter de forma legível e destacada o **nome/título oficial da obra**, ano de lançamento e indicação de referência (ex: `FILME: LAMBORGHINI (2022) · REFERÊNCIA CINEMATOGRÁFICA` ou `SÉRIE: THE DROPOUT · REFERÊNCIA`).

---

## 6. 📢 Chamada para Ação Obrigatória (CTA Completo: Like, Comentário e Inscrição)
- **Obrigatoriedade Inegociável:** É expressamente proibido encerrar qualquer episódio sem a tríade mandatória de chamada para ação de alta retenção e engajamento:
  1. **👍 Deixar o Like:** Convidar formalmente o espectador a curtir o vídeo caso a investigação tenha revelado novos bastidores ou insights valiosos.
  2. **💬 Comentar no Vídeo Dizendo o Que Achou:** Convocar explicitamente o público a **comentar no vídeo dizendo o que achou** da história, da decisão dos líderes ou do dilema ético/estratégico investigado.
  3. **🔔 Inscrever-se no Canal com Notificações:** Convidar o espectador a se inscrever no canal Códice Corporativo e ativar o sininho para não perder as próximas investigações semanais.
- **Locução Neural Mandatória (Áudio):**
  - O texto narrado na cena final / encerramento do Ato V DEVE conter verbalmente a tríade completa integrada à narrativa.
  - *Modelo padrão de locução:* "Curta este vídeo se ele trouxe novos fatos, comente abaixo o que você achou desta história e inscreva-se no Códice Corporativo para acompanhar os próximos dossiês do poder. Até o próximo dossiê."
- **Design Visual da Capa de Conclusão / CTA (`c5_f`):**
  - A imagem/card de encerramento do vídeo DEVE conter os botões visuais em destaque:
    - `[ 👍 DEIXE O SEU LIKE ]`
    - `[ 💬 COMENTE O QUE ACHOU ]`
    - `[ 🔔 INSCREVA-SE NO CANAL ]`
    - O gancho (teaser) do próximo episódio em pauta (ex: `PRÓXIMO EPISÓDIO NO RADAR: EA VS TAKE-TWO`).
- **Conformidade em Toda a Esteira:** O Roteiro em Markdown, o PDF diagramado, o Showcase HTML, a descrição do YouTube e o Master MP4 devem refletir essa chamada completa na íntegra.

---

## 7. 🎙️ Síntese Neural de Voz & Engenharia Sonora
- **Voz Oficial:** Edge-TTS `pt-BR-AntonioNeural` (tom investigativo, firme, solene e cinematográfico).
- **Tratamento de Diretórios:** Sempre utilizar `.mkdir(parents=True, exist_ok=True)` ao criar pastas de áudio para evitar `FileNotFoundError`.
- **Micropausa de Cadência:** Adicionar silêncio pad de 0.3s entre frases/cortes para respiração natural do locutor e evitar cortes abruptos entre cenas.
- **Trilha Sonora Contínua por Síntese Harmônica (Continuous Cinematic Drone):**
  - Síntese algorítmica autônoma de drone de tensão psicológica em subgraves:
    - Frequência fundamental: 52Hz (sub-bass envolvente).
    - Quinta justa harmônica: 78Hz.
    - Oitava harmônica: 104Hz.
    - Modulação LFO contínua a 0.08Hz para respiração harmônica sem repetição perceptível.
  - **Calibração de Mixagem Rigorosa:**
    - Locução neural em primeiro plano absoluto: **volume 1.0**.
    - Trilha ambiente contínua ao fundo: **calibrada em 0.16 a 0.18**.
    - Efeitos sonoros pontuais (impactos, carimbos, transições capitulares): **volume 0.35 a 0.40**.

---

## 8. 🖼️ Composição de Miniaturas de Duelo de Alto CTR (Mobile Feed First)
- **Confronto Arquetípico Prioritário:** Quando o tema envolver uma figura que rivalizou, imitou ou enfrentou um ícone mundial (ex: *Elizabeth Holmes vs. Steve Jobs*, *Ferruccio Lamborghini vs. Enzo Ferrari*, *Alice Huang vs. Jensen Huang*):
  - **É OBRIGATÓRIO priorizar a capa de confronto direto em Split-Screen polarizado (50%/50%).**
  - **Lado A (O Criador / Ícone / Gênio):** Iluminação fria (Azul Apple/Ciano ou Prateado), enquadramento imponente, badge de identificação do legado (`CRIOU O IPHONE` ou `O HOMEM DE $3 TRILHÕES`).
  - **Lado B (A Cópia / Farsa / Espiã):** Iluminação dramática (Vermelho Carmim/Sangue), olhar enigmático ou semblante derrotado, badge da consequência (`11 ANOS DE PRISÃO` ou `ESPIÃ CHINESA`).
  - **Centro de Colisão:** Linha luminosa de choque dividindo as duas faces no centro da tela com partículas/faíscas.
  - **Tipografia Central de Impacto Brutal:** Palavra A (Branco) + **VS** (Amarelo Hi-Vis `#FFEA00` 3D de 9px) + Palavra B (Vermelho Fogo 3D) — Ex: `GÊNIO VS ESPIÃ` ou `GÊNIO VS GOLPISTA`.
- **Regras Tipográficas Gerais:** Amarelo Hi-Vis (`#FFEA00`) na linha 1 com contorno e sombra 3D preta de 7 a 10px, Branco Puro na linha 2. Badges de marca e tag superior `HISTÓRIA REAL`. Hook focado em curiosidade extrema. Zero caixas burocráticas ou poluição visual que reduzam o clique no celular.

---

## 9. 🎬 Roteiro Visual Interativo Obrigatório (HTML Showcase) & Dossiê em PDF
- **Showcase Visual em HTML:**
  - Em todo episódio planejado, roteirizado ou produzido, o assistente/squad DEVE gerar e manter automaticamente o arquivo de **Roteiro Visual Completo em HTML** na raiz do canal (ex: `a-espia-que-derrubou-a-nvidia.html`).
  - O arquivo deve conter: abas por ato, banners capitulares, showcase das capas capitulares oficiais, cards de cena com imagens reais do acervo ou split-screens 50/50, textos integrais de locução, sound design (SFX), HUDs exatos e notas de movimento Ken Burns.
- **Dossiê Visual em PDF Diagramado:**
  - Gerar e manter o PDF diagramado de alta resolução (ex: `A_Espia_Que_Derrubou_a_Nvidia_Roteiro_Visual.pdf`), contendo a narrativa completa com metadados, tempo estimado, imagens integradas dos cortes e formatação editorial de luxo.

---

## 10. 🔑 Isolamento Rigoroso de Escopos OAuth (YouTube Brand vs. Google Drive)
> [!CRITICAL]
> **Regra de Isolamento de Escopos (Brand Account vs. Drive):**
> Contas de Marca do YouTube (como `@codicecorporativo`, ID: `UCh0XXlS1_w84DDPtSw47ctQ`) **NÃO possuem suporte à Google Drive API**. Solicitar escopos de Drive (`https://www.googleapis.com/auth/drive`) junto com escopos de YouTube para Contas de Marca causa o erro `https://accounts.google.com/info/servicerestricted`.

- **Isolamento de Tokens:**
  - `token.json`: Exclusivo do YouTube (`youtube`, `youtube.upload`, `youtube.force-ssl`), autenticado com a Conta de Marca **Códice Corporativo**.
  - `token_drive.json`: Exclusivo do Google Drive (`https://www.googleapis.com/auth/drive`), autenticado com a conta Google principal para a pasta compartilhada.
- **Seleção de Canal:** No fluxo OAuth do YouTube, usar sempre `prompt="select_account consent"` para permitir a seleção explícita da Conta de Marca.
- **Definição de Thumbnail:** Usar `service.thumbnails().set(videoId=video_id, media_body=...)`.

---

## 11. ☁️ Sincronização Hierárquica no Google Drive & Backup de Credenciais
- **Pasta Raiz Oficial:** `Códice Corporativo` (ID: `1ufoVlHhIWPzewYaC6kKw58lPJCyRZaOC`).
- **Backup de Credenciais e Segurança no GitHub:**
  - Os arquivos `.env`, `client_secrets.json`, `token.json` e `token_drive.json` **NUNCA devem ser enviados ao GitHub** (protegidos no `.gitignore`).
  - Sempre manter uma cópia segura e atualizada desses arquivos na pasta protegida `00_CREDENCIAIS_E_CHAVES_DE_ACESSO` no Google Drive do canal.
- **Pasta por Episódio:** `Episódio XX - Nome do Episódio`:
  - Vídeo Master em Full HD (`.mp4`)
  - Miniatura Oficial de Alto CTR (`.jpg`) e variações A/B
  - Roteiro Visual em PDF (`.pdf`)
  - Showcase Interativo (`.html`)
  - Roteiro Técnico em Markdown (`.md`)
  - Capas Capitulares Oficiais (`capa_ato1.jpg` a `capa_ato5.jpg`)

---

## 12. 💬 Canal Único de Comunicação
- Toda comunicação, notificações de status, revisões visuais e avisos ao usuário devem ocorrer **exclusivamente na janela de chat do assistente**.
- Não redirecionar nem depender do Discord, salvo solicitação explícita do usuário.
- Sempre fornecer links clicáveis no padrão `file:///` para todos os arquivos referenciados.

---

## 13. 🏛️ Uso Mandatório do Logo Oficial do Canal (`assets/logo/logo_oficial.png`)
- O logotipo oficial do Códice Corporativo (Avatar Circular / Carimbo Confidencial) DEVE ser utilizado obrigatoriamente em todos os vídeos e entregáveis do canal:
  1. **Marca D'água Tática (Watermark):** Presente no canto superior direito de cada corte narrado do vídeo, dimensionado em 48x48px com transparência e elegância ao lado da identificação do canal e episódio (`CÓDICE CORPORATIVO · EP XX`).
  2. **Capas Capitulares Oficiais:** Posicionado no topo de abertura dos Atos I a V (`capa_ato1.jpg` a `capa_ato5.jpg`) centralizado com **100x100px** em `y = 65..165`, respeitando estritamente o respiro mínimo de 30px antes do cabeçalho de texto (`y = 195`). **NUNCA sobrepor o logo sobre o texto ou badge.**
  3. **Capa de Conclusão / Card de Encerramento (CTA):** Em destaque como o selo oficial da produtora no topo da tela final (`c5_f.jpg`), com 100x100px em `y = 55..155`, mantendo 50px de respiro livre antes do título principal (`y = 205`).
  4. **Dossiê Encerrado:** Carimbo de autenticidade documental sobre a pasta física (`c5_e.jpg`), com 120x120px em `y = 65..185`, mantendo 45px de respiro antes do cabeçalho (`y = 230`).
  5. **Showcase HTML & PDF Visual:** Cabeçalho editorial dos documentos de apresentação.

---

## 14. 🚀 Padrão Audiovisual Avançado (Estilo Curioso Mercado & Documentário Premium)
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

---

## 15. 📅 Gestão de Grade, Agendamento e Seleção de Miniatura Oficial
1. **Registro Central de Publicações no `MEMORY.md`:**
   - Todo episódio produzido DEVE ter seu status atualizado na tabela do catálogo e sua data de lançamento/agendamento registrada na seção `## 📅 Sugestões de Agendamento & Grade de Publicação`.
2. **Processo de Curadoria e Seleção de Miniaturas:**
   - Sempre gerar variações A/B/C com apelos complementares (ex: *Confronto Direto*, *Curiosidade Extrema*, *Arte Vetorial / Estilizada* e *Arte Limpa*).
   - Enviar todas as opções para a pasta do episódio no Google Drive com links diretos compartilháveis.
   - Assim que o usuário aprovar/selecionar a opção desejada, promovê-la formalmente como a miniatura oficial (`thumbnail_epXX_youtube.jpg`), atualizar a capa dos documentos (Showcase HTML e PDF) e sincronizar imediatamente no Google Drive e no GitHub.

---

## 16. 🚫 Proibição Absoluta de Queimar HUDs ou Textos Estáticos na Base das Imagens (No Baked Lower Thirds)
- **Imagens Base 100% Limpas na Base:** As imagens salvas em `producao/epXX/imagens/` NUNCA devem ter barras, caixas ou textos de identificação queimados na base (funções como `add_hud` estático em imagens base são terminantemente proibidas).
- **HUD Exclusivamente Animado no Topo:** Todo HUD ou Lower Third contextual de cena deve ser gerado dinamicamente durante o processo de renderização de vídeo (`renderizar_video_completo.py`), entrando suavemente com slide-in a partir de `t = 0.5s`, segurando na tela e saindo com fade-out, sem qualquer texto estático fixo competindo na tela.

---

## 17. 📏 Alinhamento Milimétrico Mandatório da Marca D'água (Watermark Alignment Standard)
- O logotipo oficial circular do Códice Corporativo (`assets/logo/logo_wm_64.png` ou `logo_wm_48.png`) e o bloco de texto no canto superior direito DEVEM compartilhar rigorosamente o mesmo centro vertical (`cy = 35` em patch de altura 70px):
  - **Altura do Patch:** `wm_h = 70`, `wm_w = 490`.
  - **Logotipo Oficial:** 46x46 ou 48x48 posicionado em `y = 12` (`centro = 12 + 23 = 35`), posicionado a `x = wm_w - 58`. É expressamente proibido usar elipses ou formas genéricas no lugar do logotipo oficial.
  - **Texto com `anchor="rm"` em `x = wm_w - 70`:**
    - Linha 1: `CÓDICE CORPORATIVO` (fonte 18 bold, branco) em `y = 23`.
    - Linha 2: `DOSSIÊ DE INVESTIGAÇÃO · EP XX` (fonte 12 bold, na cor temática da empresa) em `y = 47`.
    - Centro médio exato do texto: `(23 + 47) / 2 = 35`, casando com perfeição absoluta com o centro do logotipo.
  - **Opacidade:** `0.80` a `0.85` com sombra de alto contraste para visibilidade cristalina em qualquer plano de fundo.

---

## 18. 🎨 Identidade Cromática do Tema Investigado (Thematic Color Integration)
- Em todo episódio, além das cores institucionais do Códice Corporativo (Carmim, Ouro, Âmbar), DEVE-SE incorporar a paleta visual característica da empresa investigada nos detalhes audiovisuais (contornos de HUD, cantoneiras táticas `draw_corner_brackets`, telemetry lines e na Linha 2 da marca d'água):
  - **Nvidia:** Verde Elétrico (`#76B900` / RGB `118, 185, 0`) e Fundo Charcoal Tech Black (`#0B0F14`).
  - **Ferrari:** Vermelho Corsa (`#DC2626`) e Amarelo Modena (`#FFEA00`).
  - **Apple:** Prata Tech e Azul Ciano (`#38BDF8`).
  - **Rockstar / Take-Two:** Laranja Hi-Vis / Amarelo Dourado e Preto Fosco.
  - **Theranos:** Azul Laboratorial e Vermelho Alerta.


