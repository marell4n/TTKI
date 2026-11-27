# Pernyataan Integritas Akademik dan Matriks Distribusi Kontribusi Kelompok

**Mata Kuliah:** Tata Tulis Karya Ilmiah (TTKI) — Semester 5  
**Program Studi:** Sarjana Terapan Teknik Informatika, Politeknik Elektronika Negeri Surabaya (PENS)  
**Tahun Akademik:** 2026/2027  
**Topik Penelitian:** P5 – Health Information System: *Medical Appointment No-Show Prediction*  
**Judul Artikel:** Evaluasi Machine Learning Peka-Biaya, Kalibrasi Probabilitas, dan Ambang Keputusan pada Prediksi Ketidakhadiran Pasien dengan Kapasitas Intervensi Terbatas  

---

## 1. Pernyataan Integritas Ilmiah (Academic Integrity Statement)

Kami yang bertanda tangan di bawah ini menyatakan dengan sesungguhnya bahwa:
1. Naskah artikel ilmiah dan seluruh kode sumber (*source code*) dalam repositori ini merupakan hasil karya orisinal kelompok kami, tanpa tindakan fabrikasi data, falsifikasi hasil eksperimen, maupun plagiarisme dalam bentuk apa pun.
2. Seluruh kutipan, teori, ide, dan metode yang dirujuk dari karya orang lain telah disebutkan sumbernya secara jujur dan lengkap dalam Daftar Pustaka sesuai kaidah sitasi ilmiah standar IEEE.
3. Dataset yang digunakan bersumber secara sah dari repositori publik Kaggle (*Medical Appointment No Shows*, lisensi CC0: Public Domain) dan dieksekusi secara mandiri (*reproducible*) tanpa manipulasi data buatan (*synthetic distortion*).
4. Seluruh hasil evaluasi metrik dilaporkan apa adanya sesuai luaran komputasi pada *chronological split* (70% Train, 15% Validation, 15% Test) tanpa menyembunyikan hasil evaluasi yang kurang optimal.

---

## 2. Matriks Distribusi Kontribusi Kelompok (Weeks 1 – 5)

| Minggu | Aktivitas & Luaran Proyek | Anggota 1 (Ketua / Lead ML) | Anggota 2 (Data & Evaluation) | Anggota 3 (Paper & Documentation) |
|---|---|---|---|---|
| **Minggu 1** | Penelusuran literatur, penyusunan matriks sintesis 9 jurnal bereputasi, perumusan Research Question & Hipotesis, penyusunan Proposal Lampiran A. | Memimpin perumusan RQ, hipotesis H1–H3, dan seleksi paper utama Toffaha (2025) & Gupta (2023). | Menelaah paper komparatif Carvalho (2026), Burlea (2026), dan Özcan (2025). | Menelaah paper Blythe (2025), Deina (2024), Oikonomidi (2023), Salazar (2022), dan memformat proposal Google Docs. |
| **Minggu 2** | Penyiapan repositori GitHub, audit kualitas data Kaggle, pembersihan anomali domain, *chronological split*, dan baseline LR & RF. | Merancang pipeline *chronological split* dan membangun modul `src/preprocessing.py`. | Melakukan audit anomali data (`Age < 0`, `lead < 0`), mengeksekusi `run_baseline.py`, dan notebook `01_eda_audit.ipynb`. | Menulis dokumentasi `README.md`, `data/README.md`, mengelola `.gitignore`, dan notebook `02_baseline.ipynb`. |
| **Minggu 3** | Implementasi Skenario A (Threshold Tuning), Skenario B (Platt & Isotonic Calibration), Skenario C (Simulasi Kuota 10%), dan log `results/metrics.csv`. | Mengembangkan algoritma kalibrasi `src/calibration.py` (Platt Scaling & Isotonic Regression). | Mengembangkan metrik evaluasi `src/evaluation.py` (ECE, PR-AUC, Precision@10%, tie-breaking). | Menjalankan `run_experiments.py`, memvalidasi log `metrics.csv`, dan notebook `03_experiment.ipynb`. |
| **Minggu 4** | Pembuatan 3 grafik ilmiah resolusi 300 DPI (`figures/`), analisis mendalam, penulisan draf artikel ilmiah lengkap berformat IMRAD 6–8 halaman. | Menulis Bab Metodologi (Methods) dan Bab Pembahasan (Discussion: sifat invarian Platt vs Isotonic ties). | Menulis Bab Hasil (Results: Tabel 1 & Tabel 2), menganalisis kuota 10% dan *theoretical ceiling* Recall@10%. | Menulis Abstrak (Bilingual), Bab Pendahuluan (Introduction), Kesimpulan, dan menyusun Daftar Pustaka format IEEE. |
| **Minggu 5** | Simulasi peer-review, perbaikan naskah (*response-to-review*), finalisasi artikel ilmiah siap cetak, audit etika, dan rilis final repositori. | Menanggapi masukan Reviewer 1 (kalibrasi & ECE), merevisi naskah dan mengunci seed repositori. | Menanggapi masukan Reviewer 2 (operasional klinik & Recall ceiling), melakukan audit keadilan demografis. | Mengompilasi dokumen `RESPONSE_TO_REVIEWERS.md`, memvalidasi repositori, dan membuat rilis GitHub Release v1.0.0. |

---

*Surabaya, 27 November 2026*  
*Kelompok Mahasiswa TTKI Topik P5 — Sarjana Terapan Teknik Informatika PENS*
