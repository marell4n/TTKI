# Evaluasi Machine Learning Peka-Biaya, Kalibrasi Probabilitas, dan Ambang Keputusan pada Prediksi Ketidakhadiran Pasien dengan Kapasitas Intervensi Terbatas

Repositori proyek akhir mata kuliah **Tata Tulis Karya Ilmiah (TTKI)** — Semester 5, Sarjana Terapan Teknik Informatika, Politeknik Elektronika Negeri Surabaya (PENS).

---

## 1. Research Question & Hipotesis

### Research Question (RQ)
> **Bagaimana pengaruh optimasi *decision threshold* dan *post-hoc probability calibration* (*Platt Scaling* / *Isotonic Calibration*) terhadap kualitas prioritisasi pasien berisiko *no-show* (`Precision@10%`, `Recall@10%`, `PR-AUC`) serta reliabilitas estimasi probabilitas (`Brier score`) ketika kapasitas intervensi pengingat dibatasi pada 10% janji temu teratas dengan protokol *chronological split*?

### Hipotesis
- **H1:** Optimasi *decision threshold* pada himpunan validasi akan mengubah trade-off antara *precision* dan *recall* secara signifikan dibandingkan threshold standar `0.5` pada data no-show yang tidak seimbang.
- **H2:** Penerapan *post-hoc probability calibration* pada data validasi terpisah akan memperbaiki reliabilitas probabilitas (menurunkan *Brier score*), tetapi tidak selalu mengubah metrik pemeringkatan murni (`Precision@10%`, `Recall@10%`, `PR-AUC`) secara drastis karena transformasi kalibrasi bersifat monotonik.
- **H3:** Pemilihan top-10% pasien berdasarkan skor risiko terkalibrasi menghasilkan konsentrasi deteksi no-show (`Precision@10%`) yang jauh lebih tinggi dibandingkan laju dasar (*base rate* ~20%) maupun pemilihan acak.

---

## 2. Struktur Repositori

```text
.
├── .gitignore
├── requirements.txt
├── README.md
├── docs/
│   ├── LITERATURE_MATRIX.md      # Matriks sintesis 9 artikel ilmiah (5 kolom)
│   └── PROPOSAL.md               # Proposal ringkas format Lampiran A
├── data/
│   ├── README.md                 # Provenance dataset, URL resmi, lisensi
│   └── KaggleV2-May-2016.csv     # File CSV lokal (diabaikan git via .gitignore)
├── src/
│   ├── __init__.py
│   ├── preprocessing.py          # Audit data, cleaning anomali, chronological split
│   ├── evaluation.py             # PR-AUC, Brier score, Precision@10%, Confusion Matrix
│   ├── calibration.py            # Threshold tuning & post-hoc probability calibration
│   ├── run_baseline.py           # Eksekusi baseline Minggu 2 (threshold = 0.50)
│   └── run_experiments.py        # Eksekusi eksperimen terkontrol Minggu 3 (Skenario A, B, C)
├── notebooks/
│   ├── 01_eda_audit.ipynb        # Audit skema data, missing values, anomali, distribusi kelas
│   ├── 02_baseline.ipynb         # Reproduksi baseline Logistic Regression & Random Forest
│   └── 03_experiment.ipynb       # Eksperimen threshold tuning & post-hoc calibration
├── results/
│   ├── baseline_metrics.csv      # Log metrik baseline
│   └── metrics.csv               # Log metrik eksperimen komparatif lengkap
└── figures/                      # Grafik visualisasi ilmiah beresolusi 300 DPI
```

---

## 3. Instalasi dan Setup Lingkungan

Gunakan Python 3.10+ (disarankan menggunakan virtual environment):

```bash
# 1. Buat dan aktifkan virtual environment
python -m venv .venv

# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# Windows (CMD):
.venv\Scripts\activate.bat
# Linux / macOS:
source .venv/bin/activate

# 2. Pasang dependensi
pip install -r requirements.txt

# 3. Kunci versi dependensi untuk reproduktibilitas penuh
python -m pip freeze > environment-freeze.txt
```

---

## 4. Cara Mengunduh Dataset

1. Kunjungi tautan resmi Kaggle: [Medical Appointment No Shows](https://www.kaggle.com/datasets/joniarroba/noshowappointments).
2. Unduh file `KaggleV2-May-2016.csv`.
3. Letakkan file tersebut di dalam folder `data/` sehingga jalurnya menjadi `data/KaggleV2-May-2016.csv`.
4. Buka `data/README.md` dan pastikan tanggal unduh telah tercatat.

---

## 5. Cara Menjalankan Kode (Reproducibility Guide)

### A. Menjalankan Skrip Python CLI

1. **Audit Data & Model Baseline (Minggu 2):**
   ```bash
   python -m src.run_baseline
   ```
   *Skrip ini akan memvalidasi skema data, membersihkan anomali (`Age < 0`, `lead_time_days < 0`), membagi data secara kronologis (70/15/15), melatih model Logistic Regression dan Random Forest baseline (threshold 0.50), serta menyimpan metrik ke `results/baseline_metrics.csv`.*

2. **Eksperimen Terkontrol Lengkap (Minggu 3 - Skenario A, B, C):**
   ```bash
   python -m src.run_experiments
   ```
   *Skrip ini mengeksekusi optimasi threshold pada Validation set (Skenario A), post-hoc probability calibration Platt & Isotonic (Skenario B), serta simulasi kapasitas outreach 10% (Skenario C). Output tersimpan di `results/metrics.csv`.*

### B. Menjalankan Jupyter Notebooks

Jalankan server Jupyter Notebook:
```bash
jupyter notebook
```
Buka dan jalankan seluruh sel (*Run All*) secara berurutan:
- `notebooks/01_eda_audit.ipynb`
- `notebooks/02_baseline.ipynb`
- `notebooks/03_experiment.ipynb`

Semua grafik visualisasi akan otomatis tersimpan dalam folder `figures/` dengan resolusi 300 DPI.

---

## 6. Cara Push ke GitHub

Inisialisasi git dan unggah repositori ke akun GitHub Anda:

```bash
# Inisialisasi Git
git init

# Tambahkan seluruh berkas
git add .

# Buat commit awal
git commit -m "feat: inisialisasi repositori proyek TTKI prediksi no-show janji temu medis"

# Ubah branch utama menjadi main
git branch -M main

# Hubungkan dengan remote repository GitHub Anda (ganti URL di bawah)
git remote add origin https://github.com/<USERNAME-ANDA>/<NAMA-REPO-ANDA>.git

# Push ke GitHub
git push -u origin main
```

---

## 7. Atribusi dan Integritas Ilmiah

- **Dataset Asli:** Joni Arroba, *Medical Appointment No Shows* (Kaggle Dataset, Lisensi CC0: Public Domain).
- **Rujukan Literatur Utama:** Toffaha, K. et al. (2025). *Predicting patient no-shows using machine learning: A comprehensive review and future research agenda*. Intelligence-Based Medicine, 11, 100229. [DOI: 10.1016/j.ibmed.2025.100229](https://doi.org/10.1016/j.ibmed.2025.100229).
- **Integritas Metodologis:** Repositori ini menerapkan protokol *chronological split* untuk mencegah kebocoran temporal (*temporal leakage*), mengisolasi transformer dan kalibrator hanya pada Train/Validation, serta melaporkan seluruh metrik secara transparan tanpa klaim kausalitas semu pada data observasional.
