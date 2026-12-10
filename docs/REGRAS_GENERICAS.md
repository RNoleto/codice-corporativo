# Regras Genéricas de Produção — Multi-Canal (Hermes)

Este arquivo define as regras obrigatórias e reutilizáveis para qualquer canal de vídeo do YouTube produzido neste estúdio. Cada canal herda estas regras e adiciona as suas próprias em `docs/MANUAL_DO_CANAL.md` e `docs/LINHA_EDITORIAL.md`.

---

## 1. Estrutura de pastas (obrigatória em todo canal)

```
<canal>/
├── assets/             # Identidade, logo, sfx, trilhas (privado do canal)
├── docs/               # MANUAL_DO_CANAL.md, LINHA_EDITORIAL.md, METRICAS.md
├── episodios/          # Um subpasta por episódio (ep01_piloto, ...)
│   └── epXX_<slug>/
│       ├── roteiro/        # Roteiro textual e visual (HTML/Markdown)
│       ├── narracao/       # Áudio de locução e mixagem final
│       ├── acervo_bruto/   # Imagens, recortes, b-rolls
│       ├── thumbnails/     # Miniaturas A/B em 1080p
│       └── renders/        # Arquivo final (exportado para o Drive)
├── tools/              # Scripts e automações locais do canal
├── canal.json          # Metadados do canal (id, handle, niche, drive_folder_id)
└── README.md           # Documento do canal
```

---

## 2. Nomeação de arquivos

Padrão: `AAAA-MM-DD_<canal>_<topico>_v<versao>.<ext>`
Exemplo: `2026-12-03_codice_ep05_gucci_v1.mp4`

Nunca sobrescrever o arquivo final. Exportar com sufixo de versão e datar.

---

## 3. Controle de versão

- Nunca sobrescrever renders finais; manter sufixo de versão (`_v1`, `_v2`).
- Commits no Git apenas de texto, código, configs e assets leves.
- Vídeos pesados (`.mp4`, `.wav`) vão para o Google Drive, não para o Git (`.gitignore` bloqueia).

---

## 4. Credenciais e segurança

- `.env`, `client_secrets.json`, `token.json`, `token_drive.json` NUNCA no Git (`.gitignore`).
- Manter cópia segura em `00_CREDENCIAIS_E_CHAVES_DE_ACESSO` no Google Drive do canal.
- Tokens de YouTube e Google Drive estritamente separados; nunca pedir escopos de Drive junto com escopos de YouTube em Contas de Marca.

---

## 5. Especificações de exportação (padrão por destino)

| Destino | Resolução | Proporção | Codec de vídeo | Áudio |
|---------|-----------|-----------|----------------|-------|
| YouTube padrão | 1920x1080 | 16:9 | H.264 / H.265 | AAC 48kHz |
| YouTube Shorts | 1080x1920 | 9:16 | H.264 / H.265 | AAC 48kHz |

Não adicionar barras pretas ou semitransparentes no topo ou na base. Preencher toda a área de forma limpa.

---

## 6. Checklist de publicação

- [ ] Título definido
- [ ] Descrição escrita
- [ ] Tags selecionadas
- [ ] Thumbnail oficial aprovada (variantes A/B/C geradas e uma promovida)
- [ ] Legenda/subs preparada
- [ ] Playlist definida
- [ ] Data/hora de agendamento registrada em `MEMORY.md` do canal

---

## 7. Backup

- Cópia do bruto e do projeto em local secundário (Google Drive do canal) antes de qualquer edição.
- Renders finais armazenados no Drive, não apenas localmente.

---

## 8. Comunicação

- Toda comunicação, notificações de status e revisões ocorre na janela de chat do assistente. Não redirecionar para Discord salvo solicitação explícita.

---

## 9. Hermes — memória persistente e autoaperfeiçoamento

- Regras, decisões e preferências de cada canal são salvas na memória persistente do Hermes (memory tool) para sobreviver entre sessões.
- Melhorias de processo aprendidas em um canal são registradas como skill reutilizável (`skill_manage`) e aplicadas a novos canais.
- Cada novo canal criado usa o template em `_studio/templates/canal-template/` e herda as regras genéricas deste arquivo.

---

## 10. Adicionar um novo canal

Usar o scaffold oficial:

```bash
python _studio/scripts/criar_canal.py "Nome do Canal" --handle "@handle" --nicho "<nicho>" --repo "<url>"
```

O comando clona o template, personaliza `canal.json`/`README.md`/docs, inicializa o Git e registra o canal em `_studio/config/studio.json`.

---

*Canal 01: Códice Corporativo (@codicecorporativo) — ativo*
*Canal 02: Fora do Roteiro (@foradoroteiro) — em desenvolvimento*