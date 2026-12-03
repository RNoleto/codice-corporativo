# 🏛️ MANUAL DE IDENTIDADE VISUAL & VIDEO DESIGN SYSTEM
## CÓDICE CORPORATIVO · *Storytelling de Negócios, Impérios & Conflitos de Poder*

> **Versão:** 1.0.0 · Oficial  
> **Aprovado para Produção:** Pipeline de Vídeo, Motion Graphics e HUDs  
> **Objetivo:** Estabelecer a consistência visual, hierarquia tipográfica, paleta cromática, modelos de HUDs documentais e diretrizes de animação para todos os episódios do canal.

---

## 🎨 1. CONCEITO EDITORIAL & ATMOSFERA VISUAL

O canal **Códice Corporativo** aborda a anatomia de impérios bilionários, fraudes financeiras, guerras de mercado e perfis de magnatas com um tom investigativo e cinematográfico.

* **Tom:** Dossiê Confidencial de Alta Finança, Investigação Forense e Documentário Premium.
* **Inspirações Estéticas:** Documentários investigativos da Bloomberg Originals, séries dramáticas da HBO (*Succession*) e arquivos desclassificados de inteligência.
* **Princípio Central:** Clareza documental, sofisticação austera e alto contraste. O espectador deve sentir que está acessando uma investigação confidencial sobre os bastidores mais implacáveis do capitalismo.

---

## 💎 2. PALETA CROMÁTICA & DESIGN TOKENS (SISTEMA INVESTIGATIVO RED & ONYX)

A identidade visual oficial utiliza uma escala cromática austera inspirada em carimbos de arquivos secretos, fios vermelhos de murais de investigação forense, pastas manila envelhecidas e tons profundos de ônix.

| Token | Nome Oficial | Hexadecimal | RGB | Aplicação |
| :--- | :--- | :--- | :--- | :--- |
| `--crimson-codice` | **Vermelho Carimbo Confidencial** | `#DC2626` | `(220, 38, 38)` | Carimbo oficial, bordas táticas de HUDs, logomarca, acentos de destaque e linhas de conexão. |
| `--crimson-dark` | **Carmim Dossiê** | `#B91C1C` | `(185, 28, 28)` | Linhas divisórias de investigação, selos de ação, fundos de badges e detalhes gráficos. |
| `--alert-crisis` | **Rubi Litígio / Alerta** | `#EF4444` | `(239, 68, 68)` | Momentos de cisão, falências, hostilidades, fraudes e alertas de conspiração. |
| `--bg-onyx` | **Ônix Profundo** | `#090C10` | `(9, 12, 16)` | Fundo absoluto de title cards, vinhetas, banner e canvas de montagem. |
| `--glass-hud` | **Fumê Glassmorphism** | `#0E131A` (88%) | `(14, 19, 26, 225)` | Superfície semi-translúcida dos cartões de HUD e dossiês investigativos. |
| `--text-primary` | **Branco Platina** | `#F8FAFC` | `(248, 250, 252)` | Título monumental, títulos de cenas, nomes de investigados e números de impacto. |
| `--text-muted` | **Cinza Dossiê** | `#94A3B8` | `(148, 163, 184)` | Metadados geográficos, descrições secundárias, relatórios periciais e datas. |
| `--accent-teal` | **Ciano Forense** | `#38BDF8` | `(56, 189, 248)` | Fronteiras geográficas, rotas financeiras, mapas vetoriais e dados periciais. |

```mermaid
flowchart LR
    R["<b>Vermelho Carimbo</b><br>#DC2626<br>Dossiê Confidencial"] --- O["<b>Ônix Profundo</b><br>#090C10<br>Fundo & Mistério"]
    O --- GL["<b>Glassmorphism</b><br>#0E131AE1<br>HUDs & Cards"]
    GL --- T["<b>Branco Platina</b><br>#F8FAFC<br>Tipografia Principal"]
    T --- A["<b>Carmim / Fios Vermelhos</b><br>#B91C1C<br>Conexões & Badges"]
```

---

## 🔤 3. TIPOGRAFIA & ESCALA HIERÁRQUICA

O canal adota uma hierarquia rígida para manter a sobriedade e a legibilidade instantânea em qualquer resolução (Full HD e 4K):

| Elemento | Família Tipográfica | Peso | Tamanho (1080p) | Caixa | Espaçamento (Tracking) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Title Card (Canal)** | Segoe UI / Cinzel | Black / Bold | `72pt` | ALTA | Largo (+150) |
| **Título do Episódio** | Segoe UI / Georgia | Bold | `32pt` | ALTA | Moderado (+50) |
| **HUD Título Principal** | Segoe UI | Bold | `21pt` | ALTA | Leve (+30) |
| **HUD Subtítulo** | Segoe UI | Regular | `15pt` | Normal | Neutro |
| **HUD Badge / Tag** | Segoe UI | Bold | `12pt` | ALTA | Largo (+100) |
| **Dossiê Nome Personagem** | Segoe UI | Bold | `28pt` | ALTA | Leve (+20) |
| **Dossiê Cargo / Papel** | Segoe UI | Bold | `18pt` | ALTA | Moderado (+50) |
| **Dossiê Período de Vida** | Segoe UI | Regular | `16pt` | Normal | Neutro |

> [!IMPORTANT]
> **Regra de Tipografia Documental:**
> Textos de identificação histórica NUNCA devem incluir rótulos metalinguísticos como *"Foto Real"*, *"Imagem Real"* ou *"Arquivo Histórico"*. O tratamento visual e a sobriedade dos dados já comunicam a veracidade do material por si só.

---

## 📐 4. SISTEMA DE COMPONENTES HUD (HEADS-UP DISPLAY)

Para garantir uma interface consistente e eliminar bugs de sobreposição, os HUDs seguem módulos estruturados:

### 4.1. Módulo HUD-01: Card de Geolocalização & Contexto (Top-Left)
Utilizado para situar a cidade, o país, a época e o status sociológico da cena.

* **Layout Hierárquico Escalonado (Anti-Colisão):**
  - **Andar 1 (Cabeçalho do Card):** Badge tática retangular com moldura própria à esquerda (`[ ANOMALIA SOCIAL ]`, `[ 1920 · BAVIERA ]`), isolada na vertical.
  - **Andar 2 (Título Geográfico):** Nome da localidade ou fábrica em fonte Bold (`HERZOGENAURACH · ALEMANHA`).
  - **Andar 3 (Subtítulo Narrativo):** Detalhamento contextual em tom suave (`Pós-Primeira Guerra Mundial · Cidade Segregada`).
* **Estrutura Visual:**
  - Borda dourada lateral esquerda com 5px de espessura.
  - Fundo em vidro fumê (`#0E131A` a 88% de opacidade) com contorno de 1.5px em dourado escurecido (`#D4AF37` a 50%).
  - Cálculo de largura dinâmica baseado na largura máxima do texto + margem de segurança de 40px (largura mínima de 480px).

```
+---------------------------------------------------------------+
| |  [ BADGE DE CONTEXTO ]                                      |
| |  TÍTULO DO LOCAL OU ENTIDADE (21pt BOLD)                    |
| |  Subtítulo narrativo e contextualização temporal (15pt)     |
+---------------------------------------------------------------+
  ^ (Barra Ouro 5px)
```

---

### 4.2. Módulo HUD-02: Selo Editorial / Marca D'água (Top-Right)
Posicionado permanentemente no canto superior direito para fortalecer a autoridade da marca sem poluir o centro da cena.

* **Composição:**
  - Linha 1: `CÓDICE CORPORATIVO` em Ouro Códice (`#D4AF37`), 18pt Bold.
  - Linha 2: `DOSSIÊ DE INVESTIGAÇÃO · EP 01` em Cinza Dossiê (`#94A3B8`), 13pt Regular.
  - Ponto de acento dourado circular de 8px ancorando o logotipo.

---

### 4.3. Módulo HUD-03: Character Cards / Dossiê Biográfico (Lower Third & Split Screen)
Introduz magnatas, fundadores e operadores-chave em tela dividida ou terço inferior.

* **Elementos Obrigatórios:**
  1. **Faixa Dourada Vertical:** Indicador de prontuário corporativo.
  2. **Nome Completo e Alcunha:** Ex: `ADOLF (ADI) DASSLER` (28pt Bold Branco).
  3. **Janela Temporal de Vida:** Ex: `O Artesão Silencioso · (1900–1978)` (16pt Cinza).
  4. **Função Executiva & Império:** Ex: `ENGENHEIRO TÉCNICO · FUNDOU A ADIDAS` (18pt Dourado Bold).
* **Divisor Central em Split Screen:**
  - Linha dourada de 4px cortando verticalmente o centro da tela (`WIDTH // 2`).
  - Selo central no topo: `[ IRMÃOS DASSLER · CISÃO DE 1948 ]` com moldura de alta precisão.

---

### 4.4. Módulo HUD-04: Corporate Metric Card (Quadro Comparativo de Marcas)
Apresenta dados de mercado, faturamento, valor e rivalidade entre corporações.

* **Estrutura:**
  - Cabeçalho: `A GÊNESE DE DOIS IMPÉRIOS GLOBAIS` (36pt Bold).
  - Coluna Esquerda: Marca A (Logotipo, Sede, Faturamento, Valor de Mercado).
  - Coluna Direita: Marca B (Logotipo, Sede, Faturamento, Valor de Mercado).
  - Faixa Inferior de Síntese: `O ÓDIO FRATERNAL MAIS LUCRATIVO DA HISTÓRIA MODERNA`.

---

### 4.5. Módulo HUD-05: Title Card de Abertura do Canal
Aparece no encerramento do Ato 1 para chancelar o início formal da narrativa analítica.

* **Design:**
  - Fundo preto absoluto (`#090C10`).
  - Dupla linha dourada central enquadrando o nome `CÓDICE CORPORATIVO`.
  - Subtítulo: `EPISÓDIO 01 · A GUERRA DE ADIDAS E PUMA`.
  - Tagline inferior: `A ANATOMIA DO PODER, DA GANÂNCIA E DOS NEGÓCIOS`.

---

### 4.6. Módulo HUD-06: Card Oficial de Chamada para Ação (CTA Inscreva-se & Curta)
Posicionado estrategicamente no terço inferior da tela para engajamento orgânico sem interrupção agressiva do fluxo narrativo cinematográfico.

* **Filosofia do CTA no Códice Corporativo:**
  Diferente de canais convencionais de YouTube que usam botões berrantes e animações infantis, o Códice Corporativo adota o conceito de **"Adesão ao Dossiê Confidencial"**. O convite à inscrição e ao like é tratado como um pacto de audiência de alta sofisticação.

* **Composição do Componente:**
  1. **Estrutura Autocontida (Sem Faixas Contínuas):** Caixa retangular de vidro fumê (`#0E131A` a 88% de opacidade) com cantos nítidos ou micro-arredondados e contorno em Ouro Códice suave (`#D4AF37` a 45%).
  2. **Faixa Dourada Nobre:** Barra vertical de 5px em Ouro Códice à esquerda.
  3. **Andar 1 (Chancela):** Badge superior com fundo escuro e borda fina: `[ CANAL OFICIAL ]` ou `[ DOSSIÊ CONFIDENCIAL ]` em 10pt Bold Âmbar (`#E5A93C`) acompanhado de ponto de status iluminado.
  4. **Andar 2 (Chamada Principal):** `INSCREVA-SE NO CÓDICE CORPORATIVO` em 16pt Bold Branco Platina (`#F8FAFC`).
  5. **Andar 3 (Engajamento Duplo):** `Deixe seu like e ative o sino para não perder os próximos impérios.` em 12pt Regular Cinza Dossiê (`#94A3B8`).
  6. **Botão de Ação Estilizado (Direita):** Botão retangular ou pílula `INSCREVER-SE` em 12pt Bold Ouro Códice sobre fundo escuro iluminado com borda dourada de alta precisão.

* **Timing de Inserção Recomendado:**
  - **Inserção 1 (Gancho / Transição do Ato 1):** Imediatamente antes da vinheta de abertura (01:25).
  - **Inserção 2 (Mid-Roll / Ponto de Virada no Ato 3):** Após a cisão irreversível dos irmãos (08:15).
  - **Inserção 3 (Fechamento Reflexivo no Ato 5):** No encerramento moral do episódio (15:00).

---

## 🚫 5. DIRETRIZES DE RETIRADA DE ELEMENTOS DE POLUIÇÃO

1. **PROIBIÇÃO DE BARRAS HORIZONTAIS TIPO 'NAVBAR' (Zero Navbar Effect):**
   - **Origem do Problema:** Faixas retangulares translúcidas contínuas que atravessam a tela de ponta a ponta (`x=0` a `x=1920`) conferem a impressão amadora de um menu de navegação de site sobreposto ao vídeo, bloqueando a visão do céu, da arquitetura e das fotografias históricas.
   - **Padrão Obrigatório:** **BARRAS HORIZONTAIS ESTICADAS ESTÃO TERMINANTEMENTE PROIBIDAS.** Todos os elementos de interface (HUDs, badges, selos e CTAs) devem ser **autocontidos** (cards isolados com suas próprias dimensões limitadas ao texto) ou **flutuantes** com sombra projetada direta (*drop-shadow* de 2px no próprio texto e ícones), deixando o restante do frame 100% visível e imersivo.

2. **Sem Legendas Lower-Third no Vídeo:**
   - As legendas automáticas de diálogo foram **removidas dos vídeos**. Isso devolve a escala cinematográfica à imagem, mantendo a tela desobstruída para a atmosfera visual e para os HUDs de alta sofisticação.

3. **Sem Prefixos Metalinguísticos:**
   - Banidas as menções *"FOTO REAL"*, *"FOTO HISTÓRICA"*, *"IMAGEM REAL"*. Os dados apresentados tratam o evento de forma direta e institucional.

---

## 🎥 6. DIRETRIZES DE MOTION GRAPHICS & ANIMAÇÃO

| Efeito | Parâmetro | Descrição |
| :--- | :--- | :--- |
| **Câmera Documental (Ken Burns)** | Zoom Linear 1.00x ➔ 1.05x | Movimento lento e imperceptível que mantém a tensão dramática contínua em fotografias estáticas. |
| **Inversão de Câmera** | Zoom Out 1.05x ➔ 1.00x | Utilizado para revelar a imensidão de cemitérios ou complexos industriais. |
| **Transições entre Atos** | Dip to Black (0.4s) | Corte seco ou fade rápido para preto com pausa dramática no áudio, enfatizando a mudança de capítulo. |
| **Split Screen Dinâmico** | Pastagem Lado a Lado | Adolf e Rudolf ocupam metades espelhadas com color grading dessaturado e iluminação direcionada. |
| **Entrada do CTA** | Slide Up + Fade In (0.5s) | O card de CTA desliza suavemente de baixo para cima com desfoque de movimento, permanece por 6 segundos e sai com Fade Out. |

---

## 📁 7. REGRAS DE IMPLEMENTAÇÃO NO CÓDIGO DO PIPELINE

* O gerador em Python (`scripts/gerar_video_ato1.py`) incorpora este manual através das funções:
  1. `create_hud_overlay()`: Renderiza cards autocontidos e selo superior direito com drop-shadow natural, **sem nenhuma barra retangular contínua horizontal de ponta a ponta**.
  2. `create_cta_overlay()`: Módulo do novo CTA oficial de inscrição e like do Códice Corporativo.
  3. Remoção total de qualquer camada de legenda sobreposta.
  4. Atribuição de assets fotográficos corretos (utilizando `herzogenaurach_aurach_real.jpg` na cena da cidade/fronteira a partir de 00:10s).

---

## 🕵️ 8. PADRÃO OFICIAL DE CAPA DE ABERTURA · MESA FORENSE DO CASO (MODELO MASTER GEMINI 2026)

> **Arquivo de Referência Master Oficial:** `assets/identidade/modelo_referencia_mesa_forense_1080p.jpg`  
> **Status:** Modelo Definitivo Aprovado para Aberturas de Vídeos e Dossiês Investigativos do Canal.

Este padrão estabelece a composição obrigatória para a cena inicial de abertura (00:00 a 00:05) de todos os episódios do canal Códice Corporativo:

```
+-----------------------------------------------------------------------------------+
| [Luminária Latão]                                     [Xícara Café] [Cinzeiro]    |
|   (Luz Âmbar)     [Polaroid 1]   [Polaroid 2]   [Polaroid 3]   [Foto Flagrante]   |
|                   (Círculo Caneta)  (Etiqueta)    (Alvo CEO)      (Setas Vermelhas)|
|                        \             /              |                             |
|       [Bloco Notas]     ==== BARBANTE VERMELHO TENSIONADO ====                    |
|       [Lupa de Latão]          \     |     /           [Evidência #105]           |
|                          [Relatório / Laudo]           (Hardware / Objeto Real)   |
|                          [Carimbo CONFIDENCIAL]                                   |
|                          [Etiqueta EVIDÊNCIA #104]     [Envelopes Manila c/ Fio]  |
+-----------------------------------------------------------------------------------+
```

### 📋 Os 7 Pilares Visuais da Mesa de Investigação:
1. **Ângulo & Atmosfera (Top-Down 75°):**
   - Vista superior zenital de uma mesa de trabalho de detetive / inteligência.
   - Superfície em madeira maciça escura (mogno/carvalho rústico) com iluminação chiaroscuro quente proveniente de um abajur de latão no canto superior esquerdo.
2. **Mural de Suspeitos Conectado (The Evidence Web):**
   - Retratos fotográficos estilo polaroid dos investigados centrais com **círculos vermelhos feitos à mão a caneta/marcador** destacando os rostos.
   - Alfinetes de cabeça vermelha ou azul (pushpins 3D) fixando as fotos.
   - **Fios vermelhos de investigação** tensionados ligando os alfinetes entre si e às provas materiais.
   - Post-its e etiquetas com anotações investigativas autênticas (`SUSPEITO`, `Quem é ela?`, `Envolvidos`).
3. **Flagrantes & Conexões Interpessoais:**
   - Fotografias secundárias menores em ângulo (jantares reservados, reuniões secretas, aparições em palestras/eventos) com setas vermelhas desenhadas à mão apontando para os alvos.
4. **Objeto Material do Caso / Evidência Física:**
   - O hardware, chip, documento original ou peça do caso pousado fisicamente sobre a mesa, acompanhado de **Etiquetas Forenses Numeradas** (`EVIDÊNCIA #104`, `EVIDÊNCIA #105`).
5. **Dossiês e Envelopes de Segurança:**
   - Pastas pardas e envelopes manila com fecho de barbante (string-tie envelopes).
   - Carimbos em tinta carmim envelhecida: `CONFIDENCIAL`, `TOP SECRET`.
6. **Instrumentos de Perícia Forense:**
   - Lupa clássica de vidro com aro dourado de latão e cabo torneado.
   - Bloco de anotações com espiral e caligrafia à mão.
   - Caneta tinteiro executiva preta e dourada, caneta esferográfica e marcador amarelo.
   - Xícara de café e cinzeiro de vidro pesado.
7. **Prompt Base para Reprodução em IA Generativa:**
   - Em novos episódios, utilizar o prompt estruturado com os elementos específicos do novo tema (investigados, ano, empresa e evidência material), mantendo esta mesma paleta cromática e iluminação documental.
