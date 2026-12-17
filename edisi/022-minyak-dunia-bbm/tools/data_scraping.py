"""Unduh data harga minyak dan kurs untuk Edisi 022.

Sumber (publik, tanpa kunci):
- Harga minyak mentah Brent harian (DCOILBRENTEU), U.S. EIA lewat FRED (fred.stlouisfed.org).
- Kurs USD/IDR harian: kurs acuan Bank Sentral Eropa (ECB) lewat Frankfurter (api.frankfurter.dev).
  Ini BUKAN JISDOR Bank Indonesia (situs BI tidak terjangkau dari lingkungan pembuat edisi ini).

Berkas harga BBM dan subsidi disalin dari Edisi 019 (Kemenkeu, APBN KiTa November 2026).
Berkas BRS BPS No. 115/12/Th. XXIX (inflasi November 2026) diunduh manual dari bps.go.id.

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
    (MENTAH / "fred-brent-harian.csv").write_bytes(get("https://fred.stlouisfed.org/graph/fredgraph.csv?id=DCOILBRENTEU&cosd=2024-01-01"))
    out = {}
    for a, b in [("2024-01-01", "2026-12-31")]:
        d = json.loads(get(f"https://api.frankfurter.dev/v1/{a}..{b}?base=USD&symbols=IDR"))["rates"]
        out.update({k: v["IDR"] for k, v in d.items()})
    pd.Series(out, name="idr_per_usd").sort_index().rename_axis("tanggal").to_csv(MENTAH / "frankfurter-usd-idr-harian.csv")
    (BASE / "data" / "tanggal-unduh.txt").write_text(date.today().isoformat() + "\n")


if __name__ == "__main__":
    main()
