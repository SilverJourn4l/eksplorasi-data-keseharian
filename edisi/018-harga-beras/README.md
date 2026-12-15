# Beras 2026: harga naik, panen menyusut. Seberapa besar, dan apakah keduanya berhubungan?

**Ringkasnya.** Menurut Badan Pusat Statistik (BPS), dalam setahun sampai November 2026 harga beras di penggilingan naik **13,0% untuk beras premium (jadi Rp15.313 per kg)** dan **7,4% untuk beras medium (Rp14.166 per kg)**. Pada saat yang sama luas panen padi menyusut: Oktober 2026 hanya 0,65 juta hektare, **turun 25%** dari Oktober 2025. BPS memperkirakan produksi beras setahun 2026 sebesar 33,04 juta ton, turun 4,8% dari 2025, dan seluruh penurunannya terjadi pada September-Desember. Namun harga sudah naik dengan laju yang hampir sama sejak awal tahun, **jauh sebelum panen menyusut**. Jadi penyusutan panen tidak bisa dijadikan penjelasan atas kenaikan harga sampai saat ini. Yang bisa dikatakan: panen yang menyusut adalah risiko bagi harga beberapa bulan ke depan, bukan penyebab kenaikan yang sudah terjadi.

## Latar Belakang

Awal Desember 2026 BPS merilis tiga laporan yang saling berkaitan: harga beras di penggilingan, luas panen dan produksi padi, dan inflasi November. Berita yang mengikutinya menyambungkan semuanya: "panen menyusut karena El Nino, harga beras naik". Edisi ini memeriksa dua hal yang bisa diukur dari angka resmi: (1) seberapa besar kenaikan harga beras dan penurunan panen, dan (2) apakah urutan waktunya cocok dengan cerita "panen turun, maka harga naik".

Edisi ini menggantikan rencana awal tentang bantuan beras, karena data penyaluran bantuan dan survei pengeluaran rumah tangga tidak dapat diunduh. Data yang dipakai di sini semuanya diunduh langsung dari BPS.

Beberapa istilah: **penggilingan** adalah tempat gabah digiling menjadi beras; harga di sini adalah harga jual beras dari penggilingan, bukan harga di warung. **Beras premium** dan **medium** adalah dua kelompok mutu. **Luas panen** adalah luas sawah yang dipanen pada bulan itu. **Angka sementara** masih bisa berubah; **angka potensi** adalah perkiraan BPS untuk bulan yang belum dipanen.

## Data & Metode

Semua angka berasal dari tiga Berita Resmi Statistik (BRS) BPS yang terbit 1 Desember 2026, diunduh langsung dari bps.go.id pada 14 Desember 2026 dan disimpan di `data/mentah/`:

- **Luas panen dan produksi padi** (BRS No. 122/12/Th. XXIX): luas panen dan produksi beras per bulan, 2025 dan 2026 (2024 dihitung mundur dari selisih yang dicatat BPS). Dasarnya survei foto lahan sawah di sekitar 31 ribu petak lahan (Survei Kerangka Sampel Area) [1].
- **Nilai Tukar Petani November 2026** (BRS No. 117/12/Th. XXIX): rata-rata harga beras di penggilingan menurut mutu, November 2025 sampai November 2026 [2].
- **Inflasi November 2026** (BRS No. 115/12/Th. XXIX): sumbangan beras pada inflasi tahunan [3].

Kode membaca tabel langsung dari teks PDF, lalu memeriksa: jumlah bulanan sama dengan total tahunan BPS, persen perubahan sama dengan yang dihitung ulang, dan angka potensi November-Januari sama dengan kutipan BPS (3,72 juta ton, turun 25,29%). Pemeriksaan harga menemukan **satu angka di tabel BPS yang tidak cocok dengan harganya sendiri** (lihat Batasan); persen kenaikan di edisi ini selalu dihitung ulang dari harga dalam rupiah.

Hitungannya hanya perbandingan dan persentase. Tidak ada model dan tidak ada uji statistik; deret harganya hanya 13 bulan, terlalu pendek untuk mengukur hubungan dengan panen secara statistik.

## Hasil 1: seberapa mahal beras sekarang

![Harga beras di penggilingan, November 2025-November 2026](gambar/01-harga-beras.png)

| Harga di penggilingan | Nov 2025 | Nov 2026 | Naik |
|---|---|---|---|
| Beras premium | Rp13.550 | Rp15.313 | **13,0%** |
| Beras medium | Rp13.195 | Rp14.166 | **7,4%** |
| Rata-rata semua mutu | Rp13.320 | Rp14.471 | 8,6% |

Dua hal menonjol. **Pertama, kenaikannya terus-menerus**: harga rata-rata naik di 11 dari 12 bulan sejak Desember 2025 (turun hanya pada Februari, 0,33%). **Kedua, selisih premium dengan medium melebar** dari Rp355 menjadi Rp1.147 per kg, yaitu 3,2 kali lipat. Premium naik lebih cepat, jadi kenaikan 13% tidak dirasakan sama oleh semua pembeli.

Di tingkat konsumen, beras menyumbang 0,20 poin dari inflasi tahunan November 2026 yang 3,01%, atau sekitar seperlima belas. Komoditas lain yang paling besar menyumbang adalah cabai rawit (0,22 poin).

## Hasil 2: seberapa besar panen menyusut, dan kapan

![Luas panen padi per bulan, 2024-2026](gambar/02-luas-panen-bulanan.png)

Luas panen bulan Oktober 2026 adalah 0,65 juta hektare, turun 25,04% dari 0,86 juta hektare pada Oktober 2025. Penurunan itu **baru muncul pada akhir tahun**: Januari sampai Agustus, produksi beras 2026 hampir persis sama dengan 2025 (+0,12% pada Januari-April dan +0,02% pada Mei-Agustus).

![Perubahan produksi beras 2026 dibanding 2025 menurut musim tanam](gambar/03-produksi-per-musim.png)

| Periode | Produksi beras 2026 dibanding 2025 |
|---|---|
| Januari-April | +0,12% |
| Mei-Agustus | +0,02% |
| September-Desember (sebagian perkiraan) | **-17,76%** (turun 1,67 juta ton) |
| Setahun 2026 (perkiraan BPS) | 33,04 juta ton, **-4,77%** (turun 1,65 juta ton) |

Dua catatan agar angka ini tidak salah baca. Pertama, 2025 adalah tahun yang luar biasa baik: produksi beras naik 13,3% dari 2024. Karena itu 2026 yang turun 4,8% masih **7,9% lebih tinggi daripada 2024** (30,62 juta ton). Kedua, angka September-Oktober masih sementara dan November-Desember masih perkiraan. Untuk November 2026 sampai Januari 2027, BPS memperkirakan produksi beras 3,72 juta ton, **turun 25,29%** dari periode yang sama setahun sebelumnya (4,98 juta ton).

## Hasil 3: apakah panen yang menyusut menjelaskan kenaikan harga?

Dari angka di atas, **belum**. Urutan waktunya tidak cocok dengan cerita "panen turun, lalu harga naik":

- Harga rata-rata naik sekitar **0,66% per bulan** dari Desember 2025 sampai Agustus 2026, ketika produksi beras bulanan masih sama dengan tahun lalu.
- Dari Agustus sampai November 2026, ketika panen mulai menyusut, harga naik sekitar **0,60% per bulan**: sama lajunya, bahkan sedikit lebih lambat.

Jadi kenaikan harga sudah berjalan sepanjang tahun, tidak mempercepat saat panen turun. Alasan yang mungkin ada banyak, misalnya kebijakan harga, biaya, mutu, stok, impor, atau panen yang turun lebih awal di sebagian daerah, tetapi **tidak satu pun diuji di edisi ini**. Yang ditunjukkan data hanyalah bahwa penurunan panen September-Desember 2026 belum terlihat di harga penggilingan sampai November, dan perkiraan panen November-Januari yang turun seperempat adalah hal yang patut diawasi.

## Pembahasan

Cerita yang beredar menggabungkan dua hal yang berjalan berbeda: harga beras naik sepanjang tahun, sedangkan panen baru turun belakangan. Menurut BPS yang dikutip media, penurunan panen dipengaruhi El Nino yang tahun ini diperkirakan lebih kuat daripada 2023 (pernyataan ini disampaikan di konferensi pers, bukan di teks laporan; Edisi 015 membahas El Nino dan kebakaran lahan). Kalau panen November-Januari benar turun seperempat, tekanan ke harga bisa muncul di bulan-bulan ke depan, tetapi menurut kutipan media, BPS menolak memperkirakan harga karena hanya mencatat kondisi saat pencacahan.

Perlu dibedakan juga dua jenis pembaca. Untuk pembeli beras medium, kenaikan setahun 7,4% lebih dari dua kali inflasi umum (3,01%). Untuk pembeli premium, 13% dengan selisih yang makin lebar. Angka rata-rata 8,6% menyembunyikan perbedaan ini.

## Batasan

- **Hanya harga di penggilingan.** Harga eceran di pasar dan harga yang dibayar konsumen tidak dianalisis. Stok pemerintah (Bulog), impor, dan penyaluran bantuan pangan tidak ada di data ini.
- **Deret harga hanya 13 bulan**, jadi tidak bisa menguji hubungan harga dan panen secara statistik. Hasil 3 hanya membandingkan laju kenaikan sebelum dan sesudah panen menyusut.
- **Angka panen sebagian belum final.** September-Oktober 2026 adalah angka sementara, November-Desember 2026 dan Januari 2027 adalah angka potensi. Hasilnya dapat berubah pada rilis berikutnya.
- **Satu angka di tabel harga BPS tidak konsisten.** Di Tabel 7 BRS No. 117, perubahan harga rata-rata Juni 2026 tertulis 0,50%, padahal dari harganya sendiri (Rp13.765 ke Rp13.898) seharusnya 0,97%. Angka harga dalam rupiah konsisten dengan kenaikan setahun yang ditulis BPS (13,01%, 7,36%, 8,64%), jadi edisi ini memakai harga dan menghitung ulang persennya. Selisih kecil (sampai 0,03 poin) pada bulan lain adalah pembulatan.
- **Perubahan cara survei harga.** Mulai 2026 survei harga beras di penggilingan digabung ke Survei Harga Produsen. BPS menyatakan cakupannya tetap 33 provinsi, tetapi perbandingan dengan November 2025 bisa terpengaruh perubahan metode.
- **Penyebab tidak diuji.** El Nino, cuaca, kebijakan, dan biaya produksi tidak dianalisis; pernyataan tentang El Nino berasal dari kutipan media atas konferensi pers BPS.
- **Perkiraan produksi dari survei foto lahan**, bukan penimbangan hasil panen; BPS mengonversi gabah ke beras dengan angka konversi tertentu.

## Kesimpulan

Dalam setahun, harga beras di penggilingan naik 13,0% (premium) dan 7,4% (medium), dengan selisih antar mutu yang melebar. Panen padi menyusut tajam sejak September 2026 (Oktober -25%), dan produksi beras setahun diperkirakan turun 4,8% dari 2025, tetapi masih 7,9% di atas 2024. Karena harga sudah naik dengan laju yang sama sebelum panen menyusut, penurunan panen belum bisa disebut penyebab kenaikan harga sejauh ini. Perkiraan panen November-Januari yang turun seperempat adalah risiko untuk harga ke depan, yang baru bisa dinilai saat data bulan-bulan berikutnya terbit.

## Referensi

[1] BPS, Berita Resmi Statistik No. 122/12/Th. XXIX, 1 Desember 2026: *Luas Panen dan Produksi Padi di Indonesia (Hasil KSA Amatan Oktober 2026)*. bps.go.id/id/pressrelease/2026/12/01/168607/, diakses 14 Desember 2026.
[2] BPS, Berita Resmi Statistik No. 117/12/Th. XXIX, 1 Desember 2026: *Perkembangan Nilai Tukar Petani November 2026* (Tabel 7, harga beras di penggilingan). bps.go.id/id/pressrelease/2026/12/01/171165/, diakses 14 Desember 2026.
[3] BPS, Berita Resmi Statistik No. 115/12/Th. XXIX, 1 Desember 2026: *Perkembangan Indeks Harga Konsumen November 2026*. bps.go.id/id/pressrelease/2026/12/01/170382/, diakses 14 Desember 2026.
