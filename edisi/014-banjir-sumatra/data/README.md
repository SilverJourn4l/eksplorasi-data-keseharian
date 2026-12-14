# Data edisi 014: banjir bandang Sumatra akhir 2025

## Sumber

- **BNPB, Portal Satu Data Bencana Indonesia** (`data.bnpb.go.id`, API CKAN
  `datastore_search`). Mentah apa adanya di `mentah/bnpb-*.json`:
  ringkasan nasional 2025 menurut jenis bencana; kejadian, meninggal, dan
  mengungsi 2025 menurut provinsi dan jenis; kejadian menurut jenis 2010-2024;
  kejadian menurut provinsi 2010-2024.
- **Open-Meteo Historical Weather API (reanalisis ERA5)**, curah hujan harian
  1 Januari 1991 sampai 8 Desember 2026 di tiga titik grid (Aceh Tamiang,
  Tapanuli Tengah, Padang Pariaman). Mentah di `mentah/hujan-harian-era5.json`.

## Berkas

- `tanggal-panen.txt` (hari hujan terakhir), `tanggal-unduh.txt`.
- `metrik-014.json`: semua angka yang dikutip di README (ditulis notebook).

## Catatan

Deret korban meninggal per provinsi 2010-2024 tidak dapat diunduh dari portal
(sumber daya datastore tidak tersedia, unduhan berkas dilindungi), jadi tidak
dipakai. Lisensi BNPB: Open Data Commons Attribution.
