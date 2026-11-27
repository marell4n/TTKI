# Ringkasan Proposal Proyek TTKI (Lampiran A) — Versi Revisi Akademik

**Mata Kuliah:** Tata Tulis Karya Ilmiah (TTKI) — Semester 5  
**Program Studi:** Sarjana Terapan Teknik Informatika, Politeknik Elektronika Negeri Surabaya (PENS)  
**Kode Topik:** P5 – Health Information System  
**Judul (Bahasa Indonesia):** Evaluasi Machine Learning Peka-Biaya, Kalibrasi Probabilitas, dan Ambang Keputusan pada Prediksi Ketidakhadiran Pasien dengan Kapasitas Intervensi Terbatas  
**Judul (Bahasa Inggris):** Evaluating Cost-Sensitive Machine Learning, Probability Calibration, and Decision Thresholds for Capacity-Constrained Medical Appointment No-Show Prediction  

---

## 1. Identitas Kelompok
- **Kelas:** 3 D4 Teknik Informatika A/B
- **Dosen Pengampu:** [Nama Dosen Pengampu TTKI PENS]
- **Anggota Kelompok:**
  1. [Nama Anggota 1] - [NRP 1]
  2. [Nama Anggota 2] - [NRP 2]
  3. [Nama Anggota 3] - [NRP 3]
- **Tautan Repositori GitHub:** `https://github.com/marell4n/TTKI` (atau repositori kelompok Anda)

---

## 2. Latar Belakang & Kesenjangan Riset (*Research Gap*)

Ketidakhadiran pasien tanpa pemberitahuan (*no-show*) pada layanan rawat jalan menimbulkan kerugian finansial dan ketidakefisienan operasional. Tinjauan sistematis terbaru oleh **Toffaha et al. (2025)** terhadap 52 publikasi mencatat bahwa mayoritas penelitian terdahulu memiliki sejumlah kelemahan metodologis:
1. **Kebocoran Data Temporal (*Data Leakage*):** Banyak studi membagi dataset secara acak (*random split*), padahal sistem prediksi klinis di dunia nyata harus memprediksi janji temu di masa depan berdasarkan data masa lalu (*chronological split*).
2. **Keterbatasan Kapasitas Intervensi Nyata:** Di klinik nyata, sumber daya staf untuk melakukan intervensi (seperti panggilan telepon konfirmasi langsung) sangat terbatas (staf umumnya hanya mampu menjangkau 5%–10% pasien berisiko tertinggi). Studi seperti **Burlea et al. (2026)** mulai meneliti kuota kapasitas, namun berfokus pada janji temu gigi dengan pembobotan durasi (*duration-weighted*).
3. **Pemisahan Kalibrasi dan Keputusan Ambang Batas:** Studi seperti **Carvalho et al. (2026)** dan **Özcan (2025)** membuktikan bahwa probabilitas mentah dari model klasifikasi sering kali tidak terkalibrasi secara andal. Di sisi lain, optimasi threshold unconstrained (seperti F1-optimal) cenderung menandai 45%–53% pasien sebagai berisiko mangkir—jauh melampaui kapasitas operasional staf klinik (kuota 10%).

**Diferensiasi dan Kontribusi Proyek Ini:**
Proyek ini menguji secara terpadu interaksi antara **dua teknik kalibrasi probabilitas pasca-pelatihan (Platt Scaling parametrik vs. Isotonic Regression non-parametrik)**, **dua strategi penentuan ambang batas (F1-optimal vs. persentil ke-90 berbasis kapasitas)**, serta **prioritisasi kuota tetap 10%** di bawah protokol *chronological split* (70% Train / 15% Validation / 15% Test) tanpa kebocoran data.

---

## 3. Research Question & Hipotesis Penelitian

### Research Question (RQ)
> Bagaimana pengaruh optimasi *decision threshold* (berbasis F1 vs kuota kapasitas) dan *post-hoc probability calibration* (*Platt Scaling* vs *Isotonic Calibration*) terhadap kualitas prioritisasi pasien berisiko *no-show* (`Precision@10%`, `Recall@10%`, `PR-AUC`) serta reliabilitas estimasi probabilitas (`Brier score`, `ECE`) ketika kapasitas intervensi pengingat dibatasi pada 10% janji temu teratas dengan protokol *chronological split*?

### Hipotesis Penelitian
- **H1 (Pergeseran Ambang Keputusan vs Kapasitas):** Optimasi *decision threshold* unconstrained untuk memaksimalkan F1 pada data validasi akan secara signifikan meningkatkan Recall dan F1 dibandingkan threshold standar `0.5`, namun akan menandai proporsi pasien yang terlalu besar (45%–53%), sehingga memerlukan *capacity-based threshold* (persentil ke-90) agar selaras dengan kuota intervensi 10% klinik.
- **H2 (Sifat Matematis Kalibrasi Probabilitas):** Penerapan *post-hoc probability calibration* pada data validasi terpisah akan memperbaiki keandalan estimasi risiko (menurunkan *Brier score* dan *Expected Calibration Error / ECE*). 
  - *Platt Scaling* bersifat monotonik ketat, sehingga urutan peringkat pasien tidak berubah dan metrik pemeringkatan murni (`Precision@10%`, `Recall@10%`, `PR-AUC`) secara matematis identik dengan model tanpa kalibrasi.
  - *Isotonic Regression* menghasilkan fungsi bertangga (*stepwise constant*) yang memicu nilai probabilitas kembar (*ties*), sehingga memerlukan aturan pemutus nilai kembar (*tie-breaking*) dan dapat sedikit menggeser batas pemeringkatan 10%.
- **H3 (Efisiensi Prioritisasi Kuota Terbatas):** Pemilihan 10% pasien berisiko tertinggi menghasilkan konsentrasi deteksi no-show (`Precision@10%`) sekitar $1.9\times$ hingga $2.15\times$ lipat lebih tinggi dibandingkan laju dasar janji temu mangkir pada data uji (~17.7%) maupun seleksi acak (*random baseline*).

---

## 4. Desain Metodologi & Pencegahan Data Leakage

1. **Dataset & Sumber:**
   - Dataset resmi Kaggle *Medical Appointment No Shows* (`KaggleV2-May-2016.csv`), ~110.527 baris observasi, rentang waktu 29 April – 8 Juni 2016.
   - Kolom identitas `PatientId` dan `AppointmentID` dieliminasi sebelum pemodelan untuk mencegah *identity leakage*.
2. **Protokol Pembagian Data (Anti-Leakage):**
   - Data diurutkan secara kronologis: `AppointmentDay`, `ScheduledDay`, `AppointmentID`.
   - Proporsi: 70% Train (~77.3k), 15% Validation/Calibration (~16.5k), 15% Test (~16.5k baris; dengan 2.936 kasus no-show atau *base rate* ~17.7%).
   - Semua *transformer* (`StandardScaler`, `OneHotEncoder`) hanya di-*fit* pada set Train.
   - Kalibrator probabilitas dan ambang keputusan hanya di-*fit* pada set Validation.
3. **Batas Teoretis Recall@10%:**
   - Dengan kuota 10% pada set Test ($k = 1.657$ janji temu) dan total kasus no-show aktual sebanyak $2.936$ pasien, batas atas matematis maksimal (*theoretical ceiling*) untuk `Recall@10%` adalah $1.657 / 2.936 \approx 56.4\%$. Nilai capaian `Recall@10%` (~21.5%) merepresentasikan penangkapan lebih dari 38% dari total batas maksimum teoretis tersebut.
4. **Keterbatasan Riset yang Diakui (*Documented Limitations*):**
   - Rentang observasi dataset Kaggle relatif singkat (~6 minggu), merefleksikan tren musiman spesifik di kota Vitória, Brasil.
   - Penghapusan `PatientId` mencegah kebocoran identitas, namun juga menghilangkan fitur riwayat no-show masa lalu per individu yang sering kali menjadi prediktor kuat pada rekam medis elektronik jangka panjang.

---

## 5. Jadwal Kerja Proyek (5 Minggu)
- **Minggu 1:** Penelusuran dan verifikasi 9 artikel ilmiah, penyusunan matriks sintesis literatur terverifikasi, dan perumusan proposal.
- **Minggu 2:** Audit data, penyiapan repositori terstandar, pembuatan pipeline preprocessing bebas bocor, implementasi baseline Logistic Regression dan Random Forest.
- **Minggu 3:** Pelaksanaan eksperimen terkontrol: Threshold Tuning F1 vs Kapasitas 90th persentil (Skenario A), Kalibrasi Platt vs Isotonic (Skenario B), dan simulasi prioritisasi kuota 10% (Skenario C).
- **Minggu 4:** Analisis hasil, visualisasi diagram kalibrasi dan reliabilitas 300 DPI, dan penulisan draf artikel ilmiah IMRAD 6–8 halaman.
- **Minggu 5:** Peer review antar kelompok, perbaikan naskah (*response-to-review*), penyerahan naskah final, dan rilis repositori GitHub.
