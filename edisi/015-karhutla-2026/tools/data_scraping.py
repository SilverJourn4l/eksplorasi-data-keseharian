"""Unduh data publik Edisi 015 (karhutla 2026 lawan 2015).

Sumber tanpa kunci/akun:
1. NASA FIRMS arsip per negara (MODIS C6.1, Indonesia) 2015-2024 -> data/mentah/modis_<tahun>_Indonesia.csv.gz
2. Open-Meteo Historical Weather API (ERA5), enam titik lahan gambut -> data/mentah/hujan_harian_era5.csv
3. Halaman BMKG prediksi musim hujan 2026/2027 -> data/mentah/bmkg_musim_hujan_2026_2027.txt

TIDAK diunduh ulang: snapshot FIRMS NRT 7 hari (2-9 Oktober 2026). FIRMS hanya
menyediakan 7 hari terakhir, jadi berkas data/mentah/*nrt7d_2026-10-09.csv.gz
adalah satu-satunya salinan dan harus dijaga. ONI (NOAA CPC), DMI (NOAA PSL), dan
luas SiPongi disimpan sebagaimana diperoleh; tidak ada skrip unduhnya.

Skrip idempoten: berkas yang sudah ada dilewati.
Jalankan dari folder edisi: python3 tools/data_scraping.py
"""
import gzip
import re
import time
from datetime import date, timedelta
from pathlib import Path

import pandas as pd
import requests

MENTAH = Path(__file__).resolve().parent.parent / "data" / "mentah"
MENTAH.mkdir(parents=True, exist_ok=True)
S = requests.Session()
S.headers["User-Agent"] = "Mozilla/5.0 (Jurnal Eksplorasi Data Keseharian)"
TITIK = {  # koordinat perkiraan di areal gambut rawan atau dekatnya
    "Riau (Bengkalis)": (1.0, 101.9), "Jambi (Muaro Jambi)": (-1.6, 103.9), "Sumsel (OKI)": (-3.3, 105.3),
    "Kalbar (Kubu Raya)": (-0.3, 109.5), "Kalteng (Pulang Pisau)": (-2.7, 114.2),
    "Papua Selatan (Merauke)": (-8.4, 140.4),
}


def get(url, **kw):
    for i in range(4):
        try:
            r = S.get(url, timeout=120, **kw)
            if r.status_code in (200, 403, 404):
                return r
        except requests.RequestException:
            pass
        time.sleep(2 * (i + 1))
    raise RuntimeError(url)


def firms():
    for y in range(2015, 2025):
        f = MENTAH / f"modis_{y}_Indonesia.csv.gz"
        if f.exists():
            continue
        r = get(f"https://firms.modaps.eosdis.nasa.gov/data/country/modis/{y}/modis_{y}_Indonesia.csv")
        assert r.status_code == 200, (y, r.status_code)
        f.write_bytes(gzip.compress(r.content))
        print("firms", y, len(r.content))


def hujan():
    f = MENTAH / "hujan_harian_era5.csv"
    if f.exists():
        return
    akhir = (date.today() - timedelta(days=6)).isoformat()
    bagian = []
    for nm, (la, lo) in TITIK.items():
        r = get("https://archive-api.open-meteo.com/v1/archive",
                params=dict(latitude=la, longitude=lo, start_date="1991-01-01", end_date=akhir,
                            daily="precipitation_sum", timezone="Asia/Jakarta"))
        assert r.status_code == 200, (nm, r.status_code)
        j = r.json()["daily"]
        bagian.append(pd.DataFrame({"wilayah": nm, "tanggal": j["time"], "hujan_mm": j["precipitation_sum"]}))
        time.sleep(1)
    pd.concat(bagian).to_csv(f, index=False)


def bmkg():
    f = MENTAH / "bmkg_musim_hujan_2026_2027.txt"
    if f.exists():
        return
    r = get("https://www.bmkg.go.id/iklim/prediksi-musim/prediksi-musim-hujan-2026-2027-di-indonesia")
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", r.text, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    f.write_text(re.sub(r"\s+", " ", t))


if __name__ == "__main__":
    firms(); hujan(); bmkg()
    print("selesai")
