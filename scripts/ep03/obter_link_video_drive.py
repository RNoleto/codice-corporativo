import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR / "tools"))
from google_drive_manager import GoogleDriveManager

def main():
    manager = GoogleDriveManager()
    manager.authenticate()

    root_id, _ = manager.get_root_folder()
    ep_id, ep_link = manager.get_or_create_folder("Episódio 03 - A Queda da Theranos", parent_id=root_id)

    query = f"'{ep_id}' in parents and trashed = false"
    results = manager.service.files().list(
        q=query,
        fields="files(id, name, webViewLink, webContentLink, mimeType)"
    ).execute()
    files = results.get("files", [])

    video_info = None
    for f in files:
        if "A_Queda_da_Theranos_Master_1080p" in f["name"]:
            video_info = f
            # Tornar o arquivo público (leitor para qualquer pessoa com o link)
            try:
                manager.service.permissions().create(
                    fileId=f["id"],
                    body={"type": "anyone", "role": "reader"}
                ).execute()
                print("✓ Permissão 'Qualquer pessoa com o link pode ver' configurada com sucesso!")
            except Exception as e:
                print(f"Aviso ao alterar permissão: {e}")

    # Também liberar a pasta inteira para visualização
    try:
        manager.service.permissions().create(
            fileId=ep_id,
            body={"type": "anyone", "role": "reader"}
        ).execute()
        print("✓ Pasta do episódio liberada publicamente!")
    except Exception as e:
        print(f"Aviso ao alterar permissão da pasta: {e}")

    if video_info:
        print("\n=======================================================")
        print(f"🎬 VÍDEO: {video_info['name']}")
        print(f"🔗 LINK DIRETO PARA ASSISTIR NO CELULAR:")
        print(video_info['webViewLink'])
        print(f"📁 PASTA DO DRIVE: {ep_link}")
        print("=======================================================")
    else:
        print("❌ Vídeo não encontrado na pasta do Drive.")

if __name__ == "__main__":
    main()
