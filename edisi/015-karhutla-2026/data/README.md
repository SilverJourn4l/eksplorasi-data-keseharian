# Data edisi 015: karhutla 2026 lawan 2015

## Sumber

- **NASA FIRMS** MODIS C6.1: arsip per negara 2015-2024 (dapat diunduh ulang) dan
  snapshot NRT 7 hari 2-9 Oktober 2026 (`mentah/*nrt7d_2026-10-09.csv.gz`;
  **dibekukan, tidak dapat diunduh ulang**, jangan dihapus). Arsip tahunan
  tidak ikut repo (besar); olahannya `hotspot-harian.csv` dan
  `hotspot-provinsi-2026.csv` ikut, dibuat oleh `tools/olah_hotspot.py`.
- **SiPongi KLHK** (luas tahunan 2015-2025) via media: `mentah/data_karhutla_tahunan.csv`;
  Januari-Juli 2026 di `mentah/sipongi_2026_catatan.txt`.
- **NOAA CPC ONI** `mentah/oni_noaa_cpc.csv`; **PSL HadISST DMI** `mentah/dmi_psl_hadisst.csv` (tidak dipakai di analisis; DMI 2026 kosong).
- **Open-Meteo (ERA5)** `mentah/hujan_harian_era5.csv`, enam titik, 1991-01-01 s.d. 2026-10-03.
- **BMKG** prediksi musim hujan 2026/2027: salinan teks `mentah/bmkg_musim_hujan_2026_2027.txt` dan hasil pemeriksaan angka `mentah/bmkg_pemeriksaan.json`.

## Berkas hasil

`hotspot-harian.csv` (titik panas kepercayaan >= 80% per tanggal), `hotspot-provinsi-2026.csv`, `metrik-015.json`, `tanggal-unduh.txt` (tanggal snapshot).

## Isi folder edisi

Seluruh bahan edisi ini ada di satu folder: `README.md` (artikel), `analisis.ipynb`,
`gambar/`, `data/`, `tools/` (`data_scraping.py`, `olah_hotspot.py`),
`naskah/naskah_karhutla.docx` (naskah ilmiah panjang) dan `linkedin/` (gambar
versi LinkedIn, `carousel/` berisi PDF, 10 slide, dan teks postingan; folder
`linkedin/` memang diabaikan git, lihat `.gitignore`).
