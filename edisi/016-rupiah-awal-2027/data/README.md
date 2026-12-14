# Data edisi 016: kurs rupiah dan tiga penggerak global

## Sumber

- **Kurs acuan ECB USD/IDR** lewat Frankfurter (`api.frankfurter.dev`), harian
  sejak 4 Januari 1999 sampai tanggal panen (11 Desember 2026; 7.156 hari
  bursa). Mentah di `mentah/frankfurter-usd-idr.json`. Ini **bukan JISDOR**
  Bank Indonesia: situs BI tidak terjangkau saat edisi ini dibuat.
- **FRED** (Federal Reserve Bank of St. Louis): `DFF` (suku bunga dana federal
  efektif, Federal Reserve), `DTWEXBGS` (indeks dolar berbobot perdagangan,
  kelompok luas, Federal Reserve, sejak 2006), `DCOILBRENTEU` (harga Brent,
  U.S. EIA). Mentah di `mentah/fred-*.csv`.

## Berkas

- `kurs-dan-penggerak.csv`: gabungan keempat seri menurut tanggal kurs; sel
  kosong berarti seri itu belum terbit pada tanggal tersebut (tidak diisi di
  berkas; notebook mengisi maksimal 7 hari ke depan).
- `tanggal-panen.txt` (tanggal terakhir kurs), `tanggal-unduh.txt` (hari unduh).
- `metrik-016.json`: semua angka yang dikutip di README (ditulis notebook).

## Uji silang yang menunggu (opsional)

Taruh `mentah/jisdor.csv` (kolom `tanggal,jisdor`, unduhan resmi situs Bank
Indonesia) lalu jalankan ulang notebook; sel uji silang akan melaporkan selisih
JISDOR terhadap seri ECB.

Lisensi data: layanan publik dikutip untuk analisis dengan atribusi.
