# Pernyataan Integritas Akademik, Transparansi AI, dan Matriks Kontribusi Kelompok

**Mata Kuliah:** Tata Tulis Karya Ilmiah (TTKI) — Semester 5  
**Program Studi:** Sarjana Terapan Teknik Informatika, Politeiknik Elektronika Negeri Surabaya (PENS)  
**Tahun Akademik:** 2026/2027  
**Topik Penelitian:** P5 – Health Information System: *Medical Appointment No-Show Prediction*  
**Judul Artikel:** Evaluasi Machine Learning Peka-Biaya, Kalibrasi Probabilitas, dan Ambang Keputusan pada Prediksi Ketidakhadiran Pasien dengan Kapasitas Intervensi Terbatas  

---

## 1. Pernyataan Integritas Ilmiah (Academic Integrity Statement)

Kami yang bertanda tangan di bawah ini menyatakan dengan sesungguhnya bahwa:
1. Naskah artikel ilmiah dan seluruh kode sumber (*source code*) dalam repositori ini merupakan hasil karya orisinal kelompok kami, tanpa tindakan fabrikasi data, falsifikasi hasil eksperimen, maupun plagiarisme dalam bentuk apa pun.
2. Seluruh kutipan, teori, ide, dan metode yang dirujuk dari karya orang lain telah disebutkan sumbernya secara jujur dan lengkap dalam Daftar Pustaka sesuai kaidah sitasi ilmiah standar IEEE, berdasarkan verifikasi langsung terhadap dokumen PDF/DOI primer.
3. Dataset yang digunakan bersumber secara sah dari repositori publik Kaggle (*Medical Appointment No Shows*, lisensi CC0: Public Domain) dan dieksekusi secara mandiri (*reproducible*) tanpa manipulasi data buatan (*synthetic distortion*).
4. Seluruh hasil evaluasi metrik dilaporkan apa adanya sesuai luaran komputasi pada *chronological split* (70% Train, 15% Validation, 15% Test) tanpa menyembunyikan hasil evaluasi yang kurang optimal (termasuk kegagalan ambang 0,5 dan efek nilai kembar *Isotonic Regression*).

---

## 2. Transparansi Penggunaan Kecerdasan Buatan (Bab 1 & Bab 3.5 Buku TTKI)

* **Perangkat AI yang Digunakan:** Scopus AI (penelusuran awal literatur ilmiah 2022–2026) serta asisten AI generatif (bantuan pemformatan dokumen, penulisan kode Python/visualisasi, dan penyuntingan struktur bahasa Indonesia akademis).
* **Verifikasi Mandiri oleh Penulis:** Penulis memeriksa secara langsung ke-9 naskah PDF primer, mengeksekusi ulang seluruh eksperimen pada dataset asli Kaggle (`data/KaggleV2-May-2016.csv`), mengaudit integritas kode anti-*data leakage* (`src/`), serta memvalidasi kecocokan seluruh angka di naskah terhadap `results/metrics.csv`.

---

## 3. Matriks Distribusi Kontribusi Kelompok (Minggu 1 – 5)

| Minggu | Aktivitas & Luaran Proyek | Anggota 1 (Ketua / Lead ML) | Anggota 2 (Data & Evaluation) | Anggota 3 (Paper & Documentation) |
|---|---|---|---|---|
| **Minggu 1** | Penelusuran literatur, penyusunan matriks sintesis 9 jurnal bereputasi, perumusan Research Question & Hipotesis, penyusunan Proposal Lampiran A. | Memimpin perumusan RQ, hipotesis H1–H3, dan seleksi paper utama Toffaha (2025) & Gupta (2023). | Menelaah paper komparatif Carvalho (2026), Burlea (2026), dan Özcan (2025). | Menelaah paper Blythe (2025), Deina (2024), Oikonomidi (2023), Salazar (2022), dan memformat proposal & matriks CSV/XLSX. |
| **Minggu 2** | Penyiapan repositori GitHub, audit kualitas data Kaggle, pembersihan anomali domain, *chronological split*, dan baseline LR & RF. | Merancang pipeline *chronological split* dan membangun modul `src/preprocessing.py`. | Melakukan audit anomali data (`Age < 0`, `lead < 0`), mengeksekusi `run_baseline.py`, dan notebook `01_eda_audit.ipynb`. | Menulis dokumentasi `README.md`, `data/README.md`, mengelola `.gitignore`, dan notebook `02_baseline.ipynb`. |
| **Minggu 3** | Implementasi Skenario A (Threshold Tuning), Skenario B (Platt & Isotonic Calibration), Skenario C (Simulasi Kuota 10%), dan log `results/metrics.csv`. | Mengembangkan algoritma kalibrasi `src/calibration.py` (Platt Scaling & Isotonic Regression). | Mengembangkan metrik evaluasi `src/evaluation.py` (ECE, PR-AUC, Precision@10%, tie-breaking). | Menjalankan `run_experiments.py`, memvalidasi log `metrics.csv`, dan eksekusi notebook `03_experiment.ipynb`. |
| **Minggu 4** | Pembuatan grafik ilmiah resolusi 300 DPI (`figures/`), analisis mendalam, penulisan artikel ilmiah lengkap berformat IMRAD 6–8 halaman. | Menulis Bab Metodologi (Methods) dan Bab Pembahasan (Discussion: sifat invarian Platt vs Isotonic ties). | Menulis Bab Hasil (Results: Tabel 1), menganalisis kuota 10% dan *theoretical ceiling* Recall@10%. | Menulis Abstrak, Bab Pendahuluan (Introduction), Kesimpulan, Daftar Pustaka IEEE, dan penyuntingan tata letak 8 halaman. |
| **Minggu 5** | Simulasi peer-review silang (Bab 8), tabel respons reviewer, finalisasi paket berkas Bab 10.1, audit etika/transparansi AI, dan rilis final repositori. | Menanggapi masukan Reviewer 1 (kalibrasi, binning ECE, & notebook outputs), merevisi naskah, dan mengunci seed. | Menanggapi masukan Reviewer 2 (Recall ceiling, audit etika, & keterbatasan), memverifikasi ulang keluaran kode. | Mengompilasi dokumen Minggu 5 (lembar review 8–13, tabel respons, integritas + transparansi AI), menyusun paket Bab 10.1, rilis `v1.0.0`. |

---

*Surabaya, 1 Desember 2026*  
*Kelompok Mahasiswa TTKI Topik P5 — Sarjana Terapan Teknik Informatika PENS*
