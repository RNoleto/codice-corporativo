#!/usr/bin/env python3
"""
Registro de Ativos · YouTube Studio

Gera `assets/ASSET_REGISTRY.json` e `assets/ASSET_REGISTRY.md` com origem, hash e
status de licença para:
  - identidade visual do canal (gerada por IA a partir de docs/PROMPTS_IA_GERACAO_IMAGEM.md);
  - imagens finais de episódio, casadas com os manifest.json existentes (source + md5).

Uso:
    python tools/studio/registro_assets.py
    python tools/studio/registro_assets.py --check
"""

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent.parent
ASSETS_DIR = REPO_DIR / "assets"
REGISTRY_JSON = ASSETS_DIR / "ASSET_REGISTRY.json"
REGISTRY_MD = ASSETS_DIR / "ASSET_REGISTRY.md"

POLICY = {
    "identidade": "Ativos de identidade do canal (gerados por IA a partir de docs/PROMPTS_IA_GERACAO_IMAGEM.md). Uso: marca e conteúdo do canal. Direitos: produção do canal.",
    "final_terceiros": "Imagens/frame de obras de terceiros usadas para comentário/ilustração. Origem: nome do arquivo de origem no manifesto. Direitos: Fair Use/editorial; remover/substituir se o titular exigir.",
    "final_sem_manifesto": "Ativo final sem manifesto associado. Origem e licença precisam ser registradas antes de uso público.",
    "bruto": "Arquivo bruto de trabalho; não publicar diretamente.",
}


def _episode_number(slug: str) -> int | None:
    lowered = slug.lower()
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


def _md5(path: Path) -> str:
    digest = hashlib.md5()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _load_manifests(repo_dir: Path) -> list[dict]:
    manifests = []
    for manifest_path in sorted((repo_dir / "episodios").glob("**/manifest*.json")):
        try:
            data = json.loads(manifest_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if isinstance(data, dict) and isinstance(data.get("shots"), dict):
            shots = data["shots"]
            total_shots = data.get("total_shots", len(shots))
        else:
            shots = {k: {**v, "file": k} for k, v in data.items() if isinstance(v, dict) and "md5" in v}
            total_shots = len(shots)
        ep_dir = None
        for parent in manifest_path.parents:
            if parent.name.startswith("ep") and "_" in parent.name:
                ep_dir = parent
                break
        if ep_dir is None:
            continue
        number = _episode_number(ep_dir.name)
        if number is None:
            continue
        manifests.append({
            "path": manifest_path.relative_to(repo_dir).as_posix(),
            "episode": number,
            "slug": ep_dir.name,
            "title": data.get("title", ""),
            "total_shots": total_shots,
            "shots": shots,
        })
    return manifests


def _find_shot(shots: dict, file_path: Path, root: Path) -> dict | None:
    relative = file_path.relative_to(root).as_posix()
    candidates = {relative, file_path.name}
    for shot in shots.values():
        if shot.get("file") in candidates:
            return shot
    return None


def _collect_identity_assets(repo_dir: Path) -> list[dict]:
    assets = []
    identity_dir = repo_dir / "assets" / "identidade"
    if not identity_dir.exists():
        return assets
    for path in sorted(identity_dir.rglob("*")):
        if not path.is_file():
            continue
        assets.append({
            "path": path.relative_to(repo_dir).as_posix(),
            "family": "identidade",
            "origin": "canal/gerado por IA (docs/PROMPTS_IA_GERACAO_IMAGEM.md)",
            "license_status": "licenca_do_canal",
            "manifest_verified": True,
            "source": None,
            "md5": None,
        })
    return assets


def _find_shot_in(shots_list: list[dict], file_path: Path, root: Path) -> tuple[dict | None, dict | None]:
    for manifest in shots_list:
        shot = _find_shot(manifest["shots"], file_path, root)
        if shot is not None:
            return shot, manifest
    return None, None


def _license_status(shot: dict | None) -> str:
    if not shot:
        return "origem_a_registrar"
    if (
        shot.get("license")
        and (shot.get("attribution") or shot.get("author_rights_holder"))
        and shot.get("reviewed_by")
    ):
        return "origem_e_licenca_confirmadas"
    s = (shot.get("source") or "").strip().lower()
    if not s or "a registrar" in s:
        return "origem_a_registrar"
    if s.startswith("original:") or s.startswith("desk:") or s.startswith("canal:"):
        return "licenca_do_canal"
    if s.startswith("wikimedia:"):
        return "terceiros_wikimedia"
    return "terceiros_fair_use_editorial"


def _collect_final_assets(repo_dir: Path, manifests: list[dict]) -> tuple[list[dict], list[dict]]:
    manifests_by_ep: dict[int, list[dict]] = {}
    for manifest in manifests:
        manifests_by_ep.setdefault(manifest["episode"], []).append(manifest)

    assets = []
    episodes_root = repo_dir / "episodios"
    if not episodes_root.exists():
        return assets, manifests

    for ep_dir in sorted(episodes_root.iterdir()):
        if not ep_dir.is_dir() or _episode_number(ep_dir.name) is None:
            continue
        episode = _episode_number(ep_dir.name)
        episode_manifests = manifests_by_ep.get(episode, [])

        manifest_roots: list[Path] = []
        for manifest in episode_manifests:
            manifest_path = repo_dir / manifest["path"]
            root = manifest_path.parent
            if root == ep_dir:
                preferred = ep_dir / "imagens"
                if preferred.is_dir() and any(p.is_file() for p in preferred.rglob("*")):
                    manifest_roots.append(preferred)
                else:
                    for candidate in ("acervo_bruto_originais", "acervo_bruto_wiki"):
                        candidate_path = ep_dir / candidate
                        if candidate_path.is_dir():
                            manifest_roots.append(candidate_path)
            elif root.is_dir():
                manifest_roots.append(root)

        covered: set[Path] = set()
        for root in manifest_roots:
            for path in sorted(root.rglob("*")):
                if not path.is_file() or path.name in {"manifest.json", ".gitkeep"}:
                    continue
                shot, manifest = _find_shot_in(episode_manifests, path, root)
                if shot is None or manifest is None:
                    continue
                covered.add(path.resolve())
                actual = _md5(path)
                expected = shot.get("md5")
                verified = bool(expected) and actual == expected
                family = "bruto_manifestado" if root.name.startswith("acervo_bruto") else "final_terceiros"
                assets.append({
                    "path": path.relative_to(repo_dir).as_posix(),
                    "family": family,
                    "origin": shot.get("source", "a registrar"),
                    "license_status": _license_status(shot),
                    "manifest_verified": verified,
                    "source": shot.get("source", "a registrar"),
                    "md5": actual,
                    "expected_md5": expected,
                    "manifest": manifest["path"],
                })

        for final_dir in sorted(ep_dir.iterdir()):
            if not final_dir.is_dir() or not final_dir.name.startswith("acervo_final"):
                continue
            for path in sorted(final_dir.rglob("*")):
                if not path.is_file() or path.name in {"manifest.json", ".gitkeep"} or path.resolve() in covered:
                    continue
                assets.append({
                    "path": path.relative_to(repo_dir).as_posix(),
                    "family": "final_sem_manifesto",
                    "origin": "a registrar",
                    "license_status": "nao_declarado",
                    "manifest_verified": False,
                    "source": None,
                    "md5": None,
                })
    return assets, manifests


def _episode_summary(repo_dir: Path, manifests: list[dict], assets: list[dict]) -> list[dict]:
    summaries = []
    episodes_root = repo_dir / "episodios"
    if not episodes_root.exists():
        return summaries
    for ep_dir in sorted(episodes_root.iterdir()):
        if not ep_dir.is_dir() or _episode_number(ep_dir.name) is None:
            continue
        number = _episode_number(ep_dir.name)
        final_files = 0
        brute_files = 0
        for child in ep_dir.iterdir():
            if not child.is_dir():
                continue
            if child.name.startswith("acervo_final"):
                final_files += sum(1 for p in child.rglob("*") if p.is_file() and p.name not in {"manifest.json", ".gitkeep"})
            elif child.name.startswith("acervo_bruto"):
                brute_files += sum(1 for p in child.rglob("*") if p.is_file() and p.name not in {"manifest.json", ".gitkeep"})
        episode_assets = [a for a in assets if a["path"].startswith(f"episodios/{ep_dir.name}/")]
        summaries.append({
            "number": number,
            "slug": ep_dir.name,
            "final_files": final_files,
            "bruto_files": brute_files,
            "manifest_files": sum(m["total_shots"] for m in manifests if m["episode"] == number),
            "verified_files": sum(1 for a in episode_assets if a.get("manifest_verified")),
            "unverified_files": sum(1 for a in episode_assets if not a.get("manifest_verified")),
            "origin_pending": sum(1 for a in episode_assets if a.get("license_status") == "origem_a_registrar"),
        })
    return summaries


def build_registry(repo_dir: Path) -> dict:
    manifests = _load_manifests(repo_dir)
    identity_assets = _collect_identity_assets(repo_dir)
    final_assets, _ = _collect_final_assets(repo_dir, manifests)
    assets = identity_assets + final_assets
    return {
        "channel": "fora-do-roteiro" if "fora-do-roteiro" in repo_dir.name else "codice-corporativo",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "policy": POLICY,
        "episodes": _episode_summary(repo_dir, manifests, assets),
        "assets": assets,
        "summary": {
            "episodes": len(_episode_summary(repo_dir, manifests, assets)),
            "identity_assets": len(identity_assets),
            "final_assets": len(final_assets),
            "verified_final_assets": sum(1 for a in final_assets if a.get("manifest_verified")),
            "unverified_final_assets": sum(1 for a in final_assets if not a.get("manifest_verified")),
            "origin_pending": sum(1 for a in assets if a.get("license_status") == "origem_a_registrar"),
        },
    }


def write_registry(repo_dir: Path, registry: dict) -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    REGISTRY_JSON.write_text(
        json.dumps(registry, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )

    lines = [
        f"# Registro de Ativos · {registry['channel'].replace('-', ' ').title()}",
        "",
        f"Gerado em {registry['generated_at']}",
        "",
        "## Política de origem e licença",
        "",
    ]
    for key, description in POLICY.items():
        lines.append(f"- **{key}**: {description}")
    lines.extend(["", "## Episódios", "", "| EP | Pasta | Final | Manifest | Verificado | Não verificado | Origem pendente | Bruto |", "|---:|---|---:|---:|---:|---:|---:|---:|"])
    for episode in registry["episodes"]:
        lines.append(
            f"| {episode['number']:02d} | `{episode['slug']}` | {episode['final_files']} | "
            f"{episode['manifest_files']} | {episode['verified_files']} | "
            f"{episode['unverified_files']} | {episode.get('origin_pending', 0)} | {episode['bruto_files']} |"
        )

    identity = [a for a in registry["assets"] if a["family"] == "identidade"]
    lines.extend(["", "## Ativos de identidade", "", "| Arquivo | Origem | Licença |", "|---|---|---|"])
    for asset in identity:
        lines.append(f"| `{asset['path']}` | {asset['origin']} | {asset['license_status']} |")

    unverified = [a for a in registry["assets"] if a["family"] == "final_sem_manifesto"]
    lines.extend(["", "## Ativos finais sem manifesto (inventário a completar)", ""])
    if unverified:
        for asset in unverified:
            lines.append(f"- `{asset['path']}`")
    else:
        lines.append("Nenhum.")

    origin_pending = [a for a in registry["assets"] if a.get("license_status") == "origem_a_registrar"]
    lines.extend(["", "## Ativos com origem a registrar", ""])
    if origin_pending:
        for asset in origin_pending:
            lines.append(f"- `{asset['path']}`")
    else:
        lines.append("Nenhum.")

    REGISTRY_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


def check_registry(repo_dir: Path) -> list[str]:
    registry = build_registry(repo_dir)
    problems = []
    for asset in registry["assets"]:
        if asset.get("md5") is None:
            continue
        path = repo_dir / asset["path"]
        if not path.exists():
            problems.append(f"missing: {asset['path']}")
            continue
        actual = _md5(path)
        expected = asset.get("expected_md5") or asset.get("md5")
        if expected and actual != expected:
            problems.append(f"md5 mismatch: {asset['path']}")

    for manifest in _load_manifests(repo_dir):
        for shot in manifest["shots"].values():
            filename = shot.get("file")
            found = any(
                asset.get("manifest") == manifest["path"] and Path(asset["path"]).name == filename
                for asset in registry["assets"]
            )
            if not found:
                problems.append(f"missing in manifest: {manifest['path']}::{filename}")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description="Registro de ativos com origem/licença e hashes")
    parser.add_argument("--check", action="store_true", help="Verifica hashes sem reescrever o registro")
    args = parser.parse_args()

    if args.check:
        problems = check_registry(REPO_DIR)
        if problems:
            print(f"❌ {len(problems)} problema(s) de hash/arquivo:")
            for problem in problems:
                print(f"   - {problem}")
            return 1
        print("✅ Todos os ativos com manifesto estão íntegros.")
        return 0

    registry = build_registry(REPO_DIR)
    write_registry(REPO_DIR, registry)
    print(f"Registro gravado: {REGISTRY_JSON}")
    print(f"Resumo gravado: {REGISTRY_MD}")
    print(f"Episódios: {registry['summary']['episodes']} · Identidade: {registry['summary']['identity_assets']} "
          f"· Finais: {registry['summary']['final_assets']} "
          f"(verificados: {registry['summary']['verified_final_assets']}, "
          f"não verificados: {registry['summary']['unverified_final_assets']}, "
          f"origem a registrar: {registry['summary']['origin_pending']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())