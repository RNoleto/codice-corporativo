#!/usr/bin/env python3

"""Copia o bruto e o projeto de um episódio para backup local (pasta sincronizada com o Drive).

Uso:
    python tools/studio/backup_projeto.py <numero> <topico>

Exemplo:
    python tools/studio/backup_projeto.py 07 chainsaw_man_makima

O script:
  1. Copia acervo_bruto/ e roteiro/ do episódio para <canal>/backup/epXX_<topico>/
  2. Registra o ID da pasta raiz do Drive do canal (config/drive_registry.json)
  3. Gera BACKUP_INFO.json com caminhos, data e status

O envio real para o Google Drive pode ser feito depois com upload_drive.py
ou com o cliente do Google Drive sincronizando a pasta de backup local.
"""

import json
import shutil
from datetime import datetime
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent.parent
CHANNEL_ID = "fora-do-roteiro" if "fora-do-roteiro" in REPO_DIR.name else "codice-corporativo"
DRIVE_REGISTRY = REPO_DIR / "config" / "drive_registry.json"

BACKUP_SUBFOLDERS = ["acervo_bruto", "roteiro"]


def backup_episodio(numero: int, topico: str) -> int:
    slug = topico.lower().strip().replace(" ", "_")
    ep_pasta = REPO_DIR / "episodios" / f"ep{numero:02d}_{slug}"

    if not ep_pasta.exists():
        print(f"Episódio não encontrado: {ep_pasta}")
        return 1

    # Carrega o registro do Drive para saber as pastas do canal
    try:
        with open(DRIVE_REGISTRY, encoding="utf-8") as f:
            registry = json.load(f)
    except FileNotFoundError:
        print(f"drive_registry.json não encontrado: {DRIVE_REGISTRY}")
        return 1

    canal_info = registry.get("channels", {}).get(CHANNEL_ID)
    if not canal_info:
        print(f"Canal não encontrado no drive_registry: {CHANNEL_ID}")
        return 1

    # Cria a pasta de backup local
    backup_root = REPO_DIR / "backup"
    ep_backup = backup_root / f"ep{numero:02d}_{slug}"
    ep_backup.mkdir(parents=True, exist_ok=True)

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    info = {
        "canal": CHANNEL_ID,
        "episodio": f"ep{numero:02d}_{slug}",
        "data_backup": now,
        "origem": str(ep_pasta),
        "destino_local": str(ep_backup),
        "drive_root_folder_id": canal_info.get("root_folder_id"),
        "drive_episodios_folder_id": canal_info.get("subfolders", {}).get("episodios"),
        "pastas_copiadas": [],
        "status": "concluido",
    }

    for sub in BACKUP_SUBFOLDERS:
        origem_sub = ep_pasta / sub
        destino_sub = ep_backup / sub
        if origem_sub.exists():
            shutil.copytree(origem_sub, destino_sub, dirs_exist_ok=True)
            info["pastas_copiadas"].append(sub)
            print(f"  Copiado: {sub}/")
        else:
            print(f"  (ignorada, não existe) {sub}/")

    # Copia também canal.json se existir na raiz do canal
    canal_json = REPO_DIR / "canal.json"
    if canal_json.exists():
        shutil.copy2(canal_json, ep_backup / "canal.json")
        info["pastas_copiadas"].append("canal.json")

    info_path = ep_backup / "BACKUP_INFO.json"
    with open(info_path, "w", encoding="utf-8") as f:
        json.dump(info, f, ensure_ascii=False, indent=2)

    print(f"\nBackup concluído: {ep_backup}")
    print(f"  Drive root: {info['drive_root_folder_id']}")
    print(f"  Drive episodios: {info['drive_episodios_folder_id']}")
    print(f"  Info: {info_path}")
    print()
    print("Próximo passo: enviar o conteúdo de backup/ para o Google Drive")
    print("  (usando upload_drive.py ou o cliente do Google Drive sincronizado)")
    return 0


if __name__ == "__main__":
    import sys

    if len(sys.argv) not in (3, 4):
        print(f"Uso: python backup_projeto.py <numero> <topico>")
        print(f"Exemplo: python backup_projeto.py 07 chainsaw_man_makima")
        sys.exit(1)
    if len(sys.argv) == 4 and sys.argv[1].lower() in ("fdr", "codice"):
        print(f"ℹ️ Este repositório é {CHANNEL_ID}; o argumento de canal é ignorado.")
    try:
        numero = int(sys.argv[1] if len(sys.argv) == 3 else sys.argv[2])
    except ValueError:
        print("Erro: <numero> deve ser um inteiro (ex: 07)")
        sys.exit(1)
    topico = sys.argv[2] if len(sys.argv) == 3 else sys.argv[3]
    raise SystemExit(backup_episodio(numero, topico))