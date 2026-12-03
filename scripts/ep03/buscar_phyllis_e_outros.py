import urllib.request
import re
import ssl
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
ACERVO_DIR = BASE_DIR / "producao" / "ep03" / "acervo_bruto"
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

ctx = ssl._create_unverified_context()

def main():
    url = "https://med.stanford.edu/news/all-news/2025/09/phyllis-gardner.html"
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, context=ctx) as resp:
            html = resp.read().decode("utf-8")
            imgs = re.findall(r'src=["\']([^"\']+\.(?:jpg|png|jpeg))["\']', html, re.I)
            print(f"Total imgs: {len(imgs)}")
            for img in imgs:
                if "gardner" in img.lower() or "faculty" in img.lower() or "news" in img.lower():
                    print("Match:", img)
                    full_url = img if img.startswith("http") else "https://med.stanford.edu" + img
                    dest = ACERVO_DIR / "phyllis_gardner_stanford.jpg"
                    print(f"Baixando: {full_url}...")
                    req_img = urllib.request.Request(full_url, headers=HEADERS)
                    with urllib.request.urlopen(req_img, context=ctx) as r_img, open(dest, "wb") as f_out:
                        f_out.write(r_img.read())
                    print("✓ Phyllis Gardner salva com sucesso!")
                    break
    except Exception as e:
        print("Erro:", e)

if __name__ == "__main__":
    main()
