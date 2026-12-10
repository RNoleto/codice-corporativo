# ⚡ Guia de Comandos de Automação · DevNoleto YouTube Studio

> Comandos CLI diretos para rodar no terminal **sem gastar tokens de agentes** em tarefas repetitivas (agendamento no YouTube, execução da esteira, criação de novos episódios, sincronização GitHub/Drive e status do estúdio).

---

## 📋 Resumo Rápido dos Comandos

| Comando | O que faz |
| :--- | :--- |
| `python _studio/scripts/agendar_youtube.py` | Sobe e agenda **Master 16:9 + Short 9:16** no YouTube (horário BRT convertido para UTC automaticamente) |
| `python _studio/scripts/rodar_esteira.py` | Executa a esteira em **modo enxuto** por padrão (sem HTML/PDF e Drive `--lite`; use `--com-pdf` / `--full-drive` se precisar) |
| `python _studio/scripts/upload_drive.py` | Sobe ao Drive apenas os **entregáveis finais** (`--lite` padrão) ou tudo (`--full`) |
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

Roda todas as etapas disponíveis para o episódio em sequência (`curar` → `clipes` → `capas` → `thumbs` → `html` → `pdf` → `tts` → `master` → `prep_short` → `short` → `drive` → `sync`).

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

Cria todas as subpastas (`acervo_bruto`, `acervo_final`, `capas`, `clipes_curtos`, `narracao`, `renders`, `roteiro`, `short`, `showcase`, `thumbnails`), ficha técnica em `docs/` e roteiro base.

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
# Sincronizar GitHub (dev + main), Google Drive e credenciais
python _studio/scripts/studio_sync.py

# Ver resumo operacional dos canais
python _studio/scripts/studio_status.py
```
