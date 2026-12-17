# Data edisi 025: PHK 2026

## Sumber

- **Kemnaker, Satu Data Kemnaker (PHK/JKP)**: https://satudata.kemnaker.go.id/data/kumpulan-data/4115. Portal ini tidak punya API publik yang bisa dipanggil dari lingkungan kerja kami, jadi angka **diketik** di `tools/transkripsi.py` dari kutipan media yang saling cocok. Pengambilan data Kemnaker 30 November 2026; publikasi 6 Desember 2026.
- **BPS BRS 113/11/Th. XXIX** (Sakernas Agustus 2026): `mentah/brs-113-2026-teks.txt` (salinan dari Edisi 020).

## Berkas hasil

- `kemnaker-phk-bulanan-2026.csv`: pekerja yang melapor PHK per bulan, dengan status data.
- `kemnaker-phk-provinsi-jan-nov-2026.csv`: per provinsi domisili (34 provinsi).
- `phk-provinsi-pangsa.csv`: pangsa dan pangsa kumulatif.
- `kemnaker-ringkasan.txt`, `metrik-025.json`, `tanggal-unduh.txt`.

## Catatan

- Jumlah bulanan sama dengan 80.801; jumlah 34 provinsi kurang 2 dari 80.801 (provinsi pemekaran Papua tidak tercantum di kutipan).
- Total Januari–Oktober 72.336 berasal dari publikasi sebelumnya; tidak boleh dibandingkan begitu saja dengan publikasi ini.
