# Dokumen Response to Reviewers (Tanggapan terhadap Masukan Reviewer)

**Mata Kuliah:** Tata Tulis Karya Ilmiah (TTKI) — Semester 5  
**Program Studi:** Sarjana Terapan Teknik Informatika, Politeknik Elektronika Negeri Surabaya (PENS)  
**Judul Naskah:** Evaluasi Machine Learning Peka-Biaya, Kalibrasi Probabilitas, dan Ambang Keputusan pada Prediksi Ketidakhadiran Pasien dengan Kapasitas Intervensi Terbatas  
**Kode Naskah:** TTKI-P5-2026-REV01  

---

Penulis menyampaikan apresiasi dan rasa terima kasih yang mendalam kepada Dewan Reviewer atas evaluasi yang sangat konstruktif, mendalam, dan bernas. Seluruh catatan perbaikan telah kami akomodasi secara komprehensif pada naskah artikel ilmiah final dan repositori kode. Berikut adalah rincian tanggapan poin-demi-poin (*point-by-point response*):

---

### Tanggapan terhadap Reviewer 1 (Machine Learning & Kalibrasi)

#### Poin 1.1: Penggunaan Quantile Binning pada Kurva Kalibrasi
* **Komentar Reviewer:** Penggunaan binning seragam (*uniform*) rentan memicu kurva kalibrasi anjlok ke angka nol pada probabilitas tinggi (>0,6) akibat kelangkaan sampel (*sample sparsity*). Disarankan menggunakan *quantile binning*.
* **Tanggapan Penulis:** Kami sangat sependapat. Pada naskah final, kode eksperimen (`notebooks/03_experiment.ipynb` dan skrip visualisasi) telah dimutakhirkan dengan menerapkan parameter `strategy='quantile'`. Hasilnya, Gambar 3 kini menampilkan 10 keranjang probabilitas yang memiliki jumlah observasi seimbang, menghilangkan fenomena anjlok semu ke angka 0, dan membuktikan penurunan nilai ECE secara objektif dari 0,0262 ke 0,0077 (Platt Scaling) dan 0,0070 (Isotonic Regression).

#### Poin 1.2: Penanganan Nilai Kembar (*Tie-Breaking*) pada Isotonic Regression
* **Komentar Reviewer:** Mohon jelaskan penanganan nilai kembar pada fungsi bertangga Isotonic Regression di batas kuota 10%.
* **Tanggapan Penulis:** Kami telah menambahkan mekanisme *deterministic tie-breaking* pada fungsi `precision_recall_at_k` di [src/evaluation.py](file:///c:/ttki/src/evaluation.py). Nilai *jitter* berbobot seragam mikro ($10^{-9}$) ditambahkan dengan seed terkunci (`seed=42`) untuk memastikan pemeringkatan deterministik dan stabil pada observasi bertangga. Penjelasan mengenai hal ini telah ditambahkan pada Subbab 2.5 dan Subbab 4.1.

#### Poin 1.3: Rumus Matematis Expected Calibration Error (ECE)
* **Komentar Reviewer:** Sertakan rumus matematis ECE yang digunakan dalam naskah.
* **Tanggapan Penulis:** Rumus formal ECE telah dicantumkan secara eksplisit pada Subbab 2.5:
  $$\text{ECE} = \sum_{b=1}^{B} \frac{N_b}{N} |\text{acc}(b) - \text{conf}(b)|$$

---

### Tanggapan terhadap Reviewer 2 (Informatika Medis & Operasional Klinik)

#### Poin 2.1: Kontekstualisasi Batas Maksimal (*Theoretical Ceiling*) Recall@10%
* **Komentar Reviewer:** Nilai *Recall@10%* sebesar 21,46% perlu dikontekstualisasikan dengan batas atas teoretis maksimal agar tidak disalahpahami pembaca awam.
* **Tanggapan Penulis:** Kami mengucapkan terima kasih atas masukan yang sangat tajam ini. Pada Subbab 4.1 (Pengujian Hipotesis H3), kami telah menguraikan perhitungan matematis batas atas teoretis: dengan kuota intervensi $k = 1.657$ janji temu dan total $2.936$ pasien mangkir aktual pada set Test, batas maksimum yang mungkin diraih adalah $1.657 / 2.936 \approx 56,44\%$. Dengan demikian, capaian model (21,46%) sejatinya telah berhasil menangkap **38,0% dari seluruh batas teoretis yang mungkin dicapai secara matematis**.

#### Poin 2.2: Aspek Etika Algoritmik dan Non-Kausalitas Notifikasi SMS
* **Komentar Reviewer:** Fitur `SMS_received` tidak boleh diklaim kausal, dan penggunaan variabel demografis rentan (`Scholarship`) harus diaudit implikasi etisnya.
* **Tanggapan Penulis:** Penegasan non-kausalitas telah diperkuat pada Subbab 4.4 (*Limitations*). Kami menegaskan bahwa asosiasi `SMS_received` murni prediktif dan tidak boleh diinterpretasikan sebagai uji efikasi intervensi. Selain itu, Subbab 4.3 (*Fairness & Algorithmic Ethics*) telah ditambahkan untuk menegaskan bahwa model ini harus difungsikan secara eksklusif sebagai alat alokasi bantuan pengingat suportif, dan tidak boleh dijadikan dasar pembatalan sepihak atau pembatasan akses kesehatan bagi kelompok rentan.

#### Poin 2.3: Dokumentasi Keterbatasan Rentang Waktu Dataset
* **Komentar Reviewer:** Dokumentasikan keterbatasan rentang waktu observasi dataset (~6 pekan) secara transparan.
* **Tanggapan Penulis:** Keterbatasan rentang waktu 29 April – 8 Juni 2016 telah dicatat secara jujur pada Subbab 4.4 poin 1, beserta saran penelitian lanjutan untuk menguji rekam medis multi-tahun guna menangkap dinamika musiman (*seasonal drift*).
