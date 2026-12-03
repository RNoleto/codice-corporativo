import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from tools.google_drive_manager import GoogleDriveManager

mgr = GoogleDriveManager()
mgr.authenticate()

ep09_id = "1hqquFMpohz_7X-g5KEGQ8oBxiMMde838"

# 1. Obter subpasta de imagens
sub_id, sub_link = mgr.get_or_create_folder("01_Imagens_e_Cortes_do_Episodio", parent_id=ep09_id)

img_c2c = Path(__file__).resolve().parent.parent.parent / "producao" / "ep09" / "imagens" / "c2_c.jpg"
res_c2c = mgr.upload_file(img_c2c, sub_id, custom_name="c2_c.jpg")
c2c_link = res_c2c.get("webViewLink")
print(f"✓ c2_c.jpg enviado: {c2c_link}")

# 2. Upload do PDF atualizado na raiz do Ep 09
pdf_path = next((p for p in [Path(__file__).resolve().parent.parent.parent / "A_Morte_da_Kodak_Roteiro_Visual.pdf", Path(__file__).resolve().parent.parent.parent.parent / "A_Morte_da_Kodak_Roteiro_Visual.pdf"] if p.exists()), Path(__file__).resolve().parent.parent.parent / "A_Morte_da_Kodak_Roteiro_Visual.pdf")
res_pdf = mgr.upload_file(pdf_path, ep09_id, custom_name="01_Roteiro_Visual_Diagramado_Ep09.pdf")
pdf_link = res_pdf.get("webViewLink")
print(f"✓ PDF atualizado enviado: {pdf_link}")

print("\n🎉 Uploads concluídos com sucesso!")
