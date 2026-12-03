"""
Upload do Short Vertical 9:16 para o Google Drive · Episódio 07: EA vs. Take-Two
Códice Corporativo
Envia o arquivo Short_Ep07_A_Recusa_de_2_Bilhoes_9x16.mp4 e seus frames de conferência
para a subpasta '03_Shorts_Verticais' na pasta oficial do Episódio 07 no Google Drive.
"""

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR))
from tools.google_drive_manager import GoogleDriveManager

def upload_short_to_drive():
    print("=======================================================")
    print("☁️ ENVIANDO SHORT VERTICAL (9:16) PARA O GOOGLE DRIVE")
    print("📌 Episódio 07: A Recusa de 2 Bilhões (EA vs. Take-Two)")
    print("=======================================================")
    
    manager = GoogleDriveManager()
    manager.authenticate()
    
    # 1. Pasta principal do Episódio 07
    ep_folder_name = "Episódio 07 - A Recusa de 2 Bilhões (EA vs Take-Two)"
    ep_id, ep_link = manager.get_or_create_folder(ep_folder_name, parent_id=manager.root_folder_id)
    print(f"📁 Pasta do Episódio 07 vinculada: '{ep_folder_name}' (ID: {ep_id})")
    
    # 2. Subpasta '03_Shorts_Verticais'
    shorts_folder_name = "03_Shorts_Verticais"
    shorts_id, shorts_link = manager.get_or_create_folder(shorts_folder_name, parent_id=ep_id)
    print(f"📱 Subpasta de Shorts vinculada: (ID: {shorts_id})")
    print(f"🔗 Link da Pasta de Shorts: {shorts_link}")
    
    # 3. Upload do arquivo de vídeo final
    video_path = BASE_DIR / "producao" / "ep07" / "shorts" / "Short_Ep07_A_Recusa_de_2_Bilhoes_9x16.mp4"
    file_id, file_link = None, None
    if video_path.exists():
        size_mb = video_path.stat().st_size / (1024 * 1024)
        print(f"\n⬆️  Enviando vídeo vertical {video_path.name} ({size_mb:.2f} MB)...")
        res = manager.upload_file(video_path, shorts_id, custom_name=video_path.name)
        file_id = res.get("id")
        file_link = res.get("webViewLink")
        print(f"✓ Upload concluído com sucesso!")
        print(f"🔗 Link direto do Vídeo: {file_link}")
    else:
        print(f"❌ Arquivo de vídeo não encontrado em: {video_path}")
        return None, None
        
    # 4. Upload dos frames de preview
    preview_dir = BASE_DIR / "producao" / "ep07" / "shorts" / "preview_frames"
    if preview_dir.exists():
        frames_folder_name = "Preview_Frames_Cenas"
        frames_id, frames_link = manager.get_or_create_folder(frames_folder_name, parent_id=shorts_id)
        for p in sorted(preview_dir.glob("*.jpg")):
            print(f"  ⬆️  Enviando frame {p.name}...")
            manager.upload_file(p, frames_id, custom_name=p.name)
            
    print("\n🎉 Todos os entregáveis do Short foram enviados para a nuvem!")
    print(f"🔗 Pasta no Drive: {shorts_link}")
    return file_id, file_link

if __name__ == "__main__":
    upload_short_to_drive()
