with open('c:/ttki/paper/paper_imrad.md', 'r', encoding='utf-8') as f:
    text = f.read()

lines = text.splitlines()
print(f"Total lines: {len(lines)}")

# Let's check for repeated sentences or repeated paragraphs
from collections import Counter
paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]
print(f"Total paragraphs: {len(paragraphs)}")

# Check duplicate sentences
sentences = []
for p in paragraphs:
    for s in p.split('.'):
        s_clean = s.strip()
        if len(s_clean) > 30:
            sentences.append(s_clean)

counts = Counter(sentences)
dupes = {k: v for k, v in counts.items() if v > 1}
print(f"Duplicate sentences count: {len(dupes)}")
for s, c in dupes.items():
    print(f"[{c}x] {s[:100]}...")
