import pypdf

reader = pypdf.PdfReader('c:/ttki/paper_exported.pdf')
print(f"Total pages: {len(reader.pages)}")

for i, page in enumerate(reader.pages):
    text = page.extract_text().strip()
    images = len(page.images)
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    first_few = ' '.join(lines[:3]) if lines else '(empty/image)'
    print(f"Page {i+1}: lines={len(lines)}, chars={len(text)}, images={images} | First: {first_few[:70]}")
