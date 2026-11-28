import pdfplumber

with pdfplumber.open('c:/ttki/paper_exported.pdf') as pdf:
    for i, p in enumerate(pdf.pages):
        text = p.extract_text() or ''
        lines = text.splitlines()
        first_line = lines[0] if lines else ''
        print(f"Page {i+1}: lines={len(lines)} | First line: {first_line[:70]}")
