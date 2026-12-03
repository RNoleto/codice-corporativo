"""
Upload de Documentação, Roteiro Visual e Miniaturas para o Google Drive · Episódio 09: A Morte da Kodak
Códice Corporativo
Envia o PDF Diagramado, o Showcase HTML, o Roteiro Markdown e as Miniaturas para a pasta oficial no Google Drive.
"""

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR))
from tools.google_drive_manager import GoogleDriveManager

def make_public_readable(service, file_id):
    """Garante permissão de leitura para visualização direta no celular."""
    try:
        service.permissions().create(
            fileId=file_id,
            body={"type": "anyone", "role": "reader"},
            fields="id"
        ).execute()
    except Exception as e:
        print(f"   [Permissão] Nota: {e}")

def main():
    print("=======================================================")
    print("☁️ ENVIANDO ROTEIRO E DOSSIÊ VISUAL PARA O GOOGLE DRIVE")
    print("📌 Episódio 09: A Morte da Kodak (A Invenção Proibida)")
    print("=======================================================")
    
    manager = GoogleDriveManager()
    manager.authenticate()
    
    # 1. Obter ou criar pasta principal do Episódio 09 na raiz do Códice Corporativo
    ep_folder_name = "Episódio 09 - A Morte da Kodak (A Invenção Proibida)"
    ep_id, ep_link = manager.get_or_create_folder(ep_folder_name, parent_id=manager.root_folder_id)
    make_public_readable(manager.service, ep_id)
    print(f"📁 Pasta do Episódio 09 vinculada: '{ep_folder_name}' (ID: {ep_id})")
    print(f"🔗 Link da Pasta Principal: {ep_link}\n")
    
    # 2. Arquivos para revisão imediata
    pdf_path = BASE_DIR / "A_Morte_da_Kodak_Roteiro_Visual.pdf"
    html_showcase = BASE_DIR / "a-morte-da-kodak-a-invencao-proibida.html"
    roteiro_md = BASE_DIR / "roteiros" / "roteiro-a-morte-da-kodak.md"
    thumb_a = BASE_DIR / "producao" / "ep09" / "thumbnails" / "thumbnail_ep09_opcao_a_confronto.jpg"
    thumb_b = BASE_DIR / "producao" / "ep09" / "thumbnails" / "thumbnail_ep09_opcao_b_curiosidade.jpg"
    thumb_c = BASE_DIR / "producao" / "ep09" / "thumbnails" / "thumbnail_ep09_opcao_c_versus_iphone.jpg"
    
    files_to_upload = [
        (pdf_path, "01_Roteiro_Visual_Diagramado_Ep09.pdf", "PDF Completo Diagramado (Ideal para Mobile)"),
        (html_showcase, "02_Showcase_Interativo_Ep09.html", "Showcase HTML Interativo"),
        (roteiro_md, "03_Roteiro_Tecnico_Ep09.md", "Roteiro Técnico em Markdown"),
        (thumb_a, "04_Thumbnail_Opcao_A_Confronto.jpg", "Miniatura Opção A (Confronto Dourado vs Vermelho)"),
        (thumb_b, "05_Thumbnail_Opcao_B_Curiosidade.jpg", "Miniatura Opção B (Curiosidade Extrema · Cofre)"),
        (thumb_c, "06_Thumbnail_Opcao_C_Versus_iPhone.jpg", "Miniatura Opção C (Kodak vs Steve Jobs iPhone)")
    ]
    
    uploaded_links = {}
    for fpath, fname, desc in files_to_upload:
        if fpath.exists():
            print(f"⬆️  Enviando: {desc} ({fname})...")
            res = manager.upload_file(fpath, ep_id, custom_name=fname)
            fid = res.get("id")
            if fid:
                make_public_readable(manager.service, fid)
                finfo = manager.service.files().get(fileId=fid, fields="webViewLink, webContentLink").execute()
                link = finfo.get("webViewLink", f"https://drive.google.com/file/d/{fid}/view?usp=sharing")
                uploaded_links[desc] = link
                print(f"   ✓ Link Direto: {link}")
    
    # Salvar registro do link na pasta de produção
    link_file = BASE_DIR / "producao" / "ep09" / "drive_links_ep09.txt"
    link_file.parent.mkdir(parents=True, exist_ok=True)
    with open(link_file, "w", encoding="utf-8") as f:
        f.write(f"PASTA DO EPISÓDIO 09: {ep_link}\n")
        f.write(f"FOLDER_ID: {ep_id}\n\n")
        for desc, link in uploaded_links.items():
            f.write(f"{desc}: {link}\n")
            
    print("\n=======================================================")
    print("🎉 UPLOAD CONCLUÍDO COM SUCESSO!")
    print(f"📂 Pasta no Google Drive: {ep_link}")
    for desc, link in uploaded_links.items():
        print(f"📄 {desc}: {link}")
    print("=======================================================")

if __name__ == "__main__":
    main()
