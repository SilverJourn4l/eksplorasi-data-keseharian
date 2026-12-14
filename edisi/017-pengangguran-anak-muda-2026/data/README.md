# Data edisi 017: pengangguran anak muda

## Sumber

- **BPS**, Berita Resmi Statistik No. 113/11/Th. XXIX, 5 November 2026 (Sakernas Agustus 2026).
  `mentah/brs-113-2026-ketenagakerjaan-agustus-2026.pdf` (salinan dari cdn.gnfi.net karena
  bps.go.id memblokir akses) dan `mentah/brs-113-2026-teks.txt` (teks hasil ekstraksi PDF).
- **ILOSTAT** (rplumber.ilo.org), data Sakernas Indonesia: `mentah/ilo-pengangguran-umur.csv`,
  `mentah/ilo-penganggur-jumlah-umur.csv`, `mentah/ilo-pengangguran-pendidikan-umur.csv` (yang terakhir diunduh tetapi belum dipakai).

## Berkas hasil

- `bps-tpt-karakteristik-agustus.csv`: Tabel 3 BPS (TPT menurut jenis kelamin, daerah, umur, pendidikan; Agustus 2024-2026).
- `bps-distribusi-penganggur-pendidikan.csv`: BRS Gambar 10, dibaca dari gambar (halaman 14); tiap kolom berjumlah 100%.
- `ilo-pengangguran-muda-dewasa-2007-2024.csv`: tingkat pengangguran usia 15-24 dan 25+ (ILO) beserta rasionya.
- `metrik-017.json`, `tanggal-unduh.txt`.

## Catatan

Angka ILO memakai definisi ILO dan lebih rendah daripada angka BPS; jangan digabung dalam satu grafik.
