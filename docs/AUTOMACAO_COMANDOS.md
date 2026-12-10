# ⚡ Guia de Comandos de Automação · DevNoleto YouTube Studio

> Comandos CLI diretos para rodar no terminal **sem gastar tokens de agentes** em tarefas repetitivas (agendamento no YouTube, execução da esteira, criação de novos episódios, sincronização GitHub/Drive e status do estúdio).

---

## 📋 Resumo Rápido dos Comandos

| Comando | O que faz |
| :--- | :--- |
| `python _studio/scripts/agendar_youtube.py` | Sobe e agenda **Master 16:9 + Short 9:16** no YouTube (horário BRT convertido para UTC automaticamente) |
| `python tools/studio/rodar_esteira.py` | Executa a esteira em **modo enxuto** por padrão (sem HTML/PDF e Drive `--lite`; use `--com-pdf` / `--full-drive` se precisar) |
| `python tools/studio/indice_episodios.py` | Gera o índice canônico de episódios e remove duplicatas vazias (nunca com conteúdo) |
| `python tools/studio/registro_assets.py` | Gera o registro de ativos com origem, md5 e status de licença |
| `python tools/studio/check_creditos.py --ep 07` | Gate de créditos/licenças antes do upload; falha se faltar metadado |
| `python tools/studio/upload_drive.py` | Sobe ao Drive apenas os **entregáveis finais** (`--lite` padrão) ou tudo (`--full`) |
| `python _studio/scripts/novo_episodio.py` | Cria estrutura completa de pastas, ficha técnica e roteiro base de um novo episódio |
| `python _studio/scripts/studio_sync.py` | Sincroniza GitHub (`dev` e `main`), Google Drive e backup de credenciais |
| `python _studio/scripts/studio_status.py` | Mostra o status consolidado de todos os canais, episódios e Git |

---

## 1. 🚀 Agendar Vídeo + Short no YouTube (`agendar_youtube.py`)

Detecta automaticamente o Master MP4, Thumbnail (`opcaoA`), Short 9:16, Capa do Short, descrição e título a partir da pasta do episódio, usando a credencial isolada do canal escolhido (`@foradoroteiro` ou `@codicecorporativo`).

### Flags disponíveis
- `--canal`: `fdr` (Fora do Roteiro) ou `codice` (Códice Corporativo)
- `--ep`: número do episódio (ex: `6` ou `06`)
- `--master "YYYY-MM-DD HH:MM"`: data/hora de publicação no **horário de Brasília (BRT)** para o vídeo principal
- `--short "YYYY-MM-DD HH:MM"`: data/hora BRT para o Short `9:16`
- `--only`: `both` (padrão), `master` ou `short`
- `--titulo "..."`: sobrescreve o título extraído do roteiro/metadata
- `--dry-run`: **simula** e mostra exatamente quais arquivos, títulos e horários UTC serão usados, sem enviar nada

### Exemplos — Fora do Roteiro (`@foradoroteiro`)
```powershell
# 1) Simular agendamento do EP 06 (Guts · Berserk) antes de enviar
python _studio/scripts/agendar_youtube.py --canal fdr --ep 06 --master "2026-12-05 19:00" --short "2026-12-06 12:00" --dry-run

# 2) Agendar oficialmente Master + Short do EP 06
python _studio/scripts/agendar_youtube.py --canal fdr --ep 06 --master "2026-12-05 19:00" --short "2026-12-06 12:00"

# 3) Agendar apenas o Short com título customizado
python _studio/scripts/agendar_youtube.py --canal fdr --ep 06 --only short --short "2026-12-06 12:00" --short-titulo "Por Que Guts Nunca Quebrou #shorts"
```

### Exemplos — Códice Corporativo (`@codicecorporativo`)
```powershell
# 1) Simular agendamento do EP 10
python _studio/scripts/agendar_youtube.py --canal codice --ep 10 --master "2026-12-07 18:00" --dry-run

# 2) Agendar apenas o vídeo principal do EP 10
python _studio/scripts/agendar_youtube.py --canal codice --ep 10 --only master --master "2026-12-07 18:00"
```

> **Dica:** Para personalizar título, descrição e tags sem passar flags longas, crie um arquivo `metadata_yt.json` dentro da pasta do episódio (`title`, `short_title`, `description`, `tags`, `short_tags`).

---

## 2. 🏭 Executar a Esteira Completa (`rodar_esteira.py`)

Roda todas as etapas disponíveis para o episódio em sequência (`curar` → `clipes` → `capas` → `thumbs` → `html` → `pdf` → `tts` → `master` → `prep_short` → `short` → `creditos` → `drive` → `sync`).

### Gate de créditos (novo)

A etapa `creditos_apply` roda `aplicar_creditos.py` e joga os campos preenchidos de `creditos/CREDITOS_EPXX.csv` nos manifests; a etapa `creditos` roda `check_creditos.py` e falha se algum ativo ainda não tiver origem, titular/licença, crédito e base de uso. Para episódios já publicados ou reexecuções legadas, use `--legacy` para pular ambas:

```powershell
# Novo episódio: o gate roda antes do Drive
python tools/studio/rodar_esteira.py --ep 07 --sync

# Episódio já publicado / reexecução legada: pula o gate
python tools/studio/rodar_esteira.py --ep 06 --legacy --sync
```

O gate valida os manifests (`acervo_final*/manifest.json` e manifests flat do Códice), não a planilha humana. A planilha `creditos/CREDITOS_EPXX.csv` é o checklist de preenchimento. O agendador (`agendar_youtube.py`) também roda o gate antes de enviar; `--skip-credit-check` é exclusivo para episódios legados.

### Exemplos — Fora do Roteiro (`@foradoroteiro`)
```powershell
# Ver quais etapas serão executadas no EP 06 (sem rodar)
python _studio/scripts/rodar_esteira.py --canal fdr --ep 06 --sync --dry-run

# Rodar do zero até o sync no Drive/GitHub
python _studio/scripts/rodar_esteira.py --canal fdr --ep 06 --sync

# Retomar apenas a partir do TTS pulando o PDF
python _studio/scripts/rodar_esteira.py --canal fdr --ep 06 --from tts --skip pdf --sync
```

### Exemplos — Códice Corporativo (`@codicecorporativo`)
```powershell
# Ver etapas automáticas disponíveis para o EP 10
python _studio/scripts/rodar_esteira.py --canal codice --ep 10 --dry-run

# Rodar curadoria, capas, upload no Drive e sync geral
python _studio/scripts/rodar_esteira.py --canal codice --ep 10 --sync
```

---

## 3. 📁 Criar Estrutura de Novo Episódio (`novo_episodio.py`)

Cria todas as subpastas (`acervo_bruto`, `acervo_final`, `capas`, `clipes_curtos`, `narracao`, `renders`, `roteiro`, `short`, `showcase`, `thumbnails`), ficha técnica em `docs/`, roteiro base e a pasta `creditos/` com `CREDITOS_EPXX.csv` e `LEIA-ME.md` para o checklist de direitos.

### Exemplos nos 2 Canais
```powershell
# Fora do Roteiro (@foradoroteiro)
python _studio/scripts/novo_episodio.py --canal fdr --ep 07 --slug "vinland_saga_thorfinn" --titulo "O Que Acontece Quando a Vingança Acaba"

# Códice Corporativo (@codicecorporativo)
python _studio/scripts/novo_episodio.py --canal codice --ep 26 --slug "enron_a_fraude" --titulo "Enron: A Fraude Que Mudou Wall Street"
```

---

## 4. 🔄 Sincronização & Status do Estúdio

```powershell
# Sincronizar GitHub e credenciais do canal
python tools/studio/studio_sync.py

# Ver status do repositório atual (episódios canônicos, duplicatas, Git)
python tools/studio/studio_status.py
```

---

## 5. 🧬 Índice Canônico de Episódios (`indice_episodios.py`)

O índice agrupa os diretórios `episodios/epNN_*` por número, escolhe uma versão canônica
e marca duplicatas. Duplicatas **vazias** podem ser removidas; duplicatas com conteúdo
nunca são removidas automaticamente.

```powershell
# Gerar docs/INDICE_EPISODIOS.json e .md
python tools/studio/indice_episodios.py

# Validar sem escrever (falha se houver duplicata com conteúdo)
python tools/studio/indice_episodios.py --check

# Remover somente duplicatas vazias (verifica que não há arquivos)
python tools/studio/indice_episodios.py --prune-empty-duplicates
```

---

## 6. 📦 Registro de Ativos e Licenças (`registro_assets.py`)

Gera `assets/ASSET_REGISTRY.json` e `.md` com origem, md5 e status de licença para
identidade visual e imagens finais casadas com `manifest.json` (ou manifestos no formato
flat `arquivo -> {source, md5}`).

```powershell
# Gerar/atualizar o registro
python tools/studio/registro_assets.py

# Verificar integridade dos hashes (falha em arquivo ausente ou md5 divergente)
python tools/studio/registro_assets.py --check
```

> Registre a origem/licença de ativos finais sem manifesto antes de uso público. O
> registro marca esses itens como `nao_declarado`.
