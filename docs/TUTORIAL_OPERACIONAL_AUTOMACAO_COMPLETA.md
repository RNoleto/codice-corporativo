# 🏛️ Guia Operacional Mestre: Automação Completa do Canal Códice Corporativo

> **Documento Oficial de Engenharia & Operações**  
> *Antigravity, Maestri Canvas, Discord Bot, YouTube Data API v3 e Google Drive Cloud Pipeline.*  
> *Canal Oficial:* [@codicecorporativo](https://www.youtube.com/@codicecorporativo)  
> *Conta Central:* `devnoleto@gmail.com`  
> *Pasta Raiz Google Drive:* [Códice Corporativo](https://drive.google.com/drive/folders/1ufoVlHhIWPzewYaC6kKw58lPJCyRZaOC)

---

## 📑 Índice
1. [Visão Geral da Arquitetura & Fluxo Operacional](#1-visão-geral-da-arquitetura)
2. [Configuração & Operação do Discord Boss Bot](#2-discord-boss-bot)
3. [Automação do YouTube (YouTube Data API v3)](#3-automação-do-youtube)
4. [Automação do Google Drive (Google Drive API)](#4-automação-do-google-drive)
5. [Configurações no Maestri Canvas](#5-configurações-no-maestri-canvas)
6. [Engine de Renderização de Vídeo & Áudio (Python + FFmpeg)](#6-engine-de-renderização-de-vídeo--áudio)
7. [Checklist de Execução para Novos Episódios](#7-checklist-de-execução-para-novos-episódios)

---

## 1. Visão Geral da Arquitetura

O canal **Códice Corporativo** opera com uma esteira 100% automatizada e desacoplada, permitindo que a produção ocorra localmente com controle total, sem necessidade de publicar diretamente no YouTube antes de sua revisão pessoal:

```mermaid
flowchart TD
    User["👤 Criador / Você"] -->|Comandos| Discord["🤖 Discord Boss Bot (@Boss)"]
    User -->|Interação Visual| Maestri["🎨 Maestri Spatial Canvas"]
    
    subgraph Workspace ["Máquina Local / Antigravity"]
        Maestro["🎩 Boss / Maestro"]
        Radar["🔵 Radar (Fact-Checking)"]
        Cronista["🟣 Cronista (Roteiro 5 Atos)"]
        Vitrine["🟡 Vitrine (Thumbnails / CTR)"]
        Cena["🟢 Cena (Imagens de Acervo)"]
        Engine["⚙️ Engine Vídeo (Pillow + FFmpeg)"]
    end
    
    Maestri <--> Workspace
    Discord <--> Workspace
    
    Engine --> Package["📦 Pacote do Episódio (Vídeo, Capa, Roteiro, Metadados)"]
    
    subgraph Cloud ["Google Cloud Ecosystem"]
        GDrive["📁 Google Drive (Pasta 'Códice Corporativo')"]
        YouTube["📺 YouTube Channel (@codicecorporativo)"]
    end
    
    Package -->|Upload Automático via API| GDrive
    GDrive -.->|Publicação Opcional / Revisada| YouTube
```

---

## 2. Discord Boss Bot

O **Boss Discord Bot** conecta o Antigravity diretamente ao seu Discord pessoal ou servidor, permitindo acionar a equipe, solicitar pautas, pedir revisões e disparar renderizações pelo celular ou computador.

### 2.1. Arquitetura do Bot
* **Script Principal:** `tools/discord_boss_bot.py`
* **Biblioteca:** `discord.py` (assíncrono)
* **Ponte Antigravity:** Executa o CLI `agy` em modo contínuo (`--mode auto --continue -p ...`).

### 2.2. Como foi configurado:
1. **Discord Developer Portal:**
   * Aplicação criada em: [Discord Developer Portal](https://discord.com/developers/applications).
   * Aba **Bot**: Token secreto gerado.
   * **Intents Obrigatórios Habilitados:** `MESSAGE CONTENT INTENT` (Permite ler mensagens e responder).
2. **Armazenamento Seguro do Token:**
   * O token fica salvo no arquivo `.env` na raiz do projeto:
     ```bash
     DISCORD_BOT_TOKEN="SEU_TOKEN_AQUI"
     ```
   * O `.env` está estritamente protegido no `.gitignore` para nunca ser enviado ao GitHub.
3. **Execução:**
   ```powershell
   python tools/discord_boss_bot.py
   ```
   *O bot roda em segundo plano e notifica nos canais quando está online.*
4. **Comandos Úteis:**
   * `@Boss [sua ordem aqui]` — Envia uma instrução direta ao Boss no canal.
   * Mensagem Direta (DM) para o bot — Conversa privada e execução de tarefas.
   * `!status` — Verifica a conexão com o repositório.

---

## 3. Automação do YouTube

Permite gerenciar metadados do canal e realizar uploads de vídeos em modo rascunho/não-listado com títulos, descrições, tags e capas automáticas.

### 3.1. Configuração no Google Cloud Console:
1. **Projeto Criado:** `Codice-Corporativo-YouTube` no [Google Cloud Console](https://console.cloud.google.com/).
2. **API Ativada:** `YouTube Data API v3`.
3. **Tela de Consentimento OAuth (OAuth Consent Screen):**
   * Tipo: **Externo** (*External*).
   * Status: **Em teste** (*Testing*) — Não requer verificação, domínio, logo nem políticas de privacidade.
   * **Usuário de Teste Adicionado:** `devnoleto@gmail.com` (Permite autenticação sem erro 403).
4. **Credenciais:**
   * Tipo: **ID do cliente OAuth** > **Aplicativo para computador** (*Desktop app*).
   * Arquivo baixado: `client_secrets.json`.
5. **Token Gerado:**
   * Na primeira execução de `tools/youtube_uploader.py`, o navegador solicita permissão uma única vez.
   * O token de acesso e refresh foi gerado e salvo em `token.json`.

### 3.2. Script `tools/youtube_uploader.py`:
* **Verificar Canal Conectado:**
  ```powershell
  python tools/youtube_uploader.py --verify
  ```
* **Atualizar Descrição Oficial (Sobre) do Canal:**
  ```powershell
  python tools/youtube_uploader.py --update-channel-desc "Seu texto aqui (máx 1000 caracteres)"
  # Ou a partir de um arquivo:
  python tools/youtube_uploader.py --desc-file assets/descricao_final.txt
  ```
* **Upload Completo com Resumo e Thumbnail:**
  ```powershell
  python tools/youtube_uploader.py --upload "video_ato2_adidas_vs_puma.mp4" --title "Adidas vs Puma · Ep 01" --desc "Descrição completa com capítulos" --thumb "producao/ato2/imagens/capa_ato2.jpg" --privacy unlisted
  ```

---

## 4. Automação do Google Drive

Permite que todo o conteúdo finalizado (vídeos pesados, capas, roteiros e textos) seja enviado para a sua nuvem no Google Drive de forma categorizada por episódio.

### 4.1. Configuração no Google Cloud Console:
1. **API Ativada:** `Google Drive API` (ativada no mesmo projeto do YouTube).
2. **Escopo OAuth:** `https://www.googleapis.com/auth/drive`.
3. **Pasta Raiz Oficial:**
   * **Nome:** `Códice Corporativo`
   * **ID da Pasta:** `1ufoVlHhIWPzewYaC6kKw58lPJCyRZaOC`
   * **Link Direto:** [https://drive.google.com/drive/folders/1ufoVlHhIWPzewYaC6kKw58lPJCyRZaOC](https://drive.google.com/drive/folders/1ufoVlHhIWPzewYaC6kKw58lPJCyRZaOC)

### 4.2. Script `tools/google_drive_manager.py`:
* **Conectar e Validar a Pasta Raiz:**
  ```powershell
  python tools/google_drive_manager.py --verify
  ```
* **Enviar Pacote Completo de Episódio:**
  ```powershell
  python tools/google_drive_manager.py --upload-episode "01 - Adidas vs Puma - A Guerra dos Irmaos Dassler" --video "video_ato2_adidas_vs_puma.mp4" --thumb "producao/ato2/imagens/capa_ato2.jpg" --roteiro "roteiros/roteiro-adidas-vs-puma.md" --meta "embalagens/embalagem-adidas-vs-puma.md"
  ```
* **Comportamento Automático:**
  * Cria automaticamente a subpasta do episódio dentro de `Códice Corporativo`.
  * Realiza upload em partes de 5MB com barra de progresso em tempo real (`0%` a `100%`).
  * Retorna o link direto da pasta criada na nuvem.

---

## 5. Configurações no Maestri Canvas

O Maestri é o painel de controle espacial onde agentes, terminais e navegadores operam lado a lado.

### 5.1. Nós Conectados no Canvas:
* **Terminais dos Agentes:**
  * **Boss (Maestro):** Direção geral, compilação e despacho.
  * **Radar:** Dossiês factuais e pesquisa de balanços (`dossies/`).
  * **Cronista:** Roteiros em 5 atos (`roteiros/`).
  * **Vitrine:** Embalagem, títulos de alto CTR e prompts de capa (`embalagens/`).
  * **Cena:** Imagens históricas em alta resolução e guias visuais (`assets/`).
* **Portais de Navegação (Browser Nodes):**
  * `"Preview Vídeo Ato 1"`: Player de comparação local (`player_ato1.html`) que roda direto no canvas com suporte a Ato 1 e Ato 2.
  * `"Roteiro Adidas vs Puma"`: Página interativa com o roteiro completo e galeria seletora de capas dos 5 atos (`a-guerra-dos-irmaos-dassler-adidas-vs-puma.html`).
  * `"Login YouTube / Google Drive"`: Visualizador direto da pasta de episódios no Google Drive e do YouTube Studio.
* **Notas de Quadro:**
  * *Brief & Anotações*
  * *Equipe de Subagents*
  * *Sugestões de Piloto*

---

## 6. Engine de Renderização de Vídeo & Áudio

Diferente de ferramentas genéricas, o canal conta com uma **engine de renderização proprietária em Python** (`scripts/gerar_video_ato1.py`, `scripts/gerar_video_ato2.py`), integrando **Pillow**, **NumPy** e **FFmpeg**.

### 6.1. Recursos Gráficos & Efeitos:
1. **Capa / Title Card de Abertura do Ato:**
   * Exibição nos primeiros 3.5 segundos com *fade-in*, micro-zoom *Ken Burns* contínuo e *fade-out* suave.
   * Narração com silêncio prévio milimétrico para iniciar a fala exatamente em `t = 3.5s`.
   * Trilha ambiente com sintetizador de impacto sonoro (*sub-bass boom* com decaimento exponencial de 58Hz para 40Hz).
2. **Enquadramento de Rosto Inteligente (`focus_y="top"` e `anchor_y="top"`):**
   * Algoritmo de posicionamento superior com folga de respiração (*headroom*), garantindo que os rostos de figuras históricas nunca fiquem cortados pela proporção 16:9.
3. **Marca D'água Dinâmica (`CÓDICE CORPORATIVO`):**
   * Oculta durante a capa de abertura.
   * Surge com opacidade 100% nos primeiros segundos da Cena 01 e transiciona suavemente (*ease-out*) para opacidade sutil (~0.28).
   * **Sem barra preta no topo:** Renderizada diretamente sobre os frames com sombra multidirecional direta.
4. **HUDs Históricos Animados (Glassmorphism Ônix & Dourado):**
   * Badges de época e contexto que deslizam no eixo X com curvas de amortecimento suaves.

---

## 7. Checklist de Execução para Novos Episódios

Para produzir e arquivar os próximos episódios do canal, siga este fluxo padrão:

1. **Definir Tema no Discord ou Maestri:**
   * Mensagem para o bot: `@Boss produzir dossiê sobre [Tema]`.
2. **Execução do Squad:**
   * Radar gera `dossie-[tema].md`.
   * Cronista gera `roteiro-[tema].md`.
   * Vitrine gera títulos e prompt de capa.
   * Cena localiza fotos históricas de alta resolução.
3. **Geração de Áudio (TTS):**
   * Rodar o gerador de narração neural para salvar as falas por cena.
4. **Composição da Capa do Ato:**
   * Rodar `scripts/compor_capa_ato[N].py` para unir arte e tipografia *Cinzel*.
5. **Renderização do Vídeo:**
   * Rodar `python scripts/gerar_video_ato[N].py`.
   * Conferir no portal `"Preview Vídeo Ato 1"`.
6. **Sincronização com o Google Drive:**
   * Executar:
     ```powershell
     python tools/google_drive_manager.py --upload-episode "0X - Nome do Episodio" --video "video_final.mp4" --thumb "capa.jpg" --roteiro "roteiro.md" --meta "embalagem.md"
     ```
   * O pacote estará instantaneamente disponível e seguro na sua pasta do Google Drive!

---
*Códice Corporativo · Sistema Editorial e Automação de Produção*
