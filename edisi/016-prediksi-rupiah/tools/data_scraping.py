"""Unduh data kurs rupiah dan penggerak globalnya untuk Edisi 016.

Sumber (semuanya publik dan bebas kunci):
- Kurs USD/IDR harian: kurs acuan Bank Sentral Eropa (ECB) lewat Frankfurter
  (api.frankfurter.dev), 1999 sampai tanggal panen. Ini BUKAN JISDOR Bank
  Indonesia: situs BI tidak terjangkau dari lingkungan pembuat edisi ini.
  Bila Anda punya berkas JISDOR, taruh di data/mentah/jisdor.csv (kolom
  tanggal,jisdor) dan notebook memakainya sebagai uji silang.
- Suku bunga acuan AS (Federal Funds Rate efektif, DFF), Federal Reserve
  lewat FRED.
- Indeks dolar AS berbobot perdagangan, kelompok luas (DTWEXBGS), Federal
  Reserve lewat FRED (tersedia sejak 2006).
- Harga minyak Brent harian (DCOILBRENTEU), U.S. EIA lewat FRED.

Setiap respons disimpan mentah di data/mentah/. Jalankan ulang untuk panen baru
(HAPUS_CACHE=1 memaksa unduh ulang). tanggal-panen.txt ditulis agar klaim
"diakses tanggal berapa" konsisten di README dan grafik.

Jalankan: python3 tools/data_scraping.py   (dari folder edisi)
"""

import io
import json
import os
import time
from datetime import date
from pathlib import Path

import pandas as pd
import requests

UA = {"User-Agent": "JurnalDataKeseharian/1.0 (jurnal edukasi)"}
BASE = Path(__file__).resolve().parent.parent
MENTAH = BASE / "data" / "mentah"
DATA = BASE / "data"
FRED = "https://fred.stlouisfed.org/graph/fredgraph.csv?id={}"
SERI_FRED = {"DFF": "fed_funds", "DTWEXBGS": "dolar_luas", "DCOILBRENTEU": "brent"}


def ambil(url, percobaan=6, tunggu=2, **kw):
    """GET dengan ulang sopan; layanan publik kadang menolak sesaat."""
    err = None
    for i in range(percobaan):
        try:
            r = requests.get(url, headers=UA, timeout=25, **kw)
            r.raise_for_status()
            return r
        except Exception as e:  # noqa: BLE001
            err = e
            time.sleep(tunggu * (i + 1))
    raise RuntimeError(f"gagal mengambil {url}: {err}")


def unduh_kurs():
    berkas = MENTAH / "frankfurter-usd-idr.json"
    if berkas.exists() and not os.environ.get("HAPUS_CACHE"):
        return json.loads(berkas.read_text(encoding="utf-8"))
    hasil = {}
    for tahun in range(1999, date.today().year + 1):
        url = (f"https://api.frankfurter.dev/v1/{tahun}-01-01..{tahun}-12-31"
               "?base=USD&symbols=IDR")
        hasil.update(ambil(url).json()["rates"])
        time.sleep(0.4)
    MENTAH.mkdir(parents=True, exist_ok=True)
    berkas.write_text(json.dumps(hasil, indent=0), encoding="utf-8")
    return hasil


def unduh_fred(kode):
    berkas = MENTAH / f"fred-{kode}.csv"
    if berkas.exists() and not os.environ.get("HAPUS_CACHE"):
        return pd.read_csv(berkas)
    teks = ambil(FRED.format(kode)).text
    MENTAH.mkdir(parents=True, exist_ok=True)
    berkas.write_text(teks, encoding="utf-8")
    return pd.read_csv(io.StringIO(teks))


def susun():
    kurs = json.loads((MENTAH / "frankfurter-usd-idr.json").read_text(encoding="utf-8"))
    df = pd.DataFrame({"tanggal": pd.to_datetime(list(kurs)),
                       "usd_idr": [v["IDR"] for v in kurs.values()]}).sort_values("tanggal")
    for kode, nama in SERI_FRED.items():
        f = pd.read_csv(MENTAH / f"fred-{kode}.csv")
        f.columns = ["tanggal", nama]
        f["tanggal"] = pd.to_datetime(f["tanggal"])
        f[nama] = pd.to_numeric(f[nama], errors="coerce")  # '.' = tak ada
        df = df.merge(f, on="tanggal", how="left")
    # pengganti sementara: nilai yang belum terbit TIDAK diisi; ffill dilakukan di notebook
    df.to_csv(DATA / "kurs-dan-penggerak.csv", index=False)
    return df


if __name__ == "__main__":
    unduh_kurs()
    for k in SERI_FRED:
        unduh_fred(k)
    d = susun()
    (DATA / "tanggal-panen.txt").write_text(d.tanggal.max().date().isoformat() + "\n")
    (DATA / "tanggal-unduh.txt").write_text(date.today().isoformat() + "\n")
    print(len(d), d.tanggal.min().date(), d.tanggal.max().date())
    print(d.tail(3).to_string(index=False))
