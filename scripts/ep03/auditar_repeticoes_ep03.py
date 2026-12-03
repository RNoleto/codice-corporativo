import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR / "scripts" / "ep03"))
from gerar_html_para_pdf_ep03 import EPISODE_DATA

def main():
    img_counts = {}
    cuts_by_img = {}

    for act in EPISODE_DATA["acts"]:
        for sc in act["scenes"]:
            for cut in sc["cuts"]:
                img = cut["img"]
                cid = cut["id"]
                img_counts[img] = img_counts.get(img, 0) + 1
                cuts_by_img.setdefault(img, []).append((cid, cut["title"], cut["narration"][:70]))

    print("=== AUDITORIA DE REPETIÇÃO DE IMAGENS · EP03 ===")
    duplicates = {k: v for k, v in cuts_by_img.items() if len(v) > 1}
    for img, cuts in duplicates.items():
        print(f"\n[REPETIÇÃO] Arquivo: {img} (usado em {len(cuts)} cortes):")
        for cid, title, narr in cuts:
            print(f"  • {cid}: {title}")
            print(f"    Texto: \"{narr}...\"")

    print(f"\nResumo: {len(img_counts)} imagens distintas para {sum(img_counts.values())} cortes.")
    print(f"Total de cortes com imagens duplicadas: {sum(len(v) for v in duplicates.values())}")

    # Também vamos checar o hash MD5 ou similar dos arquivos em producao/ep03/imagens
    # para ver se imagens diferentes têm conteúdo idêntico ou muito parecido!
    print("\n=== VERIFICAÇÃO DE ARQUIVOS IDÊNTICOS POR CONTEÚDO (HASH MD5) ===")
    import hashlib
    hashes = {}
    for act in EPISODE_DATA["acts"]:
        for sc in act["scenes"]:
            for cut in sc["cuts"]:
                cid = cut["id"]
                p = BASE_DIR / cut["img"]
                if p.exists():
                    h = hashlib.md5(p.read_bytes()).hexdigest()
                    hashes.setdefault(h, []).append((cid, p.name, cut["title"]))

    hash_dups = {k: v for k, v in hashes.items() if len(v) > 1}
    for h, flist in hash_dups.items():
        print(f"\n[HASH DUPLICADO - ARQUIVOS EXATAMENTE IGUAIS]:")
        for cid, fname, title in flist:
            print(f"  • {cid} ({fname}): {title}")

if __name__ == "__main__":
    main()
