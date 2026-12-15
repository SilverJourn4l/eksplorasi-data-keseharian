# Data edisi 019: realisasi APBN sampai Oktober 2026

## Sumber

Dokumen utama dari Kementerian Keuangan: *Publikasi Konferensi Pers APBN KiTa November 2026* (konferensi pers 13 November 2026, realisasi s.d. 31 Oktober 2026), diunduh dari media.kemenkeu.go.id pada 15 Desember 2026 (`tanggal-unduh.txt`):

- `mentah/kemenkeu-apbn-kita-nov-2026.pdf`: salinan PDF (39 halaman).
- `mentah/kemenkeu-apbn-kita-nov-2026-teks.txt`: teks hasil ekstraksi PDF (dibuat oleh `tools/data_scraping.py`; penanda `=====PAGE N=====`).

- `mentah/kepgub-dki-1142-2025-ump-2026.pdf` dan `...-teks.txt`: Keputusan Gubernur DKI Jakarta No. 1142 Tahun 2025 (UMP 2026 Rp5.729.876), dipakai sebagai skala hitung. Salinan dari llg-bwi.org (pihak ketiga); angkanya cocok dengan siaran pers Pemprov DKI.

## Berkas hasil

- `kemenkeu-realisasi-apbn-okt.csv`: tabel slide 13 (Rp triliun): APBN 2025 dan 2026, realisasi s.d. 31 Oktober 2025 dan 2026, persen terhadap APBN, dan pertumbuhan. Dibaca otomatis dari teks PDF.
- `kemenkeu-rincian-belanja-okt.csv`: belanja barang, pegawai, modal, bansos, subsidi, dan kompensasi energi (slide 22-24, 27). Diketik dari slide dan diperiksa ke teks PDF.
- `kemenkeu-harga-bbm-okt-2026.csv`: harga jual dan harga keekonomian Pertalite dan Solar, Oktober 2026 (slide 27).
- `metrik-019.json`: angka yang dikutip di README.

## Catatan

- Tiga angka di slide 13 terpecah spasi saat ekstraksi (114,8; 689,1; 595,2) dan diperbaiki oleh kode.
- Bansos 2025 = reguler Rp117,3 T + tidak reguler Rp29,9 T = Rp147,2 T (slide 24), sama dengan tabel slide 22.
- Angka realisasi bersifat sementara. Tautan unduh Kemenkeu bisa berubah; lihat `tools/data_scraping.py`.
- Data publik Kemenkeu; kutip sebagai sumber bila dipakai ulang.
