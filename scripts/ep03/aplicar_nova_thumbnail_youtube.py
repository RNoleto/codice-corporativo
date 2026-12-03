"""
Atualizador de Thumbnail do Episódio 03 no YouTube
Permite aplicar instantaneamente qualquer uma das 4 opções no vídeo publicado (AzJNQW17pvE).
"""

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR / "tools"))
from youtube_uploader import YouTubeUploader

VIDEO_ID = "AzJNQW17pvE"
EP_DIR = BASE_DIR / "producao" / "ep03"

OPTIONS = {
    "1": EP_DIR / "thumb_v2_opcao1_ela_enganou.jpg",
    "2": EP_DIR / "thumb_v2_opcao2_9_bilhoes_lixo.jpg",
    "3": EP_DIR / "thumb_v2_opcao3_clone_jobs.jpg",
    "4": EP_DIR / "thumb_v2_opcao4_maior_farsa.jpg",
    # Novas opções Jobs vs Holmes
    "j1": EP_DIR / "thumb_jobs_v1_o_clone.jpg",
    "j2": EP_DIR / "thumb_jobs_v2_tentou_ser_ele.jpg",
    "j3": EP_DIR / "thumb_jobs_v3_genio_vs_golpista.jpg",
    "j4": EP_DIR / "thumb_jobs_v4_falsa_herdeira.jpg",
}

def apply_thumbnail(option_key="1"):
    thumb_path = OPTIONS.get(str(option_key))
    if not thumb_path or not thumb_path.exists():
        raise FileNotFoundError(f"Opção {option_key} inválida ou arquivo inexistente: {thumb_path}")
        
    uploader = YouTubeUploader()
    uploader.authenticate()
    
    print(f"🖼️ Aplicando Miniatura Opção {option_key}: {thumb_path.name} ao vídeo {VIDEO_ID}...")
    success = uploader.set_thumbnail(VIDEO_ID, thumb_path)
    if success:
        # Atualizar também thumbnail_oficial.jpg
        import shutil
        shutil.copy2(thumb_path, EP_DIR / "thumbnail_oficial.jpg")
        shutil.copy2(thumb_path, BASE_DIR / "thumbnail_ep03_youtube.jpg")
        print(f"🎉 Thumbnail do YouTube atualizada com sucesso para a Opção {option_key}!")
    return success

if __name__ == "__main__":
    opt = sys.argv[1] if len(sys.argv) > 1 else "1"
    apply_thumbnail(opt)
