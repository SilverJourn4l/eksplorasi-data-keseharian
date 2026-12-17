# Data edisi 022: minyak dunia, BBM, dan subsidi

## Sumber

- **Brent harian**: U.S. EIA lewat FRED (`DCOILBRENTEU`), `mentah/fred-brent-harian.csv`, diunduh `tools/data_scraping.py` (data sampai 8 Desember 2026).
- **Kurs USD/IDR harian**: kurs acuan ECB lewat Frankfurter, `mentah/frankfurter-usd-idr-harian.csv`. Bukan JISDOR Bank Indonesia.
- **Harga BBM dan subsidi**: Kemenkeu, APBN KiTa November 2026 (realisasi sampai 31 Oktober), disalin dari Edisi 019: `kemenkeu-harga-bbm-okt-2026.csv`, `kemenkeu-rincian-belanja-okt.csv`.
- **Inflasi**: BPS BRS No. 115/12/Th. XXIX (1 Desember 2026), `mentah/brs-115-2026-inflasi-nov-2026.pdf` dan teksnya.

## Berkas hasil

- `brent-kurs-rupiah-bulanan.csv`: rata-rata bulanan Brent (US$/barel), kurs, dan minyak mentah per liter dalam rupiah (hitungan), Januari 2025–Desember 2026 (Desember sebagian).
- `inflasi-bps-vs-brent-2026.csv`: inflasi tahunan bulanan 2026 (BPS) dan Brent bulanan.
- `metrik-022.json`, `tanggal-unduh.txt`.

## Catatan

- 1 barel = 158,987 liter. Minyak mentah per liter = Brent x kurs / 158,987; bukan harga bensin.
- Nilai inflasi bulanan dibaca dari Gambar 1 BRS 115 (halaman 8) dan dicek ke teks PDF.
- FRED menerbitkan Brent EIA dengan jeda beberapa hari; data setelah 8 Desember belum ada di seri.
