import re

with open('c:/ttki/paper/paper_imrad.md', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Pastikan tidak ada Abstract bahasa Inggris
text = re.sub(r'---\s*\n+## Abstract[\s\S]*?(?=---\s*\n+## 1\. Pendahuluan)', '', text)

# 2. Ganti Tabel 1 & 2 menjadi 1 Master Table Ringkas
old_tables_pattern = r'\*\*Tabel 1: Evaluasi Metrik Global[\s\S]*?(?=\n\nPada ambang batas default)'
master_table = """**Tabel 1: Evaluasi Komparatif Model, Kalibrasi Probabilitas, dan Prioritisasi Kuota 10% (Test Set, N = 16.579)**

| Model dan Skenario | Ambang | Brier | ECE | PR-AUC | Presisi@10% | Recall@10% | Lift |
|---|---|---|---|---|---|---|---|
| Random Baseline (Tolok Ukur) | 0,5000 | 0,1457 | 0,3229 | 0,1771 | 0,1771 | 0,1000 | 1,00x |
| Logistic Regression (Baseline) | 0,5000 | 0,1336 | 0,0229 | 0,3107 | 0,3319 | 0,1873 | 1,87x |
| Logistic Regression (F1-Tuned) | 0,2100 | 0,1336 | 0,0229 | 0,3107 | 0,3319 | 0,1873 | 1,87x |
| Logistic Regression (Kapasitas 10%) | 0,3612 | 0,1336 | 0,0229 | 0,3107 | 0,3319 | 0,1873 | 1,87x |
| Logistic Regression + Platt Scaling | 0,5000 | 0,1339 | 0,0263 | 0,3107 | 0,3319 | 0,1873 | 1,87x |
| Logistic Regression + Isotonic | 0,5000 | 0,1331 | 0,0048 | 0,3036 | 0,3295 | 0,1860 | 1,86x |
| Random Forest (Baseline) | 0,5000 | 0,1326 | 0,0262 | 0,3253 | 0,3802 | 0,2146 | 2,15x |
| Random Forest (F1-Tuned) | 0,2500 | 0,1326 | 0,0262 | 0,3253 | 0,3802 | 0,2146 | 2,15x |
| Random Forest (Kapasitas 10%) | 0,3377 | 0,1326 | 0,0262 | 0,3253 | 0,3802 | 0,2146 | 2,15x |
| Random Forest + Platt Scaling | 0,5000 | 0,1319 | 0,0077 | 0,3253 | 0,3802 | 0,2146 | 2,15x |
| Random Forest + Isotonic | 0,5000 | 0,1317 | 0,0070 | 0,3162 | 0,3730 | 0,2105 | 2,11x |"""

text = re.sub(old_tables_pattern, master_table, text)

# Update referensi tabel
text = text.replace("Tabel 1 dan Tabel 2 menyajikan", "Tabel 1 menyajikan")
text = text.replace("Tabel 2 memperlihatkan", "Tabel 1 memperlihatkan")

# 3. Format persamaan matematika bersih (1 baris centered)
text = text.replace(
    r"$$\text{Persamaan (1): } P(y = 1 \mid f) = \frac{1}{1 + \exp(A \cdot f + B)}$$",
    "\nPersamaan (1):  P(y = 1 | f) = 1 / [1 + exp(A · f + B)]\n"
)
text = text.replace(
    r"$$\text{Persamaan (2): } \text{ECE} = \sum_{b=1}^{B} \frac{N_b}{N} |\text{acc}(b) - \text{conf}(b)|$$",
    "\nPersamaan (2):  ECE = Σ (N_b / N) · |acc(b) - conf(b)|\n"
)
text = text.replace(
    r"$$\text{Persamaan (3): } \text{Recall}_{\max} = \frac{1.657}{2.936} \approx 56,44\%$$",
    "\nPersamaan (3):  Recall_max = 1.657 / 2.936 ≈ 56,44%\n"
)

# Hapus tag markdown image file:///
text = re.sub(r'!\[.*?\]\(file:///.*?\)\s*\n', '', text)

# Bersihkan baris kosong ganda
text = re.sub(r'\n{3,}', '\n\n', text)

with open('c:/ttki/paper/paper_imrad_compact.md', 'w', encoding='utf-8') as f:
    f.write(text)

print("Generated paper_imrad_compact.md successfully!")
print("Words:", len(text.split()))
