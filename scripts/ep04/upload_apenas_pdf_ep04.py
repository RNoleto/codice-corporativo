import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR / "tools"))
from google_drive_manager import GoogleDriveManager

mgr = GoogleDriveManager()
mgr.authenticate()

root_id, _ = mgr.get_root_folder()
ep_id, _ = mgr.get_or_create_folder("Episódio 04 - Netflix vs Blockbuster", parent_id=root_id)

pdf_path = BASE_DIR / "A_Guerra_do_Streaming_Netflix_vs_Blockbuster_Roteiro_Visual.pdf"
print(f"Enviando apenas o PDF atualizado ({pdf_path.stat().st_size / (1024*1024):.2f} MB)...")
file_id, link = mgr.upload_file(pdf_path, ep_id, custom_name="A_Guerra_do_Streaming_Netflix_vs_Blockbuster_Roteiro_Visual.pdf")
print(f"✓ PDF enviado com sucesso!")
print(f"🔗 Link direto: {link}")
