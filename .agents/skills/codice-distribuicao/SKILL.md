---
name: codice-distribuicao
description: >-
  Curadoria de miniaturas de alta conversão (CTR), gestão de grade semanal, empacotamento, upload estruturado no Google Drive e agendamento oficial no YouTube.
  Use quando for gerar ou selecionar miniaturas de confronto arquetípico 50/50, realizar upload na nuvem, agendar vídeos via API do YouTube ou atualizar a grade de publicação em MEMORY.md.
---

# 🚀 Skill: Distribuição, Miniaturas de Alto CTR & Nuvem · Códice Corporativo

Esta skill documenta as diretrizes de publicação, curadoria visual de capas, segurança de credenciais e empacotamento na nuvem do **Códice Corporativo**.

---

## 1. 🎯 Miniaturas de Duelo & Confronto Arquetípico 50/50 (Regra 10)

O algoritmo do YouTube prioriza conflito arquetípico polarizado e clareza visual instantânea no feed mobile.

### A. Anatomia da Miniatura de Confronto:
* **Composição Split-Screen Polarizado (50% / 50%):**
  * **Lado A (O Criador / Ícone / Gênio):** Iluminação fria (Azul Apple/Ciano ou Prateado), enquadramento imponente, badge de legado (`O ORIGINAL`, `CRIOU O IPHONE`).
  * **Lado B (A Cópia / Farsa / Golpista / Rival):** Iluminação dramática (Vermelho Carmim/Sangue), semblante tenso ou derrotado, badge de consequência (`11 ANOS DE PRISÃO`, `FALÊNCIA TOTAL`).
  * **Centro de Colisão:** Linha luminosa de choque dividindo as duas faces verticalmente.
* **Tipografia 3D de Impacto Brutal:**
  * Linha 1: Palavra A (Branco Puro) + **VS** (Amarelo Hi-Vis `#FFEA00` com extrusão 3D e sombra de 10px) + Palavra B (Vermelho Fogo 3D). Exemplo: `GÊNIO VS GOLPISTA`, `TOURO VS CAVALO`.
  * Linha 2 (Hook Complementar): Branco Puro, caixa alta, fonte ultra-bold sem serifa (*Bebas Neue*, *Impact*, *Montserrat Black*).
  * Tag Superior Tática: `HISTÓRIA REAL` ou `CONFIDENCIAL` no topo superior esquerdo.

### B. Três Variantes de Teste A/B/C Obrigatórias:
1. **Opção A (Confronto Arquetípico):** Duelo direto face a face 50/50.
2. **Opção B (Curiosidade Extrema):** Detalhe forense, documento vazado, protótipo proibido ou objeto da discórdia com elemento de interrogação/segredo.
3. **Opção C (Arte Estilizada / Vetorial):** Estilo pôster cinematográfico retrofuturista ou arte editorial limpa.

---

## 2. 🔑 Isolamento Rigoroso de Escopos OAuth (Regra 9 & Regra 11)

* **NUNCA MISTURAR TOKENS DE YOUTUBE E GOOGLE DRIVE.** Contas de Marca do YouTube causam erro `servicerestricted` caso solicitem escopos de Drive.
* **Arquitetura de Tokens em `config/credentials/`:**
  * `token.json`: Exclusivo para o YouTube da Conta de Marca **Códice Corporativo** (`@codicecorporativo`, ID: `UCh0XXlS1_w84DDPtSw47ctQ`), escopos `youtube.upload` e `youtube.force-ssl`.
  * `token_drive.json`: Exclusivo para o Google Drive da conta administradora da pasta compartilhada.
* **Segurança no Git:** Ambas as credenciais estão no `.gitignore` e blindadas localmente.

---

## 3. ☁️ Estrutura de Upload no Google Drive (`tools/google_drive_manager.py`)

Todo episódio finalizado deve ser enviado para sua pasta oficial no Drive seguindo a árvore padronizada:
```text
Códice Corporativo/
└── EP XX - <Título do Episódio>/
    ├── 01_MASTER_FINAL_1080P/
    │   └── Master_EpXX_1080p24.mp4
    ├── 02_ROTEIRO_VISUAL_PDF/
    │   └── 01_Roteiro_Visual_Diagramado_EpXX.pdf
    ├── 03_THUMBNAILS_OFICIAIS/
    │   ├── thumbnail_epXX_youtube.jpg (Oficial promovida)
    │   ├── opcao_a_confronto.jpg
    │   ├── opcao_b_curiosidade.jpg
    │   └── opcao_c_estilizada.jpg
    ├── 04_SHOWCASE_HTML/
    │   └── 02_Showcase_Interativo_EpXX.html
    └── 05_SHORT_VERTICAL_9x16/
        └── Short_EpXX_9x16.mp4
```

---

## 4. 📅 Gestão de Grade & Agendamento no YouTube (Regra 18)

1. **Agendamento via API (`tools/youtube_uploader.py`):**
   * Configurar privacidade como `private` com `publishAt` definido de acordo com o calendário editorial (ex: Quinta-feira às 18:00 ou Domingo às 19:00).
   * Inserir minutagem dos 5 Atos na descrição para gerar capítulos automáticos do YouTube.
   * Adicionar cards e telas finais remetendo aos episódios cruzados correlatos.
2. **Atualização Central de Memória:**
   * Registrar a publicação, URL de visualização, ID do vídeo e data no arquivo [`docs/MEMORY_CRONOGRAMA_E_STATUS.md`](file:///C:/Users/95661913249/Documents/Pessoal/youtube/codice-corporativo/docs/MEMORY_CRONOGRAMA_E_STATUS.md).
