#!/usr/bin/env python3
"""
Aplica a planilha de créditos nos manifests de um episódio.

O CSV tem uma linha por arquivo e as colunas:
file,source_reference,source_type,work_title,author_rights_holder,license,
attribution,usage_basis,ownership,reviewed_by,reviewed_at,notes

Só aplica linhas com reviewed_by, license e (attribution ou author_rights_holder).
Linhas parciais são ignoradas para não criar metadado pela metade.

Uso:
    python tools/studio/aplicar_creditos.py --ep 07
    python tools/studio/aplicar_creditos.py --ep 07 --csv caminho/CREDITOS_EP07.csv
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent.parent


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


def _find_csv(ep_dir: Path, ep: int) -> Path | None:
    matches = sorted(ep_dir.glob("creditos/CREDITOS_EP*.csv"))
    if not matches:
        return None
    # Prefere o CSV do próprio número do episódio.
    for p in matches:
        if f"EP{ep:02d}_" in p.name.upper():
            return p
    return matches[0]


def _shots_map(data: dict) -> tuple[dict, bool] | None:
    shots = data.get("shots")
    if isinstance(shots, dict):
        return shots, False
    if isinstance(shots, list):
        return {s.get("file") or s.get("id") or f"shot{i}": s for i, s in enumerate(shots) if isinstance(s, dict)}, False
    if all(isinstance(v, dict) and ("source" in v or "md5" in v) for v in data.values()):
        return data, True
    return None


def _find_shot(shots: dict, file_name: str) -> dict | None:
    if file_name in shots:
        return shots[file_name]
    for shot in shots.values():
        if isinstance(shot, dict) and shot.get("file") == file_name:
            return shot
    return None


def apply_episode(repo_dir: Path, ep: int, csv_path: Path | None = None) -> dict:
    episodes = sorted((repo_dir / "episodios").glob(f"ep{ep:02d}_*"))
    if not episodes:
        return {"error": f"Episódio ep{ep:02d} não encontrado."}
    ep_dir = episodes[0]

    csv_path = csv_path or _find_csv(ep_dir, ep)
    if csv_path is None or not csv_path.exists():
        return {"error": f"Planilha de créditos não encontrada em {ep_dir / 'creditos'}."}

    with csv_path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    updated = 0
    skipped = 0
    missing_files: set[str] = set()

    for manifest_path in sorted(ep_dir.rglob("manifest*.json")):
        try:
            data = json.loads(manifest_path.read_text(encoding="utf-8"))
        except Exception:
            continue
        if not isinstance(data, dict):
            continue
        mapped = _shots_map(data)
        if mapped is None:
            continue
        shots, _flat = mapped

        changed = False
        for row in rows:
            file_name = (row.get("file") or "").strip()
            if not file_name:
                continue
            if not (row.get("reviewed_by") and row.get("license") and (row.get("attribution") or row.get("author_rights_holder"))):
                skipped += 1
                continue
            shot = _find_shot(shots, file_name)
            if shot is None:
                missing_files.add(file_name)
                continue
            shot["source"] = row.get("source_reference") or shot.get("source") or "a registrar"
            for field in (
                "source_type",
                "work_title",
                "author_rights_holder",
                "license",
                "attribution",
                "usage_basis",
                "ownership",
                "reviewed_by",
                "reviewed_at",
            ):
                value = (row.get(field) or "").strip()
                if value:
                    shot[field] = value
            changed = True
            updated += 1

        if changed:
            manifest_path.write_text(
                json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
            )

    return {
        "ep": ep,
        "csv": csv_path.as_posix(),
        "updated": updated,
        "skipped_partial": skipped,
        "missing_files": sorted(missing_files),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Aplica a planilha de créditos nos manifests")
    parser.add_argument("--canal", help="Opcional; deve corresponder ao repositório atual (fdr | codice)")
    parser.add_argument("--ep", required=True, type=int, help="Número do episódio")
    parser.add_argument("--csv", help="Caminho da planilha (padrão: episodios/epXX_*/creditos/CREDITOS_EPXX.csv)")
    args = parser.parse_args()

    try:
        _, repo = resolve_channel(args.canal)
    except ValueError as exc:
        print(f"❌ {exc}")
        return 2

    csv_path = Path(args.csv) if args.csv else None
    result = apply_episode(repo, args.ep, csv_path)
    if "error" in result:
        print(f"❌ {result['error']}")
        return 2

    print(f"✅ Planilha aplicada: {result['csv']}")
    print(f"   Atualizados: {result['updated']} | ignorados (parciais): {result['skipped_partial']}")
    if result["missing_files"]:
        print(f"   ⚠️  Arquivos não encontrados nos manifests: {', '.join(result['missing_files'])}")
        print("❌ A planilha referencia ativos que não existem nos manifests.")
        return 1
    print("Rode `check_creditos.py --ep {}` para validar.".format(args.ep))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())