"""
Upload de Imagens e Dossiê Visual para o Google Drive · Episódio 07: EA vs. Take-Two
Códice Corporativo
Envia todas as imagens (capas, cenas, recortes, split-screens, thumbnails e PDF)
para a pasta oficial do Episódio 07 no Google Drive para revisão visual do usuário.
"""

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR))
from tools.google_drive_manager import GoogleDriveManager

def main():
    print("=======================================================")
    print("☁️ ENVIANDO ACERVO VISUAL PARA O GOOGLE DRIVE")
    print("📌 Episódio 07: A Recusa de 2 Bilhões (EA vs. Take-Two)")
    print("=======================================================")
    
    manager = GoogleDriveManager()
    manager.authenticate()
    
    # 1. Obter ou criar pasta principal do Episódio 07 na raiz do Códice Corporativo
    ep_folder_name = "Episódio 07 - A Recusa de 2 Bilhões (EA vs Take-Two)"
    ep_id, ep_link = manager.get_or_create_folder(ep_folder_name, parent_id=manager.root_folder_id)
    print(f"📁 Pasta do Episódio 07 vinculada: '{ep_folder_name}' (ID: {ep_id})")
    print(f"🔗 Link da Pasta Principal: {ep_link}")
    
    # 2. Criar subpasta dedicada '01_Imagens_e_Cortes_do_Episodio' para visualização em galeria
    img_folder_name = "01_Imagens_e_Cortes_do_Episodio"
    img_folder_id, img_folder_link = manager.get_or_create_folder(img_folder_name, parent_id=ep_id)
    print(f"🖼️ Subpasta de Imagens vinculada: (ID: {img_folder_id})")
    
    # 3. Lista de arquivos principais na raiz do episódio (PDF, Showcase, Thumbnails)
    pdf_path = BASE_DIR / "A_Recusa_de_2_Bilhoes_EA_vs_Take_Two_Roteiro_Visual.pdf"
    html_showcase = BASE_DIR / "a-recusa-de-2-bilhoes-ea-vs-take-two.html"
    roteiro_md = BASE_DIR / "roteiro-a-recusa-de-2-bilhoes-ea-vs-take-two.md"
    thumb_oficial = BASE_DIR / "thumbnail_ep07_youtube.jpg"
    
    root_files = [
        (pdf_path, "A_Recusa_de_2_Bilhoes_EA_vs_Take_Two_Roteiro_Visual.pdf"),
        (thumb_oficial, "thumbnail_ep07_oficial_youtube.jpg"),
        (html_showcase, "a-recusa-de-2-bilhoes-ea-vs-take-two.html"),
        (roteiro_md, "roteiro-a-recusa-de-2-bilhoes-ea-vs-take-two.md")
    ]
    
    # Thumbnails para teste A/B
    thumbs_dir = BASE_DIR / "producao" / "ep07" / "thumbnails"
    if thumbs_dir.exists():
        for p in sorted(thumbs_dir.glob("*.jpg")):
            root_files.append((p, p.name))
            
    print(f"\n📦 Enviando {len(root_files)} arquivos de documentação para a pasta raiz do episódio...")
    for fpath, fname in root_files:
        if fpath.exists():
            size_mb = fpath.stat().st_size / (1024 * 1024)
            print(f"⬆️  [Raiz Ep 07] {fname} ({size_mb:.2f} MB)...")
            manager.upload_file(fpath, ep_id, custom_name=fname)
            
    # 4. Enviar todas as imagens da esteira para a subpasta '01_Imagens_e_Cortes_do_Episodio'
    img_dir = BASE_DIR / "producao" / "ep07" / "imagens"
    images_to_upload = sorted(list(img_dir.glob("*.jpg")))
    
    print(f"\n🎨 Enviando {len(images_to_upload)} imagens e cortes visuais para a galeria do Drive...")
    for ipath in images_to_upload:
        size_kb = ipath.stat().st_size / 1024
        print(f"⬆️  [Galeria] {ipath.name} ({size_kb:.0f} KB)...")
        manager.upload_file(ipath, img_folder_id, custom_name=ipath.name)
        
    print("\n🎉 Todos os assets visuais e documentos foram enviados para o Google Drive!")
    print(f"🔗 Link da Pasta Principal: {ep_link}")
    print(f"🔗 Link da Galeria de Imagens: {img_folder_link}")

if __name__ == "__main__":
    main()
