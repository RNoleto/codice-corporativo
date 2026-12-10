#!/usr/bin/env python3

"""
Agendador Universal de YouTube (Master 16:9 + Short 9:16) · Canal atual.

Uso:
    python tools/studio/agendar_youtube.py --ep 06 --master "2026-12-05 19:00" --short "2026-12-06 12:00"
    python tools/studio/agendar_youtube.py --ep 10 --master "2026-12-07 18:00" --dry-run
"""

import argparse
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent.parent
CHANNEL_ID = "fora-do-roteiro" if "fora-do-roteiro" in REPO_DIR.name else "codice-corporativo"
BRT = timezone(timedelta(hours=-3))


def resolve_channel(canal_arg: str | None) -> tuple[str, Path]:
    if canal_arg is None:
        return CHANNEL_ID, REPO_DIR
    c = canal_arg.strip().lower()
    if c in ("fdr", "fora-do-roteiro", "foradoroteiro"):
        channel_id = "fdr"
    elif c in ("codice", "codice-corporativo", "codicecorporativo"):
        channel_id = "codice"
    else:
        raise ValueError(f"Canal desconhecido '{canal_arg}'. Use 'fdr' ou 'codice'.")
    if channel_id != CHANNEL_ID:
        raise ValueError(f"Este repositório é {CHANNEL_ID}; use --canal {CHANNEL_ID} ou omita a opção.")
    return CHANNEL_ID, REPO_DIR


def find_episode_dir(channel_dir: Path, ep_num: int) -> Path:
    prefix = f"ep{ep_num:02d}_"
    matches = sorted([d for d in (channel_dir / "episodios").iterdir() if d.is_dir() and d.name.startswith(prefix)])
    if not matches:
        raise FileNotFoundError(f"Nenhuma pasta encontrada começando com '{prefix}' em {channel_dir / 'episodios'}")
    return matches[-1]


def brt_to_utc_iso(dt_str: str) -> str:
    """Converte 'YYYY-MM-DD HH:MM' (horário de Brasília -03:00) para UTC ISO-8601."""
    dt = datetime.strptime(dt_str.strip(), "%Y-%m-%d %H:%M").replace(tzinfo=BRT)
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def pick_first(patterns: list[Path], fallback_glob: tuple[Path, str] | None = None) -> Path | None:
    for p in patterns:
        if p.exists():
            return p
    if fallback_glob:
        base, pat = fallback_glob
        if base.exists():
            found = sorted(base.glob(pat))
            if found:
                return found[0]
    return None


def extract_title_from_script(ep_dir: Path, ep_num: int) -> str:
    for md in sorted((ep_dir / "roteiro").glob("*.md")):
        for line in md.read_text(encoding="utf-8", errors="ignore").splitlines():
            if line.startswith("## ") and not line.startswith("## 📋") and not line.startswith("## 🗺️") and not line.startswith("## 📜"):
                return line.lstrip("# ").replace("*", "").strip()
    return f"Episódio {ep_num:02d}"


def build_default_description(ep_dir: Path, title: str, canal: str) -> str:
    txt_candidates = sorted(ep_dir.glob("descricao*.txt"))
    if txt_candidates:
        return txt_candidates[0].read_text(encoding="utf-8").strip()

    handle = "@foradoroteiro" if canal == "fdr" else "@codicecorporativo"
    canal_nome = "Fora do Roteiro" if canal == "fdr" else "Códice Corporativo"
    return (
        f"{title}\n\n"
        f"Análise completa no canal {canal_nome} ({handle}).\n"
        "Comente abaixo sua opinião e inscreva-se para os próximos episódios!\n\n"
        f"#{canal_nome.replace(' ', '')}"
    )


def main():
    parser = argparse.ArgumentParser(description="Agendador Universal de YouTube (FDR & Códice)")
    parser.add_argument("--canal", help="Opcional; deve corresponder ao repositório atual (fdr | codice)")
    parser.add_argument("--ep", required=True, type=int, help="Número do episódio (ex: 6 ou 06)")
    parser.add_argument("--master", dest="master_dt", help="Data/hora BRT do vídeo principal: 'YYYY-MM-DD HH:MM'")
    parser.add_argument("--short", dest="short_dt", help="Data/hora BRT do Short 9:16: 'YYYY-MM-DD HH:MM'")
    parser.add_argument("--only", choices=["both", "master", "short"], default="both", help="O que agendar")
    parser.add_argument("--titulo", help="Sobrescrever título do vídeo principal")
    parser.add_argument("--short-titulo", help="Sobrescrever título do Short")
    parser.add_argument("--privacidade", default="private", choices=["private", "unlisted", "public"])
    parser.add_argument("--dry-run", action="store_true", help="Mostra o plano sem enviar ao YouTube")
    parser.add_argument("--skip-credit-check", action="store_true", help="Pula o gate de créditos (só para episódios legados)")
    args = parser.parse_args()

    canal, channel_dir = resolve_channel(args.canal)
    ep_dir = find_episode_dir(channel_dir, args.ep)

    if not args.skip_credit_check:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from check_creditos import check_episode

        rows, stats = check_episode(channel_dir, args.ep)
        if stats.get("error") or stats["shots"] == 0:
            print(f"❌ Gate de créditos: nenhum manifesto/ativo encontrado para EP {args.ep:02d}.")
            return 2
        pending = [r for r in rows if r["status"] != "ok"]
        if pending:
            print(f"❌ Gate de créditos: {len(pending)} ativo(s) sem metadado completo.")
            for r in pending[:10]:
                print(f"   - [{r['ownership']}] {r['file']} — faltando: {r['missing']}")
            print("Preencha os manifests ou use --skip-credit-check apenas para episódios legados.")
            return 1
        print(f"✅ Gate de créditos: {stats['shots']} ativos válidos.")

    master_mp4 = pick_first([], (ep_dir / "renders", "*Master*.mp4")) or pick_first([], (ep_dir / "renders", "*.mp4"))
    master_thumb = pick_first([], (ep_dir / "thumbnails", "*opcaoA*.jpg")) or pick_first([], (ep_dir / "thumbnails", "*.jpg"))
    short_mp4 = pick_first([], (ep_dir / "short", "short_*.mp4")) or pick_first([], (ep_dir / "short", "*.mp4"))
    short_thumb = pick_first([], (ep_dir / "short", "capa_short*.jpg"))

    meta_p = ep_dir / "metadata_yt.json"
    meta = json.loads(meta_p.read_text(encoding="utf-8")) if meta_p.exists() else {}

    main_title = args.titulo or meta.get("title") or extract_title_from_script(ep_dir, args.ep)
    short_title = args.short_titulo or meta.get("short_title") or f"{main_title[:88]} #shorts"
    main_desc = meta.get("description") or build_default_description(ep_dir, main_title, canal)
    default_tags = ["Fora do Roteiro", "Análise Psicológica", "Cultura Pop"] if canal == "fdr" else ["Códice Corporativo", "Negócios", "Documentário"]
    main_tags = meta.get("tags") or default_tags
    short_tags = meta.get("short_tags") or (default_tags + ["Shorts"])

    master_utc = brt_to_utc_iso(args.master_dt) if args.master_dt else None
    short_utc = brt_to_utc_iso(args.short_dt) if args.short_dt else None

    print("=" * 72)
    print(f"🎬 AGENDADOR UNIVERSAL · Canal={canal.upper()} · EP {args.ep:02d} ({ep_dir.name})")
    print("=" * 72)
    if args.only in ("both", "master"):
        print(f"  [MASTER] Vídeo : {master_mp4}")
        print(f"           Thumb : {master_thumb}")
        print(f"           Título: {main_title}")
        print(f"           Agenda: {args.master_dt or 'Imediato (' + args.privacidade + ')'} -> UTC {master_utc}")
    if args.only in ("both", "short"):
        print(f"  [SHORT]  Vídeo : {short_mp4}")
        print(f"           Capa  : {short_thumb}")
        print(f"           Título: {short_title}")
        print(f"           Agenda: {args.short_dt or 'Imediato (' + args.privacidade + ')'} -> UTC {short_utc}")

    if args.dry_run:
        print("\n[DRY-RUN] Nenhuma alteração enviada ao YouTube.")
        return

    if canal == "fdr":
        sys.path.insert(0, str(REPO_DIR / "tools"))
        from youtube_uploader_fdr import ForaDoRoteiroUploader
        uploader = ForaDoRoteiroUploader()
    else:
        sys.path.insert(0, str(REPO_DIR / "tools"))
        from youtube_uploader import YouTubeUploader
        uploader = YouTubeUploader()

    uploader.authenticate()
    out_data = {"canal": canal, "ep": args.ep, "ep_dir": ep_dir.name}

    if args.only in ("both", "master"):
        assert master_mp4 and master_mp4.exists(), "Vídeo Master MP4 não encontrado em renders/."
        if canal == "fdr":
            res_m = uploader.upload_episode_video(
                file_path=str(master_mp4),
                title=main_title,
                description=main_desc,
                tags=main_tags,
                thumbnail_path=str(master_thumb) if master_thumb else None,
                privacy_status=args.privacidade,
                publish_at=master_utc,
            )
        else:
            res_m = uploader.upload_video(
                file_path=str(master_mp4),
                title=main_title,
                description=main_desc,
                tags=main_tags,
                privacy_status=args.privacidade,
                publish_at=master_utc,
                thumbnail_path=str(master_thumb) if master_thumb else None,
            )
        out_data["master"] = res_m
        print(f"  [OK] Master enviado: {res_m.get('url')}")

    if args.only in ("both", "short"):
        assert short_mp4 and short_mp4.exists(), "Short MP4 não encontrado em short/."
        short_desc = f"{main_title}\n\nConfira a análise completa no canal!\n#shorts"
        if canal == "fdr":
            res_s = uploader.upload_episode_video(
                file_path=str(short_mp4),
                title=short_title,
                description=short_desc,
                tags=short_tags,
                thumbnail_path=str(short_thumb) if short_thumb else None,
                privacy_status=args.privacidade,
                publish_at=short_utc,
            )
        else:
            res_s = uploader.upload_video(
                file_path=str(short_mp4),
                title=short_title,
                description=short_desc,
                tags=short_tags,
                privacy_status=args.privacidade,
                publish_at=short_utc,
                thumbnail_path=str(short_thumb) if short_thumb else None,
            )
        out_data["short"] = res_s
        print(f"  [OK] Short enviado: {res_s.get('url')}")

    sched_out = ep_dir / f"agendamento_ep{args.ep:02d}_youtube.json"
    sched_out.write_text(json.dumps(out_data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\n[CONCLUIDO] Registro salvo em {sched_out}")


if __name__ == "__main__":
    raise SystemExit(main())