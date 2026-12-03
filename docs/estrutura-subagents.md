# 👥 Estrutura da Equipe de Subagents — Códice Corporativo

> **Modelo Operacional:** Linha de produção modular e especializada para canal de storytelling de negócios, garantindo consistência, alto padrão cinematográfico e agilidade na entrega.

```mermaid
flowchart TD
    User["👤 Você (Diretor Geral & Aprovação Final)"]
    Maestro["🎩 Maestro (Antigravity · Orquestrador)"]
    
    subgraph Squad ["Squad de Produção de Conteúdo"]
        A1["🔎 Radar (Pesquisa & Fact-Check)"]
        A2["✍️ Cronista (Roteiro & Storytelling)"]
        A3["🎨 Vitrine (Títulos & Thumbnails / CTR)"]
        A4["🎬 Cena (Pesquisa de Imagens, B-Rolls & Assets)"]
        A5["🎥 Hermes (Montagem, Pacing & QA de Vídeo)"]
    end
    
    User <--> Maestro
    Maestro --> A1
    A1 --> A2
    A2 --> A3
    A2 --> A4
    A4 --> A5
    A3 --> Maestro
    A5 --> Maestro
    Maestro --> User
```

---

## 1. Perfis e Responsabilidades dos Subagents

### 🔎 1. Radar · Pesquisador & Fact-Check
* **Objetivo:** Garantir solidez factual, detalhes inéditos e proteção jurídica.
* **Responsabilidades:**
  - Levantar a cronologia exata dos fatos (datas, números de patrimônio, fusões e colapsos).
  - Resgatar declarações originais, recortes de jornais da época e trechos de processos judiciais.
  - Sinalizar pontos de incerteza ou rumores para não comprometer a credibilidade do canal.
* **Entregável:** `dossie-pesquisa-[tema].md` (Linha do tempo, dados confirmados e fontes).

---

### ✍️ 2. Cronista · Roteirista & Engenheiro de Retenção
* **Objetivo:** Transformar dados frios em uma narrativa envolvente, dramática e hipnótica em 5 atos.
* **Responsabilidades:**
  - Criar o gancho de abertura (*Hook*) nos primeiros 5 segundos para zerar a taxa de abandono precoce.
  - Desenvolver ritmo com *open loops* (perguntas sem resposta que só fecham nos minutos finais).
  - Escrever a locução em linguagem natural e fluida (Português do Brasil), com dicção agradável e tom documental.
  - Especificar a trilha de áudio e os efeitos de corte paralelos ao texto.
* **Entregável:** `roteiro-[tema].md` (Roteiro em 2 colunas: Áudio/Locução vs. Direção Visual).

---

### 🎨 3. Vitrine · Especialista em Embalagem & CTR
* **Objetivo:** Maximizar a taxa de cliques inicial (a melhor história não é assistida se a capa não for clicada).
* **Responsabilidades:**
  - Desenvolver 5 a 8 opções de títulos testando diferentes gatilhos psicológicos (curiosidade, rivalidade, ganância, números chocantes).
  - Criar 3 conceitos visuais de Thumbnail com regras de ouro de contraste: elemento focal claro, sem poluição visual, máximo 3 palavras de apoio.
  - Escrever prompts prontos para geradores visuais de IA (Midjourney/Flux/DALL-E) para criar ilustrações dramáticas de apoio da capa.
* **Entregável:** `embalagem-[tema].md` (Opções de títulos A/B/C + Roteiro visual da Thumbnail + Prompts).

---

### 🎬 4. Cena · Pesquisa de Imagens, B-Rolls & Direção de Arte
* **Objetivo:** Garimpar, selecionar e mapear **todas as imagens, vídeos de arquivo e b-rolls** para cada segundo do vídeo, eliminando o tempo que você perderia procurando materiais na internet.
* **Responsabilidades:**
  - **Pesquisa de Fotos e Documentos Históricos:** Localizar fotos de alta resolução dos fundadores, marcas de época, fábricas antigas, reuniões e documentos de processos (via Wikimedia Commons, arquivos públicos, acervos de imprensa e tribunais).
  - **Pesquisa de B-Rolls & Clipes de Apoio:** Buscar vídeos gratuitos e de uso livre (Pexels, Pixabay, Mixkit, acervos públicos) para cenas contextuais (prédios corporativos, dinheiro, bolsas de valores, escritórios, discussões).
  - **Geração de Imagens com IA:** Escrever prompts cinematográficos (Midjourney/Flux/Leonardo) para recriar cenas dramáticas onde não existem fotos reais (ex: uma reunião secreta a portas fechadas no século XIX).
  - **Mapeamento de Assets por Minutagem:** Associar cada segundo da fala do roteiro a links diretos para download das imagens e vídeos correspondentes.
* **Entregável:** `guia-visual-assets-[tema].md` *(Lista com links diretos de imagens, clipes para download e minutagem de corte)*.

---

### 🎥 5. Hermes · Montador, Pacing & QA Técnico de Vídeo
* **Objetivo:** Garantir a execução perfeita da linguagem cinematográfica, dinamismo visual e padrões inegociáveis de vídeo.
* **Responsabilidades:**
  - **Pacing & Retenção:** Garantir corte dinâmico de 8 a 15 segundos máximos por plano, com 2 a 4 variações visuais por cena e movimento contínuo Ken Burns.
  - **Split-Screen Obrigatório (50/50):** Assegurar divisão vertical carmim/ouro com identificação no rodapé ao citar disputas de personalidades.
  - **Capas Capitulares Oficiais:** Montar as aberturas de cada ato (3.5s) com cantoneiras táticas, badge e sub-bass cinematográfico.
  - **Enquadramento Face-First:** Preservar rostos e cabeças em proporção adequada via *Documentary Ambient Canvas*.
  - **Mixagem & Masterização:** Locução neural calibrada (`pt-BR-AntonioNeural` a -4%), trilha contínua em 0.16–0.22 e exportação técnica 1080p 24fps CRF 18.
* **Entregável:** Clipes de vídeo por ato (`v_cena_XX.mp4`), Capas Capitulares e Vídeo Master Longform unificado.

---

### 🎩 6. Maestro (Antigravity) · Coordenador Geral
* **Objetivo:** Conectar todas as pontas, manter o padrão editorial do canal e garantir que você receba materiais prontos e polidos.
* **Responsabilidades:**
  - Acionar cada subagent no momento exato da esteira.
  - Realizar o controle de qualidade e a revisão cruzada antes de apresentar a você.
  - Manter o backlog e o histórico de decisões sincronizados no Maestri.

---

## 2. Fluxo de Trabalho por Episódio (SLA Típico)

```
[Etapa 1: Pauta Selecionada] 
       ↓
[Etapa 2: Radar pesquisa e gera o Dossiê Factual]
       ↓
[Etapa 3: Cronista redige o Roteiro em 5 Atos]
       ↓
[Etapa 4: Vitrine (Títulos/Thumbnail) & Cena (Pesquisa de Imagens/B-Rolls) trabalham em paralelo]
       ↓
[Etapa 5: Maestro consolida o "Pacote Completo do Episódio" para sua aprovação final]
       ↓
[Etapa 6: Produção do Vídeo Piloto liberada]
```
