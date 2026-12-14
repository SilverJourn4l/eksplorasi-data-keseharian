"""Unduh data Edisi 017: pengangguran anak muda (Sakernas).

Sumber:
1. Berita Resmi Statistik BPS No. 113/11/Th. XXIX, 5 November 2026, "Keadaan
   Ketenagakerjaan Indonesia Agustus 2026" (hasil Sakernas Agustus 2026).
   bps.go.id memblokir akses dari lingkungan pembuat edisi ini (HTTP 403), jadi
   PDF diambil dari salinan di cdn.gnfi.net (GoodStats). Isi tabel dicocokkan
   dengan teks rilis BPS yang dikutip media. Periksa ulang ke bps.go.id.
2. ILOSTAT (rplumber.ilo.org), data Sakernas Indonesia (sumber ILO "BA:510")
   yang diharmonisasi ILO: pengangguran menurut umur, 1990-2024.

Hasil mentah disimpan di data/mentah/. Skrip idempoten.
Jalankan dari folder edisi: python3 tools/data_scraping.py
"""
import io
from datetime import date
from pathlib import Path

import pandas as pd
import requests

BASE = Path(__file__).resolve().parent.parent
MENTAH = BASE / "data" / "mentah"
MENTAH.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (Jurnal Eksplorasi Data Keseharian)"}
BRS_URL = "https://cdn.gnfi.net/goodstats/uploads/publications/files/2026/11/10/kondisi-ketenagakerjaan-indonesia-agustus-2026-YZBKHV4BWW.pdf"
ILO = "https://rplumber.ilo.org/data/indicator/?id={id}&ref_area=IDN&format=.csv"
ILO_IDS = {
    "ilo-pengangguran-umur": "UNE_DEAP_SEX_AGE_RT_A",     # tingkat pengangguran menurut jenis kelamin dan umur
    "ilo-penganggur-jumlah-umur": "UNE_TUNE_SEX_AGE_NB_A",  # jumlah penganggur (ribu)
    "ilo-pengangguran-pendidikan-umur": "UNE_DEAP_SEX_AGE_EDU_RT_A",
}


def brs():
    pdf = MENTAH / "brs-113-2026-ketenagakerjaan-agustus-2026.pdf"
    if not pdf.exists():
        r = requests.get(BRS_URL, headers=UA, timeout=120)
        r.raise_for_status()
        assert r.content[:4] == b"%PDF"
        pdf.write_bytes(r.content)
    txt = MENTAH / "brs-113-2026-teks.txt"
    if not txt.exists():
        import pdfplumber  # hanya diperlukan untuk langkah ini
        with pdfplumber.open(pdf) as p:
            halaman = [(pg.extract_text() or "") for pg in p.pages]
        txt.write_text("\n\n=====HALAMAN=====\n".join(halaman), encoding="utf-8")


def ilo():
    for nama, i in ILO_IDS.items():
        f = MENTAH / f"{nama}.csv"
        if f.exists():
            continue
        r = requests.get(ILO.format(id=i), headers=UA, timeout=120)
        r.raise_for_status()
        pd.read_csv(io.StringIO(r.text)).to_csv(f, index=False)
        print("ilo", nama)


if __name__ == "__main__":
    brs()
    ilo()
    (BASE / "data" / "tanggal-unduh.txt").write_text(date.today().isoformat() + "\n")
    print("selesai")
