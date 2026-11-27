# Dataset Provenance

- **Nama Dataset:** Medical Appointment No Shows (`noshowappointments`)
- **Sumber Resmi:** [Kaggle Medical Appointment No Shows](https://www.kaggle.com/datasets/joniarroba/noshowappointments)
- **Nama File Asli:** `KaggleV2-May-2016.csv`
- **Lisensi:** CC0: Public Domain
- **Tanggal Unduh:** 2026-11-26
- **Unit Observasi:** Satu baris mewakili satu catatan janji temu medis rawat jalan (`AppointmentID`).
- **Target Label:** `No-show` (`No` = hadir / kelas 0; `Yes` = tidak hadir / kelas 1).
- **Laju Dasar (Base Rate):** ~20.2% pasien tidak hadir (*imbalanced class*).
- **Kolom Terlarang (Dihapus sebelum pemodelan):** `PatientId`, `AppointmentID` (mencegah kebocoran identitas / *identity leakage*).

## Instruksi Penempatan Data
1. Unduh file `KaggleV2-May-2016.csv` dari tautan resmi Kaggle di atas.
2. Letakkan file langsung di dalam folder ini: `data/KaggleV2-May-2016.csv`.
3. File CSV diabaikan oleh Git via `.gitignore` agar repositori tetap ringan dan sesuai integritas akademik.
