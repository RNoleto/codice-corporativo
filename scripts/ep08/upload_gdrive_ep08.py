"""
Upload de Documentação e Roteiro Visual para o Google Drive · Episódio 08: Sony vs. Nintendo
Códice Corporativo
Envia o PDF Diagramado, o Showcase HTML e o Roteiro Markdown para a pasta oficial do Episódio 08 no Google Drive.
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
    print("📌 Episódio 08: A Traição de 1991 (Sony vs. Nintendo)")
    print("=======================================================")
    
    manager = GoogleDriveManager()
    manager.authenticate()
    
    # 1. Obter ou criar pasta principal do Episódio 08 na raiz do Códice Corporativo
    ep_folder_name = "Episódio 08 - A Traição de 1991 (Sony vs Nintendo)"
    ep_id, ep_link = manager.get_or_create_folder(ep_folder_name, parent_id=manager.root_folder_id)
    make_public_readable(manager.service, ep_id)
    print(f"📁 Pasta do Episódio 08 vinculada: '{ep_folder_name}' (ID: {ep_id})")
    print(f"🔗 Link da Pasta Principal: {ep_link}\n")
    
    # 2. Arquivos para revisão imediata no mobile
    pdf_path = BASE_DIR / "A_Traicao_Que_Criou_o_PlayStation_Roteiro_Visual.pdf"
    html_showcase = BASE_DIR / "a-traicao-que-criou-o-playstation.html"
    roteiro_md = BASE_DIR / "roteiros" / "roteiro-sony-vs-nintendo-playstation.md"
    
    files_to_upload = [
        (pdf_path, "01_Roteiro_Visual_Diagramado_Ep08.pdf", "PDF Completo Diagramado (Ideal para Mobile)"),
        (html_showcase, "02_Showcase_Interativo_Ep08.html", "Showcase HTML Interativo"),
        (roteiro_md, "03_Roteiro_Tecnico_Ep08.md", "Roteiro Técnico em Markdown")
    ]
    
    uploaded_links = {}
    for fpath, fname, desc in files_to_upload:
        if fpath.exists():
            print(f"⬆️  Enviando: {desc} ({fname})...")
            res = manager.upload_file(fpath, ep_id, custom_name=fname)
            fid = res.get("id")
            if fid:
                make_public_readable(manager.service, fid)
                # Obter link atualizado
                finfo = manager.service.files().get(fileId=fid, fields="webViewLink, webContentLink").execute()
                link = finfo.get("webViewLink", f"https://drive.google.com/file/d/{fid}/view?usp=sharing")
                uploaded_links[desc] = link
                print(f"   ✓ Link Direto: {link}")
    
    # Salvar registro do link na pasta de produção
    link_file = BASE_DIR / "producao" / "ep08" / "drive_links_ep08.txt"
    link_file.parent.mkdir(parents=True, exist_ok=True)
    with open(link_file, "w", encoding="utf-8") as f:
        f.write(f"PASTA DO EPISÓDIO 08: {ep_link}\n")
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
