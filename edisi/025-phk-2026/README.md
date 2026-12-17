# 80.801 pekerja melaporkan PHK sepanjang Januari–November 2026: seberapa besar, di mana, dan kenapa angka terbaru tidak boleh dibaca mentah?

**Ringkasnya.** Menurut Kementerian Ketenagakerjaan (Kemnaker), **80.801 pekerja melaporkan pemutusan hubungan kerja (PHK) lewat sistem Jaminan Kehilangan Pekerjaan (JKP) pada Januari sampai November 2026**. Satu dari lima (20,75%) berdomisili di Jawa Barat; lima provinsi (Jawa Barat, Banten, Jawa Tengah, Jawa Timur, DKI Jakarta) menyumbang 59%. Jumlah itu setara 1,09% dari 7,38 juta penganggur Agustus 2026 dan 0,13% dari 62,25 juta pekerja formal. Grafik bulanan tampak turun tajam (Agustus 10.322, September 6.331, Oktober 4.499, November 460), **tetapi itu bukan berarti PHK mereda**: laporan masuk dengan jeda, sehingga bulan-bulan terakhir hampir pasti bertambah. Publikasi Januari–Oktober mencatat 72.336; Januari–November 80.801, tambahan 8.465 padahal November baru 460. Artinya sekitar 8.000 laporan susulan masuk ke bulan-bulan sebelumnya. Edisi ini tidak menyimpulkan penyebab PHK.

## Latar Belakang

PHK adalah isu yang paling dekat dengan dapur rumah tangga, dan angkanya sering berbeda antarsumber karena yang dihitung berbeda: laporan perusahaan, klaim jaminan, atau survei rumah tangga. Edisi ini memakai satu sumber saja, laporan PHK yang masuk ke sistem JKP Kemnaker, dan menaruhnya di samping data ketenagakerjaan BPS (Edisi 020) supaya ukurannya terasa.

Istilah: **PHK** adalah berakhirnya hubungan kerja karena keputusan pemberi kerja atau sebab lain. **JKP** (Jaminan Kehilangan Pekerjaan) adalah program jaminan bagi pekerja formal yang kehilangan pekerjaan. **Data sementara** berarti angka masih dapat berubah karena laporan susulan.

## Data & Metode

- **Kemnaker (Satu Data Kemnaker)**: jumlah pekerja yang melaporkan PHK lewat JKP, per bulan dan per provinsi domisili, pengambilan data 30 November 2026, dipublikasikan 6 Desember 2026. Status data menurut Kemnaker: Januari–Juni sementara, Juli–November sangat sementara.
- **BPS Sakernas Agustus 2026** (BRS 113/11/Th. XXIX): penganggur 7,38 juta, pekerja formal 62,25 juta, angkatan kerja 155,37 juta.

**Penting:** portal Satu Data Kemnaker adalah aplikasi web tanpa API publik yang dapat kami panggil dari lingkungan kerja ini. Angka **diketik dari kutipan media yang saling cocok** (lihat `tools/transkripsi.py`); kode hanya memeriksa konsistensi internal (jumlah bulanan = 80.801, jumlah 34 provinsi berbeda 2 orang dari total). Silakan cocokkan dengan portal Kemnaker.

Analisis: `analisis.ipynb`; hasil angka di `data/metrik-025.json`.

## Hasil

### 1. Per bulan: bulan terakhir menipu

![PHK per bulan](gambar/01-phk-per-bulan.png)

Rata-rata Januari–Agustus 8.689 laporan per bulan, puncak Juni (10.635). Setelah itu turun: 6.331, 4.499, dan 460. Penurunan ini sebagian besar adalah **artefak keterlambatan lapor**. Bukti terbaiknya: dari publikasi Januari–Oktober (72.336) ke Januari–November (80.801) angka naik 8.465, sedangkan November sendiri hanya 460; sekitar 8.000 laporan susulan masuk ke bulan-bulan sebelumnya. Angka antarpublikasi tidak boleh dibandingkan begitu saja, jadi selisih ini hanya petunjuk besarnya revisi, bukan ukuran pastinya.

### 2. Di mana

![PHK per provinsi](gambar/02-phk-provinsi.png)

Jawa Barat 16.764 (20,75%), Banten 10.197 (12,62%), Jawa Tengah 7.760 (9,60%), Jawa Timur 7.054 (8,73%), DKI Jakarta 6.226 (7,71%). Enam provinsi Jawa (termasuk DI Yogyakarta) menyumbang 60,4%. Empat provinsi di luar Jawa dan Sumatera masuk sepuluh besar (Kalimantan Timur, Kalimantan Selatan, Sulawesi Tengah, Sulawesi Selatan; total 17,8%). Empat belas dari 34 provinsi tercantum kurang dari 500 laporan.

### 3. Seberapa terkonsentrasi

![Konsentrasi](gambar/03-konsentrasi-provinsi.png)

Satu provinsi 20,7%, lima provinsi 59,4%, sepuluh provinsi 82,0%. Konsentrasi ini wajar mengikuti letak pekerja formal dan industri, tetapi data ini **tidak dibagi dengan jumlah pekerja per provinsi**, sehingga tidak bisa dikatakan Jawa Barat "lebih rawan" per pekerja.

### Ukuran terhadap data BPS

80.801 pekerja setara 1,09% dari penganggur Agustus 2026 dan 0,052% dari angkatan kerja. Pada Agustus 2026 penganggur berkurang 77 ribu dibanding Agustus 2025 dan TPT 4,75% (Agustus 2025: 4,85%). Dua angka ini berasal dari sumber dan cakupan yang berbeda, jadi tidak boleh dijumlahkan atau dibandingkan sebagai satu seri.

## Pembahasan

Pertama, **angka PHK versi JKP kecil dibanding pasar kerja**, tetapi itu hanya sebagian yang melapor lewat sistem; bukan seluruh PHK. Kedua, **konsentrasi di Jawa, terutama Jawa Barat dan Banten**, menunjukkan bahwa dampaknya sangat terkonsentrasi secara geografis, meskipun data ini tidak memuat sektor atau alasan PHK. Ketiga, **kemiringan turun di bulan terbaru tidak boleh dibaca sebagai membaik**; pembacaan jujur baru mungkin setelah beberapa bulan, ketika laporan susulan masuk.

## Batasan

1. Angka diketik dari kutipan media atas data Kemnaker, bukan diunduh langsung dari portal; perlu diverifikasi.
2. Hanya PHK yang dilaporkan lewat sistem JKP: pekerja informal, pekerja yang tidak terdaftar, dan PHK yang tidak dilaporkan tidak tercantum. Bukan jumlah klaim yang disetujui.
3. Januari–Juni berstatus sementara dan Juli–November sangat sementara; bulan terakhir sangat tidak lengkap.
4. Tidak ada data sektor atau alasan PHK, sehingga penyebabnya (misalnya harga energi atau pelemahan rupiah, lihat Edisi 022 dan 023) **tidak diuji**.
5. Provinsi menurut domisili pekerja, bukan lokasi perusahaan. Dua orang dari total tidak teralokasi ke provinsi yang tercantum.
6. Tidak dibagi dengan jumlah pekerja per provinsi.

## Kesimpulan

80.801 pekerja melaporkan PHK lewat JKP pada Januari–November 2026, 59% di lima provinsi dan 20,75% di Jawa Barat. Penurunan bulanan yang tampak pada bulan-bulan terakhir sebagian besar disebabkan laporan yang belum masuk. Data ini menunjukkan ukuran dan sebaran, bukan penyebab, dan baru dapat dibaca sebagai tren setelah revisi.

## Referensi

Tanggal akses 16 Desember 2026.

1. Kemnaker. *Satu Data Kemnaker: PHK/JKP.* https://satudata.kemnaker.go.id/data/kumpulan-data/4115 (angka dikutip dari Swara Indonesia Raya, Dataloka, Radar Cirebon, Mediakompeten, dan Databoks Katadata, 6–8 Desember 2026).
2. BPS. *Berita Resmi Statistik No. 113/11/Th. XXIX: Keadaan Ketenagakerjaan Indonesia Agustus 2026.* Lihat Edisi 020.

Kode dan data: `analisis.ipynb`, `tools/`, `data/`.
