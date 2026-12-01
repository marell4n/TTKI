# DOKUMEN LUARAN MINGGU 5: SIMULASI PEER-REVIEW, TANGGAPAN REVIEWER, DAN INTEGRITAS AKADEMIK

**Mata Kuliah:** Tata Tulis Karya Ilmiah (TTKI) — Semester 5  
**Program Studi:** Sarjana Terapan Teknik Informatika, Politeknik Elektronika Negeri Surabaya (PENS)  
**Tahun Akademik:** 2026/2027  
**Topik Penelitian:** P5 – Health Information System: *Medical Appointment No-Show Prediction*  
**Judul Naskah:** Evaluasi Machine Learning Peka-Biaya, Kalibrasi Probabilitas, dan Ambang Keputusan pada Prediksi Ketidakhadiran Pasien dengan Kapasitas Intervensi Terbatas  
**Kode Naskah:** TTKI-P5-2026-REV01  
**Status Evaluasi:** **Accepted with Minor Revisions (Diterima dengan Perbaikan Minor)**

---

## BAGIAN 1: LEMBAR PEER REVIEW SILANG (BAB 8.2)

> Checklist wajib rubrik penilaian Bab 8.2 (pertanyaan nomor 8–13) berdasarkan audit naskah artikel ilmiah IMRAD dan repositori GitHub.

| No. | Pertanyaan Review (Bab 8.2) | Jawaban | Bukti / Lokasi Verifikasi |
|---|---|---|---|
| 8 | Apakah research question spesifik, jawabannya didukung hasil eksperimen? | **Ya** | RQ dirumuskan eksplisit di **Bab 1 (Pendahuluan)**. Jawaban didukung data kuantitatif di **Tabel 1** (11 skenario model) dan **Subbab 4.1** (pembuktian H1, H2, dan H3). |
| 9 | Apakah literature review benar-benar menunjukkan gap atau hanya merangkum paper? | **Ya — menunjukkan gap** | **Bab 1** mengidentifikasi 3 kesenjangan spesifik dari 9 jurnal bereputasi [1]–[9] (kebocoran temporal, minimnya kuota kapasitas 5%–10%, pemisahan kalibrasi dan ambang operasional), selaras dengan **Matriks Sintesis 5 Kolom** (`docs/LITERATURE_MATRIX.md`). |
| 10 | Apakah pembagian train/validation/test mencegah kebocoran data? | **Ya** | **Subbab 2.2** dan **Diagram Alir 1** mendokumentasikan protokol *chronological split* (70%/15%/15%) berurutan waktu setelah eliminasi `PatientId` & `AppointmentID`. `StandardScaler`, `OneHotEncoder`, *threshold*, dan kalibrator hanya di-*fit* pada Train/Val. |
| 11 | Apakah eksperimen dapat diulang dari instruksi GitHub tanpa menebak parameter? | **Ya** | Repositori `https://github.com/marell4n/TTKI` (tag `v1.0.0`) memuat `README.md`, `requirements.txt`, `environment-freeze.txt`, `data/README.md`, skrip `src/run_baseline.py` & `src/run_experiments.py`, serta 3 notebook tereksekusi (`notebooks/`) dengan perintah lengkap, parameter (`n_estimators=200`, `max_depth=12`, `min_samples_leaf=5`), dan `SEED=42`. |
| 12 | Apakah Discussion membahas hasil yang tidak sesuai harapan dan limitations? | **Ya** | **Subbab 4.1** menjelaskan kegagalan total ambang 0,5 (`flagged rate` 0,0% pada RF) serta bergesernya *Precision@10%* *Isotonic* (0,3802 -> 0,3730) akibat nilai kembar. **Subbab 4.4** memaparkan 3 keterbatasan penelitian (rentang 6 pekan, ketiadaan riwayat pasien, asumsi durasi seragam). |
| 13 | Apakah klaim serta kutipan mempunyai referensi yang dapat diverifikasi? | **Ya** | Seluruh 9 rujukan di **Daftar Pustaka** memakai format IEEE lengkap dengan DOI/arXiv yang dapat diakses. Seluruh angka performa pada **Tabel 1** cocok langsung dengan keluaran `results/metrics.csv`. |

---

## BAGIAN 2: LAPORAN SIMULASI PEER-REVIEW ARTIKEL ILMIAH

> Setiap reviewer memberikan minimal **2 komentar mayor**, **2 komentar minor**, dan **1 rekomendasi yang dapat ditindaklanjuti** sesuai ketentuan Bab 8.2 Buku Petunjuk TTKI.

### Reviewer 1 (Spesialis Machine Learning dan Kalibrasi Probabilitas)
**Rekomendasi Keputusan:** *Accept with Minor Revisions*

#### Komentar Umum:
Naskah menyajikan alur eksperimen *Machine Learning* yang disiplin dalam mencegah kebocoran data melalui *chronological split* (70%/15%/15%) serta isolasi penuh *preprocessor* dan kalibrator. Temuan bahwa *Platt Scaling* bersifat monotonik ketat sehingga metrik ranking kuota tetap invarian merupakan wawasan penting bagi implementasi praktis di sistem informasi kesehatan.

#### Catatan Kritis:
1. **[Mayor — R1-M1] Strategi Binning Kurva Kalibrasi vs Perhitungan ECE:** Penggunaan *uniform binning* pada diagram reliabilitas menyebabkan titik ekor probabilitas tinggi (> 0,6) anjlok akibat kelangkaan sampel (*sample sparsity*). Penulis wajib memastikan plot kurva kalibrasi memakai *quantile binning* (`strategy='quantile'`) serta menjelaskan secara jujur di naskah metode binning yang dipakai untuk angka ECE vs grafik kalibrasi.
2. **[Mayor — R1-M2] Penanganan Nilai Kembar (*Tie-Breaking*) pada Isotonic Regression:** Fungsi bertangga pada *Isotonic Regression* memicu banyak probabilitas identik di batas kuota 10%. Naskah belum menjelaskan aturan pemutus nilai kembar (*tie-breaking*) sehingga ketertelusuran peringkat kurang terjamin.
3. **[Minor — R1-m1] Pencantuman Rumus Matematis ECE:** Cantumkan rumus matematis *Expected Calibration Error* (ECE) di Subbab 2.5 agar definisi notasi $N_b$, $\text{acc}(b)$, dan $\text{conf}(b)$ jelas.
4. **[Minor — R1-m2] Konsistensi Notasi Kuota ($k$) dan Reproducibility Notebook:** Jelaskan nilai pasti $k = 1.657$ (10% dari $N = 16.579$) pada definisi metrik maupun pembahasan, dan pastikan ketiga notebook Jupyter pada repositori sudah dieksekusi lengkap beserta outputnya.

#### Rekomendasi yang Dapat Ditindaklanjuti (**R1-R1**):
Perbarui **Subbab 2.5** untuk mencantumkan rumus ECE (Persamaan 2), membedakan secara jelas perhitungan *uniform binning* (`src/evaluation.py`) dengan visualisasi *quantile binning* (`Gambar 2`), serta mendokumentasikan mekanisme *deterministic tie-breaking* (`seed=42`, *jitter* $10^{-9}$). Jalankan pula seluruh `.ipynb` dan simpan output eksekusinya ke repositori GitHub sebelum rilis final.

---

### Reviewer 2 (Spesialis Informatika Medis dan Manajemen Pelayanan Kesehatan)
**Rekomendasi Keputusan:** *Accept with Minor Revisions*

#### Komentar Umum:
Integrasi model prediktif dengan kendala kuota intervensi staf klinik (10% janji temu teratas) menjadikan penelitian ini jauh lebih aplikatif dibandingkan studi terdahulu yang hanya mengejar ROC-AUC atau optimasi F1 tanpa batas kapasitas.

#### Catatan Kritis:
1. **[Mayor — R2-M1] Kontekstualisasi Batas Maksimal (*Theoretical Ceiling*) Recall@10%:** Nilai *Recall@10%* sebesar 21,46% dapat dianggap rendah oleh pengelola rumah sakit apabila tidak dibandingkan terhadap batas atas teoretis matematis yang dapat dicapai oleh kuota 10% ($1.657 / 2.936 \approx 56,44\%$).
2. **[Mayor — R2-M2] Audit Etika Variabel Sosio-Ekonomi (`Scholarship`) dan Non-Kausalitas `SMS_received`:** Penulis harus menegaskan bahwa variabel `SMS_received` dari data observasional tidak boleh diinterpretasikan secara kausal sebagai efek pengingat, serta memastikan variabel bantuan sosial (`Scholarship`) diaudit agar tidak memicu diskriminasi akses layanan kesehatan.
3. **[Minor — R2-m1] Transparansi Keterbatasan Rentang Waktu Dataset:** Dataset hanya mencakup periode sekitar 6 pekan (April–Juni 2016); batasan *seasonal drift* harus dinyatakan jelas pada bagian keterbatasan.
4. **[Minor — R2-m2] Asumsi Durasi Intervensi dan Urgensi Poli:** Model prioritisasi kuota 10% mengasumsikan seluruh janji temu berbiaya/berdurasi sama. Perlu penegasan keterbatasan terkait variasi spesialisasi poli dan rekomendasi pengembangannya.

#### Rekomendasi yang Dapat Ditindaklanjuti (**R2-R1**):
Tambahkan perhitungan *theoretical ceiling* Recall@10% sebagai **Persamaan (3)** di **Subbab 4.1**, buat **Subbab 4.3** khusus untuk Audit Keadilan Algoritmik dan Non-Kausalitas, serta uraikan keterbatasan rentang waktu 6 pekan dan asumsi durasi seragam pada **Subbab 4.4** beserta tindak lanjutnya pada **Subbab 5.2 (Saran Pengembangan)**.

---

## BAGIAN 3: TABEL RESPONS PENULIS (RESPONSE TO REVIEWERS — BAB 8.2)

| Kode | Komentar & Rekomendasi Reviewer | Keputusan Revisi | Lokasi Perubahan | Justifikasi & Tindak Lanjut |
|---|---|---|---|---|
| **R1-M1** | Perbedaan *uniform binning* vs *quantile binning* perlu dijelaskan dan plot kalibrasi wajib menggunakan `strategy='quantile'`. | **Diikuti (Diterima & Direvisi)** | **Subbab 2.5**, **Gambar 2**, dan `notebooks/03_experiment.ipynb` | Kurva kalibrasi pada Gambar 2 diperbarui memakai `strategy='quantile'` agar ekor probabilitas tinggi tidak anjlok semu; Subbab 2.5 menjelaskan jujur bahwa ECE numerik Tabel 1 dihitung dengan 10 keranjang seragam pada `src/evaluation.py`. |
| **R1-M2** | Mekanisme pemutus nilai kembar (*tie-breaking*) pada Isotonic Regression belum dijelaskan. | **Diikuti (Diterima & Direvisi)** | **Subbab 2.5**, **Subbab 4.1**, dan `src/evaluation.py` | Mekanisme *deterministic tie-breaking* (*jitter* seragam $10^{-9}$, `seed=42`) pada `precision_recall_at_k` telah didokumentasikan eksplisit di Subbab 2.5 dan dibahas implikasinya pada Subbab 4.1. |
| **R1-m1** | Rumus matematis *Expected Calibration Error* (ECE) belum tercantum di metodologi. | **Diikuti (Diterima & Direvisi)** | **Subbab 2.4 & 2.5 (Persamaan 2 & 4)** | Persamaan (2) ECE dan Persamaan (4) $\text{Lift@10\%}$ ditambahkan lengkap, disertai rincian *preprocessing pipeline* (`StandardScaler`, `OneHotEncoder`) dan alasan penonaktifan `class_weight="balanced"` di Subbab 2.4. |
| **R1-m2 & R1-R1** | Jelaskan kuota $k=1.657$ ($N=16.579$) secara konsisten serta simpan output eksekusi seluruh Jupyter Notebook di GitHub. | **Diikuti (Diterima & Direvisi)** | **Subbab 2.4, 2.5, 3.2 (Tabel 2), 3.4**, `notebooks/01–03.ipynb` | Notasi $k=1.657$ dan $N=16.579$ diseragamkan; ditambahkan **Tabel 2** yang membandingkan *Flagged Rate*, jumlah pasien ditandai (`TP+FP`), dan *F1-Score*; ketiga notebook dieksekusi penuh dan outputnya disimpan di repositori. |
| **R2-M1** | Nilai Recall@10% (21,46%) perlu dikontekstualisasikan terhadap *theoretical ceiling*. | **Diikuti (Diterima & Direvisi)** | **Subbab 4.1 (Persamaan 3) & Subbab 4.2** | Persamaan (3) $\text{Recall}_{\max} = 1.657/2.936 \approx 56,44\%$ ditambahkan; capaian 21,46% diinterpretasikan sebagai penguasaan **38,0%** dari batas atas matematis kuota 10%, dan diperkuat simulasi beban kerja staf (`7.484–8.862` vs `1.640–1.657` panggilan/pekan) di Subbab 4.2. |
| **R2-M2** | Audit etika variabel `Scholarship` dan penegasan non-kausalitas `SMS_received`. | **Diikuti (Diterima & Direvisi)** | **Subbab 4.3** (*Audit Keadilan Algoritmik dan Non-Kausalitas*) | Ditambahkan subbab khusus yang menegaskan model hanya untuk intervensi suportif (melarang pembatalan sepihak atau penalti kelompok rentan) serta merujuk Oikonomidi et al. (2023) untuk melarang klaim kausal pada `SMS_received`. |
| **R2-m1** | Dokumentasikan keterbatasan rentang waktu dataset (~6 pekan). | **Diikuti (Diterima & Direvisi)** | **Subbab 4.4, Poin 1** | Keterbatasan periode 29 April – 8 Juni 2016 dicatat eksplisit beserta risiko *seasonal drift*. |
| **R2-m2 & R2-R1** | Catat asumsi durasi intervensi seragam antar-poli dan usulkan tindak lanjut berbasis durasi/urgensi poli serta uji RCT. | **Diikuti sebagian pada Keterbatasan & Saran (Ditunda ke Future Work)** | **Subbab 4.4 Poin 3** dan **Subbab 5.2 Poin 2–3** | **Justifikasi:** Dataset publik Kaggle tidak memiliki variabel spesialisasi poli maupun durasi konsultasi medis, serta pengujian lapangan (RCT) berada di luar cakupan studi observasional 5 pekan ini. Oleh karena itu, keterbatasan asumsi seragam dicatat eksplisit di Subbab 4.4 dan dijadikan agenda *Future Work* di Subbab 5.2. |

---

## BAGIAN 4: PERNYATAAN INTEGRITAS AKADEMIK, TRANSPARANSI AI, DAN MATRIKS KONTRIBUSI

### 4.1 Pernyataan Integritas Ilmiah (Academic Integrity Statement)
Kami yang bertanda tangan di bawah ini menyatakan dengan sesungguhnya bahwa:
1. Naskah artikel ilmiah dan seluruh kode sumber (*source code*) dalam repositori ini merupakan hasil karya orisinal kelompok kami, tanpa tindakan fabrikasi data, falsifikasi hasil eksperimen, maupun plagiarisme dalam bentuk apa pun.
2. Seluruh kutipan, teori, ide, dan metode yang dirujuk dari karya orang lain telah disebutkan sumbernya secara jujur dan lengkap dalam Daftar Pustaka sesuai kaidah sitasi ilmiah standar IEEE, berdasarkan verifikasi langsung terhadap naskah primer/DOI asli.
3. Dataset yang digunakan bersumber secara sah dari repositori publik Kaggle (*Medical Appointment No Shows*, lisensi CC0: Public Domain) dan dieksekusi secara mandiri (*reproducible*) tanpa manipulasi data buatan (*synthetic distortion*).
4. Seluruh hasil evaluasi metrik dilaporkan apa adanya sesuai luaran komputasi pada *chronological split* (70% Train, 15% Validation, 15% Test) tanpa menyembunyikan hasil evaluasi yang kurang optimal (seperti kegagalan ambang 0,5 dan pergeseran *tie-breaking* *Isotonic*).

### 4.2 Transparansi Penggunaan Kecerdasan Buatan (Sesuai Bab 1 & Bab 3.5 Buku TTKI)
Untuk menjamin akuntabilitas akademik sesuai pedoman mata kuliah TTKI:
* **Alat yang Digunakan:** Scopus AI (penelusuran awal literatur ilmiah) serta asisten AI generatif (bantuan pemformatan teks, penyusunan skrip visualisasi/kode Python, dan penyuntingan bahasa Indonesia akademis).
* **Batas Verifikasi Penulis:** Kelompok secara mandiri memverifikasi 9 dokumen PDF primer, menghitung ulang seluruh metrik secara lokal dari dataset asli Kaggle (`data/KaggleV2-May-2016.csv`), meninjau ketepatan kode anti-kebocoran data (`src/`), serta memvalidasi konsistensi seluruh angka pada naskah terhadap luaran `results/metrics.csv`. Seluruh tanggung jawab isi ilmiah berada sepenuhnya di tangan penulis.

### 4.3 Matriks Distribusi Kontribusi Kelompok (Minggu 1 – 5)

| Minggu | Aktivitas dan Luaran Proyek | Anggota 1 (Ketua / Lead ML) | Anggota 2 (Data & Evaluation) | Anggota 3 (Paper & Documentation) |
|---|---|---|---|---|
| **Minggu 1** | Penelusuran literatur, penyusunan matriks sintesis 9 jurnal bereputasi, perumusan Research Question & Hipotesis, penyusunan Proposal Lampiran A. | Memimpin perumusan RQ, hipotesis H1–H3, dan seleksi paper utama Toffaha (2025) & Gupta (2023). | Menelaah paper komparatif Carvalho (2026), Burlea (2026), dan Özcan (2025). | Menelaah paper Blythe (2025), Deina (2024), Oikonomidi (2023), Salazar (2022), dan memformat proposal & matriks CSV/XLSX. |
| **Minggu 2** | Penyiapan repositori GitHub, audit kualitas data Kaggle, pembersihan anomali domain, *chronological split*, dan baseline LR & RF. | Merancang pipeline *chronological split* dan membangun modul `src/preprocessing.py`. | Melakukan audit anomali data (`Age < 0`, `lead < 0`), mengeksekusi `run_baseline.py`, dan notebook `01_eda_audit.ipynb`. | Menulis dokumentasi `README.md`, `data/README.md`, mengelola `.gitignore`, dan notebook `02_baseline.ipynb`. |
| **Minggu 3** | Implementasi Skenario A (Threshold Tuning), Skenario B (Platt & Isotonic Calibration), Skenario C (Simulasi Kuota 10%), dan log `results/metrics.csv`. | Mengembangkan algoritma kalibrasi `src/calibration.py` (Platt Scaling & Isotonic Regression). | Mengembangkan metrik evaluasi `src/evaluation.py` (ECE, PR-AUC, Precision@10%, tie-breaking). | Menjalankan `run_experiments.py`, memvalidasi log `metrics.csv`, dan eksekusi notebook `03_experiment.ipynb`. |
| **Minggu 4** | Pembuatan grafik ilmiah resolusi 300 DPI (`figures/`), analisis mendalam, penulisan artikel ilmiah lengkap berformat IMRAD 6–8 halaman. | Menulis Bab Metodologi (Methods) dan Bab Pembahasan (Discussion: sifat invarian Platt vs Isotonic ties). | Menulis Bab Hasil (Results: Tabel 1), menganalisis kuota 10% dan *theoretical ceiling* Recall@10%. | Menulis Abstrak, Bab Pendahuluan (Introduction), Kesimpulan, Daftar Pustaka IEEE, dan penyuntingan tata letak 8 halaman. |
| **Minggu 5** | Simulasi peer-review silang (Bab 8), tabel respons reviewer, finalisasi paket berkas Bab 10.1, audit etika/transparansi AI, dan rilis final repositori. | Menanggapi masukan Reviewer 1 (kalibrasi, binning ECE, & notebook outputs), merevisi naskah, dan mengunci seed. | Menanggapi masukan Reviewer 2 (Recall ceiling, audit etika, & keterbatasan), memverifikasi ulang keluaran kode. | Mengompilasi dokumen Minggu 5 (lembar review 8–13, tabel respons, integritas + transparansi AI), menyusun paket Bab 10.1, rilis `v1.0.0`. |

---
*Surabaya, 1 Desember 2026*  
*Kelompok Mahasiswa TTKI Topik P5 — Sarjana Terapan Teknik Informatika PENS*
