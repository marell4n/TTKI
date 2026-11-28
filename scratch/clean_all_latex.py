import re

with open('c:/ttki/paper/paper_imrad.md', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Clean math formulas
# Formula 1: Platt Scaling
text = text.replace(
    r"$$P(y=1|f) = \frac{1}{1 + \exp(A \cdot f + B)}$$",
    "P(y = 1 | f) = 1 / [1 + exp(A · f + B)]"
)
text = text.replace(
    r"P(y=1|f) = \frac{1}{1 + \exp(A \cdot f + B)}",
    "P(y = 1 | f) = 1 / [1 + exp(A · f + B)]"
)

# Formula 2: ECE
text = text.replace(
    r"$$\text{ECE} = \sum_{b=1}^{B} \frac{N_b}{N} |\text{acc}(b) - \text{conf}(b)|$$",
    "ECE = Σ (N_b / N) · |acc(b) - conf(b)|"
)
text = text.replace(
    r"\text{ECE} = \sum_{b=1}^{B} \frac{N_b}{N} |\text{acc}(b) - \text{conf}(b)|",
    "ECE = Σ (N_b / N) · |acc(b) - conf(b)|"
)

# Formula 3: Recall Max
text = text.replace(
    r"$$\text{Recall}_{\max} = \frac{1.657}{2.936} \approx 56,44\%$$",
    "Batas Maksimal Recall@10% = 1.657 / 2.936 ≈ 56,44%"
)
text = text.replace(
    r"\text{Recall}_{\max} = \frac{1.657}{2.936} \approx 56,44\%",
    "Batas Maksimal Recall@10% = 1.657 / 2.936 ≈ 56,44%"
)

# Clean \times
text = text.replace(r"2,15\times", "2,15x")
text = text.replace(r"1,9\times", "1,9x")
text = text.replace(r"\times", "x")

# Clean \text and other LaTeX tokens
text = text.replace(r"\text{AppointmentDay} - \text{ScheduledDay}", "AppointmentDay - ScheduledDay")
text = text.replace(r"\text{lead\_time\_days} = 0", "lead_time_days = 0")
text = text.replace(r"\lfloor 0,10 x N_{test} \rfloor = 1.657", "k = 10% x 16.579 = 1.657")
text = text.replace(r"\text{acc}(b)", "acc(b)")
text = text.replace(r"\text{conf}(b)", "conf(b)")
text = text.replace(r"\text{Recall}_{\max}", "Recall_max")
text = text.replace(r"\approx", "≈")

# Clean remaining stray LaTeX backslashes in math
text = re.sub(r'\\text\{([^}]+)\}', r'\1', text)
text = re.sub(r'\\frac\{([^}]+)\}\{([^}]+)\}', r'\1 / \2', text)
text = text.replace(r'\%', '%')
text = text.replace(r'\_', '_')

# Remove raw $ and $$
text = text.replace('$$', '')
text = re.sub(r'(?<!\\)\$([^$]+)\$', r'\1', text)

with open('c:/ttki/paper/paper_imrad.md', 'w', encoding='utf-8') as f:
    f.write(text)

# Also create the GDocs version without local image markdown tags that trigger 'image conversion failed'
# Keep image captions
gdocs_text = text
# Remove lines like ![Gambar ...](file:///...)
gdocs_text = re.sub(r'!\[.*?\]\(file:///.*?\)\s*\n', '', gdocs_text)

with open('c:/ttki/paper/paper_imrad_gdocs.md', 'w', encoding='utf-8') as f:
    f.write(gdocs_text)

print("Both paper_imrad.md and paper_imrad_gdocs.md cleaned successfully!")
