import re

with open('c:/ttki/paper/paper_imrad.md', 'r', encoding='utf-8') as f:
    text = f.read()

# Clean math formulas for GDocs
text = text.replace('$$P(y=1|f) = \\frac{1}{1 + \\exp(A \\cdot f + B)}$$', 'P(y=1|f) = 1 / (1 + exp(A · f + B))')
text = text.replace('$$\\text{ECE} = \\sum_{b=1}^{B} \\frac{N_b}{N} |\\text{acc}(b) - \\text{conf}(b)|$$', 'ECE = Σ (N_b / N) · |acc(b) - conf(b)|')
text = text.replace('$$\\text{Batas Maksimal Recall@10\\%} = \\frac{1.657}{2.936} \\approx 56,44\\%$$', 'Batas Maksimal Recall@10% = 1.657 / 2.936 ≈ 56,44%')
text = re.sub(r'\$([^$]+)\$', r'\1', text)

with open('c:/ttki/paper/paper_imrad_gdocs.md', 'w', encoding='utf-8') as f:
    f.write(text)

print('Updated paper_imrad_gdocs.md successfully!')
