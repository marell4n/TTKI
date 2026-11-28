import re

# Read current paper_imrad.md
with open('c:/ttki/paper/paper_imrad.md', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Hapus Abstract Bahasa Inggris (menghilangkan duplikasi bilingual)
# Pola: dari '## Abstract' sampai sebelum '## 1. Pendahuluan'
text = re.sub(r'---\s*\n+## Abstract[\s\S]*?(?=---\s*\n+## 1\. Pendahuluan)', '', text)

# 2. Ringkas Hipotesis di Bab 1 agar padat dan tidak redundan dengan Bab 4
old_hipotesis = """Penelitian ini menguji tiga hipotesis terarah:
* **H1 (Pergeseran Ambang Keputusan vs Kapasitas):** Optimasi *decision threshold unconstrained* untuk memaksimalkan F1 pada data validasi akan secara signifikan meningkatkan Recall dan F1 dibandingkan ambang standar 0,5, namun akan menandai proporsi pasien yang melebihi kapasitas operasional (45%–53%), sehingga memerlukan *capacity-based threshold* (persentil ke-90) agar selaras dengan kuota intervensi 10% klinik.
* **H2 (Sifat Matematis Kalibrasi Probabilitas):** Penerapan kalibrasi probabilitas pasca-pelatihan (post-hoc calibration) pada data validasi terpisah akan memperbaiki keandalan estimasi probabilitas risiko (menurunkan Brier score dan *Expected Calibration Error (ECE)*). *Platt Scaling* bersifat monotonik ketat sehingga urutan peringkat risiko pasien tidak berubah (Precision@10%, Recall@10%, dan PR-AUC identik dengan model tanpa kalibrasi), sedangkan *Isotonic Regression* menghasilkan fungsi bertangga (*stepwise*) yang memicu nilai probabilitas kembar (*ties*) sehingga memerlukan aturan pemutus nilai kembar (*tie-breaking*).
* **H3 (Efisiensi Prioritisasi Kuota Terbatas):** Pemilihan 10% pasien berisiko tertinggi menghasilkan konsentrasi deteksi *no-show* (Precision@10%) sekitar 1,9x hingga 2,15x lipat lebih tinggi dibandingkan laju dasar janji temu mangkir pada data uji (~17,7%) maupun pemilihan acak (*random baseline*)."""

new_hipotesis = """Penelitian ini menguji tiga hipotesis:
* **H1 (Trade-off Ambang vs Kapasitas):** Optimasi F1 pada data validasi akan meningkatkan Recall namun menghasilkan proporsi intervensi yang melampaui kapasitas operasional (45%–53%), sehingga memerlukan ambang berbasis kapasitas (*capacity-based threshold*, persentil ke-90) agar selaras dengan kuota 10% staf klinik.
* **H2 (Invarian vs Step-Ties Kalibrasi):** Kalibrasi probabilitas pasca-pelatihan memperbaiki reliabilitas estimasi risiko (menurunkan ECE dan Brier score); Platt Scaling bersifat monotonik ketat sehingga urutan peringkat risiko tetap invarian, sedangkan Isotonic Regression menghasilkan fungsi bertangga yang memicu nilai probabilitas kembar (*ties*).
* **H3 (Efisiensi Prioritisasi Kuota):** Prioritisasi pasien berisiko pada kuota 10% teratas menghasilkan konsentrasi presisi (Precision@10%) minimal 2x lipat lebih tinggi dibandingkan laju dasar (*base rate*) maupun pemilihan acak."""

text = text.replace(old_hipotesis, new_hipotesis)

# 3. Format persamaan matematika bersih dan rapi (single-line centered)
# Hindari teks berulang yang mirip caption
text = text.replace(
    "P(y = 1 | f) = 1 / [1 + exp(A · f + B)]",
    "\n\n$$\\text{Persamaan (1): } P(y = 1 \\mid f) = \\frac{1}{1 + \\exp(A \\cdot f + B)}$$\n\n"
)
text = text.replace(
    "ECE = Σ (N_b / N) · |acc(b) - conf(b)|",
    "\n\n$$\\text{Persamaan (2): } \\text{ECE} = \\sum_{b=1}^{B} \\frac{N_b}{N} |\\text{acc}(b) - \\text{conf}(b)|$$\n\n"
)
text = text.replace(
    "Batas Maksimal Recall@10% = 1.657 / 2.936 ≈ 56,44%",
    "\n\n$$\\text{Persamaan (3): } \\text{Recall}_{\\max} = \\frac{1.657}{2.936} \\approx 56,44\\%$$\n\n"
)

# Bersihkan duplikasi baris kosong berturut-turut
text = re.sub(r'\n{3,}', '\n\n', text)

with open('c:/ttki/paper/paper_imrad.md', 'w', encoding='utf-8') as f:
    f.write(text)

print("Updated paper_imrad.md successfully!")
print(f"Word count: {len(text.split())} words")
