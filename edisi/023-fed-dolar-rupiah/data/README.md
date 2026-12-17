# Data edisi 023: Fed, dolar, dan rupiah

## Sumber

- **FRED** (Federal Reserve dan EIA): `mentah/fred-dff.csv` (bunga efektif Fed), `fred-dtwexbgs.csv` (indeks dolar luas), `fred-dgs10.csv` (UST 10 tahun), `fred-dcoilbrenteu.csv` (Brent). Diunduh dengan `tools/data_scraping.py`.
- **Frankfurter / ECB**: `mentah/frankfurter-usd-idr-sejak-1999.csv` dan `frankfurter-pembanding-sejak-2024.csv` (14 mata uang). Bukan JISDOR Bank Indonesia.

## Berkas hasil

- `mata-uang-vs-dolar-sejak-akhir-2025.csv`: perubahan 14 mata uang terhadap dolar, 29 Des 2025 sampai 15 Des 2026 (%).
- `perubahan-mingguan.csv`: perubahan mingguan (Jumat) IDR, indeks dolar, Brent (%), dan imbal hasil UST (poin).
- `fed-keputusan-vs-rupiah.csv`: delapan keputusan The Fed (2024–2026) dan perubahan rupiah lima hari sesudahnya.
- `metrik-023.json`, `tanggal-unduh.txt`.

## Catatan

- Nilai kurs positif berarti rupiah melemah (lebih banyak rupiah per dolar).
- Seri FRED berjeda beberapa hari; tanggal akhir masing-masing seri berbeda.
