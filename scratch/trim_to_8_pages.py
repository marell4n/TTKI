with open('c:/ttki/paper/paper_imrad_compact.md', 'r', encoding='utf-8') as f:
    text = f.read()

# Trim slightly to ensure references fit on page 8
text = text.replace(
    "Ketidakhadiran pasien rawat jalan tanpa konfirmasi pembatalan (*no-show*) menimbulkan inefisiensi alokasi sumber daya medis dan kerugian finansial fasilitas kesehatan. Sebagian besar penelitian terdahulu mengoptimasi metrik diskriminasi global (*Accuracy*, ROC-AUC) menggunakan ambang klasifikasi default 0,5 dan pembagian data acak (*random split*), yang memicu kebocoran data temporal (*temporal leakage*) serta mengabaikan keterbatasan kapasitas staf klinik.",
    "Ketidakhadiran pasien rawat jalan (*no-show*) menimbulkan inefisiensi operasional dan pemborosan kapasitas medis. Sebagian besar penelitian terdahulu mengoptimasi metrik diskriminasi global (Accuracy, ROC-AUC) menggunakan ambang default 0,5 dan pembagian data acak (*random split*), memicu kebocoran data temporal (*temporal leakage*) serta mengabaikan kapasitas riil staf klinik."
)

text = text.replace(
    "Ketidakhadiran pasien rawat jalan (*no-show*) merupakan tantangan kronis manajemen rumah sakit yang menyebabkan kapasitas ruang periksa menganggur, dokter tidak produktif, dan antrean pasien lain memanjang [1]. Kemajuan *Machine Learning* (ML) telah melahirkan berbagai model prediksi *no-show*, namun tinjauan sistematis Toffaha et al. (2025) terhadap 52 publikasi mencatat tiga kesenjangan metodologis utama [1]:",
    "Ketidakhadiran pasien rawat jalan (*no-show*) menyebabkan waktu dokter menganggur, fasilitas tidak terutilisasi, dan antrean pasien memanjang [1]. Tinjauan sistematis Toffaha et al. (2025) terhadap 52 studi mencatat tiga kesenjangan metodologis utama [1]:"
)

text = text.replace(
    "Sistem pendukung keputusan ini memberikan efisiensi operasional yang nyata: dengan membatasi intervensi pengingat hanya pada 10% janji temu teratas, staf klinik berhasil mengidentifikasi 630 pasien yang berisiko mangkir setiap pekannya. Kuota panggilan ini sangat terukur dan tidak menimbulkan kelebihan beban kerja (*burnout*) bagi petugas administrasi rumah sakit.",
    "Sistem pendukung keputusan ini memberikan efisiensi nyata: pembatasan intervensi pada 10% janji temu teratas berhasil mengidentifikasi 630 pasien mangkir per pekan secara terukur tanpa membebani staf administrasi."
)

text = text.replace(
    "Penggunaan variabel bantuan sosial (`Scholarship` / *Bolsa Família*) diaudit untuk menjamin keadilan algoritmik. Model ini secara ketat difungsikan sebagai alat alokasi bantuan pengingat suportif, dan tidak boleh dijadikan dasar pembatalan sepihak atau pembatasan akses layanan medis bagi kelompok sosio-ekonomi rentan. Selain itu, fitur `SMS_received` diposisikan murni sebagai fitur prediktif observasional, bukan sebagai kesimpulan uji kausal [8].",
    "Variabel bantuan sosial (`Scholarship`) diaudit agar model murni difungsikan sebagai alokasi pengingat suportif, bukan pembatasan akses bagi kelompok rentan. Fitur `SMS_received` diposisikan murni prediktif, bukan kesimpulan kausal [8]."
)

# Tighten references (single line per ref)
text = text.replace("\n\n[", "\n[")

with open('c:/ttki/paper/paper_imrad_compact.md', 'w', encoding='utf-8') as f:
    f.write(text)

print("Trimmed paper_imrad_compact.md successfully!")
print("Words:", len(text.split()))
