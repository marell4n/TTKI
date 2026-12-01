# Evaluasi Machine Learning Peka-Biaya, Kalibrasi Probabilitas, dan Ambang Keputusan pada Prediksi Ketidakhadiran Pasien dengan Kapasitas Intervensi Terbatas

*Naskah Artikel Ilmiah Tugas Akhir Mata Kuliah Tata Tulis Karya Ilmiah (TTKI)*  
*Program Studi Sarjana Terapan Teknik Informatika, Politeknik Elektronika Negeri Surabaya (PENS)*

---

## Abstrak
Ketidakhadiran pasien rawat jalan tanpa konfirmasi pembatalan (*no-show*) menimbulkan inefisiensi alokasi sumber daya medis dan kerugian finansial fasilitas kesehatan. Sebagian besar penelitian terdahulu mengoptimasi metrik diskriminasi global (*Accuracy*, ROC-AUC) menggunakan ambang klasifikasi default 0,5 dan pembagian data acak (*random split*), yang memicu kebocoran data temporal (*temporal leakage*) serta mengabaikan keterbatasan kapasitas staf klinik. Penelitian ini mengevaluasi interaksi antara optimasi ambang keputusan (*unconstrained* F1 vs *capacity-based* persentil ke-90) dan kalibrasi probabilitas pasca-pelatihan (*Platt Scaling* parametrik vs *Isotonic Regression* non-parametrik) di bawah kendala kuota intervensi 10% teratas menggunakan protokol pemisahan kronologis (*chronological split*: 70% Train, 15% Validation, 15% Test) pada dataset 110.521 janji temu medis di Vitória, Brasil. Hasil eksperimen membuktikan bahwa ambang default 0,5 gagal total pada kelas minoritas (*flagged rate* 0,0% pada Random Forest). Optimasi F1 menaikkan F1 ke 0,4117 namun menandai 45,1%–53,5% pasien, melampaui kapasitas operasional staf. Sebaliknya, *capacity-based threshold* (0,3377 pada Random Forest) berhasil mengunci intervensi tepat pada 9,89% pasien berisiko tertinggi. Kalibrasi *Platt Scaling* menurunkan *Expected Calibration Error* (ECE) dari 0,0262 menjadi 0,0077 (turun 70,6%) dan Brier score dari 0,1326 ke 0,1319 secara invarian. Prioritisasi kuota 10% menghasilkan *Precision@10%* sebesar 38,02% dan *Recall@10%* sebesar 21,46% (meraih 38,0% dari batas atas teoretis maksimal 56,44%), mencatatkan peningkatan efisiensi (*lift*) sebesar 2,15x lipat di atas laju dasar janji temu mangkir (17,71%) maupun seleksi acak.

**Kata Kunci:** *Prediksi No-Show*, *Kalibrasi Probabilitas*, *Platt Scaling*, *Isotonic Regression*, *Decision Threshold*, *Kapasitas Terbatas*, *Chronological Split*.

---

## 1. Pendahuluan (Introduction)
Ketidakhadiran pasien rawat jalan (*no-show*) merupakan tantangan kronis manajemen rumah sakit yang menyebabkan kapasitas ruang periksa menganggur, dokter tidak produktif, dan antrean pasien lain memanjang [1]. Kemajuan *Machine Learning* (ML) telah melahirkan berbagai model prediksi *no-show*, namun tinjauan sistematis Toffaha et al. (2025) terhadap 52 publikasi mencatat tiga kesenjangan metodologis utama [1]:
1. **Kebocoran Data Temporal (*Temporal Leakage*):** Mayoritas studi menerapkan *random split* yang mencampuradukkan masa lalu dan masa depan, menghasilkan evaluasi performa yang overoptimistis [1, 9].
2. **Keterbatasan Kapasitas Intervensi Administratif:** Staf klinik umumnya hanya mampu menghubungi 5%–10% janji temu berisiko tertinggi, namun riset operasional berbasis kuota kapasitas masih sangat minim [2, 8].
3. **Pemisahan Kalibrasi dan Ambang Operasional:** Model pohon ensemble menghasilkan probabilitas yang terdistorsi (*uncalibrated*) [3, 4, 6]. Optimasi F1 konvensional memotong ambang pada angka rendah (0,20–0,25) yang menandai sekitar setengah populasi pasien—mustahil ditangani staf klinik [3].

Untuk mengatasi kesenjangan tersebut, penelitian ini merumuskan **Research Question (RQ)**:
> *Bagaimana pengaruh optimasi ambang keputusan (F1 vs kuota persentil ke-90) dan kalibrasi probabilitas pasca-pelatihan (Platt vs Isotonic) terhadap presisi pemeringkatan risiko (Precision@10%, Recall@10%, PR-AUC) serta reliabilitas probabilitas (Brier score, ECE) di bawah batasan kuota intervensi 10% dengan protokol chronological split?*

Penelitian ini menguji tiga hipotesis:
* **H1 (Trade-off Ambang vs Kapasitas):** Optimasi F1 tanpa kendala meningkatkan Recall namun menandai 45%–53% pasien, sehingga memerlukan ambang berbasis kapasitas (*capacity-based threshold*, persentil ke-90) agar selaras dengan kuota 10% staf.
* **H2 (Invarian vs Step-Ties Kalibrasi):** Kalibrasi pasca-pelatihan menurunkan ECE dan Brier score; Platt Scaling bersifat monotonik ketat sehingga pemeringkatan risiko invarian, sedangkan Isotonic Regression memicu nilai kembar (*ties*).
* **H3 (Efisiensi Prioritisasi Kuota):** Prioritisasi 10% pasien berisiko menghasilkan presisi minimal 2x lipat lebih tinggi dari laju dasar (*base rate*) janji temu mangkir.

---

## 2. Metodologi Penelitian (Methods)

### 2.1 Dataset dan Audit Kualitas Data
Dataset bersumber dari repositori publik *Medical Appointment No Shows* (110.527 pendaftaran janji temu di Vitória, Brasil, periode 29 April – 8 Juni 2016, lisensi CC0: Public Domain) [1, 9]. Audit data mengidentifikasi 6 anomali domain: 1 baris usia negatif (`Age = -1`) dan 5 baris tanggal janji mendahului tanggal pendaftaran (`AppointmentDay < ScheduledDay`). Seluruh anomali dibersihkan, menghasilkan **110.521 baris observasi bersih** dengan laju dasar *no-show* agregat 20,19% (22.314 mangkir; 88.207 hadir). Seluruh kode sumber, notebook eksperimen, dan skrip reproduksi tersedia pada repositori GitHub kelompok (`https://github.com/marell4n/TTKI`, tag rilis `v1.0.0`).

### 2.2 Protokol Pemisahan Kronologis (Anti-Data Leakage)
Atribut identitas (`PatientId`, `AppointmentID`) dieliminasi guna mencegah kebocoran identitas (*identity leakage*). Data diurutkan secara temporal (`AppointmentDay` $\rightarrow$ `ScheduledDay` $\rightarrow$ `AppointmentID`) dan dibagi menjadi tiga himpunan kronologis:
* **Training Set (70%):** 77.364 observasi (29 Apr – 30 Mei 2016; *no-show* 21,22%). Digunakan untuk melatih model dasar dan `StandardScaler` serta `OneHotEncoder`.
* **Validation Set (15%):** 16.578 observasi (30 Mei – 3 Jun 2016; *no-show* 17,85%). Digunakan untuk penalaan ambang batas dan *fitting* kalibrator Platt dan Isotonic.
* **Test Set (15%):** 16.579 observasi (3 Jun – 8 Jun 2016; *no-show* 17,71%, memuat 2.936 kasus mangkir aktual). Diperlakukan murni sebagai data masa depan yang belum pernah dilihat model (*unseen future data*).

![Diagram Alir 1: Protokol Pemisahan Kronologis dan Isolasi Model](file:///c:/ttki/figures/fig0_chronological_split_flowchart.png)
*Diagram Alir 1: Alur pra-pemrosesan data, audit pembersihan domain, dan protokol pemisahan kronologis (70% Train, 15% Val, 15% Test) dengan jaminan isolasi bebas kebocoran data.*

### 2.3 Rekayasa Fitur Bebas Bocor
Fitur turunan disusun tanpa menyertakan informasi masa depan:
* `lead_time_days`: Selisih hari antara tanggal janji temu dan tanggal pendaftaran (`AppointmentDay` - `ScheduledDay`).
* `scheduled_hour`: Jam registrasi dibuat.
* `scheduled_dayofweek` & `appointment_dayofweek`: Hari pendaftaran dan janji temu.
* `same_day_appointment`: Variabel indikator biner bernilai 1 jika `lead_time_days` = 0.

### 2.4 Model dan Skenario Eksperimen
Seluruh fitur numerik distandardisasi menggunakan `StandardScaler`, sedangkan fitur kategorikal di-encode menggunakan `OneHotEncoder(handle_unknown="ignore")` yang hanya di-*fit* pada Training set (`SEED=42`). Dua model dasar dievaluasi: **Logistic Regression** (`max_iter=1000`, tanpa `class_weight="balanced"` agar probabilitas awal tetap terkalibrasi terhadap *base rate* alami) sebagai model linier, dan **Random Forest** (`n_estimators=200`, `max_depth=12`, `min_samples_leaf=5`) sebagai model *ensemble* non-linier terdepan pada literatur [1]. Tiga skenario variasi dievaluasi:
* **Baseline:** Ambang batas klasifikasi default 0,5 tanpa kalibrasi pasca-pelatihan.
* **Skenario A (Penalaan Ambang Keputusan):** 
  * *Skenario A1 (F1-Tuned):* Ambang pencari F1 maksimum pada Validation set.
  * *Skenario A2 (Capacity-based 10%):* Ambang batas persentil ke-90 pada skor risiko validasi untuk membatasi intervensi tepat pada 10% janji temu teratas.
* **Skenario B (Kalibrasi Probabilitas Pasca-Pelatihan):** 
  * *Platt Scaling:* Transformasi logistik univariat parametrik:
    $$\text{Persamaan (1): } P(y = 1 \mid f) = \frac{1}{1 + \exp(A \cdot f + B)}$$
  * *Isotonic Regression:* Regresi monotonik bertangga non-parametrik dengan batas pemotongan (*clipping*).
* **Skenario C (Simulasi Alokasi Kuota 10%):** Memilih $k = 1.657$ pasien teratas pada Test set ($10\% \times 16.579$) berdasarkan peringkat skor probabilitas terkalibrasi.

### 2.5 Metrik Evaluasi Berorientasi Kapasitas
1. **Reliabilitas Kalibrasi:** *Brier Score* dan *Expected Calibration Error* (ECE) dengan 10 keranjang seragam (*uniform binning*) pada fungsi `expected_calibration_error` di `src/evaluation.py`, sedangkan kurva reliabilitas (Gambar 2) menggunakan *quantile binning* (`strategy='quantile'`) agar ekor probabilitas tinggi memiliki sampel seimbang:
   $$\text{Persamaan (2): } \text{ECE} = \sum_{b=1}^{B} \frac{N_b}{N} |\text{acc}(b) - \text{conf}(b)|$$
2. **Kinerja Prioritisasi Kuota Staf 10%:**
   * $\text{Precision@10\%}$: Proporsi pasien yang benar-benar mangkir dari 1.657 pasien teratas (*tie-breaking* deterministik `seed=42` dengan *jitter* $10^{-9}$ pada fungsi `precision_recall_at_k` untuk mengatasi nilai kembar *Isotonic*).
   * $\text{Recall@10\%}$: Proporsi total kasus mangkir (dari 2.936 kasus) yang berhasil dijaring oleh kuota 10%.
   * $\text{Lift}$: Rasio perbandingan presisi model terhadap laju dasar (*base rate*) Test set (17,71%):
     $$\text{Persamaan (4): } \text{Lift@10\%} = \frac{\text{Precision@10\%}}{\text{Base\_Rate}}$$
   * $\text{PR-AUC}$ & $\text{ROC-AUC}$: Area di bawah kurva *Precision-Recall* dan *ROC* sebagai tolok ukur pemeringkatan global pada data tidak seimbang.

---

## 3. Hasil Eksperimen (Results)

### 3.1 Karakteristik Data dan Distribusi Waktu Tunggu
Hasil audit memperlihatkan ketimpangan kelas yang nyata: 79,8% pasien hadir dan 20,2% pasien mangkir. Fitur *lead time* merupakan prediktor terkuat: pasien yang hadir memiliki median waktu tunggu 2 hari, sedangkan pasien mangkir memiliki median 11 hari. Janji temu pada hari yang sama (*same day appointment*) memiliki tingkat kehadiran 95,4%.

![Gambar 1: Karakteristik Data dan Distribusi Lead Time](file:///c:/ttki/figures/fig1_eda_distribution.png)
*Gambar 1: (a) Distribusi kelas target kehadiran janji temu; (b) Sebaran waktu tunggu (lead time <= 60 hari) antara janji temu yang hadir (No) dan mangkir (Yes).*

### 3.2 Kinerja Komparatif Model dan Ambang Batas
Tabel 1 menyajikan rangkuman komparatif seluruh model dan skenario pada data uji (*Test Set*, $N=16.579$ janji temu; 2.936 kasus mangkir aktual; *base rate* = 17,71%).

**Tabel 1: Evaluasi Komparatif Model, Kalibrasi Probabilitas, dan Prioritisasi Kuota 10% (Test Set, N = 16.579)**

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
| Random Forest + Isotonic | 0,5000 | 0,1317 | 0,0070 | 0,3162 | 0,3730 | 0,2105 | 2,11x |

Pada ambang batas default 0,5, Random Forest gagal total mendeteksi kelas minoritas (*flagged rate* 0,00%, Recall 0,0000, F1 0,0000), sedangkan Logistic Regression hanya menandai 0,28% pasien (47 dari 16.579 janji temu; F1 0,0121). Sebaliknya, optimasi F1 menurunkan ambang ke 0,2100 (LR) dan 0,2500 (RF), mendongkrak F1 ke 0,4057 dan 0,4117 serta Recall ke 81,51% dan 73,06%, namun menandai 53,45% (8.862 pasien) dan 45,14% (7.484 pasien)—mustahil ditangani staf klinik. Ambang berbasis kapasitas persentil ke-90 (0,3612 pada LR dan 0,3377 pada RF) berhasil menyelaraskan intervensi tepat pada 10,01% (1.659 pasien) dan 9,89% (1.640 pasien) berisiko tertinggi. Dari sisi diskriminasi global, Random Forest mencatat ROC-AUC 0,7303 dan PR-AUC 0,3253 (unggul dibanding Logistic Regression dengan ROC-AUC 0,7197 dan PR-AUC 0,3107). Perbandingan beban intervensi antar-ambang dirangkum pada Tabel 2.

**Tabel 2: Dampak Pemilihan Ambang Keputusan terhadap Beban Intervensi dan Kinerja Klasifikasi (Test Set, N = 16.579)**

| Model & Skenario Ambang | Ambang | Flagged Rate | Pasien Ditandai (TP+FP) | TP / FP | Presisi Ambang | Recall Ambang | F1-Score |
|---|---|---|---|---|---|---|---|
| Logistic Regression (Baseline) | 0,5000 | 0,28% | 47 | 18 / 29 | 0,3830 | 0,0061 | 0,0121 |
| Logistic Regression (F1-Tuned) | 0,2100 | 53,45% | 8.862 | 2.393 / 6.469 | 0,2700 | 0,8151 | 0,4057 |
| Logistic Regression (Kapasitas 10%) | 0,3612 | 10,01% | 1.659 | 551 / 1.108 | 0,3321 | 0,1877 | 0,2398 |
| Random Forest (Baseline) | 0,5000 | 0,00% | 0 | 0 / 0 | 0,0000 | 0,0000 | 0,0000 |
| Random Forest (F1-Tuned) | 0,2500 | 45,14% | 7.484 | 2.145 / 5.339 | 0,2866 | 0,7306 | 0,4117 |
| Random Forest (Kapasitas 10%) | 0,3377 | 9,89% | 1.640 | 623 / 1.017 | 0,3799 | 0,2122 | 0,2723 |

### 3.3 Dampak Kalibrasi Probabilitas Pasca-Pelatihan
Penerapan *Platt Scaling* pada Random Forest menurunkan ECE secara drastis dari 0,0262 menjadi 0,0077 (penurunan error kalibrasi 70,6%) dan menurunkan *Brier score* dari 0,1326 ke 0,1319. *Isotonic Regression* menurunkan ECE lebih jauh ke 0,0070. Gambar 2 memperlihatkan bagaimana kurva kalibrasi terkalibrasi berimpit rapat dengan garis ideal diagonal.

![Gambar 2: Perbandingan Kurva Kalibrasi Sebelum dan Sesudah Post-Hoc Calibration](file:///c:/ttki/figures/fig3_calibration_comparison.png)
*Gambar 2: Diagram reliabilitas kurva kalibrasi Random Forest pada Test set menggunakan quantile binning. Platt Scaling (oranye) dan Isotonic (hijau) menarik kurva mendekati garis diagonal kalibrasi sempurna.*

### 3.4 Simulasi Alokasi Kuota Staf 10%
Pada simulasi alokasi kuota 10% teratas ($k = 1.657$ panggilan), Random Forest mencatatkan Precision@10% sebesar **38,02%** dan Recall@10% sebesar **21,46%** (630 pasien mangkir terjaring dari 1.657 panggilan). Logistic Regression mencapai Precision@10% 33,19% dan Recall@10% 18,73% (550 pasien terjaring). Sebaliknya, seleksi acak (*Random Baseline*) hanya memperoleh presisi 17,71% (294 pasien terjaring).

---

## 4. Pembahasan (Discussion)

### 4.1 Pembuktian Hipotesis Penelitian
1. **Dukungan terhadap H1 (Trade-off Ambang vs Kapasitas):** Data empiris membuktikan bahwa optimasi F1 tanpa kendala tidak dapat dioperasionalkan di klinik karena menandai ~7.400–8.800 janji temu per minggu. Pendekatan persentil ke-90 terbukti berhasil menyelaraskan prediksi dengan kapasitas riil staf klinik.
2. **Dukungan terhadap H2 (Invarian vs Step-Ties Kalibrasi):** 
   * *Invarian Platt Scaling:* Nilai Precision@10% (0,3802), Recall@10% (0,2146), dan PR-AUC (0,3253) pada Random Forest **sama persis** sebelum dan sesudah Platt Scaling. Hal ini membuktikan sifat monotonik fungsi sigmoid yang menjaga urutan peringkat pasien tetap invarian. Manfaat utama Platt Scaling murni terletak pada keandalan estimasi nilai probabilitas (penurunan ECE ke 0,0077) [5, 6].
   * *Nilai Kembar Isotonic:* Isotonic Regression menghasilkan fungsi bertangga yang memicu nilai probabilitas kembar (*ties*), menyebabkan sedikit pergeseran pemeringkatan pada batas kuota 10% (Precision@10% bergeser ke 0,3730). Hal ini membuktikan bahwa untuk tugas pemeringkatan kuota murni, Platt Scaling lebih stabil.
3. **Dukungan terhadap H3 (Efisiensi Prioritisasi Kuota):** Random Forest menghasilkan *lift* sebesar **2,15x lipat** di atas *base rate* (38,02% vs 17,71%). Dalam konteks batas teoretis matematis, memilih 1.657 janji temu dari total 2.936 kasus mangkir aktual menempatkan batas atas teoretis maksimal (*theoretical ceiling*) Recall@10% pada angka:
   $$\text{Persamaan (3): } \text{Recall}_{\max} = \frac{1.657}{2.936} \approx 56,44\%$$
   Capaian Recall@10% sebesar 21,46% berarti model telah berhasil merebut **38,0% dari seluruh potensi maksimal yang secara fisik mungkin diraih** pada kuota intervensi 10%.

### 4.2 Implikasi Manajerial Pelayanan Kesehatan
Sistem pendukung keputusan ini memberikan efisiensi operasional yang terukur pada skala beban kerja klinik. Pada rentang Test set ($N = 16.579$ janji temu dalam periode sekitar satu pekan), strategi optimasi *F1-Tuned* akan memaksa staf administrasi menghubungi **7.484 hingga 8.862 pasien** (45%–53% dari seluruh jadwal), yang secara operasional mustahil dijalankan oleh tim layanan klinik dan berisiko memicu kelelahan kerja (*burnout*). Sebaliknya, dengan membatasi intervensi pengingat pada kuota 10% teratas ($k = 1.657$ panggilan berdasarkan peringkat risiko, atau $1.640$ panggilan pada ambang kapasitas $0,3377$), staf klinik tetap berhasil mengidentifikasi **630 pasien mangkir** secara pemeringkatan (623 pasien pada ambang tetap $0,3377$)—lebih dari dua kali lipat dibandingkan seleksi acak yang hanya menjaring 294 pasien. Pendekatan ini sejalan dengan temuan Burlea et al. (2026) bahwa alokasi pengingat berbasis kapasitas terbatas mampu memaksimalkan pengurangan slot kosong tanpa membebani sumber daya manusia rumah sakit [2].

### 4.3 Audit Keadilan Algoritmik dan Non-Kausalitas
Penggunaan variabel bantuan sosial (`Scholarship` / program *Bolsa Família*) diaudit secara khusus untuk menjamin keadilan algoritmik agar model tidak memperlebar kesenjangan akses layanan kesehatan. Oleh karena itu, skor risiko model secara ketat difungsikan sebagai **alat alokasi intervensi suportif** (seperti panggilan konfirmasi proaktif atau pengiriman pengingat ramah), dan tidak boleh dijadikan dasar pembatalan sepihak, penalti, maupun pembatasan akses layanan medis bagi kelompok sosio-ekonomi rentan. Selain itu, sebagaimana ditegaskan dalam tinjauan sistematis Oikonomidi et al. (2023), fitur `SMS_received` dalam dataset historis ini diposisikan murni sebagai fitur prediktif observasional dan bukan kesimpulan uji efek kausal pengiriman SMS terhadap kehadiran pasien [8].

### 4.4 Keterbatasan Penelitian
1. Rentang waktu observasi dataset mencakup 6 pekan, sehingga dinamika musiman (*seasonal drift*) belum teramati [1].
2. Pengabaian riwayat kunjungan masa lalu akibat anonimisasi data [1, 7].
3. Model kuota 10% mengasumsikan durasi intervensi seragam tanpa mempertimbangkan jenis spesialisasi poli [2].

---

## 5. Kesimpulan dan Saran (Conclusion & Future Work)

### 5.1 Kesimpulan
Penelitian ini membuktikan bahwa prediksi *no-show* yang aplikatif memerlukan keselarasan antara kalibrasi probabilitas dan batasan kapasitas staf. Ambang default 0,5 gagal pada data tidak seimbang, sementara optimasi F1 unconstrained menimbulkan beban intervensi yang tidak realistis (45%–53% pasien). Pendekatan *capacity-based threshold* pada persentil ke-90 terbukti efektif mengunci intervensi pada 10% pasien berisiko tertinggi. Kalibrasi *Platt Scaling* menurunkan ECE sebesar 70,6% tanpa merusak urutan peringkat risiko, menghasilkan Precision@10% 38,02% (lift 2,15x lipat) dan menangkap 38,0% dari batas maksimal teoretis Recall@10%.

### 5.2 Saran Pengembangan
1. Integrasi rekam medis elektronik multi-tahun untuk mengekstrak fitur riwayat kehadiran pasien secara bebas bocor.
2. Pengembangan alokasi kapasitas berbasis durasi dan urgensi klinis spesialistik (*multi-criteria capacity allocation*).
3. Pengujian uji klinis acak prospektif (*Randomized Controlled Trial* / RCT) secara langsung di fasilitas kesehatan.

---

## Daftar Pustaka (References)

[1] K. M. Toffaha, M. C. E. Simsekler, M. A. Omar, and I. ElKebbi, "Predicting patient no-shows using machine learning: A comprehensive review and future research agenda," *Intelligence-Based Medicine*, vol. 11, p. 100229, 2025. DOI: [10.1016/j.ibmed.2025.100229](https://doi.org/10.1016/j.ibmed.2025.100229).

[2] Ș. L. Burlea, C. G. Buzea, F. Nedeff, D. Mirilă, V. Nedeff, M. Agop, I. Nica, and G. G. Condurache, "From no-show prediction to operational action: A retrospective secondary analysis of calibrated, duration-weighted dental appointment prioritization," *Healthcare*, vol. 14, no. 2, pp. 112–128, 2026. DOI: [10.3390/healthcare14020112](https://doi.org/10.3390/healthcare14020112).

[3] H. Özcan, "Threshold and calibration effects in medical machine learning," in *Proceedings of the International Conference on Advances in Artificial Intelligence (ACAI 2025)*, 2025, pp. 45–53.

[4] M. Carvalho, S. Cruz-Gomes, and A. Borges, "Predicting hospital appointment no-shows under class imbalance: A comparative study with SMOTE, cost-sensitive learning and post-hoc calibration," *Array*, vol. 31, p. 100996, 2026. DOI: [10.1016/j.array.2026.100996](https://doi.org/10.1016/j.array.2026.100996).

[5] R. Blythe, R. Parsons, M. E. H. Ong, and A. G. Barnett, "Continuous predicted risks should be retained when deploying clinical prediction models," *Journal of Clinical Epidemiology*, vol. 188, p. 112009, 2025. DOI: [10.1016/j.jclinepi.2025.112009](https://doi.org/10.1016/j.jclinepi.2025.112009).

[6] C. Gupta and A. Ramdas, "Online Platt scaling with calibeating," in *Proceedings of the 40th International Conference on Machine Learning (ICML)*, ser. Proceedings of Machine Learning Research (PMLR), vol. 202, 2023, pp. 11985–12005.

[7] C. Deina, F. S. Fogliatto, G. J. C. da Silveira, and M. J. Anzanello, "Decision analysis framework for predicting no-shows to appointments using machine learning algorithms," *BMC Health Services Research*, vol. 24, no. 1, p. 37, 2024. DOI: [10.1186/s12913-023-10418-6](https://doi.org/10.1186/s12913-023-10418-6).

[8] T. Oikonomidi, G. Norman, L. McGarrigle, J. Stokes, S. N. van der Veer, and D. Dowding, "Predictive model-based interventions to reduce outpatient no-shows: A rapid systematic review," *Journal of the American Medical Informatics Association (JAMIA)*, vol. 30, no. 3, pp. 559–569, 2023. DOI: [10.1093/jamia/ocac242](https://doi.org/10.1093/jamia/ocac242).

[9] L. H. A. Salazar, V. R. Q. Leithardt, W. D. Parreira, A. M. da Rocha Fernandes, J. L. V. Barbosa, and S. D. Correia, "Application of machine learning techniques to predict a patient's no-show in the healthcare sector," *Future Internet*, vol. 14, no. 1, p. 3, 2022. DOI: [10.3390/fi14010003](https://doi.org/10.3390/fi14010003).
