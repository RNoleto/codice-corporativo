import sys
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
SCRIPTS_DIR = BASE_DIR / "scripts" / "ep04"

def main():
    master_video = BASE_DIR / "A_Guerra_do_Streaming_Netflix_vs_Blockbuster_Master_1080p.mp4"
    if not (master_video.exists() and master_video.stat().st_size > 50 * 1024 * 1024):
        print("🚀 [1/3] Renderizando vídeo Master do Episódio 04...")
        ret_render = subprocess.run([sys.executable, str(SCRIPTS_DIR / "renderizar_video_completo_ep04.py")])
        if ret_render.returncode != 0:
            print(f"❌ Erro na renderização do vídeo (código {ret_render.returncode})")
            sys.exit(ret_render.returncode)
    else:
        print("✓ [1/3] Vídeo Master 1080p já existe e está pronto!")
        
    print("\n🚀 [2/3] Iniciando upload e agendamento no YouTube...")
    ret_upload = subprocess.run([sys.executable, str(SCRIPTS_DIR / "upload_youtube_ep04.py")])
    if ret_upload.returncode != 0:
        print(f"❌ Erro no upload do vídeo (código {ret_upload.returncode})")
        sys.exit(ret_upload.returncode)
        
    print("\n🚀 [3/3] Sincronizando com o Google Drive...")
    ret_drive = subprocess.run([sys.executable, str(SCRIPTS_DIR / "upload_gdrive_ep04.py")])
    if ret_drive.returncode != 0:
        print(f"⚠️ Alerta na sincronização do Google Drive (código {ret_drive.returncode})")
        
    print("\n🎉 Pipeline de produção, agendamento e sincronização do Episódio 04 finalizado com sucesso total!")

if __name__ == "__main__":
    main()
