import re

with open('c:/ttki/paper/paper_imrad.md', 'r', encoding='utf-8') as f:
    text = f.read()

# Make clean Unicode equations for Google Docs
text = text.replace(
    r"$$\text{Persamaan (1): } P(y = 1 \mid f) = \frac{1}{1 + \exp(A \cdot f + B)}$$",
    "Persamaan (1):  P(y = 1 | f) = 1 / [1 + exp(A · f + B)]"
)
text = text.replace(
    r"$$\text{Persamaan (2): } \text{ECE} = \sum_{b=1}^{B} \frac{N_b}{N} |\text{acc}(b) - \text{conf}(b)|$$",
    "Persamaan (2):  ECE = Σ (N_b / N) · |acc(b) - conf(b)|"
)
text = text.replace(
    r"$$\text{Persamaan (3): } \text{Recall}_{\max} = \frac{1.657}{2.936} \approx 56,44\%$$",
    "Persamaan (3):  Recall_max = 1.657 / 2.936 ≈ 56,44%"
)

# Clean remaining LaTeX math syntax
text = text.replace('$$', '')
text = re.sub(r'\\text\{([^}]+)\}', r'\1', text)
text = re.sub(r'\\frac\{([^}]+)\}\{([^}]+)\}', r'\1 / \2', text)
text = text.replace(r'\approx', '≈')
text = text.replace(r'\_', '_')
text = text.replace(r'\%', '%')
text = re.sub(r'(?<!\\)\$([^$]+)\$', r'\1', text)

# Remove local image markdown tags like ![...](file:///...) so import-md doesn't fail
# Keep the italic caption
text = re.sub(r'!\[.*?\]\(file:///.*?\)\s*\n', '', text)

# Clean multiple blank lines
text = re.sub(r'\n{3,}', '\n\n', text)

with open('c:/ttki/paper/paper_imrad_gdocs.md', 'w', encoding='utf-8') as f:
    f.write(text)

print("Generated clean paper_imrad_gdocs.md successfully!")
print("Words:", len(text.split()))
