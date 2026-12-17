"""Unduh BRS BPS No. 80/2026 (Profil Kemiskinan Maret 2026) dan ekstrak teksnya, untuk Edisi 021.

Tautan unduh ada di halaman BRS bps.go.id (tombol "Unduh Berita Resmi Statistik"); halaman itu tidak bisa dibuka langsung
dari lingkungan pembuat edisi ini (HTTP 403 dari curl), jadi tautan webapi.bps.go.id/download.php diambil lewat
fetch halaman, lalu diunduh dengan User-Agent browser. Tautan bertoken bisa kedaluwarsa: ambil ulang dari halaman
https://www.bps.go.id/id/pressrelease/2026/08/05/2594/persentase-penduduk-miskin-maret-2026-turun-menjadi-8-07-persen-.html
Skrip idempoten. Jalankan dari folder edisi: python3 tools/data_scraping.py
"""
from datetime import date
from pathlib import Path

import requests

MENTAH = Path(__file__).resolve().parents[1] / "data" / "mentah"
PDF = MENTAH / "brs-80-2026-profil-kemiskinan-maret-2026.pdf"
TEKS = MENTAH / "brs-80-2026-teks.txt"
# Isi dengan tautan "Unduh Berita Resmi Statistik" terbaru dari halaman BRS bila berkas belum ada.
URL = ""


def main():
    MENTAH.mkdir(parents=True, exist_ok=True)
    if not PDF.exists():
        assert URL, "isi URL unduhan dari halaman BRS BPS"
        r = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"}, timeout=120)
        r.raise_for_status()
        assert r.content[:4] == b"%PDF"
        PDF.write_bytes(r.content)
    if not TEKS.exists():
        import pdfplumber

        with pdfplumber.open(PDF) as p:
            TEKS.write_text("".join(f"\n=====HALAMAN {i + 1}=====\n" + (pg.extract_text() or "") for i, pg in enumerate(p.pages)), encoding="utf-8")
    (MENTAH.parent / "tanggal-unduh.txt").write_text(date.today().isoformat() + "\n")


if __name__ == "__main__":
    main()
