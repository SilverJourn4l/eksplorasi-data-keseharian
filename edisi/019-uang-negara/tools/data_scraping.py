"""Unduh slide Konferensi Pers APBN KiTa edisi November 2026 (realisasi APBN s.d. 31 Oktober 2026) dan ekstrak teksnya.

Sumber: Kementerian Keuangan, https://www.kemenkeu.go.id/APBNKITANovember2026 (tombol unduh publikasi).
Juga mengunduh Keputusan Gubernur DKI Jakarta No. 1142 Tahun 2025 (UMP 2026) sebagai skala hitung.
Skrip aman dijalankan ulang: berkas yang sudah ada dilewati.
"""
from datetime import date
from pathlib import Path

import requests

MENTAH = Path(__file__).resolve().parents[1] / "data" / "mentah"
URL = "https://media.kemenkeu.go.id/getmedia/e15f6400-fc1e-4c21-aa7f-903cc971721d/Publikasi-Web-Konpers-APBN-KITA-Nov-2026.pdf?ext=.pdf"
PDF = MENTAH / "kemenkeu-apbn-kita-nov-2026.pdf"
TEKS = MENTAH / "kemenkeu-apbn-kita-nov-2026-teks.txt"


KEPGUB_URL = "https://llg-bwi.org/file_publish/Keputusan%20Gubernur%20(Kepgub%20-%20SK%20Gub)%20Daerah%20Khusus%20Ibukota%20Jakarta%20Nomor%201142%20Tahun%202025%20tentang%20Upah%20Minimum%20Provinsi%20Tahun%202026.pdf"
KEPGUB = MENTAH / "kepgub-dki-1142-2025-ump-2026.pdf"
KEPGUB_TEKS = MENTAH / "kepgub-dki-1142-2025-ump-2026-teks.txt"


def unduh_berkas(url, tujuan, min_byte):
    if tujuan.exists() and tujuan.stat().st_size > min_byte:
        print("lewati (sudah ada):", tujuan.name)
        return
    r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=90)
    assert r.status_code == 200 and r.content[:5] == b"%PDF-", f"bukan PDF (status {r.status_code}); cari tautan baru"
    tujuan.write_bytes(r.content)
    print("unduh:", tujuan.name, len(r.content), "byte")


def unduh():
    unduh_berkas(URL, PDF, 100_000)
    unduh_berkas(KEPGUB_URL, KEPGUB, 50_000)


def ekstrak():
    import pdfplumber

    for pdf, out in ((PDF, TEKS), (KEPGUB, KEPGUB_TEKS)):
        with pdfplumber.open(pdf) as p:
            teks = "".join(f"\n=====PAGE {i + 1}=====\n" + (pg.extract_text() or "") for i, pg in enumerate(p.pages))
        out.write_text(teks, encoding="utf-8")
        print("teks:", out.name, len(teks), "karakter")


if __name__ == "__main__":
    MENTAH.mkdir(parents=True, exist_ok=True)
    unduh()
    ekstrak()
    (MENTAH.parent / "tanggal-unduh.txt").write_text(date.today().isoformat() + "\n")
