# Rupiah awal 2027: di kisaran berapa, dan seberapa bisa dipercaya perkiraannya?

**Ringkasnya.** Per 11 Desember 2026 satu dolar AS Rp18.391. Tiga bulan lagi, kurs yang masuk akal ada di antara **Rp17.874 dan Rp19.249** (rentang 80%: dari 10 kali, sekitar 8 kali kurs jatuh di dalam rentang ini). Saya mencoba empat cara menebak kurs yang lebih pintar, dan **tidak satu pun lebih jitu daripada tebakan paling sederhana: "kurs tidak berubah dari hari ini"**. Karena itu jawaban yang jujur untuk "berapa kurs Maret 2027?" adalah sebuah rentang, bukan satu angka.

## Latar Belakang

Rupiah melemah hampir sepanjang 2026: dari Rp16.716 per dolar pada 2 Januari menjadi Rp18.391 pada 11 Desember (melemah 10,0%; 2,5% sejak 1 Oktober). Titik terlemahnya Rp18.412 pada 2 Desember 2026. Wajar kalau orang bertanya, "sampai di mana?"

Pertanyaan itu menggoda karena jawabannya satu angka. Padahal para peneliti sejak 1983 berulang kali menemukan hal yang sama: sulit mengalahkan tebakan "kurs besok sama dengan kurs hari ini" [3]. Edisi ini tidak meramal. Edisi ini menguji tiga hal:

1. Seberapa jauh rupiah biasanya bergerak dalam satu dan tiga bulan?
2. Adakah cara menebak yang sederhana tetapi lebih jitu daripada "kurs tidak berubah"?
3. Kalau tidak ada, rentang berapa yang layak disebut, dan seberapa sering rentang itu benar?

## Data & Metode

**Data.** Kurs dolar AS terhadap rupiah per hari, dari acuan Bank Sentral Eropa (ECB) lewat situs Frankfurter, 4 Januari 1999 sampai 11 Desember 2026 (7.156 hari bursa) [1]. Ditambah tiga hal dari luar negeri yang sering dianggap menggerakkan kurs, dari FRED [2]: suku bunga bank sentral AS, kekuatan dolar terhadap mata uang dunia, dan harga minyak Brent. Catatan penting: ini kurs acuan ECB, bukan kurs JISDOR milik Bank Indonesia, karena situs BI tidak bisa dijangkau saat edisi ini dibuat. Data diunduh 14 Desember 2026 dan disimpan apa adanya di `data/mentah/`.

**Cara menebak yang diuji.** Setiap cara menebak seberapa besar kurs berubah dalam 1 bulan (21 hari bursa) dan 3 bulan (63 hari bursa). Pembandingnya: tebakan "kurs tidak berubah". Empat cara yang diuji:
- **Tren 5 tahun**: gerakan rata-rata lima tahun terakhir diteruskan.
- **Momentum**: kalau 3 bulan terakhir melemah, tebak masih melemah (dan sebaliknya).
- **Penggerak global**: dilihat dari perubahan dolar dunia, suku bunga AS, dan minyak.
- **Gabungan** ketiganya.

**Cara mengujinya.** Seperti ujian ke belakang: mulai 2 Januari 2012, di setiap titik waktu (tiap lima hari bursa), tiap cara menebak hanya boleh memakai data sampai hari itu, lalu hasil tebakannya dibandingkan dengan kenyataan. Dilakukan 761 kali untuk 1 bulan dan 753 kali untuk 3 bulan. Karena periode uji saling tumpang tindih, jumlah pengamatan yang benar-benar terpisah jauh lebih sedikit: sekitar 181 (1 bulan) dan 60 (3 bulan). Perbedaan dinilai dengan uji statistik baku (Diebold-Mariano) [4][5] yang menjawab: apakah selisihnya nyata, atau mungkin kebetulan? Makin kecil nilai p, makin sulit selisih itu disebut kebetulan; p di bawah 0,05 dianggap nyata.

**Rentang.** Dibuat dari seberapa besar kurs berubah dalam lima tahun terakhir. Kejujurannya diperiksa dengan satu pertanyaan: dari seluruh tebakan rentang di masa lalu, berapa persen yang benar-benar memuat kenyataan?

## Hasil 1: seberapa jauh rupiah biasanya bergerak

Sejak 2012, kurs rupiah biasanya bergeser sekitar **2,2%** dalam satu bulan dan **3,6%** dalam tiga bulan (ukuran sebaran: simpangan baku). Dalam 62% dari seluruh jendela satu bulan sejak 2012, rupiah berakhir lebih lemah daripada awalnya. Jadi ada kecenderungan melemah, tetapi tidak cukup kuat untuk dijadikan dasar menebak satu angka, seperti terlihat di bawah.

## Hasil 2: tidak ada cara menebak yang mengalahkan "kurs tidak berubah"

![Seberapa meleset tiap cara menebak dibanding tebakan kurs tidak berubah](gambar/02-uji-model.png)

Cara membaca grafik: angka **1,00** berarti sama melesetnya dengan tebakan "kurs tidak berubah". Di bawah 1 berarti lebih jitu, di atas 1 berarti lebih meleset.

| Cara menebak | 1 bulan | 3 bulan | Selisihnya nyata? (nilai p) |
|---|---|---|---|
| Tren 5 tahun | 1,000 | 0,994 | tidak (0,99 dan 0,87) |
| Momentum 3 bulan | 0,991 | 0,989 | tidak (0,24 dan 0,67) |
| Penggerak global | 1,049 | 1,038 | tidak (0,22 dan 0,47) |
| Gabungan | 1,083 | 1,078 | nyaris (0,051 dan 0,15) |

- **Momentum** sedikit lebih jitu, tetapi selisihnya sangat kecil dan bisa saja kebetulan.
- **Tren 5 tahun** hasilnya praktis sama dengan "kurs tidak berubah".
- **Menambah dolar dunia, suku bunga AS, dan minyak justru memperburuk.** Gabungan semuanya paling meleset: hampir terbukti lebih buruk daripada tidak berbuat apa-apa. Pola ini sama di dua separuh periode (2012-2019 dan 2020-2026).

**Jebakan ketepatan arah.** Tren dan momentum tepat menebak arah (melemah atau menguat) pada 61% sampai 66% kasus. Kedengarannya bagus. Tetapi rupiah memang berakhir lebih lemah pada 62% jendela satu bulan dan 67% jendela tiga bulan, jadi siapa pun yang selalu menebak "melemah" akan sama benarnya. Cara yang paling rumit (gabungan) malah lebih sering salah (53% dan 60% benar).

## Hasil 3: kisaran, dan seberapa jujur kisaran itu

![Kisaran kurs rupiah tiga bulan ke depan](gambar/01-kisaran-rupiah.png)

Karena angka tengah tidak bisa diperbaiki, patokannya kurs terakhir, Rp18.391. Informasi yang bisa dipertanggungjawabkan ada pada lebar rentangnya, dihitung dari seberapa besar kurs berubah dalam lima tahun terakhir:

| Jangka waktu | Rentang 50% | Rentang 80% | Rentang 95% |
|---|---|---|---|
| 1 bulan (sekitar 11 Jan 2027) | 18.323 - 18.650 | **18.078 - 18.816** | 17.764 - 19.011 |
| 3 bulan (sekitar 10 Mar 2027) | 18.326 - 18.960 | **17.874 - 19.249** | 17.543 - 19.485 |

Rentang ini miring ke arah pelemahan (titik tengah 18.490 dan 18.670) karena dalam lima tahun terakhir rupiah memang melemah. Itu catatan sejarah, bukan keyakinan bahwa pelemahan berlanjut.

**Apakah rentangnya jujur?** Diperiksa ke belakang: rentang yang dijanjikan 80% ternyata memuat kenyataan **81,6%** (1 bulan) dan **78,5%** (3 bulan) dari waktu. Rentang 95% memuat **96,1%** dan **95,4%**. Artinya janji rentangnya ditepati. Rentang cara lain (yang mengandaikan bentuk sebaran tertentu) lebih sempit tetapi terlalu sering meleset: yang dijanjikan 95% hanya memuat 91,5% dan 91,2%.

## Pembahasan

Hasil ini sejalan dengan temuan lama para peneliti kurs: untuk satu sampai tiga bulan, hal-hal yang masuk akal menggerakkan kurs (momentum, kekuatan dolar dunia, suku bunga AS, minyak) tidak membuat tebakan lebih jitu, dan cara yang lebih rumit malah cenderung lebih buruk karena ikut menangkap "keributan" acak [3]. Ini **bukan** berarti rupiah bergerak tanpa sebab. Artinya, dari data yang diuji, sebab-sebab itu tidak bisa dipakai menebak angka yang lebih baik daripada "kurs tidak berubah".

Yang tersisa dan berguna adalah ukuran ketidakpastiannya. Bagi siapa pun yang punya kewajiban dalam dolar (cicilan, impor, biaya kuliah), pertanyaan yang tepat bukan "berapa kurs Maret?", melainkan "bagaimana kalau kurs jadi Rp19.250 dalam tiga bulan?" Dalam sejarah uji, kurs melewati batas atas rentang 80% sekitar satu dari sepuluh kali. Lebar rentang tiga bulan (Rp1.375 dari ujung ke ujung) sekitar 7,5% dari kurs hari ini, dan angka ini lebih berguna untuk merencanakan anggaran daripada tebakan satu angka.

## Batasan

- Kurs yang dipakai adalah acuan ECB (sekali sehari), bukan JISDOR Bank Indonesia. Selisihnya kecil, tetapi belum diukur karena berkas JISDOR belum ada. Notebook menyediakan sel pemeriksaan bila Anda menaruh `data/mentah/jisdor.csv`.
- Faktor dalam negeri (BI-Rate, inflasi, cadangan devisa, defisit anggaran, arus modal asing) **tidak diuji** karena datanya tidak bisa dijangkau. Kesimpulan "tidak ada yang menang" hanya berlaku untuk empat cara yang diuji.
- Pengamatan yang benar-benar terpisah sedikit (sekitar 181 dan 60), jadi uji ini kurang peka untuk keunggulan kecil. Hasil "tidak terbukti lebih baik" **tidak sama** dengan "terbukti sama".
- Setiap cara menebak dipilih satu bentuk sebelum melihat hasil dan tidak disetel. Bentuk lain mungkin berbeda.
- Lima tahun terakhir rupiah melemah, jadi rentang agak condong ke atas. Bila periode itu tidak berulang, rentangnya agak bergeser.
- Tidak ada data yang bisa meramalkan peristiwa tunggal (keputusan kebijakan, gejolak politik, krisis dunia). Ini bukan saran investasi.

## Kesimpulan

Rupiah di Rp18.391 per dolar AS, titik terlemah dalam seri sejak 1999. Tiga bulan lagi, rentang 80% adalah Rp17.874 sampai Rp19.249. Tidak ada cara menebak sederhana yang diuji (tren, momentum, dolar dunia, atau gabungannya) yang lebih jitu daripada anggapan "kurs tidak berubah", sehingga jawaban jujur untuk "berapa kurs Maret 2027?" adalah sebuah rentang. Rentang itu, pada uji ke belakang 2012-2026, benar sesuai janjinya (78,5% sampai 96,1%, tergantung tingkatnya).

## Referensi

[1] Kurs acuan ECB USD/IDR lewat Frankfurter (api.frankfurter.dev), 4 Januari 1999 - 11 Desember 2026, diakses 14 Desember 2026.
[2] FRED, Federal Reserve Bank of St. Louis: DFF (suku bunga dana federal efektif), DTWEXBGS (indeks dolar berbobot perdagangan, kelompok luas), DCOILBRENTEU (harga minyak Brent), diakses 14 Desember 2026.
[3] Meese, R. A. dan Rogoff, K. (1983). Empirical exchange rate models of the seventies: do they fit out of sample? *Journal of International Economics*, 14(1-2), 3-24.
[4] Diebold, F. X. dan Mariano, R. S. (1995). Comparing predictive accuracy. *Journal of Business & Economic Statistics*, 13(3), 253-263.
[5] Harvey, D., Leybourne, S. dan Newbold, P. (1997). Testing the equality of prediction mean squared errors. *International Journal of Forecasting*, 13(2), 281-291.
