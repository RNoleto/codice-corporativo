import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR / "tools"))
from google_drive_manager import GoogleDriveManager

def main():
    manager = GoogleDriveManager()
    manager.authenticate()

    root_id, _ = manager.get_root_folder()
    ep_id, _ = manager.get_or_create_folder("Episódio 03 - A Queda da Theranos", parent_id=root_id)

    ep_dir = BASE_DIR / "producao" / "ep03"
    targets = [
        ("thumb_jobs_v1_o_clone.jpg", "Jobs_vs_Holmes_Opcao_1_O_Clone.jpg"),
        ("thumb_jobs_v2_tentou_ser_ele.jpg", "Jobs_vs_Holmes_Opcao_2_Tentou_Ser_Ele.jpg"),
        ("thumb_jobs_v3_genio_vs_golpista.jpg", "Jobs_vs_Holmes_Opcao_3_Genio_vs_Golpista.jpg"),
        ("thumb_jobs_v4_falsa_herdeira.jpg", "Jobs_vs_Holmes_Opcao_4_Falsa_Herdeira.jpg"),
    ]

    links = {}
    for src_name, drive_name in targets:
        p = ep_dir / src_name
        print(f"Enviando {p.name}...")
        f_up = manager.upload_file(p, ep_id, custom_name=drive_name)
        try:
            manager.service.permissions().create(
                fileId=f_up["id"],
                body={"type": "anyone", "role": "reader"}
            ).execute()
        except Exception as e:
            print(f"Aviso permissao: {e}")
        link = f_up.get("webViewLink")
        links[src_name] = link
        print(f"✓ {drive_name} -> {link}")

    print("\nTodos os links gerados:")
    for k, v in links.items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    main()
