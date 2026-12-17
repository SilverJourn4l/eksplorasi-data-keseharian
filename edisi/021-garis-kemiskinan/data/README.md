# Data edisi 021: garis kemiskinan dan UMP

## Sumber

- **BPS**, Berita Resmi Statistik No. 80/08/Th. XXIX, 5 Agustus 2026, *Profil Kemiskinan di Indonesia Maret 2026* (Susenas Maret 2026): `mentah/brs-80-2026-profil-kemiskinan-maret-2026.pdf` dan `mentah/brs-80-2026-teks.txt` (teks hasil ekstraksi PDF). Diunduh dari `webapi.bps.go.id/download.php` lewat halaman BRS di bps.go.id.
- **UMP 2026** per provinsi: `ump-2026-provinsi.csv`, salinan dari Edisi 020 (bernas.id, dicocokkan dengan Kompas, bisnis.com, infografik Kemnaker).

## Berkas hasil

- `bps-persen-miskin-2015-2026.csv`: Gambar 1 BRS (persentase penduduk miskin, 22 titik).
- `bps-miskin-pulau-maret-2026.csv`: Tabel 2 (persentase dan jumlah per pulau dan daerah).
- `bps-komoditas-garis-kemiskinan-maret-2026.csv`: Tabel 4 (8 komoditas terpilih), dipasangkan dari kalimat narasi BPS.
- `ump-vs-garis-kemiskinan-provinsi.csv`: gabungan Tabel 8, Tabel 10, dan UMP per provinsi, beserta rasio.
- `metrik-021.json`, `tanggal-unduh.txt`.

## Catatan

- Di teks PDF Tabel 4, kolom perkotaan dan perdesaan berpasangan per baris, bukan per komoditas; karena itu nilai dipasangkan dari kalimat narasi BPS dan diperiksa ke teks.
- Garis kemiskinan per rumah tangga (Tabel 10) berlaku untuk rumah tangga miskin, bukan rumah tangga umum.
