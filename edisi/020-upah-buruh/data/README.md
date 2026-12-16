# Data edisi 020: upah buruh dan UMP 2026

## Sumber

- **BPS**, Berita Resmi Statistik No. 113/11/Th. XXIX, 5 November 2026 (Sakernas Agustus 2026): `mentah/brs-113-2026-ketenagakerjaan-agustus-2026.pdf` (salinan dari cdn.gnfi.net, sama dengan edisi 017) dan `mentah/brs-113-2026-teks.txt`. Gambar 12-14 (upah buruh) ada di halaman 17 dan 19; render halaman ada di `mentah/brs-113-hal17-gambar12.png` dan `mentah/brs-113-hal19-gambar13-14.png`.
- **UMP 2026, 38 provinsi**: bernas.id/karir/ump (merujuk Kemnaker, PP 49/2025), dicocokkan dengan Kompas, CNBC Indonesia, dan Kabar24 (Bisnis.com). Diketik di `tools/transkripsi.py`.

## Berkas hasil

- `bps-upah-lapangan-usaha-agustus-2026.csv`: BRS Gambar 12 (17 kelompok lapangan usaha; total, laki-laki, perempuan; juta rupiah per bulan), dibaca dari gambar.
- `bps-upah-pendidikan-agustus-2026.csv`: BRS Gambar 13 (6 jenjang), dibaca dari gambar.
- `bps-upah-umur-agustus-2026.csv`: BRS Gambar 14 (10 kelompok umur), dibaca dari gambar.
- `ump-2026-provinsi.csv`: UMP 2026 (rupiah) per provinsi.
- `metrik-020.json`, `tanggal-unduh.txt`.

## Catatan

- Angka dari grafik diketik manual; angka kunci diperiksa terhadap teks narasi BPS di notebook.
- Perbedaan sumber UMP: Papua Selatan Rp4.508.100 (bernas, Kabar24, CNBC) vs Rp4.508.850 (satu sumber); Aceh Rp3.932.552 vs Rp3.932.554; Sumatera Utara Rp3.228.949 vs Rp3.228.971. Dipakai nilai terbanyak; tidak mengubah hasil.
- UMP berlaku untuk masa kerja kurang dari satu tahun; upah minimum kabupaten/kota (UMK) tidak dimasukkan.
