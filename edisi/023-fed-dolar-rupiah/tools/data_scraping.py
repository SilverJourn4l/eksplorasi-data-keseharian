"""Unduh data Edisi 023: suku bunga Fed, indeks dolar, imbal hasil obligasi AS, Brent, dan kurs rupiah.

Sumber (publik, tanpa kunci):
- Suku bunga efektif Federal Funds (DFF), indeks dolar AS berbobot perdagangan kelompok luas (DTWEXBGS),
  imbal hasil obligasi AS tenor 10 tahun (DGS10), harga Brent (DCOILBRENTEU): Federal Reserve dan EIA lewat FRED.
- Kurs terhadap dolar AS (IDR dan mata uang pembanding): kurs acuan Bank Sentral Eropa lewat Frankfurter.
  Ini BUKAN JISDOR Bank Indonesia (situs BI tidak terjangkau dari lingkungan pembuat edisi ini).

Jalankan dari folder edisi: python3 tools/data_scraping.py
"""
import json
import time
from datetime import date
from pathlib import Path

import pandas as pd
import requests

BASE = Path(__file__).resolve().parents[1]
MENTAH = BASE / "data" / "mentah"
FRED = ["DFF", "DTWEXBGS", "DGS10", "DCOILBRENTEU"]
PEMBANDING = ["IDR", "INR", "MYR", "PHP", "THB", "KRW", "SGD", "CNY", "BRL", "MXN", "ZAR", "TRY", "JPY", "EUR"]


def get(url, percobaan=5):
    """FRED kadang lambat atau menolak User-Agent khusus: pakai requests dengan header bawaan dan ulangi bila gagal."""
    for i in range(percobaan):
        try:
            r = requests.get(url, timeout=60)
            r.raise_for_status()
            return r.content
        except Exception:
            if i == percobaan - 1:
                raise
            time.sleep(3 * (i + 1))


def main():
    MENTAH.mkdir(parents=True, exist_ok=True)
    for s in FRED:
        (MENTAH / f"fred-{s.lower()}.csv").write_bytes(get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={s}&cosd=2024-01-01"))
    # IDR sejak 1999 (untuk pernyataan "tertinggi sejak 1999") dan mata uang pembanding sejak 2024
    idr = {}
    for a, b in [("1999-01-04", "2007-12-31"), ("2008-01-01", "2016-12-31"), ("2017-01-01", "2026-12-31")]:
        idr.update({k: v["IDR"] for k, v in json.loads(get(f"https://api.frankfurter.dev/v1/{a}..{b}?base=USD&symbols=IDR"))["rates"].items()})
    pd.Series(idr, name="idr_per_usd").sort_index().rename_axis("tanggal").to_csv(MENTAH / "frankfurter-usd-idr-sejak-1999.csv")
    r = json.loads(get("https://api.frankfurter.dev/v1/2024-01-01..2026-12-31?base=USD&symbols=" + ",".join(PEMBANDING)))["rates"]
    pd.DataFrame(r).T.sort_index().rename_axis("tanggal").to_csv(MENTAH / "frankfurter-pembanding-sejak-2024.csv")
    (BASE / "data" / "tanggal-unduh.txt").write_text(date.today().isoformat() + "\n")


if __name__ == "__main__":
    main()
