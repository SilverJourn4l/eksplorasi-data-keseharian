"""Olah hotspot FIRMS mentah menjadi tabel harian (data/hotspot-harian.csv).

Langkah: ambil titik MODIS tipe 0 (api vegetasi), buang yang di luar daratan
Indonesia (poligon batas provinsi geoBoundaries ADM1), simpan hanya jumlah titik
berkepercayaan >= 80 per tanggal. Untuk snapshot 2026 (7 hari terakhir, tanpa
kolom 'type') ditambah tabel per provinsi.

Pemakaian: python3 tools/olah_hotspot.py <batas_provinsi.geojson>
Berkas batas tidak ikut repo (15 MB). Hasil olahan ikut repo.
"""
import glob
import gzip
import json
import sys
from pathlib import Path

import pandas as pd
from shapely import contains_xy
from shapely.geometry import shape
from shapely.ops import unary_union

BASE = Path(__file__).resolve().parent.parent
MENTAH = BASE / "data" / "mentah"
G = json.load(open(sys.argv[1]))
polys = [(f["properties"].get("shapeName") or f["properties"].get("name"), shape(f["geometry"])) for f in G["features"]]
NEG = unary_union([p for _, p in polys])


def dalam(d):
    return d[contains_xy(NEG, d.longitude.values, d.latitude.values)].copy()


baris = []
for y in range(2015, 2025):
    f = MENTAH / f"modis_{y}_Indonesia.csv.gz"
    d = pd.read_csv(f)
    d = dalam(d[d["type"] == 0])
    d = d[d.confidence >= 80]
    baris.append(d.groupby("acq_date").size().rename("hotspot_tinggi").reset_index())
nrt = pd.read_csv(glob.glob(str(MENTAH / "modis_nrt7d_*.csv.gz"))[0])
nrt = dalam(nrt)
nrt = nrt[nrt.confidence >= 80]
baris.append(nrt.groupby("acq_date").size().rename("hotspot_tinggi").reset_index())
out = pd.concat(baris)
out["tahun"] = pd.to_datetime(out.acq_date).dt.year
out.to_csv(BASE / "data" / "hotspot-harian.csv", index=False)
prov = {}
for nm, p in polys:
    c = int(contains_xy(p, nrt.longitude.values, nrt.latitude.values).sum())
    if c:
        prov[nm] = c
pd.Series(prov, name="hotspot_tinggi").sort_values(ascending=False).rename_axis("provinsi").reset_index().to_csv(
    BASE / "data" / "hotspot-provinsi-2026.csv", index=False)
print(out.groupby("tahun").hotspot_tinggi.sum().to_string())
