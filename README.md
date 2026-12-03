# 🏛️ Códice Corporativo

> **Sistema Editorial & Linha de Produção para Canal no YouTube**  
> *Storytelling de Negócios, Impérios, Grandes Fraudes e Guerras Corporativas.*  
> *"Um canal começa com um sistema, não com um vídeo."*

---

## 📌 Sobre o Canal
O **Códice Corporativo** é um canal narrado (*faceless*) focado em mini-documentários cinematográficos (12 a 16 minutos) sobre os bastidores de poder, a ascensão de impérios industriais, escândalos bilionários e as rivalidades ferozes que moldaram a economia mundial.

### 🎯 Tese & Posicionamento
* **Público:** Homens e mulheres de 20 a 45 anos interessados em negócios, finanças, história corporativa e curiosidades sobre fortunas e quedas.
* **Promessa:** *"As histórias não contadas, os erros fatais e as quedas dramáticas dos maiores impérios e magnatas do mundo."*
* **Tom de Voz:** Narração envolvente, crítica e fluida em Português do Brasil, sem jargões maçantes, com foco no drama humano e na estratégia.

---

## 🏛️ Os 4 Pilares de Conteúdo

1. **Ascensão & Queda:** Empresas gigantescas que foram à ruína por arrogância ou miopia (ex: Blockbuster, WeWork, Kodak, Panair).
2. **Grandes Fraudes & Escândalos:** Crimes de colarinho branco, manipulações contábeis e ganância sem limites (ex: Theranos, Enron, Parmalat, Americanas).
3. **Guerras de Marcas:** Disputas territoriais brutais entre concorrentes históricos (ex: Adidas vs. Puma, Ferrari vs. Lamborghini, Coca vs. Pepsi).
4. **Bastidores dos Magnatas:** A mente, as obsessões e os métodos implacáveis dos bilionários (ex: Elon Musk, Eike Batista, Steve Jobs, Rockefeller).

---

## 👥 Equipe de Subagents (Esteira de Produção)

O projeto opera com uma linha de produção modular coordenada pelo **Maestro**:

```mermaid
flowchart TD
    User["👤 Direção Geral (Você)"]
    Maestro["🎩 Maestro (Coordenação & Qualidade)"]
    
    subgraph Squad ["Squad Editorial"]
        A1["🔎 Radar (Pesquisa & Fact-Check)"]
        A2["✍️ Cronista (Roteiro & Storytelling)"]
        A3["🎨 Vitrine (Títulos & Thumbnails / CTR)"]
        A4["🎬 Cena (Pesquisa de Imagens & B-Rolls)"]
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

* **🔎 Radar (Pesquisa & Fact-Check):** Monta a linha do tempo factual, valores reais e proteção contra riscos jurídicos.
* **✍️ Cronista (Roteirista):** Estrutura o roteiro cinematográfico em 5 atos com *hooks* hipnóticos de retenção.
* **🎨 Vitrine (Embalagem & CTR):** Desenvolve títulos magnéticos e conceitos de capa com alto contraste.
* **🎬 Cena (Pesquisa de Imagens & B-Rolls):** Garimpa fotos históricas, vídeos de arquivo e gera prompts de IA para recriação visual.
* **🎥 Hermes (Montagem & QA de Vídeo):** Guardião do ritmo de corte dinâmico (8 a 15s), split-screen oficial (50/50), capas capitulares, enquadramento Face-First e mixagem técnica 1080p.
* **🎩 Maestro (Antigravity):** Orquestra o squad, realiza controle de qualidade e consolida os entregáveis.

---

## 📁 Estrutura do Repositório (Arquitetura Organizada por Episódio)

O projeto adota uma arquitetura modular, limpa e padronizada, isolando entregáveis por episódio e centralizando configurações e documentação:

```text
codice-corporativo/
├── README.md                           # Apresentação do canal e documentação geral
├── AGENTS.md                           # Diretrizes dos agentes e subagents
├── sync.bat                            # Atalho Windows para sincronização completa (Git + Drive)
├── config/                             # Configurações do ambiente de trabalho
│   ├── .env / .env.example             # Variáveis de ambiente
│   ├── credentials/                    # Chaves de acesso OAuth2 (Drive e YouTube) - gitignored
│   │   ├── client_secrets.json
│   │   ├── token.json
│   │   └── token_drive.json
│   └── maestri/                        # Canvas e templates de orquestração Maestri
├── docs/                               # Memória operacional, tutoriais e diretrizes
│   ├── MEMORY_CRONOGRAMA_E_STATUS.md   # Catálogo geral e grade oficial de publicação
│   ├── TUTORIAL_OPERACIONAL_AUTOMACAO_COMPLETA.md
│   ├── CONFIGURACOES_E_CHAVES_SEGURAS.md
│   ├── MANUAL_IDENTIDADE_VISUAL_RED_EDITION.md
│   └── ...
├── episodios/                          # Acervo de entregáveis organizado por episódio
│   ├── ep01_adidas_vs_puma/            # {video, roteiros, showcase, thumbnails}
│   ├── ep02_ferrari_vs_lamborghini/    # {video, pdf, roteiros, showcase, thumbnails}
│   ├── ep03_a_queda_da_theranos/       # {video, pdf, roteiros, showcase, thumbnails}
│   ├── ep04_netflix_vs_blockbuster/    # {video, pdf, roteiros, thumbnails}
│   ├── ep05_o_hack_do_gta_6/           # {video, pdf, roteiros, showcase, thumbnails}
│   ├── ep06_a_espia_que_derrubou_a_nvidia/ # {video, pdf, roteiros, showcase, thumbnails}
│   ├── ep07_a_recusa_de_2_bilhoes_ea_vs_take_two/ # {video, pdf, roteiros, showcase, thumbnails}
│   ├── ep08_sony_vs_nintendo/          # {video, pdf, roteiros, showcase, thumbnails}
│   ├── ep09_a_morte_da_kodak/          # {video, pdf, roteiros, showcase, thumbnails}
│   └── ep10_a_dinastia_gucci/          # {pdf, showcase, imagens, capas}
├── tools/                              # Automações gerais (YouTube, Drive, Discord, Sync)
├── scripts/                            # Scripts de renderização e automações de mídia
├── producao/                           # Pipelines de montagem e cortes
├── dossies/                            # Dossiês factuais e pesquisas históricas
├── roteiros/                           # Roteiros em 5 atos com marcações de áudio
├── embalagens/                         # Estratégias de títulos e testes de CTR
└── assets/                             # Identidade visual, banners, marcas d'água e áudios
```

---

## 🛠️ Ferramentas de Automação Conectadas

### 1. 🤖 Discord Boss Bot (`tools/discord_boss_bot.py`)
Permite interagir e comandar a esteira de produção e o Antigravity diretamente pelo Discord (DM ou menção `@Boss`).

### 2. 📁 Google Drive Manager (`tools/google_drive_manager.py`)
Sincroniza automaticamente os pacotes finalizados de cada episódio (vídeo 1080p, thumbnail oficial, roteiro e metadados) dentro da pasta raiz oficial **Códice Corporativo** no Google Drive.

### 3. 📺 YouTube Data API v3 (`tools/youtube_uploader.py`)
Módulo seguro para gerenciar o canal [@codicecorporativo](https://www.youtube.com/@codicecorporativo), atualizar descrição e fazer uploads de vídeos em modo `unlisted` ou agendado com metadados e tags.

---

## 🚀 Status dos Portões de Aprovação
- [x] **Gate A · Fundação:** Brief aprovado (nicho de negócios/fraudes).
- [x] **Gate B · Evidência:** Inteligência de mercado e validação de alto RPM realizada.
- [x] **Gate C · Arquitetura:** Nome definido (*Códice Corporativo*), pilares e fórmula de roteiro aprovados.
- [x] **Gate D · Preparação:** Squad, papéis (roles), esteira e canvas Maestri configurados.
- [x] **Gate E · Piloto & Produção:** Produção cinematográfica completa dos 5 Atos de *Adidas vs Puma* concluída, Master unificado renderizado, pacote visual (Capa de Documentário e Miniatura CTR) finalizado, e episódio oficial agendado com sucesso no YouTube [@codicecorporativo](https://www.youtube.com/@codicecorporativo).
- [x] **Gate E2 · Episódio 02 (Ferrari vs. Lamborghini):** Produção cinematográfica completa dos 5 Atos de *Ferrari vs. Lamborghini: A Vingança dos Tratores* finalizada, 16 cenas geradas em áudio e vídeo com motion graphics, Vídeo Master unificado (`episodio02_master_completo.mp4`, 12m37s, 1080p 24fps), Capa de Documentário e Miniatura oficial de alto CTR geradas e aprovadas.
- [x] **Gate E10 · Episódio 10 (A Dinastia Gucci):** Roteiro Visual Forense Master com 5 Atos, capas periciais individuais para cada capítulo, identidade HUD investigativa e design sonoro tático finalizado e sincronizado no Google Drive.
