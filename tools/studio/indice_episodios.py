#!/usr/bin/env python3
"""
Índice canônico de episódios · YouTube Studio

Escaneia `episodios/epNN_*`, agrupa por número de episódio e escolhe uma versão canônica
para cada número. Diretórios duplicados vazios são marcados como removíveis; duplicatas
com conteúdo nunca são removidas automaticamente.

Uso:
    python tools/studio/indice_episodios.py
    python tools/studio/indice_episodios.py --check
    python tools/studio/indice_episodios.py --prune-empty-duplicates
"""

import argparse
import json
import shutil
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent.parent
CHANNEL_ID = "fora-do-roteiro" if "fora-do-roteiro" in REPO_DIR.name else "codice-corporativo"
DOCS_DIR = REPO_DIR / "docs"
INDEX_JSON = DOCS_DIR / "INDICE_EPISODIOS.json"
INDEX_MD = DOCS_DIR / "INDICE_EPISODIOS.md"


def _episode_number(name: str) -> int | None:
    lowered = name.lower()
    if not lowered.startswith("ep"):
        return None
    digits = ""
    for ch in lowered[2:]:
        if ch.isdigit():
            digits += ch
        elif ch == "_":
            break
        else:
            return None
    return int(digits) if digits else None


def _scan_files(path: Path) -> tuple[int, int]:
    files = [p for p in path.rglob("*") if p.is_file()]
    return len(files), sum(p.stat().st_size for p in files)


def scan_episodes(repo_dir: Path) -> list[dict]:
    episodes_dir = repo_dir / "episodios"
    if not episodes_dir.exists():
        return []

    entries: list[dict] = []
    for path in sorted(episodes_dir.iterdir()):
        if not path.is_dir():
            continue
        number = _episode_number(path.name)
        if number is None:
            continue
        file_count, total_bytes = _scan_files(path)
        files = [p for p in path.rglob("*") if p.is_file()]
        entries.append({
            "number": number,
            "slug": path.name,
            "path": str(path.relative_to(repo_dir)),
            "file_count": file_count,
            "total_bytes": total_bytes,
            "has_roteiro": any("roteiro" in p.name.lower() and p.suffix.lower() in {".md", ".txt"} for p in files),
            "has_render": any(p.suffix.lower() in {".mp4", ".mov", ".mkv"} for p in files),
            "is_canonical": False,
            "duplicate_of": None,
            "removable_empty": False,
        })
    return entries


def resolve_canonical(entries: list[dict]) -> tuple[list[dict], list[dict]]:
    groups: dict[int, list[dict]] = defaultdict(list)
    for entry in entries:
        groups[entry["number"]].append(entry)

    canonical: list[dict] = []
    duplicates: list[dict] = []
    for number, group in sorted(groups.items()):
        if len(group) == 1:
            chosen = group[0]
            chosen["is_canonical"] = True
            canonical.append(chosen)
            continue

        non_empty = [e for e in group if e["file_count"] > 0]
        if len(non_empty) >= 2:
            non_empty.sort(key=lambda e: (-e["file_count"], e["slug"]))
            chosen = non_empty[0]
        elif non_empty:
            chosen = sorted(non_empty, key=lambda e: e["slug"])[0]
        else:
            chosen = sorted(group, key=lambda e: e["slug"])[0]

        chosen["is_canonical"] = True
        canonical.append(chosen)
        for entry in group:
            if entry is chosen:
                continue
            entry["is_canonical"] = False
            entry["duplicate_of"] = chosen["slug"]
            entry["removable_empty"] = entry["file_count"] == 0
            duplicates.append(entry)

    return canonical, duplicates


def build_index(repo_dir: Path) -> dict:
    entries = scan_episodes(repo_dir)
    canonical, duplicates = resolve_canonical(entries)
    return {
        "channel": CHANNEL_ID,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "stats": {
            "directories": len(entries),
            "canonical_episodes": len(canonical),
            "duplicate_directories": len(duplicates),
            "empty_duplicates": sum(1 for d in duplicates if d["removable_empty"]),
            "ambiguous_duplicates": sum(1 for d in duplicates if not d["removable_empty"]),
        },
        "episodes": canonical,
        "duplicates": duplicates,
    }


def _write_markdown(index: dict) -> None:
    lines = [
        f"# Índice de Episódios — {index['channel'].replace('-', ' ').title()}",
        "",
        f"Gerado em {index['generated_at']}",
        "",
        f"- Diretórios encontrados: {index['stats']['directories']}",
        f"- Episódios canônicos: {index['stats']['canonical_episodes']}",
        f"- Duplicatas: {index['stats']['duplicate_directories']}",
        f"- Duplicatas vazias removíveis: {index['stats']['empty_duplicates']}",
        f"- Duplicatas com conteúdo (ambiguidade): {index['stats']['ambiguous_duplicates']}",
        "",
        "| EP | Pasta | Arquivos | Bytes | Roteiro | Render |",
        "|---:|---|---:|---:|:---:|:---:|",
    ]
    for ep in index["episodes"]:
        lines.append(
            f"| {ep['number']:02d} | `{ep['slug']}` | {ep['file_count']} | {ep['total_bytes']} | "
            f"{'sim' if ep['has_roteiro'] else 'não'} | {'sim' if ep['has_render'] else 'não'} |"
        )

    if index["duplicates"]:
        lines.extend(["", "## Duplicatas", ""])
        for dup in index["duplicates"]:
            status = "vazia — removível" if dup["removable_empty"] else "com conteúdo — revisar"
            lines.append(f"- EP {dup['number']:02d}: `{dup['slug']}` → canônica `{dup['duplicate_of']}` ({status})")
    else:
        lines.extend(["", "## Duplicatas", "", "Nenhuma."])

    INDEX_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_index(repo_dir: Path) -> dict:
    index = build_index(repo_dir)
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    INDEX_JSON.write_text(json.dumps(index, indent=2, ensure_ascii=False), encoding="utf-8")
    _write_markdown(index)
    return index


def prune_empty_duplicates(repo_dir: Path, apply: bool = False) -> list[Path]:
    _, duplicates = resolve_canonical(scan_episodes(repo_dir))
    removed: list[Path] = []
    for duplicate in duplicates:
        if not duplicate["removable_empty"]:
            continue
        path = repo_dir / duplicate["path"]
        if apply:
            if path.exists():
                shutil.rmtree(path)
                removed.append(path)
                print(f"  Removida: {path}")
        else:
            print(f"  Removível: {path}")
    return removed


def main() -> int:
    parser = argparse.ArgumentParser(description="Índice canônico de episódios")
    parser.add_argument("--check", action="store_true", help="Valida sem escrever índice")
    parser.add_argument("--prune-empty-duplicates", action="store_true", help="Remove duplicatas vazias (nunca com conteúdo)")
    args = parser.parse_args()

    if args.prune_empty_duplicates:
        print("Verificando duplicatas vazias...")
        prune_empty_duplicates(REPO_DIR, apply=True)

    index = build_index(REPO_DIR)
    if args.check:
        if index["stats"]["ambiguous_duplicates"]:
            print(f"❌ {index['stats']['ambiguous_duplicates']} duplicata(s) com conteúdo precisam de decisão manual.")
            return 1
        print(f"✅ OK: {index['stats']['canonical_episodes']} episódios canônicos, "
              f"{index['stats']['duplicate_directories']} duplicatas, "
              f"{index['stats']['empty_duplicates']} vazias removíveis.")
        return 0

    write_index(REPO_DIR)
    print(f"Índice gravado em {INDEX_JSON}")
    print(f"Índice gravado em {INDEX_MD}")
    print(f"Canônicos: {index['stats']['canonical_episodes']} · Duplicatas: {index['stats']['duplicate_directories']} "
          f"(vazias: {index['stats']['empty_duplicates']}, com conteúdo: {index['stats']['ambiguous_duplicates']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())