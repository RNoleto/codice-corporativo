"""
Upload do Short do Episódio 06 para o Google Drive · Códice Corporativo
"""

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR))
from tools.google_drive_manager import GoogleDriveManager

def main():
    print("=======================================================")
    print("☁️ UPLOAD DO SHORT NO GOOGLE DRIVE · CÓDICE CORPORATIVO")
    print("📌 Episódio 06: A Espiã que Derrubou a Nvidia (Short 9:16)")
    print("=======================================================")
    
    manager = GoogleDriveManager()
    manager.authenticate()
    
    video_path = BASE_DIR / "Short_Ep06_A_Espia_Que_Derrubou_a_Nvidia_9x16.mp4"
    if not video_path.exists():
        video_path = BASE_DIR / "producao" / "ep06" / "shorts" / "Short_Ep06_A_Espia_Que_Derrubou_a_Nvidia_9x16.mp4"
        
    if not video_path.exists():
        print(f"❌ Vídeo do short não encontrado: {video_path}")
        sys.exit(1)
        
    # 1. Upload para a pasta do Episódio 06
    ep06_folder_id = "16Ku15V7u-yOlUqq4MC6hhYGvSCICnuPn"
    print(f"⬆️  Enviando para a Pasta do Episódio 06 (ID: {ep06_folder_id})...")
    res_ep = manager.upload_file(video_path, ep06_folder_id, custom_name="Short_Ep06_A_Espia_Que_Derrubou_a_Nvidia_9x16.mp4")
    link_ep = res_ep.get("webViewLink", "")
    
    # 2. Upload para a pasta oficial de Shorts do canal
    shorts_folder_id = "1hPtHZrMAFkfcZp0ZGvic321RstUMX8kL"
    print(f"⬆️  Enviando para a Pasta de Shorts do Canal (ID: {shorts_folder_id})...")
    res_sh = manager.upload_file(video_path, shorts_folder_id, custom_name="Short_Ep06_A_Espia_Que_Derrubou_a_Nvidia_9x16.mp4")
    link_sh = res_sh.get("webViewLink", "")
    
    print("\n🎉 Short sincronizado no Google Drive com sucesso absoluto!")
    print(f"🔗 Link do Short no Drive: {link_ep}")
    return link_ep

if __name__ == "__main__":
    main()
