"""Menyalin data PHK Kemnaker (Satu Data Kemnaker, JKP) ke CSV untuk Edisi 025.

KEJUJURAN SUMBER: portal https://satudata.kemnaker.go.id/data/kumpulan-data/4115 adalah aplikasi web (SPA) yang tidak
menyediakan API publik yang dapat kami panggil, dan halamannya tidak memuat angka saat diambil dari lingkungan kerja ini.
Angka di bawah DIKETIK dari kutipan data Kemnaker (publikasi 6 Desember 2026, pengambilan data 30 November 2026 pukul 23.59.59 WIB)
oleh media berikut, yang saling cocok: Swara Indonesia Raya (6 Des 2026), Dataloka (8 Des 2026), Radar Cirebon (8 Des 2026),
Mediakompeten (6 Des 2026), dan Databoks Katadata (8 Des 2026). Skrip ini memeriksa konsistensi internal (jumlah bulanan = 80.801;
jumlah provinsi = 80.801 dikurangi sisa kecil), bukan keaslian angka. Verifikasi ke portal Kemnaker sangat dianjurkan.

Jalankan dari folder edisi: python3 tools/transkripsi.py
"""
import csv
from datetime import date
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TOTAL = 80_801
BULAN = [("2026-01", 5937), ("2026-02", 7901), ("2026-03", 7205), ("2026-04", 8780), ("2026-05", 9661), ("2026-06", 10635),
         ("2026-07", 9070), ("2026-08", 10322), ("2026-09", 6331), ("2026-10", 4499), ("2026-11", 460)]
# status data menurut Kemnaker: Jan-Jun "sementara", Jul-Nov "sangat sementara" (laporan masuk dengan jeda setelah PHK; bulan terbaru paling tidak lengkap)
PROVINSI = {
    "Jawa Barat": 16764, "Banten": 10197, "Jawa Tengah": 7760, "Jawa Timur": 7054, "DKI Jakarta": 6226, "Kalimantan Timur": 4561,
    "Sumatera Utara": 3891, "Kalimantan Selatan": 3723, "Sulawesi Tengah": 3101, "Sulawesi Selatan": 2997, "Sumatera Selatan": 2734,
    "Sulawesi Tenggara": 1358, "Kalimantan Barat": 1239, "Riau": 1204, "Jambi": 1115, "Sumatera Barat": 891, "DI Yogyakarta": 781,
    "Kalimantan Tengah": 769, "Lampung": 677, "Kepulauan Riau": 553, "Bali": 466, "Sulawesi Utara": 395, "Aceh": 354, "Bengkulu": 283,
    "Nusa Tenggara Barat": 272, "Kalimantan Utara": 259, "Kepulauan Bangka Belitung": 257, "Maluku Utara": 174, "Nusa Tenggara Timur": 171,
    "Papua Barat": 135, "Sulawesi Barat": 133, "Papua": 132, "Maluku": 100, "Gorontalo": 73,
}
# Publikasi sebelumnya (Januari-Oktober 2026), dari Mediakompeten (mengutip Kemnaker): 72.336 orang
JAN_OKT = 72_336


def main():
    assert sum(v for _, v in BULAN) == TOTAL
    sisa = TOTAL - sum(PROVINSI.values())
    assert 0 <= sisa <= 10, sisa  # provinsi baru (mis. Papua Tengah/Selatan/Pegunungan/Barat Daya) tidak tercantum di kutipan media
    with open(DATA / "kemnaker-phk-bulanan-2026.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["bulan", "pekerja_lapor_phk_jkp", "status_data"])
        for b, v in BULAN:
            w.writerow([b, v, "sementara" if b <= "2026-06" else "sangat_sementara"])
    with open(DATA / "kemnaker-phk-provinsi-jan-nov-2026.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["provinsi", "pekerja_lapor_phk_jkp"])
        for p, v in sorted(PROVINSI.items(), key=lambda x: -x[1]):
            w.writerow([p, v])
    (DATA / "kemnaker-ringkasan.txt").write_text(f"total_jan_nov_2026={TOTAL}\ntotal_jan_okt_2026_publikasi_sebelumnya={JAN_OKT}\nsisa_provinsi_tak_tercantum={sisa}\n", encoding="utf-8")
    (DATA / "tanggal-unduh.txt").write_text(date.today().isoformat() + "\n")


if __name__ == "__main__":
    main()
