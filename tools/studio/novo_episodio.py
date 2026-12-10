#!/usr/bin/env python3
"""
Gerador Instantâneo de Estrutura de Novo Episódio · DevNoleto YouTube Studio.

Uso:
    python tools/studio/novo_episodio.py --ep 07 --slug "vinland_saga_thorfinn" --titulo "O Que Acontece Quando a Vingança Acaba"
    python tools/studio/novo_episodio.py --canal codice --ep 26 --slug "enron_a_fraude" --titulo "Enron: A Fraude Que Mudou Wall Street"
"""

import argparse
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent.parent
CHANNEL_ID = "fora-do-roteiro" if "fora-do-roteiro" in REPO_DIR.name else "codice-corporativo"


def resolve_channel(canal_arg: str | None) -> tuple[str, Path]:
    if canal_arg is None:
        return CHANNEL_ID, REPO_DIR
    c = canal_arg.strip().lower()
    if c in ("fdr", "fora-do-roteiro", "foradoroteiro"):
        channel_id = "fora-do-roteiro"
    elif c in ("codice", "codice-corporativo", "codicecorporativo"):
        channel_id = "codice-corporativo"
    else:
        raise ValueError(f"Canal desconhecido '{canal_arg}'.")
    if channel_id != CHANNEL_ID:
        raise ValueError(f"Este repositório é {CHANNEL_ID}; use --canal {CHANNEL_ID} ou omita a opção.")
    return CHANNEL_ID, REPO_DIR


def main():
    parser = argparse.ArgumentParser(description="Scaffold de Novo Episódio (FDR & Códice)")
    parser.add_argument("--canal", help="Opcional; deve corresponder ao repositório atual (fdr | codice)")
    parser.add_argument("--ep", required=True, type=int, help="Número do episódio (ex: 7)")
    parser.add_argument("--slug", required=True, help="Slug sem acentos (ex: vinland_saga_thorfinn)")
    parser.add_argument("--titulo", required=True, help="Título provisório do episódio")
    args = parser.parse_args()

    canal, ch_dir = resolve_channel(args.canal)
    e = f"{args.ep:02d}"
    ep_dir = ch_dir / "episodios" / f"ep{e}_{args.slug}"

    subdirs = [
        "acervo_bruto/anime_manga" if canal == "fdr" else "acervo_bruto",
        "acervo_bruto/probes",
        "acervo_final",
        "capas",
        "capas_opcoes",
        "clipes_curtos",
        "narracao",
        "renders",
        "roteiro",
        "short",
        "showcase",
        "thumbnails",
    ]
    for sub in subdirs:
        (ep_dir / sub).mkdir(parents=True, exist_ok=True)

    ficha_p = ch_dir / "docs" / f"EPISODIO_{e}_{args.slug.upper()}.md"
    ficha_p.parent.mkdir(parents=True, exist_ok=True)
    if not ficha_p.exists():
        ficha_p.write_text(
            f"# 🎬 Ficha Técnica — Episódio {e}\n\n"
            f"- **Canal:** {'Fora do Roteiro (@foradoroteiro)' if canal == 'fdr' else 'Códice Corporativo (@codicecorporativo)'}\n"
            f"- **Título:** *{args.titulo}*\n"
            f"- **Diretório:** `episodios/ep{e}_{args.slug}`\n"
            "- **Regra:** Zero numeração de episódio/caso (`CASO XX`, `EP XX`) nos vídeos e Shorts.\n",
            encoding="utf-8",
        )

    roteiro_p = ep_dir / "roteiro" / f"roteiro_ep{e}_{args.slug}.md"
    if not roteiro_p.exists():
        roteiro_p.write_text(
            f"# 🎬 ROTEIRO OFICIAL (EPISÓDIO {e})\n"
            f"## {args.titulo}\n\n"
            "---\n\n"
            "## 📜 ROTEIRO INTEGRAL EM 3 COLUNAS\n\n"
            "### 🎣 GANCHO DIRETO (`00:00 — 00:55`) — *Sem Vinheta Inicial*\n\n"
            "| Minutagem & SFX | Texto da Locução (PT-BR Fluida) | Direção de Cena / Visual |\n"
            "| :--- | :--- | :--- |\n",
            encoding="utf-8",
        )

    creditos_dir = ep_dir / "creditos"
    creditos_dir.mkdir(parents=True, exist_ok=True)
    creditos_p = creditos_dir / f"CREDITOS_EP{e}_{args.slug.upper()}.csv"
    if not creditos_p.exists():
        creditos_p.write_text(
            "file,source_reference,source_type,work_title,author_rights_holder,license,"
            "attribution,usage_basis,ownership,reviewed_by,reviewed_at,notes\n",
            encoding="utf-8",
        )
    leia_p = creditos_dir / "LEIA-ME.md"
    if not leia_p.exists():
        leia_p.write_text(
            "# Créditos e licenças — Episódio "
            f"{e}\n\n"
            "Preencha esta planilha durante a curadoria, por ativo.\n\n"
            "- `source_reference`: arquivo/timecode/URL de origem.\n"
            "- `source_type`: anime_frame, manga_page, wikimedia, stock, original, ai, outro.\n"
            "- `ownership`: canal ou terceiro.\n"
            "- `license`, `attribution`, `usage_basis`: licença/base real e crédito.\n"
            "- `reviewed_by` e `reviewed_at`: quem revisou e quando.\n\n"
            "A esteira nova roda `check_creditos.py` antes do upload e falha se faltar "
            "metadado. Para reexecutar episódio já publicado, use `--legacy` para pular "
            "a etapa `creditos`.\n",
            encoding="utf-8",
        )

    print(f"[OK] Estrutura criada em: {ep_dir}")
    print(f"[OK] Ficha técnica:       {ficha_p}")
    print(f"[OK] Roteiro base:        {roteiro_p}")
    print(f"[OK] Planilha de créditos: {creditos_p}")

if __name__ == "__main__":
    main()
