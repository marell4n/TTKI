# Laporan Simulasi Peer-Review Artikel Ilmiah (Minggu 5)

**Judul Naskah:** Evaluasi Machine Learning Peka-Biaya, Kalibrasi Probabilitas, dan Ambang Keputusan pada Prediksi Ketidakhadiran Pasien dengan Kapasitas Intervensi Terbatas  
**Kode Naskah:** TTKI-P5-2026-REV01  
**Mata Kuliah:** Tata Tulis Karya Ilmiah (TTKI) — Semester 5, Sarjana Terapan Teknik Informatika PENS  
**Status Evaluasi:** **Accepted with Minor Revisions (Diterima dengan Perbaikan Minor)**

---

## Reviewer 1 (Spesialis Machine Learning & Kalibrasi Probabilitas)
**Rekomendasi:** *Accept with Minor Revisions*

### Komentar Umum:
Naskah ini menyajikan metodologi penelitian yang sangat solid dan disiplin dalam menghindari *data leakage*. Penggunaan *chronological split* (70% Train, 15% Validation, 15% Test) dengan isolasi *preprocessor* dan kalibrator hanya pada data latih/validasi patut diapresiasi, mengingat banyak literatur sebelumnya terjebak dalam *random split*. Penjelasan mengenai sifat matematis *Platt Scaling* yang monotonik ketat (menghasilkan metrik *ranking* yang identik) adalah temuan penting yang sering disalahpahami dalam literatur terapan.

### Catatan Kritis & Saran Perbaikan:
1. **Strategi Binning pada Kurva Kalibrasi:** Pada diagram reliabilitas awal, penggunaan binning seragam (*uniform binning*) rentan menyebabkan kurva anjlok ke angka nol pada ekor probabilitas tinggi (> 0,6) akibat kelangkaan data (*sample sparsity*). Pastikan naskah dan grafik secara eksplisit menggunakan strategi *quantile binning* (`strategy='quantile'`) agar setiap bin memiliki bobot sampel yang seimbang.
2. **Penanganan Nilai Kembar pada Isotonic Regression:** Mohon dijelaskan secara eksplisit bagaimana aturan pemutus nilai kembar (*tie-breaking*) diimplementasikan ketika Isotonic Regression menghasilkan fungsi bertangga pada batas kuota 10%.
3. **Klarifikasi Expected Calibration Error (ECE):** Sertakan rumus matematis ECE yang digunakan dalam naskah untuk menjamin ketertelusuran metodologis.

---

## Reviewer 2 (Spesialis Informatika Medis & Manajemen Pelayanan Kesehatan)
**Rekomendasi:** *Accept with Minor Revisions*

### Komentar Umum:
Penelitian ini memberikan kontribusi yang sangat praktis dan relevan bagi manajemen operasional fasilitas kesehatan. Menghubungkan penskoran risiko kecerdasan buatan dengan kuota kapasitas intervensi nyata staf klinik (10% janji temu teratas) adalah lompatan besar dari sekadar mengejar akurasi statistik teoretis. Perbandingan kontras antara optimasi F1 unconstrained (yang menandai ~50% pasien) dan *capacity-based threshold* (menandai ~10% pasien) sangat membuka wawasan mengenai kendala operasional klinik.

### Catatan Kritis & Saran Perbaikan:
1. **Konteks Batas Maksimal Recall@10%:** Angka capaian *Recall@10%* sebesar 21,46% mungkin terkesan rendah bagi pembaca awam di bidang kesehatan. Penulis perlu mengontekstualisasikan angka ini dengan menghitung batas atas teoretis maksimal (*theoretical ceiling*) yang mungkin dicapai oleh kuota 10% (yaitu $1.657 / 2.936 \approx 56,44\%$).
2. **Aspek Etika & Non-Kausalitas Notifikasi:** Variabel `SMS_received` dalam dataset observasional sering disalahartikan sebagai intervensi kausal. Penulis harus menegaskan batasan bahwa fitur ini tidak boleh dijadikan kesimpulan kausal. Selain itu, ulas implikasi etis penggunaan variabel bantuan sosial (`Scholarship`) agar model tidak digunakan untuk mendiskriminasi pasien rentan.
3. **Keterbatasan Rentang Waktu:** Dataset yang digunakan hanya mencakup rentang waktu sekitar 6 pekan. Mohon dokumentasikan hal ini secara transparan pada bagian *Limitations*.
