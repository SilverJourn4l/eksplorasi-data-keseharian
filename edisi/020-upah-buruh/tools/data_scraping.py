"""Unduh BRS BPS No. 113/2026 (Sakernas Agustus 2026) dan ekstrak teksnya, untuk Edisi 020.

bps.go.id memblokir akses langsung dari lingkungan pembuat edisi ini, jadi PDF diambil dari salinan di
cdn.gnfi.net (sama seperti edisi 017). Periksa ulang ke bps.go.id. Angka upah per lapangan usaha, pendidikan,
dan umur (Gambar 12-14) diketik di tools/transkripsi.py setelah halaman 17 dan 19 dirender dan dibaca;
daftar UMP 38 provinsi diketik dari bernas.id dan dicocokkan dengan Kompas, CNBC Indonesia, dan Kabar24.
Skrip idempoten. Jalankan dari folder edisi: python3 tools/data_scraping.py
"""
from datetime import date
from pathlib import Path

import requests

MENTAH = Path(__file__).resolve().parents[1] / "data" / "mentah"
URL = "https://cdn.gnfi.net/goodstats/uploads/publications/files/2026/11/10/kondisi-ketenagakerjaan-indonesia-agustus-2026-YZBKHV4BWW.pdf"
PDF = MENTAH / "brs-113-2026-ketenagakerjaan-agustus-2026.pdf"
TEKS = MENTAH / "brs-113-2026-teks.txt"


def main():
    MENTAH.mkdir(parents=True, exist_ok=True)
    if not PDF.exists():
        r = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"}, timeout=120)
        r.raise_for_status()
        assert r.content[:4] == b"%PDF"
        PDF.write_bytes(r.content)
    if not TEKS.exists():
        import pdfplumber

        with pdfplumber.open(PDF) as p:
            TEKS.write_text("\n\n=====HALAMAN=====\n".join((pg.extract_text() or "") for pg in p.pages), encoding="utf-8")
    (MENTAH.parent / "tanggal-unduh.txt").write_text(date.today().isoformat() + "\n")


if __name__ == "__main__":
    main()
