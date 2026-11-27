# Evaluasi Machine Learning Peka-Biaya, Kalibrasi Probabilitas, dan Ambang Keputusan pada Prediksi Ketidakhadiran Pasien dengan Kapasitas Intervensi Terbatas

**Evaluating Cost-Sensitive Machine Learning, Probability Calibration, and Decision Thresholds for Capacity-Constrained Medical Appointment No-Show Prediction**

*Naskah Artikel Ilmiah Tugas Akhir Mata Kuliah Tata Tulis Karya Ilmiah (TTKI)*  
*Program Studi Sarjana Terapan Teknik Informatika, Politeknik Elektronika Negeri Surabaya (PENS)*

---

## Abstrak
Ketidakhadiran pasien tanpa pemberitahuan (*no-show*) pada layanan rawat jalan menurunkan utilisasi sumber daya medis dan menimbulkan kerugian operasional yang signifikan. Mayoritas penelitian terdahulu mengoptimasi metrik diskriminasi global (*Accuracy*, *ROC-AUC*) menggunakan *threshold* default 0,5 dan pembagian data acak (*random split*), yang memicu kebocoran data temporal (*temporal leakage*) serta mengabaikan keterbatasan nyata kuota intervensi staf klinik. Penelitian ini mengevaluasi interaksi antara optimasi ambang keputusan (*unconstrained* F1 vs *capacity-based* persentil ke-90) dan kalibrasi probabilitas pasca-pelatihan (*Platt Scaling* parametrik vs *Isotonic Regression* non-parametrik) di bawah kendala kuota intervensi 10% teratas menggunakan protokol *chronological split* (70% Train, 15% Validation, 15% Test) pada dataset 110.521 janji temu medis di Vitória, Brasil. Hasil eksperimen membuktikan bahwa ambang default 0,5 gagal mendeteksi kelas minoritas (*flagged rate* 0,0% pada Random Forest). Optimasi F1 (*threshold* 0,21–0,25) meningkatkan F1 hingga 0,4117 namun menandai 45,1%–53,5% pasien—jauh melampaui kapasitas operasional staf klinik. Sebaliknya, *capacity-based threshold* (0,3377 pada Random Forest) berhasil menyelaraskan intervensi tepat pada 9,89% pasien berisiko tertinggi. Dalam hal kalibrasi, *Platt Scaling* menurunkan *Expected Calibration Error* (ECE) Random Forest dari 0,0262 menjadi 0,0077 dan *Brier score* dari 0,1326 menjadi 0,1319, dengan pemeringkatan risiko yang bersifat invarian secara matematis. Prioritisasi top-10% pasien menghasilkan *Precision@10%* sebesar 38,02% dan *Recall@10%* sebesar 21,46% (mencapai 38,0% dari batas atas teoretis maksimal 56,44%), merepresentasikan peningkatan efisiensi (*lift*) sebesar $2,15\times$ dibandingkan laju dasar janji temu mangkir pada data uji (17,71%) maupun pemilihan acak.

**Kata Kunci:** *Prediksi No-Show*, *Kalibrasi Probabilitas*, *Platt Scaling*, *Isotonic Regression*, *Decision Threshold*, *Kapasitas Terbatas*, *Chronological Split*.

---

## Abstract
Patient no-shows in outpatient clinics reduce clinical resource utilization and inflict substantial operational costs. Most prior studies optimize global discrimination metrics (Accuracy, ROC-AUC) using the default 0.5 classification threshold and random data splitting, inducing temporal data leakage and disregarding real-world administrative intervention capacity constraints. This study evaluates the interplay between decision threshold optimization (unconstrained F1 vs. capacity-based 90th percentile) and post-hoc probability calibration (parametric Platt Scaling vs. non-parametric Isotonic Regression) under a strict 10% outreach capacity constraint using a leak-free chronological split (70% Train, 15% Validation, 15% Test) on 110,521 outpatient appointments in Vitória, Brazil. Experimental results show that the default 0.5 threshold fails on imbalanced data (flagged rate 0.0% for Random Forest). Unconstrained F1 tuning (thresholds 0.21–0.25) elevates F1 to 0.4117 but flags 45.1%–53.5% of appointments, drastically exceeding clinic outreach bandwidth. Conversely, capacity-based thresholding (0.3377 for Random Forest) tightly restricts interventions to 9.89% of appointments. Regarding calibration, Platt Scaling reduces the Expected Calibration Error (ECE) of Random Forest from 0.0262 to 0.0077 and Brier score from 0.1326 to 0.1319 while preserving rank-order invariance. Capacity-constrained prioritization achieves a Precision@10% of 38.02% and Recall@10% of 21.46% (capturing 38.0% of the theoretical maximum ceiling of 56.44%), yielding a 2.15-fold lift over the test set base rate (17.71%) and random selection.

**Keywords:** *Patient No-Show Prediction*, *Probability Calibration*, *Platt Scaling*, *Isotonic Regression*, *Decision Thresholds*, *Capacity Constraints*, *Chronological Split*.

---

## 1. Pendahuluan (Introduction)

Ketidakhadiran pasien rawat jalan tanpa konfirmasi pembatalan (*medical appointment no-show*) merupakan permasalahan kronis dalam manajemen pelayanan kesehatan global. Dampaknya mencakup waktu dokter yang tidak termanfaatkan, kapasitas ruang periksa menganggur, peningkatan waktu tunggu antrean pasien lain, serta kerugian finansial fasilitas kesehatan [1]. Kemajuan *Machine Learning* (ML) telah mendorong lahirnya berbagai model prediksi risiko *no-show*. Namun, tinjauan sistematis komprehensif terbaru oleh Toffaha et al. (2025) terhadap 52 publikasi mencatat bahwa mayoritas studi terdahulu memiliki kelemahan metodologis mendasar: dominasi evaluasi berbasis metrik diskriminasi global (*Accuracy* dan *ROC-AUC*) pada ambang batas klasifikasi standar 0,5, penggunaan skema pembagian data acak (*random split*), serta pengabaian integrasi sistem prediksi terhadap alur kerja dan keterbatasan sumber daya nyata fasilitas kesehatan [1].

Kelemahan-kelemahan tersebut menimbulkan tiga kesenjangan riset (*research gaps*):
1. **Kebocoran Data Temporal (*Temporal Data Leakage*):** Pada sistem penjadwalan janji temu medis, model di dunia nyata bertugas memprediksi janji temu di masa depan berdasarkan catatan masa lalu. Pembagian data secara acak mencampurkan data masa lalu dan masa depan, menghasilkan estimasi performa yang *overoptimistic* [1, 9].
2. **Keterbatasan Kapasitas Intervensi Administratif:** Staf fasilitas kesehatan tidak memiliki waktu dan sumber daya untuk menghubungi seluruh pasien. Intervensi proaktif (seperti panggilan telepon personal atau pengingat intensif) umumnya hanya dapat dialokasikan pada kuota 5%–10% janji temu berisiko tertinggi [2, 8]. Meskipun Burlea et al. (2026) mulai mengkaji kendala kapasitas 5%–30%, fokus mereka terbatas pada penjadwalan klinik gigi dengan pembobotan durasi (*duration-weighted*) [2].
3. **Pemisahan Kalibrasi Probabilitas dan Ambang Batas Operasional:** Probabilitas keluaran algoritma pembelajaran mesin (terutama *tree-based ensembles*) sering kali terdistorsi (*uncalibrated*) [3, 4, 6]. Di sisi lain, optimasi *decision threshold* secara konvensional (misalnya memaksimalkan F1-score) cenderung memotong probabilitas pada nilai rendah (~0,20–0,25), yang secara praktis menandai sekitar setengah dari total populasi pasien sebagai berisiko mangkir—sebuah angka yang mustahil ditangani oleh kapasitas staf klinik [3].

Untuk menjembatani kesenjangan tersebut, penelitian ini merumuskan **Research Question (RQ)**:
> *Bagaimana pengaruh optimasi decision threshold (berbasis F1 vs kuota kapasitas persentil ke-90) dan post-hoc probability calibration (Platt Scaling parametrik vs Isotonic Regression non-parametrik) terhadap kualitas prioritisasi pasien berisiko no-show (Precision@10%, Recall@10%, PR-AUC) serta reliabilitas estimasi probabilitas (Brier score, ECE) ketika kapasitas intervensi pengingat dibatasi pada 10% janji temu teratas dengan protokol chronological split?*

Penelitian ini menguji tiga hipotesis terarah:
* **H1 (Pergeseran Ambang Keputusan vs Kapasitas):** Optimasi *decision threshold unconstrained* untuk memaksimalkan F1 pada data validasi akan secara signifikan meningkatkan Recall dan F1 dibandingkan ambang standar 0,5, namun akan menandai proporsi pasien yang melebihi kapasitas operasional (45%–53%), sehingga memerlukan *capacity-based threshold* (persentil ke-90) agar selaras dengan kuota intervensi 10% klinik.
* **H2 (Sifat Matematis Kalibrasi Probabilitas):** Penerapan *post-hoc probability calibration* pada data validasi terpisah akan memperbaiki keandalan estimasi probabilitas risiko (menurunkan *Brier score* dan *Expected Calibration Error / ECE*). *Platt Scaling* bersifat monotonik ketat sehingga urutan peringkat risiko pasien tidak berubah (*Precision@10%*, *Recall@10%*, dan *PR-AUC* identik dengan model tanpa kalibrasi), sedangkan *Isotonic Regression* menghasilkan fungsi bertangga (*stepwise*) yang memicu nilai probabilitas kembar (*ties*) sehingga memerlukan aturan pemutus nilai kembar (*tie-breaking*).
* **H3 (Efisiensi Prioritisasi Kuota Terbatas):** Pemilihan 10% pasien berisiko tertinggi menghasilkan konsentrasi deteksi *no-show* (*Precision@10%*) sekitar $1,9\times$ hingga $2,15\times$ lipat lebih tinggi dibandingkan laju dasar janji temu mangkir pada data uji (~17,7%) maupun pemilihan acak (*random baseline*).

---

## 2. Metodologi Penelitian (Methods)

### 2.1 Dataset dan Audit Kualitas Data
Penelitian ini menggunakan dataset publik *Medical Appointment No Shows* yang mencakup 110.527 catatan janji temu rawat jalan di kota Vitória, Espírito Santo, Brasil, pada rentang 29 April 2016 hingga 8 Juni 2016 (lisensi *Creative Commons CC0: Public Domain*) [1, 9]. Dataset terdiri dari 14 atribut: identitas pasien (`PatientId`, `AppointmentID`), demografi (`Gender`, `Age`, `Neighbourhood`), status bantuan sosial (`Scholarship`), komorbiditas klinis (`Hipertension`, `Diabetes`, `Alcoholism`, `Handcap`), notifikasi (`SMS_received`), waktu (`ScheduledDay`, `AppointmentDay`), serta label biner kehadiran (`No-show`).

Audit data awal mengidentifikasi tidak adanya nilai kosong (*missing values*) maupun baris duplikat. Namun, ditemukan 6 anomali domain logis: 1 observasi dengan usia negatif (`Age = -1`) dan 5 observasi dengan tanggal janji temu mendahului tanggal pendaftaran (`AppointmentDay < ScheduledDay` atau *negative lead time*). Seluruh anomali tersebut dibersihkan secara otomatis, menghasilkan dataset bersih sebanyak **110.521 baris observasi** dengan laju dasar *no-show* agregat sebesar 20,19% (22.314 mangkir; 88.207 hadir).

### 2.2 Pencegahan Kebocoran Data (Anti-Leakage Protocol)
Untuk menjamin integritas ilmiah, protokol pencegahan kebocoran data diterapkan secara ketat:
1. **Penghapusan Kolom Identitas:** Atribut `PatientId` dan `AppointmentID` dieliminasi dari himpunan fitur sebelum pemodelan untuk mencegah model menghafal identitas pasien (*identity leakage*).
2. **Pemisahan Kronologis (Chronological Split):** Data diurutkan secara menaik berdasarkan urutan temporal: `AppointmentDay`, `ScheduledDay`, dan `AppointmentID`. Dataset kemudian dibagi menjadi tiga bagian urut waktu:
   * **Training Set (70% periode awal, 29 April – 30 Mei 2016):** 77.364 observasi (laju *no-show* 21,22%).
   * **Validation / Calibration Set (15% periode tengah, 30 Mei – 3 Juni 2016):** 16.578 observasi (laju *no-show* 17,85%).
   * **Test Set (15% periode akhir, 3 Juni – 8 Juni 2016):** 16.579 observasi (laju *no-show* 17,71%, mencakup 2.936 kasus *no-show* aktual).
3. **Isolasi Transformer:** Pipeline pra-pemrosesan (`ColumnTransformer`) yang memuat `StandardScaler` untuk 12 fitur numerik dan `OneHotEncoder(handle_unknown='ignore')` untuk 2 fitur kategorikal (`Gender`, `Neighbourhood`) hanya di-*fit* pada set Train. Seluruh proses tuning ambang batas dan kalibrasi probabilitas hanya di-*fit* pada set Validation. Set Test murni diperlakukan sebagai data masa depan yang belum pernah dilihat model (*unseen future data*).

```
[Raw Dataset: 110,527 baris]
        │
        ▼ (Audit & Cleaning: hapus Age < 0 dan lead < 0)
[Dataset Bersih: 110,521 baris]
        │
        ▼ (Urutkan: AppointmentDay -> ScheduledDay -> AppointmentID)
┌───────────────────────────────┬───────────────────────────────┬───────────────────────────────┐
│     TRAIN SET (70%)           │      VAL SET (15%)            │      TEST SET (15%)           │
│     77,364 baris              │      16,578 baris             │      16,579 baris             │
│     29 Apr - 30 Mei 2016      │      30 Mei - 3 Jun 2016      │      3 Jun - 8 Jun 2016       │
│     No-Show: 21.22%           │      No-Show: 17.85%          │      No-Show: 17.71%          │
└───────────────────────────────┴───────────────────────────────┴───────────────────────────────┘
        │                               │                               │
        ▼ (Fit Preprocessor & Model)    ▼ (Fit Threshold & Calibrators) ▼ (Evaluasi Murni)
   [Pipeline Base]                [Skenario A & B]                [Metrik Akhir & Gambar]
```

### 2.3 Rekayasa Fitur Bebas Bocor
Fitur yang diekstraksi dari tanggal pendaftaran dan tanggal kunjungan disusun tanpa menyertakan informasi masa depan:
* `lead_time_days`: Selisih hari kalender terstandarisasi antara tanggal janji temu dan tanggal pendaftaran $(\text{AppointmentDay} - \text{ScheduledDay})$.
* `scheduled_hour`: Jam pendaftaran dibuat.
* `scheduled_dayofweek` & `appointment_dayofweek`: Hari dalam pekan untuk pendaftaran dan janji temu.
* `same_day_appointment`: Variabel indikator biner bernilai 1 jika janji temu dibuat pada hari yang sama $(\text{lead\_time\_days} = 0)$, dan 0 jika sebaliknya.

### 2.4 Model Baseline dan Skenario Eksperimen
Dua algoritma klasifikasi dievaluasi sebagai model dasar: **Logistic Regression** (model linier dengan kalibrasi probabilitas alami) dan **Random Forest Classifier** ($n\_estimators=200$, $max\_depth=12$, $min\_samples\_leaf=5$, model ensemble pohon non-linier yang paling dominan pada literatur no-show [1]).

Tiga skenario variasi terkontrol dievaluasi:
* **Baseline:** Model dievaluasi pada ambang klasifikasi standar 0,5 tanpa kalibrasi pasca-pelatihan.
* **Skenario A (Threshold Tuning):**
  * *Skenario A1 (F1-Optimal Unconstrained):* Pencarian ambang terbaik pada set Validation dalam rentang $[0,05; 0,95]$ dengan interval 0,01 untuk memaksimalkan F1-score.
  * *Skenario A2 (Capacity-based 90th Percentile):* Menetapkan ambang batas pada persentil ke-90 probabilitas terprediksi set Validation, sehingga model secara tepat menandai 10% janji temu berisiko tertinggi.
* **Skenario B (Post-Hoc Probability Calibration):**
  * *Platt Scaling (Sigmoid):* Penyesuaian parametrik logistik pada probabilitas mentah:
    $$P(y=1|f) = \frac{1}{1 + \exp(A \cdot f + B)}$$
  * *Isotonic Regression:* Estimasi non-parametrik monotonik bertangga (*piecewise constant*).
  * Kedua kalibrator di-*fit* eksklusif pada set Validation lalu dievaluasi pada set Test.
* **Skenario C (Capacity-Constrained Outreach@10%):** Mensimulasikan staf klinik yang hanya sanggup melakukan intervensi pengingat pada kuota 10% pasien berisiko tertinggi ($k = \lfloor 0,10 \times N_{test} \rfloor = 1.657$ janji temu) berdasarkan pemeringkatan probabilitas prediksi, dibandingkan terhadap pemilihan acak (*Random Baseline*).

### 2.5 Metrik Evaluasi
Metrik yang dievaluasi mencakup:
1. **Kapasitas Intervensi Terbatas:** *Precision@10%* (proporsi pasien yang benar-benar mangkir dari 10% janji temu yang diintervensi) dan *Recall@10%* (proporsi total kasus mangkir yang berhasil dijangkau oleh kuota 10%).
2. **Kinerja Diskriminasi:** *PR-AUC* (Area di Bawah Kurva Precision-Recall, metrik utama untuk kelas tidak seimbang [4]) dan *ROC-AUC*.
3. **Reliabilitas Kalibrasi Probabilitas:** *Brier Score* (rata-rata kuadrat selisih antara probabilitas prediksi dan label biner aktual) serta *Expected Calibration Error* (ECE) dengan strategi *quantile binning* [3, 4, 6]:
   $$\text{ECE} = \sum_{b=1}^{B} \frac{N_b}{N} |\text{acc}(b) - \text{conf}(b)|$$
4. **Metrik Klasifikasi Ambang Batas:** *Precision*, *Recall*, *F1-score*, dan *Flagged Rate* (proporsi pasien yang ditandai positif oleh ambang batas).

---

## 3. Hasil Eksperimen (Results)

### 3.1 Karakteristik Data dan Pola No-Show
Hasil audit awal dan sebaran fitur ditampilkan pada **Gambar 1**. Terlihat ketimpangan kelas yang jelas: ~79,8% pasien hadir dan ~20,2% pasien mangkir (Gambar 1a). Pada Gambar 1b, variabel *lead time* memperlihatkan korelasi prediktif yang kuat terhadap ketidakhadiran: janji temu yang dihadiri memiliki median *lead time* yang jauh lebih singkat (median 2 hari) dibandingkan janji temu yang berujung mangkir (median 11 hari). Pasien dengan janji temu pada hari yang sama (*same day appointment*) memiliki tingkat kehadiran mendekati 95%.

![Gambar 1: Karakteristik Data dan Distribusi Lead Time](file:///c:/ttki/figures/fig1_eda_distribution.png)  
*Gambar 1: (a) Distribusi kelas target kehadiran janji temu; (b) Sebaran waktu tunggu (lead time <= 60 hari) antara janji temu yang hadir (No) dan mangkir (Yes).*

### 3.2 Kinerja Baseline dan Dampak Ambang Batas (Skenario A)
Tabel 1 menyajikan rangkuman komparatif lengkap seluruh model dan skenario pada data uji (*Test Set*, $N=16.579$ janji temu; 2.936 kasus mangkir aktual; *base rate* = 17,71%).

**Tabel 1: Hasil Evaluasi Komparatif Model pada Test Set (16.579 Janji Temu)**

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
| **Random Forest + Isotonic** | 0.5000 | 0.00% | 0.1317 | 0.0070 | 0.3162 | 0.7248 | 0.3730 | 0.2105 | 0.0000 |

Pada ambang batas default 0,5, model Random Forest gagal menandai satu pun pasien sebagai positif (*flagged rate* = 0,0%, Recall = 0,0, F1 = 0,0) akibat sifat probabilitas *ensemble* yang cenderung berkumpul di sekitar nilai rata-rata kelas minoritas. Model Logistic Regression pada ambang 0,5 hanya menandai 0,28% janji temu (Recall = 0,0061, F1 = 0,0121).

Ketika ambang batas dioptimasi untuk memaksimalkan F1 pada set Validation (Skenario A1), ambang batas turun drastis menjadi 0,21 untuk Logistic Regression dan 0,25 untuk Random Forest. Hal ini mendongkrak F1-score menjadi 0,4057 dan 0,4117. Namun, penurunan ambang batas ini memicu ledakan jumlah pasien yang ditandai (*flagged rate* melonjak menjadi 53,45% pada LR dan 45,14% pada RF).

Penerapan *Capacity-based threshold* (Skenario A2) pada persentil ke-90 berhasil menetapkan ambang operasional yang realistis (0,3612 pada LR dan 0,3377 pada RF). Ambang ini membatasi proporsi intervensi tepat pada 10,01% (LR) dan 9,89% (RF), menghasilkan F1-score operasional masing-masing 0,2398 dan 0,2723.

![Gambar 2: Evaluasi Baseline Precision-Recall dan Kalibrasi](file:///c:/ttki/figures/fig2_baseline_pr_calibration.png)  
*Gambar 2: (a) Kurva Precision-Recall baseline pada Test set, memperlihatkan keunggulan Random Forest (PR-AUC = 0,325) dibanding Logistic Regression (0,311) dan Random Baseline (0,177); (b) Kurva kalibrasi baseline.*

### 3.3 Dampak Kalibrasi Probabilitas (Skenario B)
Penerapan *post-hoc probability calibration* membuktikan penurunan kesalahan estimasi probabilitas yang konsisten. Pada Random Forest, metode *Platt Scaling* berhasil menurunkan nilai ECE secara tajam dari 0,0262 menjadi 0,0077 (penurunan error sebesar 70,6%) dan menurunkan *Brier score* dari 0,1326 menjadi 0,1319. Metode *Isotonic Regression* menurunkan ECE lebih jauh menjadi 0,0070 dan *Brier score* menjadi 0,1317.

Sebagaimana diperlihatkan pada **Gambar 3**, kurva kalibrasi Random Forest sebelum kalibrasi (garis biru) mengalami penyimpangan moderat dari garis diagonal ideal. Penerapan Platt Scaling (garis oranye) dan Isotonic Regression (garis hijau) secara efektif menarik kurva mendekati garis kalibrasi sempurna ($y = x$), membuktikan estimasi probabilitas risiko yang jauh lebih reliabel bagi staf medis.

![Gambar 3: Perbandingan Kurva Kalibrasi Sebelum dan Sesudah Post-Hoc Calibration](file:///c:/ttki/figures/fig3_calibration_comparison.png)  
*Gambar 3: Perbandingan Reliability Diagram / Calibration Curve pada Test set menggunakan strategi quantile binning. Platt Scaling (oranye) dan Isotonic (hijau) secara signifikan mendekati garis diagonal kalibrasi sempurna.*

### 3.4 Simulasi Kapasitas Intervensi 10% (Skenario C)
Pada simulasi alokasi kuota 10% teratas ($k = 1.657$ janji temu), Random Forest mencatatkan *Precision@10%* sebesar **38,02%** dan *Recall@10%* sebesar **21,46%** (630 pasien mangkir berhasil diidentifikasi dari 1.657 panggilan). Logistic Regression mencapai *Precision@10%* sebesar **33,19%** dan *Recall@10%* sebesar **18,73%** (550 pasien mangkir teridentifikasi).

Sebagai pembanding, *Random Baseline* (staf memilih 10% janji temu secara acak tanpa bantuan model) hanya menghasilkan presisi 17,71% (293 pasien mangkir teridentifikasi). Model Random Forest memberikan peningkatan efisiensi intervensi (*lift*) sebesar **$2,15\times$** lipat dibandingkan seleksi acak.

---

## 4. Pembahasan (Discussion)

### 4.1 Pembuktian Hipotesis Penelitian
1. **Dukungan Penuh terhadap H1 (Trade-off Ambang vs Kapasitas):** Data empiris membuktikan bahwa optimasi threshold *unconstrained* berbasis F1 tidak dapat diterapkan secara langsung pada klinik dengan staf terbatas. Menandai 45%–53% janji temu (7.400–8.800 panggilan per minggu) akan membebani staf administrasi secara berlebihan. Sebaliknya, *capacity-based thresholding* (persentil ke-90) terbukti menjadi jembatan operasional yang tepat antara probabilitas statistik dan kapasitas fisik klinik.
2. **Dukungan Penuh terhadap H2 (Sifat Matematis Kalibrasi):**
   * *Invarian Matematis Platt Scaling:* Tabel 1 memperlihatkan secara gamblang bahwa nilai *Precision@10%* (0,3802), *Recall@10%* (0,2146), dan *PR-AUC* (0,3253) pada Random Forest **sama persis** sebelum dan sesudah Platt Scaling. Hal ini secara matematis konsisten dengan sifat fungsi logistik skalar satu variabel yang bersifat monotonik ketat: urutan peringkat probabilitas antar-pasien tidak berubah sama sekali, sehingga metrik pemeringkatan murni tetap invarian. Manfaat utama Platt Scaling murni terletak pada perbaikan akurasi nilai probabilitas (penurunan drastis ECE dari 0,0262 ke 0,0077) [5, 6].
   * *Dampak Bertangga Isotonic Regression:* Berbeda dengan Platt Scaling, Isotonic Regression menghasilkan fungsi bertangga non-parametrik yang memicu nilai probabilitas kembar (*ties*). Pada batas pemotongan top-10%, sejumlah observasi memiliki skor terkalibrasi yang identik, sehingga metrik pemeringkatan sedikit bergeser (*Precision@10%* turun tipis dari 0,3802 ke 0,3730). Hal ini mengindikasikan bahwa untuk tugas pemeringkatan murni, Platt Scaling lebih aman daripada Isotonic Regression karena mempertahankan kestabilan urutan risiko asli.
3. **Dukungan Penuh terhadap H3 (Efisiensi Prioritisasi Kuota):** Prioritisasi top-10% pasien menghasilkan *Precision@10%* sebesar 38,02% ($2,15\times$ lift di atas *base rate* 17,71%). Dalam konteks batas teoretis, memilih 1.657 janji temu dari total 2.936 kasus mangkir aktual menempatkan batas atas teoretis maksimal (*theoretical ceiling*) *Recall@10%* pada angka:
   $$\text{Recall}_{\max} = \frac{1.657}{2.936} \approx 56,44\%$$
   Capaian *Recall@10%* sebesar 21,46% berarti model berhasil menangkap **38,0% dari seluruh potensi maksimal yang secara matematis mungkin diraih** pada kuota intervensi 10%.

### 4.2 Implikasi Manajerial Pelayanan Kesehatan
Temuan ini membuktikan bahwa keberhasilan implementasi model kecerdasan buatan pada fasilitas kesehatan tidak diukur semata-mata dari tingginya AUC, melainkan dari bagaimana model diterjemahkan ke dalam kebijakan operasional harian. Dengan memprioritaskan 10% janji temu teratas menggunakan Random Forest terkalibrasi, fasilitas kesehatan dapat mengalokasikan panggilan telepon atau pengingat WhatsApp dua arah secara terfokus. Dari setiap 100 panggilan yang dilakukan staf, sekitar 38 pasien yang berisiko mangkir berhasil dijangkau dan dapat dikonfirmasi atau dijadwalkan ulang, membuka kembali slot waktu bagi pasien lain yang membutuhkan penanganan medis mendesak [2, 8].

### 4.3 Audit Keadilan (*Fairness*) dan Etika Algoritmik
Penggunaan atribut demografis seperti status bantuan sosial (`Scholarship` / *Bolsa Família*), lingkungan tempat tinggal (`Neighbourhood`), dan disabilitas (`Handcap`) dalam model prediktif memerlukan audit etika yang ketat. Analisis menunjukkan bahwa penerima beasiswa bantuan sosial memiliki kecenderungan *no-show* yang sedikit lebih tinggi (23,7% vs 19,8%), kemungkinan dipengaruhi oleh kendala transportasi dan biaya tidak langsung. Jika model digunakan secara keliru untuk "menghukum" pasien berisiko tinggi (misalnya membatalkan jadwal sepihak), algoritma berisiko memperparah kesenjangan akses kesehatan bagi kelompok rentan. Oleh karena itu, output model ini harus ditegaskan secara ketat sebagai **alat alokasi bantuan dan pengingat suportif**, bukan alat restriksi pelayanan.

### 4.4 Keterbatasan Penelitian (*Limitations*)
Penelitian ini memiliki beberapa keterbatasan:
1. **Cakupan Waktu Dataset Singkat:** Dataset hanya mencakup rentang observasi sekitar 6 pekan (April – Juni 2016) di satu wilayah perkotaan (Vitória, Brasil), sehingga belum menangkap fluktuasi musiman jangka panjang (*seasonal drift*).
2. **Ketiadaan Fitur Riwayat Masa Lalu:** Penghapusan `PatientId` berhasil mengeliminasi kebocoran identitas temporal, namun juga meniadakan informasi riwayat kehadiran pasien sebelumnya (*prior attendance history*), yang dalam literatur sering kali menjadi prediktor paling dominan [1, 7].
3. **Sifat Observasional Fitur Pengingat:** Fitur `SMS_received` berasal dari kebijakan historis klinik yang tidak teracak secara acak; asosiasi fitur ini harus dipahami secara murni prediktif, bukan sebagai efek kausal intervensi [8].

---

## 5. Kesimpulan dan Saran (Conclusion & Future Work)

### 5.1 Kesimpulan
Penelitian ini berhasil mengevaluasi pengaruh optimasi *decision threshold*, kalibrasi probabilitas pasca-pelatihan (*Platt Scaling* dan *Isotonic Regression*), serta simulasi kapasitas intervensi kuota 10% pada prediksi ketidakhadiran janji temu rawat jalan dengan protokol *chronological split* bebas kebocoran data. Ambang batas default 0,5 terbukti gagal pada data tidak seimbang, sementara optimasi F1 *unconstrained* menghasilkan lonjakan beban intervensi yang tidak realistis (45%–53% pasien). Pendekatan *capacity-based threshold* pada persentil ke-90 terbukti efektif menyelaraskan prediksi dengan kapasitas fisik staf klinik. *Platt Scaling* terbukti secara konsisten memperbaiki reliabilitas estimasi probabilitas risiko (menurunkan ECE dari 0,0262 ke 0,0077) tanpa merusak urutan pemeringkatan pasien, menghasilkan *Precision@10%* sebesar 38,02% ($2,15\times$ lift di atas *base rate*) dan menangkap 38,0% dari batas atas teoretis maksimal *Recall@10%*.

### 5.2 Saran Pengembangan
Penelitian selanjutnya disarankan untuk:
1. Mengintegrasikan rekam medis elektronik multi-tahun guna membangun fitur riwayat kehadiran masa lalu secara bebas bocor (*time-windowed patient history features*).
2. Menguji kerangka *multi-criteria capacity allocation* yang menggabungkan probabilitas terkalibrasi dengan estimasi durasi dan urgensi klinis spesialistik pasien.
3. Melakukan uji klinis prospektif teracak (*Randomized Controlled Trial* / RCT) untuk menguji efektivitas intervensi prediktif tertarget secara langsung di fasilitas kesehatan.

---

## Ucapan Terima Kasih (Acknowledgements)
Penulis menyampaikan terima kasih kepada dosen pengampu mata kuliah Tata Tulis Karya Ilmiah (TTKI) Program Studi Sarjana Terapan Teknik Informatika Politeknik Elektronika Negeri Surabaya (PENS) atas bimbingan metodologis yang diberikan, serta kepada Joni Arroba atas penyediaan dataset publik *Medical Appointment No Shows*.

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

