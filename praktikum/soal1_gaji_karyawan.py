"""
Soal Praktik 1: Rata-rata gaji per jabatan dari file CSV.

Membaca data_karyawan.csv (NIP, Nama, Jabatan, Gaji) dengan
csv.DictReader, lalu menghitung dan menampilkan rata-rata gaji
untuk setiap jabatan.
"""

import csv
from collections import defaultdict
from pathlib import Path

FOLDER = Path(__file__).resolve().parent
FILE_KARYAWAN = FOLDER / "data_karyawan.csv"


def rata_rata_gaji_per_jabatan(path_csv):
    """Mengembalikan dict {jabatan: (jumlah_karyawan, rata_rata_gaji)}."""
    total_gaji = defaultdict(float)
    jumlah = defaultdict(int)

    with open(path_csv, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for baris in reader:
            jabatan = baris["Jabatan"].strip()
            gaji = float(baris["Gaji"])
            total_gaji[jabatan] += gaji
            jumlah[jabatan] += 1

    return {
        jabatan: (jumlah[jabatan], total_gaji[jabatan] / jumlah[jabatan])
        for jabatan in total_gaji
    }


def format_rupiah(angka):
    return f"Rp {angka:,.0f}".replace(",", ".")


if __name__ == "__main__":
    print("=== Soal 1: Rata-rata Gaji per Jabatan ===")
    print(f"Membaca file: {FILE_KARYAWAN.name} (csv.DictReader)\n")

    try:
        hasil = rata_rata_gaji_per_jabatan(FILE_KARYAWAN)
    except FileNotFoundError:
        print(f"Error: file {FILE_KARYAWAN.name} tidak ditemukan.")
        raise SystemExit(1)

    print(f"{'Jabatan':<15} {'Karyawan':>8} {'Rata-rata Gaji':>18}")
    print("-" * 43)
    total_karyawan = 0
    for jabatan in sorted(hasil):
        jumlah, rata_rata = hasil[jabatan]
        total_karyawan += jumlah
        print(f"{jabatan:<15} {jumlah:>8} {format_rupiah(rata_rata):>18}")
    print("-" * 43)
    print(f"Total karyawan: {total_karyawan} orang")
