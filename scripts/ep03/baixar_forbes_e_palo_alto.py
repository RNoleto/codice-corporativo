import urllib.request
import ssl
import re
from pathlib import Path

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36'}
ctx = ssl._create_unverified_context()
acervo = Path(__file__).resolve().parent.parent.parent / "producao" / "ep03" / "acervo_bruto"

url = "https://www.forbes.com/sites/cartercoudriet/2019/03/19/the-story-behind-elizabeth-holmess-iconic-forbes-magazine-cover/"
req = urllib.request.Request(url, headers=headers)
try:
    with urllib.request.urlopen(req, context=ctx) as r:
        html = r.read().decode("utf-8")
        imgs = re.findall(r'https://[^\s\"\'<>]+\.(?:jpg|jpeg|png)', html)
        print(f"Total urls: {len(imgs)}")
        found = False
        for img in set(imgs):
            if any(k in img.lower() for k in ["forbes", "holmes", "pines", "cover"]):
                print("Candidate:", img)
                dest = acervo / "forbes_cover_2014.jpg"
                try:
                    r_img = urllib.request.Request(img, headers=headers)
                    with urllib.request.urlopen(r_img, context=ctx) as r_i, open(dest, "wb") as f_out:
                        f_out.write(r_i.read())
                    print(f"✓ Salvo {dest.name} ({dest.stat().st_size} bytes)")
                    found = True
                    break
                except Exception as e:
                    print("Erro baixando candidato:", e)
        if not found:
            print("Nenhum candidato baixado.")
except Exception as e:
    print("Erro abrindo Forbes:", e)
