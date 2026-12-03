"""
Setup do Ambiente Maestri · Códice Corporativo
Restaura o canvas com todos os 5 agentes, 4 notas e 4 portais na máquina de casa.
"""

import os
import sys
import json
import shutil
from pathlib import Path

# Diretórios base
SCRIPT_DIR = Path(__file__).resolve().parent
REPO_DIR = SCRIPT_DIR.parent.parent
MAESTRI_USER_DIR = Path.home() / ".maestri"

WORKSPACE_ID = "9e35c246-df32-4518-b636-2f744373a29d"
ORIGINAL_PATH = "C:\\Users\\95661913249\\Documents\\Pessoal\\youtube"
CURRENT_REPO_PATH = str(REPO_DIR).replace("/", "\\")

def setup():
    print("\n=======================================================")
    print("🎩 RESTAURANDO AMBIENTE MAESTRI · CÓDICE CORPORATIVO")
    print("=======================================================")
    print(f"📁 Diretório do Projeto Local: {CURRENT_REPO_PATH}")
    print(f"⚙️ Diretório de Configurações do Maestri: {MAESTRI_USER_DIR}\n")

    if not MAESTRI_USER_DIR.exists():
        MAESTRI_USER_DIR.mkdir(parents=True, exist_ok=True)
        print("✓ Diretório ~/.maestri criado.")

    # 1. Instalar Partitura
    partituras_dir = MAESTRI_USER_DIR / "partituras"
    partituras_dir.mkdir(parents=True, exist_ok=True)
    partitura_src = SCRIPT_DIR / "Codice_Corporativo.maestripartitura"
    if partitura_src.exists():
        partitura_dest = partituras_dir / "A24A3485-1ED7-41EB-9B16-53D091F98F28.maestripartitura"
        shutil.copy2(partitura_src, partitura_dest)
        print(f"✓ Partitura instalada com sucesso em: {partitura_dest.name}")

    # 2. Instalar Backup (.maestribak)
    backups_dir = MAESTRI_USER_DIR / "backups"
    backups_dir.mkdir(parents=True, exist_ok=True)
    backup_src = SCRIPT_DIR / "Codice_Corporativo_backup.maestribak"
    if backup_src.exists():
        backup_dest = backups_dir / "Codice_Corporativo_Restaurado.maestribak"
        shutil.copy2(backup_src, backup_dest)
        print(f"✓ Backup de restauração instalado em: {backup_dest.name}")

    # 3. Configurar Workspace Direto
    ws_dir = MAESTRI_USER_DIR / "workspaces" / WORKSPACE_ID
    ws_notes_dir = ws_dir / "notes"
    ws_dir.mkdir(parents=True, exist_ok=True)
    ws_notes_dir.mkdir(parents=True, exist_ok=True)

    template_src = SCRIPT_DIR / "workspace_template.json"
    if template_src.exists():
        with open(template_src, "r", encoding="utf-8") as f:
            content = f.read()
        
        # Ajustar caminhos absolutos para o caminho desta máquina
        adapted_content = content.replace(ORIGINAL_PATH, CURRENT_REPO_PATH)
        # Também ajustar caso venha com barras normais
        adapted_content = adapted_content.replace(ORIGINAL_PATH.replace("\\", "/"), str(REPO_DIR).replace("\\", "/"))

        ws_dest = ws_dir / "workspace.json"
        with open(ws_dest, "w", encoding="utf-8") as f:
            f.write(adapted_content)
        print("✓ Arquivo workspace.json gerado e adaptado para o caminho desta máquina.")

    # 4. Copiar Notas do Canvas
    notes_src_dir = SCRIPT_DIR / "notes"
    if notes_src_dir.exists():
        for note_file in notes_src_dir.glob("*.md"):
            dest_note = ws_notes_dir / note_file.name
            shutil.copy2(note_file, dest_note)
            print(f"  - Nota copiada: {note_file.name}")
        print("✓ Todas as 4 notas do canvas foram restauradas com sucesso.")

    print("\n=======================================================")
    print("🎉 AMBIENTE MAESTRI CONFIGURADO COM SUCESSO!")
    print("=======================================================")
    print("Como abrir no seu Maestri em casa:")
    print("1. Abra o aplicativo Maestri.")
    print("2. No menu lateral ou tela inicial, o workspace 'Códice Corporativo'")
    print("   já estará listado apontando para esta pasta.")
    print("3. Se preferir criar um novo canvas em branco e colar:")
    print("   Abra a paleta de Partituras (ou digite: maestri partitura insert 'Codice Corporativo').")
    print("=======================================================\n")

if __name__ == "__main__":
    setup()
