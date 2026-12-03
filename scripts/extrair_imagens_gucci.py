import pymupdf
from pathlib import Path

pdf_path = Path(__file__).resolve().parent.parent / "A_Dinastia_Gucci_Roteiro_Visual.pdf"
out_dir = Path(__file__).resolve().parent.parent / "producao" / "ep10" / "assets_pdf"
out_dir.mkdir(parents=True, exist_ok=True)

doc = pymupdf.open(pdf_path)

extracted = []
for pno in range(len(doc)):
    page = doc[pno]
    image_list = page.get_images(full=True)
    for img_idx, img in enumerate(image_list):
        xref = img[0]
        base_image = doc.extract_image(xref)
        image_bytes = base_image["image"]
        image_ext = base_image["ext"]
        filename = f"page_{pno+1}_img_{img_idx+1}_{xref}.{image_ext}"
        filepath = out_dir / filename
        with open(filepath, "wb") as f:
            f.write(image_bytes)
        extracted.append({
            "page": pno + 1,
            "filename": filename,
            "size_kb": len(image_bytes) / 1024,
            "width": base_image.get("width"),
            "height": base_image.get("height"),
            "ext": image_ext,
            "path": filepath
        })

print(f"Total extraído: {len(extracted)} imagens")
for item in extracted:
    print(f"Página {item['page']}: {item['filename']} ({item['width']}x{item['height']}, {item['size_kb']:.1f} KB)")
