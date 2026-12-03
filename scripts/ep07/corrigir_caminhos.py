from pathlib import Path

ep7_dir = Path(r"C:\Users\95661913249\Documents\Pessoal\youtube\codice-corporativo\scripts\ep07")

old_patterns = [
    r'Path(__file__).resolve().parent.parent.parent',
    r'Path("D:/Documents/Codice-Corporativo")',
    r'r"C:\Users\95661913249\Documents\Pessoal\youtube\codice-corporativo"',
    r'"D:/Documents/Codice-Corporativo"'
]

for py_file in ep7_dir.glob("*.py"):
    text = py_file.read_text(encoding="utf-8")
    modified = False
    
    # Substituir padrão BASE_DIR = Path(...)
    if 'Path(r"D:\\Documents\\Codice-Corporativo")' in text:
        text = text.replace('Path(r"D:\\Documents\\Codice-Corporativo")', 'Path(__file__).resolve().parent.parent.parent')
        modified = True
    
    # Substituir caminhos diretos
    if r"C:\Users\95661913249\Documents\Pessoal\youtube\codice-corporativo" in text:
        text = text.replace(r"C:\Users\95661913249\Documents\Pessoal\youtube\codice-corporativo", r"C:\Users\95661913249\Documents\Pessoal\youtube\codice-corporativo")
        modified = True

    if modified:
        py_file.write_text(text, encoding="utf-8")
        print(f"✓ Atualizado: {py_file.name}")

print("Concluído!")
