"""
Script de Refatoração de Caminhos Estáticos para Dinâmicos
Substitui caminhos hardcoded por caminhos relativos portáteis com Path(__file__).
"""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent

def refactor():
    print("=== REFATORANDO SCRIPTS PARA CAMINHOS DINÂMICOS ===")
    
    # 1. Scripts em scripts/*.py
    scripts_dir = ROOT / "scripts"
    for py_file in scripts_dir.glob("*.py"):
        if py_file.name == "refatorar_caminhos_dinamicos.py":
            continue
        content = py_file.read_text(encoding="utf-8")
        orig = content
        
        # Substituir BASE_DIR
        content = re.sub(
            r'BASE_DIR\s*=\s*Path\(r?"C:\\Users\\95661913249\\Documents\\Pessoal\\youtube"\)',
            'BASE_DIR = Path(__file__).resolve().parent.parent',
            content
        )
        content = re.sub(
            r'Path\(r?"C:\\Users\\95661913249\\Documents\\Pessoal\\youtube"\)',
            'Path(__file__).resolve().parent.parent',
            content
        )
        
        if content != orig:
            py_file.write_text(content, encoding="utf-8")
            print(f"✓ Atualizado scripts/{py_file.name}")
            
    # 2. Scripts em scripts/ep02/*.py
    ep02_dir = scripts_dir / "ep02"
    if ep02_dir.exists():
        for py_file in ep02_dir.glob("*.py"):
            content = py_file.read_text(encoding="utf-8")
            orig = content
            
            content = re.sub(
                r'BASE_DIR\s*=\s*Path\(r?"C:\\Users\\95661913249\\Documents\\Pessoal\\youtube\\producao\\ep02\\acervo_bruto"\)',
                'BASE_DIR = Path(__file__).resolve().parent.parent.parent / "producao" / "ep02" / "acervo_bruto"',
                content
            )
            content = re.sub(
                r'BASE_DIR\s*=\s*Path\(r?"C:\\Users\\95661913249\\Documents\\Pessoal\\youtube\\producao\\ep02"\)',
                'BASE_DIR = Path(__file__).resolve().parent.parent.parent / "producao" / "ep02"',
                content
            )
            content = re.sub(
                r'BASE_DIR\s*=\s*Path\(r?"C:\\Users\\95661913249\\Documents\\Pessoal\\youtube"\)',
                'BASE_DIR = Path(__file__).resolve().parent.parent.parent',
                content
            )
            content = re.sub(
                r'Path\(r?"C:\\Users\\95661913249\\Documents\\Pessoal\\youtube"\)',
                'Path(__file__).resolve().parent.parent.parent',
                content
            )
            
            if content != orig:
                py_file.write_text(content, encoding="utf-8")
                print(f"✓ Atualizado scripts/ep02/{py_file.name}")
                
    print("\n✓ Todos os scripts foram refatorados com sucesso para portabilidade total!")

if __name__ == "__main__":
    refactor()
