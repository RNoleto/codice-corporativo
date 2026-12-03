---
name: codice-visual
description: >-
  Direção de arte, acervo visual documental, composição de mesas investigativas forenses, diagramação de PDFs A4 e geração de Showcases HTML interativos para o Códice Corporativo.
  Use quando for montar o acervo de imagens reais, desenhar capas capitulares, gerar recortes de jornais de época, diagramar PDFs de roteiro visual ou atualizar o showcase HTML interativo.
---

# 🎨 Skill: Direção de Arte e Acervo Visual · Códice Corporativo

Esta skill documenta os padrões estéticos, regras de enquadramento, hierarquia visual e ferramentas de diagramação do **Códice Corporativo**.

---

## 1. 🖼️ Documentary Ambient Canvas & Enquadramento Facial (Regra 4)

Para manter a fidelidade histórica sem barras pretas estáticas:
* **Fundo (Ambient Layer):** Fotografia expandida para 1920x1080 com Blur Gaussiano (raio 25) e vinheta escura suave nas bordas.
* **Primeiro Plano (Foreground Layer):** A fotografia histórica original, nítida, centralizada e proporcional.
* **Face-First Framing (Rosto Sempre Íntegro):**
  * Em retratos de personalidades históricas, o topo da cabeça, a testa e os olhos **NUNCA devem ser cortados**.
  * É expressamente proibido aplicar corte centralizado cego (`(new_h - target_h) // 2`).
  * Em imagens verticais de pessoas, priorizar alinhamento com folga superior (`top_pad = 40px` a `60px`) para manter o headroom elegante.
* **Enquadramento Integral de Objetos:**
  * Peças mecânicas, protótipos, documentos e patentes devem aparecer 100% visíveis, sem bordas degoladas.

---

## 2. 🏛️ Capas Capitulares Oficiais dos Atos I a V (Regra 3 & Regra 16)

Cada ato do documentário abre com uma Capa Oficial de Transição Capitular (`capa_ato1.jpg` a `capa_ato5.jpg`):
* **Proibição Absoluta de Colisão de Texto (Zero Text Collision):**
  * É terminantemente proibido colar ou sobrepor o logo oficial sobre o texto do cabeçalho ou sobre o badge capitular.
* **Hierarquia Vertical Rígida (Zonas em 1080p):**
  * **Zona 1 (`y = 65 a 165`):** Logo Oficial Circular (`assets/logo/logo_capa_100.png`, 100x100px) centralizado em `x = (WIDTH - 100) // 2`.
  * *Respiro livre de 30px (`y = 165 a 195`).*
  * **Zona 2 (`y = 195`):** Cabeçalho `DOSSIÊ DE INVESTIGAÇÃO CORPORATIVA` (tamanho 18 bold, cor âmbar `#FCA5A5`).
  * *Respiro livre de 40px a 50px.*
  * **Zona 3 (`y = 245 a 295`):** Badge do Ato `ATO X · TRANSIÇÃO CAPITULAR` (box 440x50px com contorno dourado `#EAB308`).
  * *Respiro livre de 120px a 135px.*
  * **Zona 4 (`y = 430`):** Título Serifado do Ato (tamanho 42 bold serif, branco com sombra reforçada).
  * *Respiro livre de 50px a 60px.*
  * **Zona 5 (`y = 515 a 525`):** Subtítulo Investigativo (tamanho 22, cinza `#94A3B8`).
  * *Respiro livre de 110px.*
  * **Zona 6 (`y = 640 a 695`):** Barra de Período Histórico (box 400x55px com contorno carmim).
  * *Respiro livre de 240px.*
  * **Zona 7 (`y = 950`):** Rodapé Institucional `CÓDICE CORPORATIVO · ARQUIVO CONFIDENCIAL`.
* **Elementos Táticos:** Cantoneiras douradas (`draw_corner_brackets`), textura de fundo escuro e iluminação dramática.

---

## 3. 📰 Mesa Investigativa Forense & Recortes de Jornal (Regra 17)

Sempre que a narração citar denúncias de imprensa, matérias de capa ou laudos periciais:
* **Mesa Forense:** Textura de madeira escura envelhecida com iluminação focalizada (spotlight no centro e bordas escurecidas).
* **Textura de Papel Realista:**
  * Papel jornal clássico cinza/pardo com vincos e dobras.
  * Papel salmão oficial do *Financial Times*.
* **Adereços Táticos:**
  * Tachas metálicas prateadas/douradas (push pins) nos cantos dos recortes.
  * Fita adesiva translúcida/amarelada (scotch tape) fixando cantos de relatórios.
  * Carimbos táticos vermelhos (`CONFIDENTIAL`, `CLASSIFIED`, `EVIDENCE`) com rotação angular leve (-6° a +6°).
  * **Marcador de Texto Translúcido:** Traço de marca-texto amarelo neon (`#FFEA00`) ou vermelho sobre as frases mais bombásticas da manchete.
* **Margem Segura:** Margem mínima de 40px em relação à borda do papel, impedindo corte de palavras.

---

## 3.1. 🕵️ Padrão Master de Capa de Abertura (Mesa de Dossiê do Caso)
* **Referência Oficial:** `assets/identidade/modelo_referencia_mesa_forense_1080p.jpg`.
* **Composição Obrigatória da Abertura (00:00 - 00:05):**
  1. Mesa de madeira nobre escura vista de cima (top-down / 75°), com luminária de latão iluminando em tom âmbar quente.
  2. Mural de polaroids dos investigados com círculos vermelhos a caneta em volta dos rostos e etiquetas manuscritas (`SUSPEITO`, `Quem é ela?`).
  3. Fios vermelhos tensionados conectando os alfinetes das fotos às evidências materiais.
  4. Fotos secundárias de flagrantes (jantares, aparições públicas) com setas vermelhas de conexão.
  5. Objeto físico/hardware do caso pousado sobre a mesa com etiquetas periciais numeradas (`EVIDÊNCIA #104`, `EVIDÊNCIA #105`).
  6. Pastas e envelopes manila com fecho de barbante, carimbos carmim `CONFIDENCIAL` e `TOP SECRET`.
  7. Bloco de notas espiral, caneta tinteiro, lupa de vidro com aro de latão, xícara de café e cinzeiro.

---

## 4. 📐 Área de Segurança Inferior (Safe Margin HUD Clearance)

* Quando um documento vertical, livro ou capa de revista (*TIME*, *Forbes*, *Fortune*) for apresentado:
  * A altura máxima da peça deve ser `HEIGHT - 180` (900px máximo em 1080p).
  * A base do documento deve ficar acima de `y = 900`, garantindo folga de pelo menos 40px para a entrada do HUD animado de Lower Third sem obstruir a manchete da revista.

---

## 5. 🌐 Showcase HTML Interativo & Diagramação em PDF A4 (Regra 8)

1. **Showcase HTML Interativo:**
   * Salvo em `episodios/epXX_<slug>/showcase/02_Showcase_Interativo_EpXX.html`.
   * Deve conter abas interativas dos 5 Atos, banners capitulares, cards de cada corte com imagem real, HUDs, tempos e notas de sound design.
2. **Compilação de PDF Diagramado A4:**
   * Salvo em `episodios/epXX_<slug>/pdf/01_Roteiro_Visual_Diagramado_EpXX.pdf`.
   * Compilado via WeasyPrint ou Puppeteer/Chrome headless, com cabeçalho editorial, numeração de páginas, marcas d'água táticas e resolução de impressão profissional.
