"""Angka yang diketik dari BRS BPS No. 113/2026 (Gambar 12-14, dibaca dari render halaman 17 dan 19) dan daftar UMP 2026 (bernas.id, dicocokkan dengan Kompas, CNBC, Kabar24)."""
import pandas as pd
SEKTOR = [
("L","Keuangan dan asuransi",5.35,5.28,5.45),("B","Pertambangan",5.14,5.11,5.73),("J,K","Informasi dan komunikasi",5.11,5.22,4.77),
("D","Listrik dan gas",5.00,5.07,4.48),("M","Real estat",4.92,5.05,4.63),("P","Administrasi pemerintahan",4.51,4.66,4.16),
("N,O","Jasa profesional dan administratif",4.47,4.49,4.40),("H","Transportasi dan pergudangan",3.98,3.93,4.43),
("R","Kesehatan dan kegiatan sosial",3.77,4.34,3.55),("F","Konstruksi",3.57,3.52,4.92),("C","Industri pengolahan",3.43,3.75,2.84),
("Q","Pendidikan",3.21,3.62,2.96),("E","Air dan pengelolaan limbah",3.07,3.23,2.21),("G","Perdagangan besar dan eceran",2.94,3.14,2.65),
("I","Akomodasi dan makan minum",2.59,2.95,2.19),("A","Pertanian",2.24,2.43,1.56),("S,T,U,V","Jasa lainnya",2.23,2.63,1.83)]
PEND = [("SD ke bawah",2.15,2.41,1.54),("SMP",2.49,2.72,1.95),("SMA",3.21,3.52,2.55),("SMK",3.27,3.50,2.73),("Diploma I/II/III",4.49,5.32,3.81),("Diploma IV, S1, S2, S3",5.05,6.00,4.18)]
UMUR = [("15-19",2.15,2.28,1.99),("20-24",2.72,2.90,2.50),("25-29",3.18,3.28,3.01),("30-34",3.54,3.74,3.16),("35-39",3.80,4.07,3.26),("40-44",3.76,3.99,3.29),("45-49",3.90,4.22,3.28),("50-54",3.79,4.12,3.10),("55-59",3.71,3.93,3.29),("60 ke atas",2.66,3.01,1.90)]
UMP = [("DKI Jakarta",5729876),("Papua Pegunungan",4508714),("Papua Selatan",4508100),("Papua",4436283),("Papua Tengah",4285848),("Kepulauan Bangka Belitung",4035000),("Sulawesi Utara",4002630),("Sumatera Selatan",3942963),("Aceh",3932552),("Sulawesi Selatan",3921088),("Kepulauan Riau",3879520),("Papua Barat",3841000),("Riau",3780495),("Kalimantan Utara",3775243),("Papua Barat Daya",3766000),("Kalimantan Timur",3762431),("Kalimantan Selatan",3725000),("Kalimantan Tengah",3686138),("Maluku Utara",3510240),("Jambi",3471497),("Gorontalo",3405144),("Maluku",3334490),("Sulawesi Barat",3315934),("Sulawesi Tenggara",3306496),("Sumatera Utara",3228949),("Bali",3207459),("Sumatera Barat",3182955),("Sulawesi Tengah",3179565),("Banten",3100881),("Kalimantan Barat",3054552),("Lampung",3047734),("Bengkulu",2827250),("Nusa Tenggara Barat",2673861),("Nusa Tenggara Timur",2455898),("Jawa Timur",2446880),("DI Yogyakarta",2417495),("Jawa Tengah",2327386),("Jawa Barat",2317601)]
