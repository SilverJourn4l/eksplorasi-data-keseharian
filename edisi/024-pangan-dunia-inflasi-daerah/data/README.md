# Data edisi 024: pangan dunia dan inflasi daerah

## Sumber

- **FAO Food Price Index**: `mentah/fao-food-price-indices-data.csv` (tabel resmi FAO, 2014–2016 = 100), diunduh `tools/data_scraping.py`.
- **BPS BRS No. 115/12/Th. XXIX** (inflasi November 2026): `mentah/brs-115-2026-inflasi-nov-2026.pdf` dan `brs-115-2026-teks.txt` (teks ekstraksi).
- **Persen penduduk miskin provinsi Maret 2026**: `persen-miskin-provinsi-021.csv` (salinan dari Edisi 021, kolom `persen_miskin` dari BPS BRS 80/2026).

## Berkas hasil

- `fao-ffpi-2020-2026.csv`: FFPI dan subindeks (daging, susu, serealia, minyak nabati, gula), 2020–2026.
- `bps-inflasi-provinsi-nov-2026.csv`: IHK, inflasi tahunan dan bulanan 38 provinsi, dan kelompok wilayah.
- `inflasi-vs-kemiskinan-provinsi.csv`: gabungan inflasi dan persen miskin provinsi.
- `metrik-024.json`, `tanggal-unduh.txt`.

## Catatan

- Provinsi dikelompokkan sesuai BPS: 10 provinsi Sumatera, 6 Jawa, 22 di luar Jawa dan Sumatera.
- "Kep. Bangka Belitung" di BRS disamakan dengan "Kepulauan Bangka Belitung" untuk menggabungkan data.
