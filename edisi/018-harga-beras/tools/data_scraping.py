"""Unduh tiga Berita Resmi Statistik (BRS) BPS untuk Edisi 018 dan ekstrak teksnya.

Tiga berkas, semuanya dirilis BPS pada 1 Desember 2026:
  - BRS No. 122/12/Th. XXIX  Luas Panen dan Produksi Padi (KSA amatan Oktober 2026)
  - BRS No. 117/12/Th. XXIX  Perkembangan Nilai Tukar Petani November 2026 (memuat harga beras di penggilingan)
  - BRS No. 115/12/Th. XXIX  Perkembangan Indeks Harga Konsumen November 2026 (inflasi)

Tautan unduh diambil dari halaman BRS di bps.go.id (tombol "Unduh Berita Resmi Statistik").
Tautan itu berupa kode panjang dan bisa kedaluwarsa. Bila gagal (bukan PDF), buka halaman
BRS di bawah, salin tautan tombol unduh yang baru, dan ganti nilai di dict BRS.
Skrip aman dijalankan ulang: berkas yang sudah ada dilewati.
"""
from datetime import date
from pathlib import Path

import requests

MENTAH = Path(__file__).resolve().parents[1] / "data" / "mentah"
UA = {"User-Agent": "Mozilla/5.0"}
DL = "https://webapi.bps.go.id/download.php?f="

BRS = {
    "brs-122-2026-padi-oktober-2026": {
        "halaman": "https://www.bps.go.id/id/pressrelease/2026/12/01/168607/",
        "f": "AQADKxPK7z7XEvnR4Ki6VYQTPc91RUnYvEl6fGBRlb50EIg3wWpzu9F9qXNWcCfKDZWVe2ChKQPSuwKaW1mAVxtL7LRNu5t-3vntTykwIFCpgWsNzA0mSZR7cuC_Lkju-Vdp6wYpfuxtRSQKdYHEodbvjlGtztmtIQ1aAP0R4OWu1xv9oRxrvsa24k2gfSVW7yGqXGCEB5HSWu47yEhL8-DCV65L3oHCUWt70poNrOgwllhXMBBlnVT7UEmij3MF4UlB9AbKgl3TqV-0eEShg4x9NkiDneLcK4PnO1g_6BGnSZSJUNljDDUiEDaf9-0",
    },
    "brs-117-2026-ntp-november-2026": {
        "halaman": "https://www.bps.go.id/id/pressrelease/2026/12/01/171165/",
        "f": "AQADSeHQvBfLoR-xxwZIjQkuhN5sC9stGnD7bvQjwXryecAhFzIs1Fdr2odTZIt-CkvFXUY3cSRyETMM4lWEA6YK63JntdW6q93t1thxcOWU1ubhksyGjs_qdvF9zBwaI2ufnoKA0o5rwrlmmcVgKRFxshCOZ1NkDNG6inEUlDA4mkQiUJLwyVWsE_N7S0cVTTsGWwMyEl0bi1KfSWNmtEkV-UBOA1MCcwmH8DLBn9MscYBKubO_FvMU4narAgI5Ksc1OIDmupTF2tdsNyFlAkCrBdiLznNy6Q",
    },
    "brs-115-2026-inflasi-november-2026": {
        "halaman": "https://www.bps.go.id/id/pressrelease/2026/12/01/170382/",
        "f": "AQADHeq8y2nj74WtR4LFH6EPamRszyI8JiY4WQizJfoVo6eGIXN01aT393aaEQEKuUANMd71dnBon4G3UPiGS4SI8W1S8q_ss1syXjR6czPgfTynaCCtuuVBtkClSijPFsuXdDeE3NfcRrH7_bnK-Fw9XCqD-nRoBFWmW4rcfNXMOJgSpI8YoEEqBkFKw1dLyQYYNDWqsivVFW3GPXqiSDGJL4VYeVmnStro6NX_mUIWvDwZofTVsxlvDMVwLX7kxC16zxdpPn8anzQm8OwjKGQyhDkTrOdafvVYVA",
    },
}


def unduh(nama, info):
    pdf = MENTAH / f"{nama}.pdf"
    if pdf.exists() and pdf.stat().st_size > 100_000:
        print("lewati (sudah ada):", pdf.name)
        return pdf
    r = requests.get(DL + info["f"], headers=UA, timeout=90)
    assert r.status_code == 200 and r.content[:5] == b"%PDF-", f"{nama}: bukan PDF (status {r.status_code}); ambil tautan baru dari {info['halaman']}"
    pdf.write_bytes(r.content)
    print("unduh:", pdf.name, len(r.content), "byte")
    return pdf


def ekstrak(pdf):
    import pdfplumber

    nomor = pdf.stem.split("-")[1]
    out = MENTAH / f"brs-{nomor}-2026-teks.txt"
    with pdfplumber.open(pdf) as p:
        teks = "".join(f"\n=====PAGE {i + 1}=====\n" + (pg.extract_text() or "") for i, pg in enumerate(p.pages))
    out.write_text(teks, encoding="utf-8")
    print("teks:", out.name, len(teks), "karakter")


if __name__ == "__main__":
    MENTAH.mkdir(parents=True, exist_ok=True)
    for nama, info in BRS.items():
        ekstrak(unduh(nama, info))
    (MENTAH.parent / "tanggal-unduh.txt").write_text(date.today().isoformat() + "\n")
