#!/usr/bin/env python3
"""
Gate de créditos/licenças por episódio.

Verifica os manifests de acervo final e falha se algum ativo de terceiro (ou
canal, na versão atual) não tiver os metadados mínimos de origem, titular,
licença/crédito e base de uso.

Uso:
    python tools/studio/check_creditos.py --ep 07
    python tools/studio/check_creditos.py --ep 07 --csv docs/CHECK_CREDITOS_EP07.csv

Exit codes:
    0 = tudo completo
    1 = há ativos pendentes
    2 = episódio/manifesto não encontrado
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent.parent

THIRD_FIELDS = (
    "source_type",
    "work_title",
    "author_rights_holder",
    "license",
    "attribution",
    "usage_basis",
    "reviewed_by",
    "reviewed_at",
)
CANAL_FIELDS = ("source_type", "reviewed_by", "reviewed_at")


def resolve_channel(canal_arg: str | None) -> tuple[str, Path]:
    repo = REPO_DIR.name
    if canal_arg is None:
        channel = "fora-do-roteiro" if "fora-do-roteiro" in repo else "codice-corporativo"
        return channel, REPO_DIR
    c = canal_arg.strip().lower()
    if c in ("fdr", "fora-do-roteiro", "foradoroteiro"):
        channel = "fora-do-roteiro"
    elif c in ("codice", "codice-corporativo", "codicecorporativo"):
        channel = "codice-corporativo"
    else:
        raise ValueError(f"Canal desconhecido '{canal_arg}'.")
    if channel != repo:
        raise ValueError(f"Este repositório é {repo}; use --canal {repo} ou omita a opção.")
    return channel, REPO_DIR


def _ownership(shot: dict, source: str) -> str:
    own = (shot.get("ownership") or "").strip().lower()
    if own in {"canal", "original", "ai", "internal", "próprio", "proprio"}:
        return "canal"
    if own in {"terceiro", "third_party", "external"}:
        return "terceiro"
    s = source.strip().lower()
    if s.startswith(("original:", "desk:", "canal:")):
        return "canal"
    return "terceiro"


def _missing_fields(shot: dict, source: str, ownership: str) -> list[str]:
    fields = CANAL_FIELDS if ownership == "canal" else THIRD_FIELDS
    missing = [f for f in fields if not str(shot.get(f) or "").strip()]
    if not source.strip():
        missing.append("source_reference")
    elif "a registrar" in source.lower():
        missing.append("source_reference")
    # preserva ordem e remove duplicatas
    return list(dict.fromkeys(missing))


def iter_shots(ep_dir: Path):
    """Yena (manifest_path, file, shot) para manifests de acervo final."""
    for manifest_path in sorted(ep_dir.rglob("manifest*.json")):
        try:
            data = json.loads(manifest_path.read_text(encoding="utf-8"))
        except Exception:
            continue
        if not isinstance(data, dict):
            continue

        shots = data.get("shots")
        if isinstance(shots, dict):
            items = list(shots.items())
        elif isinstance(shots, list):
            items = [
                (s.get("file") or s.get("id") or f"shot{i}", s)
                for i, s in enumerate(shots)
                if isinstance(s, dict)
            ]
        elif all(isinstance(v, dict) and ("source" in v or "md5" in v) for v in data.values()):
            # Manifest flat (estilo Códice): a própria raiz é o mapa de shots.
            items = list(data.items())
        else:
            continue

        for key, shot in items:
            if not isinstance(shot, dict):
                continue
            file = shot.get("file") or key
            source = str(shot.get("source") or "")
            yield manifest_path, str(file), shot, source


def check_episode(repo_dir: Path, ep: int) -> tuple[list[dict], dict]:
    episodes = sorted((repo_dir / "episodios").glob(f"ep{ep:02d}_*"))
    if not episodes:
        return [], {"error": f"Episódio ep{ep:02d} não encontrado."}
    ep_dir = episodes[0]

    rows: list[dict] = []
    for manifest_path, file, shot, source in iter_shots(ep_dir):
        ownership = _ownership(shot, source)
        missing = _missing_fields(shot, source, ownership)
        rows.append(
            {
                "manifest": manifest_path.relative_to(repo_dir).as_posix(),
                "file": file,
                "source": source,
                "ownership": ownership,
                "status": "ok" if not missing else "pending",
                "missing": ", ".join(missing),
            }
        )

    stats = {
        "shots": len(rows),
        "terceiros": sum(1 for r in rows if r["ownership"] == "terceiro"),
        "canais": sum(1 for r in rows if r["ownership"] == "canal"),
        "pending": sum(1 for r in rows if r["status"] != "ok"),
        "error": None,
    }
    return rows, stats


def main() -> int:
    parser = argparse.ArgumentParser(description="Gate de créditos/licenças do episódio")
    parser.add_argument("--canal", help="Opcional; deve corresponder ao repositório atual (fdr | codice)")
    parser.add_argument("--ep", required=True, type=int, help="Número do episódio")
    parser.add_argument("--csv", help="Grava uma planilha de auditoria com todos os ativos")
    args = parser.parse_args()

    try:
        channel, repo = resolve_channel(args.canal)
    except ValueError as exc:
        print(f"❌ {exc}")
        return 2

    rows, stats = check_episode(repo, args.ep)
    if stats.get("error"):
        print(f"❌ {stats['error']}")
        return 2
    if stats["shots"] == 0:
        print(f"❌ Nenhum manifesto/ativo encontrado para EP {args.ep:02d}.")
        return 2

    print(f"=== CHECK DE CRÉDITOS · {channel.upper()} · EP {args.ep:02d} ===")
    print(
        f"Ativos: {stats['shots']} | Terceiros: {stats['terceiros']} | "
        f"Canal: {stats['canais']} | Pendentes: {stats['pending']}"
    )

    if args.csv:
        args.csv_path = Path(args.csv)
        args.csv_path.parent.mkdir(parents=True, exist_ok=True)
        with args.csv_path.open("w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(
                f,
                fieldnames=["manifest", "file", "source", "ownership", "status", "missing"],
                lineterminator="\n",
            )
            w.writeheader()
            w.writerows(rows)
        print(f"Planilha de auditoria: {args.csv_path}")

    pending = [r for r in rows if r["status"] != "ok"]
    if pending:
        print(f"\n❌ {len(pending)} ativo(s) sem crédito completo:")
        for r in pending[:50]:
            print(f"   - [{r['ownership']}] {r['file']} ({r['manifest']})")
            print(f"     faltando: {r['missing']}")
        if len(pending) > 50:
            print(f"   ... e mais {len(pending) - 50}. Use --csv para a lista completa.")
        return 1

    print("✅ Todos os ativos têm origem, titular/licença/crédito e base de uso registrados.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())