# DOKUMEN LUARAN MINGGU 5: SIMULASI PEER-REVIEW, TANGGAPAN REVIEWER, DAN INTEGRITAS AKADEMIK

**Mata Kuliah:** Tata Tulis Karya Ilmiah (TTKI) — Semester 5  
**Program Studi:** Sarjana Terapan Teknik Informatika, Politeknik Elektronika Negeri Surabaya (PENS)  
**Tahun Akademik:** 2026/2027  
**Topik Penelitian:** P5 – Health Information System: *Medical Appointment No-Show Prediction*  
**Judul Naskah:** Evaluasi Machine Learning Peka-Biaya, Kalibrasi Probabilitas, dan Ambang Keputusan pada Prediksi Ketidakhadiran Pasien dengan Kapasitas Intervensi Terbatas  
**Kode Naskah:** TTKI-P5-2026-REV01  
**Status Evaluasi:** **Accepted with Minor Revisions (Diterima dengan Perbaikan Minor)**

---

## BAGIAN 1: LAPORAN SIMULASI PEER-REVIEW ARTIKEL ILMIAH

### Reviewer 1 (Spesialis Machine Learning dan Kalibrasi Probabilitas)
**Rekomendasi:** *Accept with Minor Revisions*

#### Komentar Umum:
Naskah ini menyajikan metodologi penelitian yang sangat solid dan disiplin dalam menghindari kebocoran data (*zero data leakage*). Penggunaan pemisahan kronologis (*chronological split*: 70% Train, 15% Validation, 15% Test) dengan isolasi *preprocessor* dan kalibrator hanya pada data latih dan validasi patut diapresiasi, mengingat banyak literatur sebelumnya terjebak dalam pembagian data acak (*random split*). Penjelasan mengenai sifat matematis *Platt Scaling* yang monotonik ketat (menghasilkan urutan pemeringkatan risiko yang identik) adalah temuan penting yang sering disalahpahami dalam literatur terapan.

#### Catatan Kritis dan Saran Perbaikan:
1. **Strategi Binning pada Kurva Kalibrasi:** Pada diagram reliabilitas awal, penggunaan binning seragam (*uniform binning*) rentan menyebabkan kurva anjlok ke angka nol pada ekor probabilitas tinggi (> 0,6) akibat kelangkaan data (*sample sparsity*). Pastikan naskah dan grafik secara eksplisit menggunakan strategi *quantile binning* (`strategy='quantile'`) agar setiap bin memiliki bobot sampel yang seimbang.
2. **Penanganan Nilai Kembar pada Isotonic Regression:** Mohon dijelaskan secara eksplisit bagaimana aturan pemutus nilai kembar (*tie-breaking*) diimplementasikan ketika Isotonic Regression menghasilkan fungsi bertangga pada batas kuota 10%.
3. **Klarifikasi Expected Calibration Error (ECE):** Sertakan rumus matematis ECE yang digunakan dalam naskah untuk menjamin ketertelusuran metodologis.

---

### Reviewer 2 (Spesialis Informatika Medis dan Manajemen Pelayanan Kesehatan)
**Rekomendasi:** *Accept with Minor Revisions*

#### Komentar Umum:
Penelitian ini memberikan kontribusi yang sangat praktis dan relevan bagi manajemen operasional fasilitas kesehatan. Menghubungkan penskoran risiko kecerdasan buatan dengan kuota kapasitas intervensi nyata staf klinik (10% janji temu teratas) adalah lompatan besar dari sekadar mengejar akurasi statistik teoretis. Perbandingan kontras antara optimasi F1 *unconstrained* (yang menandai ~50% pasien) dan *capacity-based threshold* (menandai ~10% pasien) sangat membuka wawasan mengenai kendala operasional klinik.

#### Catatan Kritis dan Saran Perbaikan:
1. **Konteks Batas Maksimal Recall@10%:** Angka capaian Recall@10% sebesar 21,46% mungkin terkesan rendah bagi pembaca awam di bidang kesehatan. Penulis perlu mengontekstualisasikan angka ini dengan menghitung batas atas teoretis maksimal (*theoretical ceiling*) yang mungkin dicapai oleh kuota 10% (yaitu 1.657 / 2.936 ≈ 56,44%).
2. **Aspek Etika dan Non-Kausalitas Notifikasi:** Variabel `SMS_received` dalam dataset observasional sering disalahartikan sebagai intervensi kausal. Penulis harus menegaskan batasan bahwa fitur ini tidak boleh dijadikan kesimpulan kausal. Selain itu, ulas implikasi etis penggunaan variabel bantuan sosial (`Scholarship`) agar model tidak digunakan untuk mendiskriminasi pasien rentan.
3. **Keterbatasan Rentang Waktu:** Dataset yang digunakan hanya mencakup rentang waktu sekitar 6 pekan. Mohon dokumentasikan hal ini secara transparan pada bagian *Limitations*.

---

## BAGIAN 2: DOKUMEN TANGGAPAN PENULIS (RESPONSE TO REVIEWERS)

Penulis menyampaikan apresiasi dan rasa terima kasih yang mendalam kepada Dewan Reviewer atas evaluasi yang sangat konstruktif, mendalam, dan bernas. Seluruh catatan perbaikan telah kami akomodasi secara komprehensif pada naskah artikel ilmiah final dan repositori kode. Berikut adalah rincian tanggapan poin-demi-poin (*point-by-point response*):

### Tanggapan terhadap Reviewer 1 (Machine Learning dan Kalibrasi)

#### Poin 1.1: Penggunaan Quantile Binning pada Kurva Kalibrasi
* **Komentar Reviewer:** Penggunaan binning seragam rentan memicu kurva kalibrasi anjlok ke angka nol pada probabilitas tinggi (>0,6) akibat kelangkaan sampel. Disarankan menggunakan *quantile binning*.
* **Tanggapan Penulis:** Kami sangat sependapat. Pada naskah final, kode eksperimen (`notebooks/03_experiment.ipynb` dan skrip visualisasi) telah dimutakhirkan dengan menerapkan parameter `strategy='quantile'`. Hasilnya, Gambar 3 kini menampilkan 10 keranjang probabilitas yang memiliki jumlah observasi seimbang, menghilangkan fenomena anjlok semu ke angka 0, dan membuktikan penurunan nilai ECE secara objektif dari 0,0262 ke 0,0077 (Platt Scaling) dan 0,0070 (Isotonic Regression).

#### Poin 1.2: Penanganan Nilai Kembar (*Tie-Breaking*) pada Isotonic Regression
* **Komentar Reviewer:** Mohon jelaskan penanganan nilai kembar pada fungsi bertangga Isotonic Regression di batas kuota 10%.
* **Tanggapan Penulis:** Kami telah menambahkan mekanisme *deterministic tie-breaking* pada fungsi `precision_recall_at_k` di modul `src/evaluation.py`. Nilai *jitter* berbobot seragam mikro (10^-9) ditambahkan dengan seed terkunci (`seed=42`) untuk memastikan pemeringkatan deterministik dan stabil pada observasi bertangga. Penjelasan mengenai hal ini telah ditambahkan pada Subbab 2.5 dan Subbab 4.1.

#### Poin 1.3: Rumus Matematis Expected Calibration Error (ECE)
* **Komentar Reviewer:** Sertakan rumus matematis ECE yang digunakan dalam naskah.
* **Tanggapan Penulis:** Rumus formal ECE telah dicantumkan secara eksplisit pada Subbab 2.5:
  ECE = Σ (N_b / N) · |acc(b) - conf(b)|

---

### Tanggapan terhadap Reviewer 2 (Informatika Medis dan Operasional Klinik)

#### Poin 2.1: Kontekstualisasi Batas Maksimal (*Theoretical Ceiling*) Recall@10%
* **Komentar Reviewer:** Nilai Recall@10% sebesar 21,46% perlu dikontekstualisasikan dengan batas atas teoretis maksimal agar tidak disalahpahami pembaca awam.
* **Tanggapan Penulis:** Kami mengucapkan terima kasih atas masukan yang sangat tajam ini. Pada Subbab 4.1 (Pengujian Hipotesis H3), kami telah menguraikan perhitungan matematis batas atas teoretis: dengan kuota intervensi k = 1.657 janji temu dan total 2.936 pasien mangkir aktual pada set Test, batas maksimum yang mungkin diraih adalah 1.657 / 2.936 ≈ 56,44%. Dengan demikian, capaian model (21,46%) sejatinya telah berhasil menangkap **38,0% dari seluruh batas teoretis yang mungkin dicapai secara matematis**.

#### Poin 2.2: Aspek Etika Algoritmik dan Non-Kausalitas Notifikasi SMS
* **Komentar Reviewer:** Fitur `SMS_received` tidak boleh diklaim kausal, dan penggunaan variabel demografis rentan (`Scholarship`) harus diaudit implikasi etisnya.
* **Tanggapan Penulis:** Penegasan non-kausalitas telah diperkuat pada Subbab 4.4 (*Limitations*). Kami menegaskan bahwa asosiasi `SMS_received` murni prediktif dan tidak boleh diinterpretasikan sebagai uji efikasi intervensi. Selain itu, Subbab 4.3 (*Fairness & Algorithmic Ethics*) telah ditambahkan untuk menegaskan bahwa model ini harus difungsikan secara eksklusif sebagai alat alokasi bantuan pengingat suportif, dan tidak boleh dijadikan dasar pembatalan sepihak atau pembatasan akses kesehatan bagi kelompok rentan.

#### Poin 2.3: Dokumentasi Keterbatasan Rentang Waktu Dataset
* **Komentar Reviewer:** Dokumentasikan keterbatasan rentang waktu observasi dataset (~6 pekan) secara transparan.
* **Tanggapan Penulis:** Keterbatasan rentang waktu 29 April – 8 Juni 2016 telah dicatat secara jujur pada Subbab 4.4 poin 1, beserta saran penelitian lanjutan untuk menguji rekam medis multi-tahun guna menangkap dinamika musiman (*seasonal drift*).

---

## BAGIAN 3: PERNYATAAN INTEGRITAS AKADEMIK DAN MATRIKS KONTRIBUSI KELOMPOK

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
| **Minggu 4** | Pembuatan grafik ilmiah resolusi 300 DPI (`figures/`), analisis mendalam, penulisan draf artikel ilmiah lengkap berformat IMRAD 6–8 halaman. | Menulis Bab Metodologi (Methods) dan Bab Pembahasan (Discussion: sifat invarian Platt vs Isotonic ties). | Menulis Bab Hasil (Results: Tabel 1 & Tabel 2), menganalisis kuota 10% dan *theoretical ceiling* Recall@10%. | Menulis Abstrak (Bilingual), Bab Pendahuluan (Introduction), Kesimpulan, dan menyusun Daftar Pustaka format IEEE. |
| **Minggu 5** | Simulasi peer-review, perbaikan naskah (*response-to-review*), finalisasi artikel ilmiah siap cetak, audit etika, dan rilis final repositori. | Menanggapi masukan Reviewer 1 (kalibrasi & ECE), merevisi naskah dan mengunci seed repositori. | Menanggapi masukan Reviewer 2 (operasional klinik & Recall ceiling), melakukan audit keadilan demografis. | Mengompilasi dokumen `RESPONSE_TO_REVIEWERS.md`, memvalidasi repositori, dan membuat rilis GitHub Release v1.0.0. |

---
*Surabaya, 28 November 2026*  
*Kelompok Mahasiswa TTKI Topik P5 — Sarjana Terapan Teknik Informatika PENS*
