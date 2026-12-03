import sys
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
SCRIPTS_DIR = BASE_DIR / "scripts" / "ep03"

def main():
    print("🚀 [1/2] Iniciando renderização do vídeo Master do Episódio 03...")
    ret_render = subprocess.run([sys.executable, str(SCRIPTS_DIR / "renderizar_video_completo_ep03.py")])
    if ret_render.returncode != 0:
        print(f"❌ Erro na renderização do vídeo (código {ret_render.returncode})")
        sys.exit(ret_render.returncode)
        
    print("\n🚀 [2/2] Vídeo Master renderizado! Iniciando upload e agendamento no YouTube...")
    ret_upload = subprocess.run([sys.executable, str(SCRIPTS_DIR / "upload_youtube_ep03.py")])
    if ret_upload.returncode != 0:
        print(f"❌ Erro no upload do vídeo (código {ret_upload.returncode})")
        sys.exit(ret_upload.returncode)
        
    print("\n🎉 Pipeline de produção e agendamento do Episódio 03 finalizado com sucesso total!")

if __name__ == "__main__":
    main()
