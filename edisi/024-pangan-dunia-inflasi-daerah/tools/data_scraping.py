"""Unduh data Edisi 024: indeks harga pangan FAO.

Sumber: FAO Food Price Index (FFPI), tabel bulanan resmi (2014-2016 = 100), halaman
https://www.fao.org/worldfoodsituation/foodpricesindex/en/ . Tautan berkas CSV diambil dari halaman itu
(atribut href mengandung "food_price_indices_data.csv"), jadi skrip membaca halaman lebih dulu.

Berkas BRS BPS No. 115/12/Th. XXIX (inflasi November 2026) diunduh manual dari bps.go.id (halaman BRS memuat
tautan unduh bertoken webapi.bps.go.id/download.php); teksnya diekstrak dengan pdfplumber (lihat data/README.md).
Data persen penduduk miskin provinsi disalin dari Edisi 021 (BPS BRS 80/2026).

Jalankan dari folder edisi: python3 tools/data_scraping.py
"""
import html
import re
import time
from datetime import date
from pathlib import Path

import requests

BASE = Path(__file__).resolve().parents[1]
MENTAH = BASE / "data" / "mentah"
HALAMAN = "https://www.fao.org/worldfoodsituation/foodpricesindex/en/"
UA = {"User-Agent": "Mozilla/5.0"}


def get(url, percobaan=5):
    for i in range(percobaan):
        try:
            r = requests.get(url, headers=UA, timeout=90)
            r.raise_for_status()
            return r
        except Exception:
            if i == percobaan - 1:
                raise
            time.sleep(3 * (i + 1))


def main():
    MENTAH.mkdir(parents=True, exist_ok=True)
    h = get(HALAMAN).text
    tautan = re.findall(r'href="([^"]*food_price_indices_data\.csv[^"]*)"', h)
    assert tautan, "tautan CSV FFPI tidak ditemukan di halaman FAO"
    (MENTAH / "fao-food-price-indices-data.csv").write_bytes(get(html.unescape(tautan[0])).content)
    (BASE / "data" / "tanggal-unduh.txt").write_text(date.today().isoformat() + "\n")


if __name__ == "__main__":
    main()
