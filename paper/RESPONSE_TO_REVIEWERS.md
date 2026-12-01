# Dokumen Response to Reviewers (Tanggapan terhadap Masukan Reviewer — Bab 8.2)

**Mata Kuliah:** Tata Tulis Karya Ilmiah (TTKI) — Semester 5  
**Program Studi:** Sarjana Terapan Teknik Informatika, Politeknik Elektronika Negeri Surabaya (PENS)  
**Judul Naskah:** Evaluasi Machine Learning Peka-Biaya, Kalibrasi Probabilitas, dan Ambang Keputusan pada Prediksi Ketidakhadiran Pasien dengan Kapasitas Intervensi Terbatas  
**Kode Naskah:** TTKI-P5-2026-REV01  

---

Penulis menyampaikan terima kasih kepada Reviewer 1 dan Reviewer 2 atas tinjauan konstruktif yang telah diberikan. Berikut adalah tabel respons formal sesuai format Rubrik Bab 8.2 (memuat komentar/rekomendasi, keputusan revisi, lokasi perubahan, dan justifikasi tindak lanjut):

| Kode | Komentar & Rekomendasi Reviewer | Keputusan Revisi | Lokasi Perubahan | Justifikasi & Tindak Lanjut |
|---|---|---|---|---|
| **R1-M1** | Perbedaan *uniform binning* vs *quantile binning* perlu dijelaskan dan plot kalibrasi wajib menggunakan `strategy='quantile'`. | **Diikuti (Diterima & Direvisi)** | **Subbab 2.5**, **Gambar 2**, dan [03_experiment.ipynb](file:///c:/ttki/notebooks/03_experiment.ipynb) | Kurva kalibrasi pada Gambar 2 diperbarui memakai `strategy='quantile'` agar ekor probabilitas tinggi tidak anjlok semu; Subbab 2.5 menjelaskan jujur bahwa ECE numerik Tabel 1 dihitung dengan 10 keranjang seragam pada [src/evaluation.py](file:///c:/ttki/src/evaluation.py). |
| **R1-M2** | Mekanisme pemutus nilai kembar (*tie-breaking*) pada Isotonic Regression belum dijelaskan. | **Diikuti (Diterima & Direvisi)** | **Subbab 2.5**, **Subbab 4.1**, dan [src/evaluation.py](file:///c:/ttki/src/evaluation.py) | Mekanisme *deterministic tie-breaking* (*jitter* seragam $10^{-9}$, `seed=42`) pada `precision_recall_at_k` telah didokumentasikan eksplisit di Subbab 2.5 dan dibahas implikasinya pada Subbab 4.1. |
| **R1-m1** | Rumus matematis *Expected Calibration Error* (ECE) belum tercantum di metodologi. | **Diikuti (Diterima & Direvisi)** | **Subbab 2.5 (Persamaan 2)** | Persamaan (2) $\text{ECE} = \sum_{b=1}^{B} \frac{N_b}{N} |\text{acc}(b) - \text{conf}(b)|$ ditambahkan lengkap dengan definisi variabelnya. |
| **R1-m2 & R1-R1** | Jelaskan kuota $k=1.657$ ($N=16.579$) secara konsisten serta simpan output eksekusi seluruh Jupyter Notebook di GitHub. | **Diikuti (Diterima & Direvisi)** | **Subbab 2.4, 2.5, 3.4**, `notebooks/01–03.ipynb` | Notasi $k=1.657$ dan $N=16.579$ diseragamkan di seluruh naskah; ketiga notebook (`01_eda_audit`, `02_baseline`, `03_experiment`) dieksekusi penuh dan outputnya disimpan di repositori. |
| **R2-M1** | Nilai Recall@10% (21,46%) perlu dikontekstualisasikan terhadap *theoretical ceiling*. | **Diikuti (Diterima & Direvisi)** | **Subbab 4.1 (Persamaan 3)** | Persamaan (3) $\text{Recall}_{\max} = 1.657/2.936 \approx 56,44\%$ ditambahkan; capaian 21,46% diinterpretasikan sebagai penguasaan **38,0%** dari batas atas matematis kuota 10%. |
| **R2-M2** | Audit etika variabel `Scholarship` dan penegasan non-kausalitas `SMS_received`. | **Diikuti (Diterima & Direvisi)** | **Subbab 4.3** (*Audit Keadilan Algoritmik dan Non-Kausalitas*) | Ditambahkan subbab khusus yang menegaskan model hanya untuk alokasi pengingat suportif (bukan pembatalan sepihak) dan melarang klaim kausal pada `SMS_received`. |
| **R2-m1** | Dokumentasikan keterbatasan rentang waktu dataset (~6 pekan). | **Diikuti (Diterima & Direvisi)** | **Subbab 4.4, Poin 1** | Keterbatasan periode 29 April – 8 Juni 2016 dicatat eksplisit beserta risiko *seasonal drift*. |
| **R2-m2 & R2-R1** | Catat asumsi durasi intervensi seragam antar-poli dan usulkan tindak lanjut berbasis durasi/urgensi poli serta uji RCT. | **Diikuti sebagian pada Keterbatasan & Saran (Ditunda ke Future Work)** | **Subbab 4.4 Poin 3** dan **Subbab 5.2 Poin 2–3** | **Justifikasi:** Dataset publik Kaggle tidak memiliki variabel spesialisasi poli maupun durasi konsultasi medis, serta pengujian lapangan (RCT) berada di luar cakupan studi observasional 5 pekan ini. Oleh karena itu, keterbatasan asumsi seragam dicatat eksplisit di Subbab 4.4 dan dijadikan agenda *Future Work* di Subbab 5.2. |
