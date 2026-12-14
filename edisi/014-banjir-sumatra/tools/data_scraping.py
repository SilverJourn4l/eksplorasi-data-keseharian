"""Unduh data Edisi 014: banjir bandang Sumatra akhir 2025.

Sumber (publik, tanpa kunci):
- Portal Satu Data Bencana Indonesia, BNPB (data.bnpb.go.id, API CKAN
  datastore_search): kejadian dan korban bencana menurut provinsi dan jenis.
- Open-Meteo Historical Weather API (reanalisis ERA5): curah hujan harian di
  tiga titik grid, 1991 sampai tanggal panen.

Setiap respons disimpan mentah di data/mentah/. Skrip memakai berkas yang sudah
ada (HAPUS_CACHE=1 memaksa unduh ulang). tanggal-panen.txt ditulis agar klaim
"diakses tanggal berapa" konsisten.

Jalankan: python3 tools/data_scraping.py   (dari folder edisi)
"""

import json
import os
import time
from datetime import date, timedelta
from pathlib import Path

import requests

UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/125 Safari/537.36"}
BASE = Path(__file__).resolve().parent.parent
MENTAH = BASE / "data" / "mentah"
BNPB = "https://data.bnpb.go.id/api/3/action/datastore_search"

SUMBER_BNPB = {
    "bnpb-ringkasan-2025": "6e947c9c-2404-4c02-b743-34dc5320f399",         # menurut jenis bencana
    "bnpb-meninggal-provinsi-2025": "aefe8331-5962-4610-8b0c-2de637a336cd",  # provinsi x jenis
    "bnpb-kejadian-provinsi-2025": "df39e8c3-117e-40fa-b518-ff1037743955",   # provinsi x jenis
    "bnpb-mengungsi-provinsi-2025": "eefa5746-5c65-4156-ac74-2eff2bfac767",  # provinsi x jenis
    "bnpb-kejadian-jenis-2010-2024": "9b41007e-c998-456b-8cbc-385b17986e46",  # jenis x tahun
    "bnpb-kejadian-provinsi-2010-2024": "5dfcae7e-acb3-4548-82b5-61d876ea478a",  # provinsi x tahun
}
TITIK = {  # titik di wilayah terdampak; dipilih SETELAH kejadian diketahui (lihat Batasan)
    "Aceh (Aceh Tamiang)": (4.25, 98.0),
    "Sumut (Tapanuli Tengah)": (1.85, 98.7),
    "Sumbar (Padang Pariaman)": (-0.6, 100.2),
}


def ambil(url, params, percobaan=5):
    err = None
    for i in range(percobaan):
        try:
            r = requests.get(url, params=params, headers=UA, timeout=90)
            r.raise_for_status()
            return r.json()
        except Exception as e:  # noqa: BLE001
            err = e
            time.sleep(2 * (i + 1))
    raise RuntimeError(f"gagal {url}: {err}")


def unduh():
    MENTAH.mkdir(parents=True, exist_ok=True)
    paksa = bool(os.environ.get("HAPUS_CACHE"))
    for nama, rid in SUMBER_BNPB.items():
        f = MENTAH / f"{nama}.json"
        if f.exists() and not paksa:
            continue
        j = ambil(BNPB, {"resource_id": rid, "limit": 1000})
        assert j["success"], nama
        f.write_text(json.dumps({"resource_id": rid, "records": j["result"]["records"]},
                                ensure_ascii=False, indent=1), encoding="utf-8")
        print("bnpb", nama, len(j["result"]["records"]))
    akhir = (date.today() - timedelta(days=6)).isoformat()  # ERA5 tertinggal ~5 hari
    f = MENTAH / "hujan-harian-era5.json"
    if not f.exists() or paksa:
        hasil = {}
        for nama, (la, lo) in TITIK.items():
            j = ambil("https://archive-api.open-meteo.com/v1/archive",
                      {"latitude": la, "longitude": lo, "start_date": "1991-01-01",
                       "end_date": akhir, "daily": "precipitation_sum", "timezone": "Asia/Jakarta"})
            hasil[nama] = {"lat": la, "lon": lo, "grid": [j.get("latitude"), j.get("longitude")],
                           "tanggal": j["daily"]["time"], "hujan_mm": j["daily"]["precipitation_sum"]}
            print("hujan", nama, len(j["daily"]["time"]))
            time.sleep(1)
        f.write_text(json.dumps(hasil, ensure_ascii=False), encoding="utf-8")
    hasil = json.loads(f.read_text(encoding="utf-8"))
    tgl_akhir = max(max(v["tanggal"]) for v in hasil.values())
    (BASE / "data" / "tanggal-panen.txt").write_text(tgl_akhir + "\n")
    (BASE / "data" / "tanggal-unduh.txt").write_text(date.today().isoformat() + "\n")
    print("panen sampai", tgl_akhir)


if __name__ == "__main__":
    unduh()
