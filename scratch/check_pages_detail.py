import pdfplumber

with pdfplumber.open('c:/ttki/paper_test.pdf') as pdf:
    print(f"Total pages: {len(pdf.pages)}")
    for i, p in enumerate(pdf.pages):
        text = p.extract_text() or ''
        lines = [l.strip() for l in text.splitlines() if l.strip()]
        first_line = lines[0] if lines else ''
        last_line = lines[-1] if lines else ''
        print(f"Page {i+1} ({len(lines)} lines, {len(text)} chars) | Top: {first_line[:50]} | Bottom: {last_line[:50]}")
