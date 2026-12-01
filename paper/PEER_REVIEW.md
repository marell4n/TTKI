# Laporan Simulasi Peer-Review Artikel Ilmiah (Minggu 5)

**Judul Naskah:** Evaluasi Machine Learning Peka-Biaya, Kalibrasi Probabilitas, dan Ambang Keputusan pada Prediksi Ketidakhadiran Pasien dengan Kapasitas Intervensi Terbatas  
**Kode Naskah:** TTKI-P5-2026-REV01  
**Mata Kuliah:** Tata Tulis Karya Ilmiah (TTKI) — Semester 5, Sarjana Terapan Teknik Informatika PENS  
**Status Evaluasi:** **Accepted with Minor Revisions (Diterima dengan Perbaikan Minor)**

---

## 1. Lembar Peer Review Silang (Rubrik Bab 8.2, Pertanyaan 8–13)

| No. | Pertanyaan Review | Jawaban | Bukti / Lokasi Verifikasi |
|---|---|---|---|
| 8 | Apakah research question spesifik, jawabannya didukung hasil eksperimen? | **Ya** | RQ dirumuskan eksplisit di **Bab 1 (Pendahuluan)**. Jawaban didukung data kuantitatif di **Tabel 1** (11 skenario model) dan **Subbab 4.1** (pembuktian H1, H2, dan H3). |
| 9 | Apakah literature review benar-benar menunjukkan gap atau hanya merangkum paper? | **Ya — menunjukkan gap** | **Bab 1** mengidentifikasi 3 kesenjangan spesifik dari 9 jurnal bereputasi [1]–[9] (kebocoran temporal, minimnya kuota kapasitas 5%–10%, pemisahan kalibrasi dan ambang operasional), selaras dengan **Matriks Sintesis 5 Kolom** (`docs/LITERATURE_MATRIX.md`). |
| 10 | Apakah pembagian train/validation/test mencegah kebocoran data? | **Ya** | **Subbab 2.2** dan **Diagram Alir 1** mendokumentasikan protokol *chronological split* (70%/15%/15%) berurutan waktu setelah eliminasi `PatientId` & `AppointmentID`. `StandardScaler`, `OneHotEncoder`, *threshold*, dan kalibrator hanya di-*fit* pada Train/Val. |
| 11 | Apakah eksperimen dapat diulang dari instruksi GitHub tanpa menebak parameter? | **Ya** | `README.md`, `requirements.txt`, `environment-freeze.txt`, `data/README.md`, skrip `src/run_baseline.py` & `src/run_experiments.py`, serta 3 notebook tereksekusi (`notebooks/`) mencantumkan perintah lengkap, parameter (`n_estimators=200`, `max_depth=12`, `min_samples_leaf=5`), dan `SEED=42`. |
| 12 | Apakah Discussion membahas hasil yang tidak sesuai harapan dan limitations? | **Ya** | **Subbab 4.1** menjelaskan kegagalan total ambang 0,5 (`flagged rate` 0,0% pada RF) serta bergesernya *Precision@10%* *Isotonic* (0,3802 -> 0,3730) akibat nilai kembar. **Subbab 4.4** memaparkan 3 keterbatasan penelitian (rentang 6 pekan, ketiadaan riwayat pasien, asumsi durasi seragam). |
| 13 | Apakah klaim serta kutipan mempunyai referensi yang dapat diverifikasi? | **Ya** | Seluruh 9 rujukan di **Daftar Pustaka** memakai format IEEE lengkap dengan DOI/arXiv yang dapat diakses. Seluruh angka performa pada **Tabel 1** cocok langsung dengan keluaran `results/metrics.csv`. |

---

## 2. Ulasan Reviewer 1 (Spesialis Machine Learning & Kalibrasi Probabilitas)
**Rekomendasi Keputusan:** *Accept with Minor Revisions*

### Komentar Umum:
Naskah menyajikan alur eksperimen *Machine Learning* yang disiplin dalam mencegah kebocoran data melalui *chronological split* (70%/15%/15%) serta isolasi penuh *preprocessor* dan kalibrator. Temuan bahwa *Platt Scaling* bersifat monotonik ketat sehingga metrik ranking kuota tetap invarian merupakan wawasan penting bagi implementasi praktis di sistem informasi kesehatan.

### Catatan Kritis:
1. **[Mayor — R1-M1] Strategi Binning Kurva Kalibrasi vs Perhitungan ECE:** Penggunaan *uniform binning* pada diagram reliabilitas menyebabkan titik ekor probabilitas tinggi (> 0,6) anjlok akibat kelangkaan sampel (*sample sparsity*). Penulis wajib memastikan plot kurva kalibrasi memakai *quantile binning* (`strategy='quantile'`) serta menjelaskan secara jujur metode binning yang dipakai untuk angka ECE vs grafik kalibrasi.
2. **[Mayor — R1-M2] Penanganan Nilai Kembar (*Tie-Breaking*) pada Isotonic Regression:** Fungsi bertangga pada *Isotonic Regression* memicu banyak probabilitas identik di batas kuota 10%. Naskah belum menjelaskan aturan pemutus nilai kembar (*tie-breaking*) sehingga ketertelusuran peringkat kurang terjamin.
3. **[Minor — R1-m1] Pencantuman Rumus Matematis ECE:** Cantumkan rumus matematis *Expected Calibration Error* (ECE) di Subbab 2.5 agar definisi notasi $N_b$, $\text{acc}(b)$, dan $\text{conf}(b)$ jelas.
4. **[Minor — R1-m2] Konsistensi Notasi Kuota ($k$) dan Reproducibility Notebook:** Jelaskan nilai pasti $k = 1.657$ (10% dari $N = 16.579$) pada definisi metrik maupun pembahasan, dan pastikan ketiga notebook Jupyter pada repositori sudah dieksekusi lengkap beserta outputnya.

### Rekomendasi yang Dapat Ditindaklanjuti (**R1-R1**):
Perbarui **Subbab 2.5** untuk mencantumkan rumus ECE (Persamaan 2), membedakan secara jelas perhitungan *uniform binning* (`src/evaluation.py`) dengan visualisasi *quantile binning* (`Gambar 2`), serta mendokumentasikan mekanisme *deterministic tie-breaking* (`seed=42`, *jitter* $10^{-9}$). Jalankan pula seluruh `.ipynb` dan simpan output eksekusinya ke repositori GitHub sebelum rilis final.

---

## 3. Ulasan Reviewer 2 (Spesialis Informatika Medis & Manajemen Pelayanan Kesehatan)
**Rekomendasi Keputusan:** *Accept with Minor Revisions*

### Komentar Umum:
Integrasi model prediktif dengan kendala kuota intervensi staf klinik (10% janji temu teratas) menjadikan penelitian ini jauh lebih aplikatif dibandingkan studi terdahulu yang hanya mengejar ROC-AUC atau optimasi F1 tanpa batas kapasitas.

### Catatan Kritis:
1. **[Mayor — R2-M1] Kontekstualisasi Batas Maksimal (*Theoretical Ceiling*) Recall@10%:** Nilai *Recall@10%* sebesar 21,46% dapat dianggap rendah oleh pengelola rumah sakit apabila tidak dibandingkan terhadap batas atas teoretis matematis yang dapat dicapai oleh kuota 10% ($1.657 / 2.936 \approx 56,44\%$).
2. **[Mayor — R2-M2] Audit Etika Variabel Sosio-Ekonomi (`Scholarship`) dan Non-Kausalitas `SMS_received`:** Penulis harus menegaskan bahwa variabel `SMS_received` dari data observasional tidak boleh diinterpretasikan secara kausal sebagai efek pengingat, serta memastikan variabel bantuan sosial (`Scholarship`) diaudit agar tidak memicu diskriminasi akses layanan kesehatan.
3. **[Minor — R2-m1] Transparansi Keterbatasan Rentang Waktu Dataset:** Dataset hanya mencakup periode sekitar 6 pekan (April–Juni 2016); batasan *seasonal drift* harus dinyatakan jelas pada bagian keterbatasan.
4. **[Minor — R2-m2] Asumsi Durasi Intervensi dan Urgensi Poli:** Model prioritisasi kuota 10% mengasumsikan seluruh janji temu berbiaya/berdurasi sama. Perlu penegasan keterbatasan terkait variasi spesialisasi poli dan rekomendasi pengembangannya.

### Rekomendasi yang Dapat Ditindaklanjuti (**R2-R1**):
Tambahkan perhitungan *theoretical ceiling* Recall@10% sebagai **Persamaan (3)** di **Subbab 4.1**, buat **Subbab 4.3** khusus untuk Audit Keadilan Algoritmik dan Non-Kausalitas, serta uraikan keterbatasan rentang waktu 6 pekan dan asumsi durasi seragam pada **Subbab 4.4** beserta tindak lanjutnya pada **Subbab 5.2 (Saran Pengembangan)**.
