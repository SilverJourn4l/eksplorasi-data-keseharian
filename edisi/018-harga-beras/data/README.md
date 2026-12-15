# Data edisi 018: harga beras dan panen padi

## Sumber

Tiga Berita Resmi Statistik (BRS) BPS, terbit 1 Desember 2026, diunduh langsung dari bps.go.id pada 14 Desember 2026 (`tanggal-unduh.txt`):

- BRS No. 122/12/Th. XXIX, *Luas Panen dan Produksi Padi di Indonesia (Hasil KSA Amatan Oktober 2026)*: `mentah/brs-122-2026-padi-oktober-2026.pdf`.
- BRS No. 117/12/Th. XXIX, *Perkembangan Nilai Tukar Petani November 2026* (Tabel 7, harga beras di penggilingan): `mentah/brs-117-2026-ntp-november-2026.pdf`.
- BRS No. 115/12/Th. XXIX, *Perkembangan Indeks Harga Konsumen November 2026*: `mentah/brs-115-2026-inflasi-november-2026.pdf`.

Berkas `mentah/brs-*-teks.txt` adalah teks hasil ekstraksi PDF (dibuat oleh `tools/data_scraping.py`).

## Berkas hasil

- `bps-padi-bulanan.csv`: luas panen (hektare) dan produksi beras (ton) per bulan, 2024-2026. Data 2024 dihitung mundur dari selisih tahunan BPS. Kolom `catatan_2026`: `sementara` (September-Oktober) dan `potensi` (November-Desember).
- `bps-harga-beras-penggilingan.csv`: harga rata-rata beras di penggilingan (Rp/kg) menurut mutu, November 2025 sampai November 2026. Kolom `*_pct` adalah persen perubahan bulanan menurut BPS, `*_pct_hitung` dihitung ulang dari harga.
- `metrik-018.json`: angka yang dikutip di README.

## Catatan

- Perubahan harga rata-rata (semua mutu) Juni 2026 di Tabel 7 tertulis 0,50%, padahal dari harganya seharusnya 0,97%. Berkas ini menyimpan keduanya.
- Tautan unduh BPS berupa kode panjang yang dapat kedaluwarsa; lihat petunjuk di `tools/data_scraping.py`.
- Data publik BPS; kutip sebagai sumber bila dipakai ulang.
