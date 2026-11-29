# DOKUMEN LUARAN MINGGU 5: SIMULASI PEER-REVIEW, TANGGAPAN REVIEWER, DAN INTEGRITAS AKADEMIK

**Mata Kuliah:** Tata Tulis Karya Ilmiah (TTKI) — Semester 5  
**Program Studi:** Sarjana Terapan Teknik Informatika, Politeknik Elektronika Negeri Surabaya (PENS)  
**Tahun Akademik:** 2026/2027  
**Topik Penelitian:** P5 – Health Information System: *Medical Appointment No-Show Prediction*  
**Judul Naskah:** Evaluasi Machine Learning Peka-Biaya, Kalibrasi Probabilitas, dan Ambang Keputusan pada Prediksi Ketidakhadiran Pasien dengan Kapasitas Intervensi Terbatas  
**Kode Naskah:** TTKI-P5-2026-REV01  
**Status Evaluasi:** **Accepted with Minor Revisions (Diterima dengan Perbaikan Minor)**

---

## BAGIAN 1: LEMBAR PEER REVIEW SILANG

> Menjawab pertanyaan wajib rubrik Bab 8.2 (nomor 8–13) secara eksplisit berdasarkan pembacaan naskah.

| No. | Pertanyaan Review | Jawaban | Bukti / Lokasi dalam Naskah |
|---|---|---|---|
| 8 | Apakah research question spesifik, jawabannya didukung hasil eksperimen? | **Ya** | RQ dirumuskan eksplisit pada Subbab 1 (Pendahuluan). Jawaban terbukti melalui Tabel 1 (11 skenario model, Precision@10%, Recall@10%, Lift, ECE) dan Subbab 4.1 (pembuktian H1, H2, H3 dengan data numerik). |
| 9 | Apakah literature review benar-benar menunjukkan gap atau hanya merangkum paper? | **Ya — menunjukkan gap** | Tiga gap metodologis diidentifikasi secara eksplisit di Subbab 1: (1) temporal leakage akibat random split, (2) absensi riset berbasis kuota kapasitas, (3) pemisahan kalibrasi dan ambang operasional. Disintesis dari 9 jurnal bereputasi [1]–[9]. |
| 10 | Apakah pembagian train/validation/test mencegah kebocoran data? | **Ya** | Subbab 2.2 mendeskripsikan protokol chronological split (70%/15%/15%) dengan urutan temporal ketat. Preprocessor (StandardScaler, OneHotEncoder) dan kalibrator (Platt, Isotonic) difit hanya pada Train/Validation, tidak pernah melihat Test set. Diagram Alir 1 memvisualisasikan isolasi penuh. |
| 11 | Apakah eksperimen dapat diulang di instruksi GitHub tanpa menebak parameter? | **Ya** | README.md memuat instruksi instalasi dependensi (`requirements.txt`), perintah eksekusi (`python run_experiments.py`), dan seed terkunci (`seed=42`). Semua parameter model (n_estimators=200, max_depth=12, min_samples_leaf=5) tercantum di Subbab 2.4 dan di kode sumber `src/`. |
| 12 | Apakah Discussion membahas hasil yang tidak sesuai harapan dan limitations? | **Ya** | Subbab 4.4 (Keterbatasan) mendokumentasikan 3 keterbatasan: (1) rentang waktu observasi hanya 6 pekan, (2) riwayat kunjungan masa lalu tidak tersedia akibat anonimisasi, (3) model kuota 10% mengasumsikan durasi intervensi seragam. Subbab 4.1 juga membahas nilai kembar Isotonic yang menyebabkan pergeseran Precision@10% dari 0,3802 ke 0,3730. |
| 13 | Apakah klaim serta kutipan mempunyai referensi yang dapat diverifikasi? | **Ya** | Seluruh 9 referensi menggunakan format IEEE lengkap dengan DOI yang dapat diakses. Metrik hasil eksperimen (ECE=0,0077, Precision@10%=38,02%, Lift=2,15x) dapat diverifikasi ulang dari `results/metrics.csv` di repositori. |

---

## BAGIAN 2: LAPORAN SIMULASI PEER-REVIEW ARTIKEL ILMIAH

### Reviewer 1 (Spesialis Machine Learning dan Kalibrasi Probabilitas)
**Rekomendasi:** *Accept with Minor Revisions*

#### Komentar Umum:
Naskah ini menyajikan metodologi penelitian yang sangat solid dan disiplin dalam menghindari kebocoran data (*zero data leakage*). Penggunaan pemisahan kronologis (*chronological split*: 70% Train, 15% Validation, 15% Test) dengan isolasi *preprocessor* dan kalibrator hanya pada data latih dan validasi patut diapresiasi, mengingat banyak literatur sebelumnya terjebak dalam pembagian data acak (*random split*). Penjelasan mengenai sifat matematis *Platt Scaling* yang monotonik ketat (menghasilkan urutan pemeringkatan risiko yang identik) adalah temuan penting yang sering disalahpahami dalam literatur terapan.

#### Catatan Kritis dan Saran Perbaikan:

**Komentar Mayor 1 — Strategi Binning pada Kurva Kalibrasi:**
Pada diagram reliabilitas, penggunaan binning seragam (*uniform binning*) rentan menyebabkan kurva anjlok ke angka nol pada ekor probabilitas tinggi (> 0,6) akibat kelangkaan data (*sample sparsity*). Pastikan naskah dan grafik secara eksplisit menggunakan strategi *quantile binning* (`strategy='quantile'`) agar setiap bin memiliki bobot sampel yang seimbang.

**Komentar Mayor 2 — Penanganan Nilai Kembar pada Isotonic Regression:**
Mohon dijelaskan secara eksplisit bagaimana aturan pemutus nilai kembar (*tie-breaking*) diimplementasikan ketika Isotonic Regression menghasilkan fungsi bertangga pada batas kuota 10%. Tanpa penjelasan ini, reproduksibilitas hasil tidak dapat dijamin.

**Komentar Minor 1 — Klarifikasi Expected Calibration Error (ECE):**
Sertakan rumus matematis ECE yang digunakan dalam naskah untuk menjamin ketertelusuran metodologis bagi pembaca yang ingin mereplikasi eksperimen.

---

### Reviewer 2 (Spesialis Informatika Medis dan Manajemen Pelayanan Kesehatan)
**Rekomendasi:** *Accept with Minor Revisions*

#### Komentar Umum:
Penelitian ini memberikan kontribusi yang sangat praktis dan relevan bagi manajemen operasional fasilitas kesehatan. Menghubungkan penskoran risiko kecerdasan buatan dengan kuota kapasitas intervensi nyata staf klinik (10% janji temu teratas) adalah lompatan besar dari sekadar mengejar akurasi statistik teoretis. Perbandingan kontras antara optimasi F1 *unconstrained* (yang menandai ~50% pasien) dan *capacity-based threshold* (menandai ~10% pasien) sangat membuka wawasan mengenai kendala operasional klinik.

#### Catatan Kritis dan Saran Perbaikan:

**Komentar Mayor 1 — Konteks Batas Maksimal Recall@10%:**
Angka capaian Recall@10% sebesar 21,46% mungkin terkesan rendah bagi pembaca awam di bidang kesehatan. Penulis perlu mengontekstualisasikan angka ini dengan menghitung batas atas teoretis maksimal (*theoretical ceiling*) yang mungkin dicapai oleh kuota 10% (yaitu 1.657 / 2.936 ≈ 56,44%).

**Komentar Mayor 2 — Aspek Etika dan Non-Kausalitas Notifikasi:**
Variabel `SMS_received` dalam dataset observasional sering disalahartikan sebagai intervensi kausal. Penulis harus menegaskan batasan bahwa fitur ini tidak boleh dijadikan kesimpulan kausal. Selain itu, ulas implikasi etis penggunaan variabel bantuan sosial (`Scholarship`) agar model tidak digunakan untuk mendiskriminasi pasien rentan.

**Komentar Minor 1 — Keterbatasan Rentang Waktu:**
Dataset yang digunakan hanya mencakup rentang waktu sekitar 6 pekan. Mohon dokumentasikan hal ini secara transparan pada bagian *Limitations* beserta saran arah penelitian lanjutan.

---

## BAGIAN 3: TABEL RESPONS PENULIS (RESPONSE TO REVIEWERS)

> Format sesuai rubrik Bab 8.2: komentar | keputusan revisi | lokasi perubahan | justifikasi.

### Respons terhadap Reviewer 1

| No. | Komentar Reviewer | Keputusan Revisi | Lokasi Perubahan dalam Naskah | Justifikasi |
|---|---|---|---|---|
| R1-M1 | Binning seragam rentan memicu kurva kalibrasi anjlok ke nol pada probabilitas tinggi (>0,6). Disarankan menggunakan *quantile binning*. | **Diterima dan Direvisi** | Subbab 2.5 (keterangan metrik ECE); Gambar 2 (keterangan *quantile binning*); `notebooks/03_experiment.ipynb` | Kami sependapat sepenuhnya. Parameter `strategy='quantile'` telah diterapkan. Gambar 2 kini menampilkan 10 keranjang dengan bobot observasi seimbang. |
| R1-M2 | Mekanisme *tie-breaking* pada Isotonic Regression di batas kuota 10% tidak dijelaskan, sehingga reproduksibilitas tidak terjamin. | **Diterima dan Direvisi** | Subbab 2.5 (paragraf akhir); Subbab 4.1 (pembahasan H2); `src/evaluation.py` | *Deterministic jitter* (10⁻⁹, seed=42) telah ditambahkan pada fungsi `precision_recall_at_k`. Penjelasan mekanisme ini ditambahkan pada Subbab 2.5 dan 4.1. |
| R1-m1 | Rumus matematis ECE belum dicantumkan secara eksplisit dalam naskah. | **Diterima dan Direvisi** | Subbab 2.5 (Persamaan 2) | Rumus formal ECE = Σ (N_b / N) · |acc(b) − conf(b)| telah dicantumkan sebagai Persamaan (2) di Subbab 2.5. |

### Respons terhadap Reviewer 2

| No. | Komentar Reviewer | Keputusan Revisi | Lokasi Perubahan dalam Naskah | Justifikasi |
|---|---|---|---|---|
| R2-M1 | Recall@10% sebesar 21,46% perlu dikontekstualisasikan dengan batas atas teoretis maksimal agar tidak disalahpahami pembaca awam. | **Diterima dan Direvisi** | Subbab 4.1 (Pembuktian H3); Persamaan (3) | Perhitungan *theoretical ceiling* Recall_max = 1.657/2.936 ≈ 56,44% ditambahkan sebagai Persamaan (3). Capaian 21,46% diinterpretasikan sebagai 38,0% dari batas maksimal yang mungkin dicapai. |
| R2-M2 | Fitur `SMS_received` tidak boleh diklaim kausal; variabel `Scholarship` perlu diaudit implikasi etisnya. | **Diterima dan Direvisi** | Subbab 4.3 (Audit Keadilan Algoritmik); Subbab 4.4 (Keterbatasan) | Subbab 4.3 menegaskan bahwa model berfungsi eksklusif sebagai alat alokasi pengingat suportif. Penegasan non-kausalitas `SMS_received` diperkuat di Subbab 4.4. |
| R2-m1 | Keterbatasan rentang waktu dataset (~6 pekan) perlu didokumentasikan secara transparan. | **Diterima dan Direvisi** | Subbab 4.4 (Keterbatasan), Poin 1 | Keterbatasan rentang waktu 29 April – 8 Juni 2016 dicatat secara eksplisit di Subbab 4.4 poin 1, disertai saran pengembangan multi-tahun di Subbab 5.2. |

---

## BAGIAN 4: PERNYATAAN INTEGRITAS AKADEMIK DAN MATRIKS KONTRIBUSI KELOMPOK

### Pernyataan Integritas Ilmiah
Kami yang bertanda tangan di bawah ini menyatakan dengan sesungguhnya bahwa:
1. Naskah artikel ilmiah dan seluruh kode sumber (*source code*) dalam repositori ini merupakan hasil karya orisinal kelompok kami, tanpa tindakan fabrikasi data, falsifikasi hasil eksperimen, maupun plagiarisme dalam bentuk apa pun.
2. Seluruh kutipan, teori, ide, dan metode yang dirujuk dari karya orang lain telah disebutkan sumbernya secara jujur dan lengkap dalam Daftar Pustaka sesuai kaidah sitasi ilmiah standar IEEE.
3. Dataset yang digunakan bersumber secara sah dari repositori publik Kaggle (*Medical Appointment No Shows*, lisensi CC0: Public Domain) dan dieksekusi secara mandiri (*reproducible*) tanpa manipulasi data buatan.
4. Seluruh hasil evaluasi metrik dilaporkan apa adanya sesuai luaran komputasi pada *chronological split* (70% Train, 15% Validation, 15% Test) tanpa menyembunyikan hasil evaluasi yang kurang optimal.

### Matriks Distribusi Kontribusi Kelompok (Minggu 1 – 5)

| Minggu | Aktivitas dan Luaran Proyek | Anggota 1 (Ketua / Lead ML) | Anggota 2 (Data & Evaluation) | Anggota 3 (Paper & Documentation) |
|---|---|---|---|---|
| **Minggu 1** | Penelusuran literatur, penyusunan matriks sintesis 9 jurnal bereputasi, perumusan Research Question & Hipotesis, penyusunan Proposal Lampiran A. | Memimpin perumusan RQ, hipotesis H1–H3, dan seleksi paper utama Toffaha (2025) & Gupta (2023). | Menelaah paper komparatif Carvalho (2026), Burlea (2026), dan Özcan (2025). | Menelaah paper Blythe (2025), Deina (2024), Oikonomidi (2023), Salazar (2022), dan memformat proposal Google Docs. |
| **Minggu 2** | Penyiapan repositori GitHub, audit kualitas data Kaggle, pembersihan anomali domain, *chronological split*, dan baseline LR & RF. | Merancang pipeline *chronological split* dan membangun modul `src/preprocessing.py`. | Melakukan audit anomali data (`Age < 0`, `lead < 0`), mengeksekusi `run_baseline.py`, dan notebook `01_eda_audit.ipynb`. | Menulis dokumentasi `README.md`, `data/README.md`, mengelola `.gitignore`, dan notebook `02_baseline.ipynb`. |
| **Minggu 3** | Implementasi Skenario A (Threshold Tuning), Skenario B (Platt & Isotonic Calibration), Skenario C (Simulasi Kuota 10%), dan log `results/metrics.csv`. | Mengembangkan algoritma kalibrasi `src/calibration.py` (Platt Scaling & Isotonic Regression). | Mengembangkan metrik evaluasi `src/evaluation.py` (ECE, PR-AUC, Precision@10%, tie-breaking). | Menjalankan `run_experiments.py`, memvalidasi log `metrics.csv`, dan notebook `03_experiment.ipynb`. |
| **Minggu 4** | Pembuatan grafik ilmiah resolusi 300 DPI (`figures/`), analisis mendalam, penulisan draf artikel ilmiah lengkap berformat IMRAD 6–8 halaman. | Menulis Bab Metodologi (Methods) dan Bab Pembahasan (Discussion: sifat invarian Platt vs Isotonic ties). | Menulis Bab Hasil (Results: Tabel 1), menganalisis kuota 10% dan *theoretical ceiling* Recall@10%. | Menulis Abstrak, Bab Pendahuluan (Introduction), Kesimpulan, dan menyusun Daftar Pustaka format IEEE. |
| **Minggu 5** | Simulasi peer-review silang, perbaikan naskah (*response-to-review*), finalisasi artikel ilmiah siap cetak, audit etika, dan rilis final repositori. | Menanggapi masukan Reviewer 1 (kalibrasi & ECE), merevisi naskah dan mengunci seed repositori. | Menanggapi masukan Reviewer 2 (operasional klinik & Recall ceiling), melakukan audit keadilan demografis. | Mengompilasi dokumen Minggu 5 (lembar peer review, tabel respons, pernyataan integritas), memvalidasi repositori, rilis `v1.0.0`. |

---
*Surabaya, 29 November 2026*  
*Kelompok Mahasiswa TTKI Topik P5 — Sarjana Terapan Teknik Informatika PENS*
