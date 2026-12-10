#!/usr/bin/env python3
"""
Executor Universal da Esteira de Produção · Canal atual.

Modo Enxuto (padrão): pula HTML/PDF pesados e usa upload_drive.py (--lite) para
economizar tokens, tempo de CPU e upload. Use --com-pdf ou --full-drive quando precisar.

A esteira falha antes de executar se alguma etapa obrigatória não existir no repositório.
Use --skip para pular uma etapa conscientemente.

Uso:
    python tools/studio/rodar_esteira.py --ep 06 --sync
    python tools/studio/rodar_esteira.py --ep 07 --dry-run
    python tools/studio/rodar_esteira.py --ep 10 --com-pdf --full-drive --sync
"""

import argparse
import subprocess
import sys
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent.parent
CHANNEL_ID = "fora-do-roteiro" if "fora-do-roteiro" in REPO_DIR.name else "codice-corporativo"
CANAL_SHORT = "fdr" if CHANNEL_ID == "fora-do-roteiro" else "codice"


def resolve_channel(canal_arg: str | None) -> tuple[str, Path]:
    if canal_arg is None:
        return CANAL_SHORT, REPO_DIR
    c = canal_arg.strip().lower()
    if c in ("fdr", "fora-do-roteiro", "foradoroteiro"):
        channel_id = "fdr"
    elif c in ("codice", "codice-corporativo", "codicecorporativo"):
        channel_id = "codice"
    else:
        raise ValueError(f"Canal desconhecido '{canal_arg}'.")
    if channel_id != CANAL_SHORT:
        raise ValueError(f"Este repositório é {CHANNEL_ID}; use --canal {CHANNEL_ID} ou omita a opção.")
    return CANAL_SHORT, REPO_DIR


def build_steps_fdr(tools: Path, ep: int, com_pdf: bool, full_drive: bool) -> list[tuple[str, list[str]]]:
    e = f"{ep:02d}"
    steps: list[tuple[str, list[str]]] = [
        ("curar", [str(tools / f"curar_acervo_ep{e}.py")]),
        ("clipes", [str(tools / f"preparar_clipes_ep{e}.py")]),
        ("capas", [str(tools / f"gerar_capas_ep{e}.py")]),
        ("thumbs", [str(tools / f"gerar_thumbs_ab_ep{e}.py")]),
    ]
    if com_pdf:
        steps.append(("html", [str(tools / f"gerar_roteiro_visual_ep{e}.py")]))
        steps.append(("pdf", [str(tools / f"gerar_pdf_roteiro_ep{e}.py")]))
    steps.extend([
        ("tts", [str(tools / f"sintetizar_narracao_ep{e}.py")]),
        ("master", [str(tools / f"renderizar_episodio_{e}_fdr.py")]),
        ("prep_short", [str(tools / f"preparar_short_ep{e}.py")]),
        ("short", [str(tools / f"renderizar_short_ep{e}_fdr.py")]),
    ])
    drive_cmd = [str(REPO_DIR / "tools" / "studio" / "upload_drive.py"), "--ep", str(ep)]
    if full_drive:
        drive_cmd.append("--full")
    steps.append(("drive", drive_cmd))
    return steps


def build_steps_codice(tools: Path, ep: int) -> list[tuple[str, list[str]]]:
    e = f"{ep:02d}"
    capas = tools / f"gerar_capas_completas_ep{e}.py"
    if not capas.exists():
        capas = tools / f"gerar_capas_ep{e}.py"
    drive = tools / f"upload_capas_ep{e}_drive.py"
    return [
        ("curar", [str(tools / f"curar_acervo_ep{e}.py")]),
        ("capas", [str(capas)]),
        ("creditos_apply", [str(tools / "studio" / "aplicar_creditos.py"), "--ep", str(ep)]),
        ("creditos", [str(tools / "studio" / "check_creditos.py"), "--ep", str(ep)]),
        ("drive", [str(drive)]),
    ]


def main():
    parser = argparse.ArgumentParser(description="Executor da Esteira do Canal (falha rápido em etapas ausentes)")
    parser.add_argument("--canal", help="Opcional; deve corresponder ao repositório atual (fdr | codice)")
    parser.add_argument("--ep", required=True, type=int, help="Número do episódio (ex: 6)")
    parser.add_argument("--from", dest="start_from", help="Começar a partir da etapa (ex: tts, master, short, drive)")
    parser.add_argument("--skip", default="", help="Etapas a pular separadas por vírgula")
    parser.add_argument("--legacy", action="store_true", help="Pula a etapa 'creditos' (episódios já publicados)")
    parser.add_argument("--com-pdf", action="store_true", help="Inclui geração de HTML Showcase e PDF")
    parser.add_argument("--full-drive", action="store_true", help="Envia também subpastas brutas ao Drive")
    parser.add_argument("--sync", action="store_true", help="Rodar studio_sync.py ao final")
    parser.add_argument("--dry-run", action="store_true", help="Apenas listar os comandos que seriam executados")
    args = parser.parse_args()

    canal, ch_dir = resolve_channel(args.canal)
    tools = ch_dir / "tools"
    steps = build_steps_fdr(tools, args.ep, args.com_pdf, args.full_drive) if canal == "fdr" else build_steps_codice(tools, args.ep)
    if args.legacy:
        steps = [(name, cmd) for name, cmd in steps if name not in {"creditos", "creditos_apply"}]
    skip_set = {s.strip() for s in args.skip.split(",") if s.strip()}

    step_names = {name for name, _ in steps}
    if args.start_from and args.start_from not in step_names:
        print(f"❌ Etapa inicial desconhecida: {args.start_from}")
        print(f"   Etapas disponíveis: {', '.join(sorted(step_names))}")
        raise SystemExit(2)

    started = args.start_from is None
    queue: list[tuple[str, list[str]]] = []
    missing: list[tuple[str, str]] = []
    for step_name, cmd_args in steps:
        if step_name == args.start_from:
            started = True
        if not started:
            continue
        if step_name in skip_set:
            continue
        if Path(cmd_args[0]).exists():
            queue.append((step_name, cmd_args))
        else:
            missing.append((step_name, cmd_args[0]))

    if missing:
        print(f"=== ESTEIRA {canal.upper()} · EP {args.ep:02d} ===")
        print("❌ Etapas obrigatórias ausentes:")
        for step_name, cmd in missing:
            print(f"   - [{step_name:10}] {cmd}")
        print("\nDica: use --skip para pular etapas conscientemente ou crie os scripts faltantes.")
        raise SystemExit(2)

    if args.sync:
        queue.append(("sync", [str(REPO_DIR / "tools" / "studio" / "studio_sync.py")]))

    mode_lbl = "COMPLETA" if (args.com_pdf or args.full_drive) else "ENXUTA (LITE)"
    print(f"=== ESTEIRA {canal.upper()} [{mode_lbl}] · EP {args.ep:02d} ({len(queue)} etapa(s)) ===")
    for step_name, cmd_args in queue:
        rel = Path(cmd_args[0]).relative_to(REPO_DIR)
        extra = " " + " ".join(cmd_args[1:]) if len(cmd_args) > 1 else ""
        print(f"  -> [{step_name:10}] {rel}{extra}")

    if args.dry_run:
        print("\n[DRY-RUN] Nenhuma etapa executada.")
        return

    for step_name, cmd_args in queue:
        print(f"\n>>> Executando [{step_name}]: {' '.join(cmd_args)}")
        res = subprocess.run([sys.executable, *cmd_args], cwd=str(REPO_DIR))
        if res.returncode != 0:
            raise SystemExit(f"Falha na etapa '{step_name}' (código {res.returncode}).")

    print("\n[CONCLUIDO] Esteira finalizada com sucesso!")


if __name__ == "__main__":
    main()