# Harga pangan dunia naik 5,4% setahun, tetapi inflasi Sulawesi Utara 7,47% dan Jakarta 2,26%: kenapa beda jauh?

**Ringkasnya.** Indeks harga pangan dunia Organisasi Pangan dan Pertanian PBB (FAO) pada November 2026 adalah 132,0: **naik 5,4% dari November 2025**, turun 1,3% dari Oktober, dan masih 18% di bawah puncak Maret 2022 (160,2). Di Indonesia, Badan Pusat Statistik (BPS) mencatat inflasi tahunan November 2026 sebesar 3,01%, tetapi di tingkat provinsi rentangnya lebar: **DKI Jakarta 2,26% sampai Sulawesi Utara 7,47%, 3,3 kali lipat**. Seluruh 38 provinsi mengalami inflasi; median 3,59%, dan 16 provinsi di atas 4%. Enam provinsi di Jawa semuanya tidak lebih dari 2,80%, sedangkan 22 provinsi di luar Jawa dan Sumatera punya median 4,32%. Penyumbang terbesar inflasi nasional adalah kelompok makanan, minuman, dan tembakau (1,32 dari 3,01 poin), dan pangan bergejolak (cabai, beras, tomat) 5,23%, dua kali lipat inflasi inti (2,41%). Edisi ini menunjukkan sebarannya; ia tidak menjelaskan sebab tiap provinsi.

## Latar Belakang

Isu pangan hampir selalu dibahas sebagai angka nasional, padahal harga cabai di Manado, beras di Jayapura, dan ayam di Jakarta tidak bergerak bersama. Untuk melihat jarak itu kami memakai dua data resmi: indeks pangan dunia (FAO) sebagai latar global, dan inflasi BPS per provinsi sebagai potret domestik.

Istilah: **Inflasi tahunan (year-on-year)** adalah kenaikan indeks harga konsumen dibanding bulan yang sama tahun lalu. **Inflasi inti** tidak memasukkan harga pangan bergejolak dan harga yang diatur pemerintah. **Harga bergejolak** adalah kelompok pangan yang naik-turunnya tajam (cabai, bawang, daging, beras). **Andil** adalah sumbangan satu komponen terhadap inflasi umum, dalam poin persentase.

## Data & Metode

- Indeks harga pangan FAO (FFPI, 2014–2016 = 100), bulanan sejak 1990 [1]. Berkas CSV resmi diunduh dengan `tools/data_scraping.py`; data sampai November 2026.
- BPS, Berita Resmi Statistik No. 115/12/Th. XXIX, 1 Desember 2026, Perkembangan Indeks Harga Konsumen November 2026 [2]. Inflasi 38 provinsi (Tabel 3–5) dan komponen inflasi dibaca kode dari teks PDF.
- Persen penduduk miskin provinsi Maret 2026: BPS BRS 80/2026 [3] (Edisi 021).

Kode memeriksa jumlah provinsi (38), nilai ekstrem sama dengan narasi BPS (Sulawesi Utara 7,47%; DKI Jakarta 2,26%), jumlah andil komponen (1,54 + 0,61 + 0,86 = 3,01), dan kecocokan nama provinsi dengan data kemiskinan. Ukuran yang dipakai: median, kuartil, dan korelasi peringkat Spearman, semuanya deskriptif.

## Hasil 1: harga pangan dunia

![Indeks harga pangan FAO](gambar/01-harga-pangan-dunia.png)

Indeks FAO November 2026 132,0, naik 5,4% setahun (November 2025: 125,2). Turun dari 133,7 pada Oktober (−1,3%). Puncak seri adalah 160,2 pada Maret 2022. Subindeksnya berbeda-beda, dari bulan November 2025 ke November 2026: **gula +23,6%, minyak nabati +20,2% (198,3), serealia +7,6%, daging −0,6%, produk susu −12,1%**. Jadi kenaikan pangan dunia bukan merata: minyak goreng dan gula naik tajam, sedangkan susu turun.

## Hasil 2: inflasi di 38 provinsi

![Inflasi November 2026 per provinsi](gambar/02-inflasi-provinsi.png)

Seluruh provinsi mengalami inflasi tahunan. Terendah DKI Jakarta (2,26%), Banten (2,44%), Nusa Tenggara Timur (2,46%), Kalimantan Utara (2,51%), dan Jawa Barat (2,65%). Tertinggi Sulawesi Utara (7,47%), Papua Pegunungan (7,13%), Papua Selatan (6,47%), Aceh (5,54%), dan Papua Barat (5,14%). Median provinsi 3,59% (kuartil 2,78% dan 4,63%); 27 provinsi di atas angka nasional dan 16 di atas 4%. Menurut wilayah: Jawa median 2,66% (2,26–2,80), Sumatera 3,56% (2,77–5,54), luar Jawa dan Sumatera 4,32% (2,46–7,47). Di tingkat kabupaten/kota, BPS mencatat rentang 1,47% (Berau) sampai 8,84% (Minahasa Utara).

Tinggi-rendahnya angka tahunan tidak berarti harga sedang naik cepat sekarang. Sulawesi Utara justru **deflasi 0,96% secara bulanan** (November dibanding Oktober), sedangkan 21 dari 38 provinsi deflasi bulanan. Angka tahunan memuat 12 bulan, jadi kenaikan beberapa bulan sebelumnya masih tercatat (korelasi peringkat inflasi tahunan dan bulanan antarprovinsi hanya 0,06). Menurut BPS Sulawesi Utara (lewat media), penurunan harga cabai rawit, tomat, dan kangkung yang pasokannya meningkat menahan inflasi bulanan; kami tidak memverifikasi rinciannya dari BRS provinsi.

## Hasil 3: dari mana inflasi nasional berasal

![Komponen inflasi November 2026](gambar/03-komponen-inflasi.png)

Dari inflasi nasional 3,01%: inflasi inti 2,41% (sumbangan 1,54 poin), harga diatur pemerintah 3,14% (0,61 poin), dan harga bergejolak 5,23% (0,86 poin). Kelompok makanan, minuman, dan tembakau mengalami inflasi 4,52% dengan andil 1,32 poin, atau 44% dari inflasi umum. Komoditas yang dominan memberi andil: cabai rawit, beras, ikan segar, minyak goreng, tomat, rokok kretek mesin, cabai merah, dan daging sapi; sedangkan telur ayam ras, bawang merah, kelapa, wortel, dan bawang putih memberi andil deflasi. Kenaikan minyak nabati dunia (+20,2%) sejalan dengan minyak goreng sebagai salah satu penyumbang, tetapi tanpa data harga domestik kami tidak bisa mengukur pengaruhnya.

## Hasil 4: apakah provinsi dengan inflasi tinggi lebih miskin?

Korelasi peringkat antara inflasi tahunan dan persen penduduk miskin Maret 2026 antarprovinsi: **rho = 0,31** (n = 38), korelasi positif yang lemah. Dari sebelas provinsi dengan inflasi di atas 4,5%, delapan memiliki kemiskinan di atas 10%: Aceh (12,3%), Sulawesi Tenggara (10,0%), Gorontalo (12,2%), dan lima provinsi Papua (Papua Barat 18,7%, Papua Barat Daya 16,5%, Papua Selatan 18,5%, Papua Tengah 30,4%, Papua Pegunungan 26,3%). Tiga lainnya rendah kemiskinan: Sulawesi Utara (6,3%), Kalimantan Tengah (5,1%), dan Maluku Utara (5,8%). Rata-rata persen miskin 12,2% di provinsi di atas median inflasi dan 8,0% di bawahnya. Kelompok yang dominan di sini adalah provinsi-provinsi Papua; tanpa mereka hubungan ini kemungkinan jauh lebih lemah, dan data ini tidak menunjukkan arah sebab-akibat.

## Pembahasan

Pertama, **pangan dunia bukan penjelasan utama jarak antarprovinsi**. Indeks FAO satu angka untuk seluruh dunia, sedangkan inflasi Jakarta dan Manado berbeda 5 poin persentase; perbedaan itu tentu berasal dari faktor setempat (pasokan, jarak, angkutan, musim, dasar harga tahun lalu). Kedua, **bagian terbesar inflasi nasional adalah pangan**, dan pangan bergejolak bergerak lebih cepat daripada harga lain. Ketiga, **provinsi di luar Jawa memikul inflasi lebih tinggi** (median 4,32% dibanding 2,66% di Jawa), dan provinsi Papua mendominasi lima provinsi teratas; data ini tidak menjelaskan alasannya, tetapi menunjukkan bahwa satu angka nasional menyembunyikan jarak yang besar.

## Batasan

1. Indeks FAO adalah harga pangan di pasar internasional dalam dolar AS, bukan harga di pasar Indonesia.
2. Inflasi tahunan satu bulan (November 2026) bukan tren; deflasi bulanan di 21 provinsi menunjukkan bahwa angka tahunan memuat kenaikan bulan-bulan sebelumnya.
3. Kami tidak memiliki harga komoditas per provinsi, sehingga sebab perbedaan antarprovinsi tidak diuji.
4. Korelasi dengan kemiskinan (n = 38) deskriptif dan didorong oleh kelompok provinsi Papua.
5. Rincian Sulawesi Utara berasal dari berita yang mengutip BPS provinsi, bukan dari BRS provinsi.
6. Komponen inflasi (inti, diatur pemerintah, bergejolak) mengikuti definisi BPS, yang berbeda dari kelompok pengeluaran.

## Kesimpulan

Harga pangan dunia naik 5,4% dalam setahun, dengan minyak nabati dan gula paling tajam. Di Indonesia, inflasi tahunan 3,01% menyembunyikan rentang 2,26% (Jakarta) sampai 7,47% (Sulawesi Utara), dan provinsi di luar Jawa lebih tinggi daripada provinsi Jawa. Kelompok pangan menyumbang 44% inflasi nasional. Angka nasional dan harga dunia belum cukup menggambarkan apa yang dirasakan di tiap daerah.

## Referensi

Tanggal akses 16 Desember 2026.

1. FAO. *FAO Food Price Index.* https://www.fao.org/worldfoodsituation/foodpricesindex/en/
2. BPS. *Berita Resmi Statistik No. 115/12/Th. XXIX, 1 Desember 2026: Perkembangan Indeks Harga Konsumen November 2026.* https://www.bps.go.id/id/pressrelease/2026/12/01/170382/inflasi-year-on-year--y-on-y--pada-november-2026-sebesar-3-01-persen-.html
3. BPS. *Berita Resmi Statistik No. 80/08/Th. XXIX, 5 Agustus 2026: Profil Kemiskinan di Indonesia Maret 2026.* Lihat Edisi 021.

Kode dan data: `analisis.ipynb`, `tools/`, `data/`.
