# Karhutla 2026: seburuk 2015?

**Ringkasnya.** Pada pekan 2-9 Oktober 2026, satelit mencatat **4.621 titik panas** (kemungkinan kebakaran) di daratan Indonesia. Pekan yang sama di 2015 mencatat 4.370, dan biasanya hanya sekitar 146. Tahun 2015 berakhir dengan 2,61 juta hektare hutan dan lahan terbakar. Penyebab besarnya mirip: laut Pasifik sangat hangat (El Nino) dan hujan kemarau 47% di bawah normal (2015: 61%). Jadi **awal Oktober 2026 setara dengan 2015**. Tetapi **luas lahan yang terbakar sepanjang 2026 belum diketahui**, sehingga edisi ini tidak menyebut angka perkiraan luasnya.

## Latar Belakang

Oktober 2026 asap pekat dilaporkan di Kalimantan Tengah dan sekitarnya, dan sebagian pihak mendesak penetapan status bencana nasional. BMKG pada 2 Oktober 2026 menyatakan El Nino Sangat Kuat akan berlangsung sampai awal 2027. Pertanyaannya: apakah tahun ini sama buruknya dengan 2015, tahun kebakaran terbesar dalam satu dekade terakhir?

Edisi ini membandingkan tiga hal yang bisa diperiksa dari data terbuka: titik panas satelit pada pekan yang sama, suhu laut Pasifik, dan hujan musim kemarau. Ukuran yang paling penting, **luas lahan terbakar sepanjang 2026**, belum tersedia utuh (lihat Batasan).

## Data & Metode

**Titik panas.** Data satelit NASA (FIRMS, sensor MODIS): arsip 2015-2024 dan rekaman 7 hari terakhir, yaitu 2-9 Oktober 2026 yang saya ambil pada 9 Oktober 2026 dan disimpan karena tidak bisa diunduh lagi [1]. Hanya titik dengan tingkat keyakinan 80% ke atas dan berada di daratan Indonesia yang dipakai. Perbandingan memakai pekan yang sama (2-9 Oktober) di tiap tahun. Cara pengolahannya ada di `tools/olah_hotspot.py`.

**Luas kebakaran.** Luas tahunan 2015-2025 menurut SiPongi (Kementerian Kehutanan), saya kutip dari pemberitaan dan situs data, bukan diunduh dari SiPongi (sumber per tahun tercatat di `data/mentah/data_karhutla_tahunan.csv`) [2].

**Suhu laut Pasifik.** Indeks ONI dari lembaga cuaca AS (NOAA) [3]: seberapa jauh suhu laut Pasifik tengah menyimpang dari normal, dirata-ratakan Juli-September. Nilai positif tinggi berarti El Nino kuat, yang biasanya membuat kemarau Indonesia lebih kering.

**Hujan.** Data hujan harian dari Open-Meteo (berbasis ERA5, gabungan pengamatan dan model cuaca dunia) di enam titik lahan gambut rawan (Riau, Jambi, Sumatra Selatan, Kalimantan Barat, Kalimantan Tengah, Papua Selatan). Dihitung total Juli-September dibanding normal 1991-2020 [4].

**Hitungan.** Keterkaitan suhu laut dengan luas kebakaran diukur dengan korelasi peringkat (Spearman), p dari 10.000 pengacakan. Kekuatan hubungannya dinyatakan sebagai "tiap suhu naik 1 derajat, luas berlipat berapa kali" lengkap dengan rentang ketidakpastian. Tidak ada model peramalan.

## Hasil 1: titik panas pekan 2-9 Oktober

![Titik panas 2-9 Oktober menurut tahun](gambar/01-titik-panas-oktober.png)

| Tahun | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | **2026** |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Titik panas | 4.370 | 92 | 116 | 820 | 697 | 163 | 81 | 14 | 1.235 | 129 | **4.621** |

2026 menempati peringkat pertama dari 11 tahun, 1,06 kali 2015 dan 31,7 kali nilai tengah 2015-2024 (146). Tiga provinsi menyumbang 72,3%: Kalimantan Tengah 1.447, Sumatra Selatan 1.047, dan Papua 845; berikutnya Kalimantan Barat 268, Papua Barat 179, dan Kalimantan Timur 178.

Ingat bahwa jendelanya hanya delapan hari. Pada 2015, pekan ini baru 9,0% dari seluruh titik panas setahun; sebagian besar (35.042 titik) justru muncul pada September-Oktober.

## Hasil 2: suhu laut dan hujan

![Suhu laut Pasifik Juli-September dan luas kebakaran tahunan, 2015-2025](gambar/02-oni-dan-luas.png)

Selama 2015-2025, suhu laut Pasifik yang lebih hangat berjalan bersama luas kebakaran yang lebih besar: **korelasi 0,79** (skala 0 sampai 1; p = 0,006 dari 11 tahun, jadi sangat kecil kemungkinannya kebetulan). Tiap naik 1 derajat, luas kebakaran sekitar **2,6 kali** (rentang ketidakpastian 95%: 1,9 sampai 4,7 kali). Tahun-tahun besar: 2015 (suhu +1,73; 2,61 juta ha), 2019 (+0,20; 1,65 juta ha), dan 2023 (+1,25; 1,16 juta ha).

Suhu laut 2026 adalah **+2,16**, lebih tinggi daripada semua tahun yang ada di data (-0,78 sampai +1,73). Garis hubungan itu tidak boleh diperpanjang sampai ke sana, karena belum pernah teramati.

![Selisih hujan Juli-September terhadap normal](gambar/03-hujan-kemarau.png)

Hujan Juli-September 2026 rata-rata **47% di bawah normal** di enam titik. Per titik: Kalimantan Tengah -74%, Kalimantan Barat -67%, Sumatra Selatan -64%, Jambi -61%, Papua Selatan -13%, Riau -5%. Pada 2015 rata-ratanya -61%. Dalam 36 tahun data, 2026 termasuk lima kemarau terkering, tetapi bukan yang paling kering. Suhu laut dan kekeringan hampir selalu datang bersamaan (korelasi -0,90), jadi dengan data sebanyak ini keduanya tidak bisa dipisahkan sebagai penyebab.

## Pembahasan

Tiga petunjuk searah: titik panas pekan Oktober setara 2015, laut Pasifik lebih hangat daripada 2015, dan hujan kemarau jauh di bawah normal, terutama di Kalimantan Tengah, Kalimantan Barat, dan Sumatra Selatan. Itu cukup untuk mengatakan bahwa **tekanan api pada awal Oktober 2026 sebanding dengan 2015**. Itu belum cukup untuk mengatakan bahwa **luas yang terbakar akan sebanding**. Alasannya:

1. **Titik panas bukan luas lahan.** Satu titik satelit bisa berupa api kecil atau area luas.
2. **Luas resmi 2026 baru tersedia sampai Juli**: 202.004 hektare menurut SiPongi (diakses 14 Desember 2026) [5]. Sebagian besar titik panas 2015 baru muncul pada September-Oktober, jadi angka Januari-Juli tidak bisa dibandingkan langsung dengan total setahun 2015. Angka Agustus-Desember 2026 belum saya temukan.
3. **Kebijakan dan pengelolaan air gambut sekarang berbeda dari 2015.** Data edisi ini tidak menguji pengaruhnya.

## Batasan

- Hanya 11 tahun data dan hanya tiga tahun besar, jadi rentang ketidakpastiannya lebar. Hubungan suhu laut dan luas kebakaran tidak membuktikan sebab-akibat.
- Suhu laut 2026 di luar rentang data, jadi tidak ada perkiraan luas 2026.
- Jendela 2-9 Oktober hanya delapan hari, dan puncak kebakaran bisa bergeser.
- Titik panas bukan kebakaran yang sudah dipastikan di lapangan. Data arsip dan data rekaman 7 hari sedikit berbeda cara penyaringannya.
- Luas tahunan SiPongi dikutip dari media dan situs data, bukan diunduh langsung dari SiPongi. Angka Januari-Juli 2026 berasal dari kutipan di media dan hasil pencarian web.
- Enam titik hujan dipilih di daerah gambut rawan, bukan seluruh Indonesia.
- Indeks Dipol Samudra Hindia (faktor iklim lain) 2026 belum tersedia pada tanggal pengambilan data.
- Naskah ilmiah versi panjang ada di `naskah/naskah_karhutla.docx`.

## Kesimpulan

Menurut tiga petunjuk yang bisa diperiksa, awal Oktober 2026 setara dengan 2015: 4.621 titik panas dibanding 4.370 pada pekan yang sama, laut Pasifik lebih hangat (+2,16 dibanding +1,73), dan kemarau 47% lebih kering dari normal (2015: 61%). Luas lahan terbakar 2026 sampai Desember belum bisa dibandingkan dengan 2,61 juta hektare pada 2015, karena data resminya belum lengkap.

## Referensi

[1] NASA FIRMS, MODIS C6.1 arsip per negara (Indonesia) 2015-2024 dan data 7 hari Asia Tenggara; rekaman 9 Oktober 2026 (firms.modaps.eosdis.nasa.gov).
[2] KLHK/Kemenhut, SiPongi: luas karhutla tahunan 2015-2025; dikutip dari madaniberkelanjutan.id, dataindonesia.id, Kompas Data, GoodStats (catatan per tahun di `data/mentah/data_karhutla_tahunan.csv`).
[3] NOAA Climate Prediction Center, Oceanic Nino Index (ONI).
[4] Open-Meteo Historical Weather API (data ERA5), enam titik, 1 Januari 1991 - 3 Oktober 2026.
[5] SiPongi Kemenhut, Indikasi Luas Kebakaran: Januari-Juli 2026 = 202.004,30 ha (sipongi.gakkum.kehutanan.go.id; dikutip tirto.id, disway.id); diakses 14 Desember 2026 lewat hasil pencarian web.
