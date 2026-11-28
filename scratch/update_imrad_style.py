import re

with open('c:/ttki/paper/paper_imrad.md', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Pastikan Ucapan Terima Kasih sudah bersih
if "## Ucapan Terima Kasih" in text:
    text = re.sub(r'---\s*\n+## Ucapan Terima Kasih \(Acknowledgements\)[\s\S]*?(?=---\s*\n+## Daftar Pustaka)', '', text)

# 2. Ganti Tabel 10 kolom menjadi 2 Tabel A4 yang rapi dan elegan
old_table_block = """**Tabel 1: Hasil Evaluasi Komparatif Model pada Test Set (16.579 Janji Temu)**

| Model / Skenario | Threshold | Flagged Rate | Brier Score | ECE | PR-AUC | ROC-AUC | Precision@10% | Recall@10% | F1-Score |
|---|---|---|---|---|---|---|---|---|---|
| **Random Baseline (Benchmark)** | 0.5000 | 10.00% | 0.1457 | 0.3229 | 0.1771 | 0.5000 | 0.1771 | 0.1000 | 0.1278 |
| **Logistic Regression (Baseline)** | 0.5000 | 0.28% | 0.1336 | 0.0229 | 0.3107 | 0.7197 | 0.3319 | 0.1873 | 0.0121 |
| **Logistic Regression (F1-Tuned)** | 0.2100 | 53.45% | 0.1336 | 0.0229 | 0.3107 | 0.7197 | 0.3319 | 0.1873 | 0.4057 |
| **Logistic Regression (Capacity-10%)** | 0.3612 | 10.01% | 0.1336 | 0.0229 | 0.3107 | 0.7197 | 0.3319 | 0.1873 | 0.2398 |
| **Logistic Regression + Platt Scaling** | 0.5000 | 0.86% | 0.1339 | 0.0263 | 0.3107 | 0.7197 | 0.3319 | 0.1873 | 0.0370 |
| **Logistic Regression + Isotonic** | 0.5000 | 0.04% | 0.1331 | 0.0048 | 0.3036 | 0.7130 | 0.3295 | 0.1860 | 0.0014 |
| **Random Forest (Baseline)** | 0.5000 | 0.00% | 0.1326 | 0.0262 | 0.3253 | 0.7303 | 0.3802 | 0.2146 | 0.0000 |
| **Random Forest (F1-Tuned)** | 0.2500 | 45.14% | 0.1326 | 0.0262 | 0.3253 | 0.7303 | 0.3802 | 0.2146 | 0.4117 |
| **Random Forest (Capacity-10%)** | 0.3377 | 9.89% | 0.1326 | 0.0262 | 0.3253 | 0.7303 | 0.3802 | 0.2146 | 0.2723 |
| **Random Forest + Platt Scaling** | 0.5000 | 0.28% | 0.1319 | 0.0077 | 0.3253 | 0.7303 | 0.3802 | 0.2146 | 0.0141 |
| **Random Forest + Isotonic** | 0.5000 | 0.00% | 0.1317 | 0.0070 | 0.3162 | 0.7248 | 0.3730 | 0.2105 | 0.0000 |"""

new_tables_block = """**Tabel 1: Evaluasi Metrik Global dan Reliabilitas Kalibrasi Probabilitas (Test Set, N = 16.579)**

| Model dan Skenario | Ambang Batas | Flagged Rate | Brier Score | ECE | PR-AUC | ROC-AUC |
|---|---|---|---|---|---|---|
| Random Baseline (Tolok Ukur) | 0,5000 | 10,00% | 0,1457 | 0,3229 | 0,1771 | 0,5000 |
| Logistic Regression (Baseline) | 0,5000 | 0,28% | 0,1336 | 0,0229 | 0,3107 | 0,7197 |
| Logistic Regression (F1-Tuned) | 0,2100 | 53,45% | 0,1336 | 0,0229 | 0,3107 | 0,7197 |
| Logistic Regression (Kapasitas 10%) | 0,3612 | 10,01% | 0,1336 | 0,0229 | 0,3107 | 0,7197 |
| Logistic Regression + Platt Scaling | 0,5000 | 0,86% | 0,1339 | 0,0263 | 0,3107 | 0,7197 |
| Logistic Regression + Isotonic | 0,5000 | 0,04% | 0,1331 | 0,0048 | 0,3036 | 0,7130 |
| Random Forest (Baseline) | 0,5000 | 0,00% | 0,1326 | 0,0262 | 0,3253 | 0,7303 |
| Random Forest (F1-Tuned) | 0,2500 | 45,14% | 0,1326 | 0,0262 | 0,3253 | 0,7303 |
| Random Forest (Kapasitas 10%) | 0,3377 | 9,89% | 0,1326 | 0,0262 | 0,3253 | 0,7303 |
| Random Forest + Platt Scaling | 0,5000 | 0,28% | 0,1319 | 0,0077 | 0,3253 | 0,7303 |
| Random Forest + Isotonic | 0,5000 | 0,00% | 0,1317 | 0,0070 | 0,3162 | 0,7248 |

**Tabel 2: Evaluasi Kinerja Pemeringkatan Risiko pada Batas Kuota Intervensi Staf 10% (Test Set)**

| Model dan Skenario | Ambang Terpilih | Kuota Ditandai | Precision@10% | Recall@10% | F1-Score | Rasio Angkat (Lift) |
|---|---|---|---|---|---|---|
| Random Baseline (Tolok Ukur) | 0,5000 | 10,00% | 0,1771 | 0,1000 | 0,1278 | 1,00x |
| Logistic Regression (Baseline) | 0,5000 | 0,28% | 0,3319 | 0,1873 | 0,0121 | 1,87x |
| Logistic Regression (F1-Tuned) | 0,2100 | 53,45% | 0,3319 | 0,1873 | 0,4057 | 1,87x |
| Logistic Regression (Kapasitas 10%) | 0,3612 | 10,01% | 0,3319 | 0,1873 | 0,2398 | 1,87x |
| Logistic Regression + Platt Scaling | 0,5000 | 0,86% | 0,3319 | 0,1873 | 0,0370 | 1,87x |
| Logistic Regression + Isotonic | 0,5000 | 0,04% | 0,3295 | 0,1860 | 0,0014 | 1,86x |
| Random Forest (Baseline) | 0,5000 | 0,00% | 0,3802 | 0,2146 | 0,0000 | 2,15x |
| Random Forest (F1-Tuned) | 0,2500 | 45,14% | 0,3802 | 0,2146 | 0,4117 | 2,15x |
| Random Forest (Kapasitas 10%) | 0,3377 | 9,89% | 0,3802 | 0,2146 | 0,2723 | 2,15x |
| Random Forest + Platt Scaling | 0,5000 | 0,28% | 0,3802 | 0,2146 | 0,0141 | 2,15x |
| Random Forest + Isotonic | 0,5000 | 0,00% | 0,3730 | 0,2105 | 0,0000 | 2,11x |"""

text = text.replace(old_table_block, new_tables_block)

# 3. Rapikan garis miring (slash) dan kurangi italic berlebihan pada teks penjelasan
text = text.replace("Tabel 1 menyajikan rangkuman komparatif", "Tabel 1 dan Tabel 2 menyajikan rangkuman komparatif")
text = text.replace("Tabel 1 memperlihatkan secara gamblang bahwa nilai *Precision@10%*", "Tabel 2 memperlihatkan secara gamblang bahwa nilai Precision@10%")
text = text.replace("Tabel 1 memperlihatkan secara gamblang bahwa nilai Precision@10%", "Tabel 2 memperlihatkan secara gamblang bahwa nilai Precision@10%")

# Ganti slash di narasi
text = text.replace("Validation / Calibration Set", "Validation Set (Set Validasi dan Kalibrasi)")
text = text.replace("Expected Calibration Error / ECE", "Expected Calibration Error (ECE)")
text = text.replace("Reliability Diagram / Calibration Curve", "Diagram Reliabilitas (Kurva Kalibrasi)")
text = text.replace("Scholarship` / *Bolsa Família*", "Scholarship (Bolsa Família)")
text = text.replace("Randomized Controlled Trial* / RCT", "Randomized Controlled Trial (RCT)")
text = text.replace("Train / Val / Test", "Train, Validation, dan Test")
text = text.replace("Train/Val", "Train dan Validation")

# Kurangi over-italicizing pada metrik yang sering berulang
text = text.replace("*Precision@10%*", "Precision@10%")
text = text.replace("*Recall@10%*", "Recall@10%")
text = text.replace("*PR-AUC*", "PR-AUC")
text = text.replace("*ROC-AUC*", "ROC-AUC")
text = text.replace("*Brier score*", "Brier score")
text = text.replace("*Expected Calibration Error* (ECE)", "Expected Calibration Error (ECE)")
text = text.replace("*Expected Calibration Error*", "Expected Calibration Error")
text = text.replace("*flagged rate*", "flagged rate (proporsi pasien ditandai)")
text = text.replace("*lift*", "rasio angkat (lift)")
text = text.replace("*decision threshold*", "ambang keputusan (decision threshold)")
text = text.replace("*post-hoc probability calibration*", "kalibrasi probabilitas pasca-pelatihan (post-hoc calibration)")
text = text.replace("*chronological split*", "pemisahan kronologis (chronological split)")
text = text.replace("*random split*", "pemisahan acak (random split)")

with open('c:/ttki/paper/paper_imrad.md', 'w', encoding='utf-8') as f:
    f.write(text)

print("Updated paper_imrad.md successfully!")
