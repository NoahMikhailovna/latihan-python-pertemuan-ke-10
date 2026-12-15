"""
Soal Praktik 3: Fungsi convert_csv_to_json().

Membaca file CSV dan mengonversinya ke format JSON. Header CSV
menjadi key, setiap baris data menjadi satu dictionary di dalam
list of dictionary.
"""

import csv
import json
from pathlib import Path

FOLDER = Path(__file__).resolve().parent


def convert_csv_to_json(path_csv, path_json):
    """
    Mengonversi file CSV ke JSON.

    Args:
        path_csv: path file CSV sumber (baris pertama = header).
        path_json: path file JSON tujuan.

    Returns:
        list: data hasil konversi (list of dictionary).
    """
    with open(path_csv, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)  # header otomatis menjadi key
        data = [dict(baris) for baris in reader]

    with open(path_json, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    return data


if __name__ == "__main__":
    file_csv = FOLDER / "data_produk.csv"
    file_json = FOLDER / "data_produk.json"

    print("=== Soal 3: convert_csv_to_json() ===")
    print(f"Mengonversi {file_csv.name} -> {file_json.name}\n")

    try:
        hasil = convert_csv_to_json(file_csv, file_json)
    except FileNotFoundError:
        print(f"Error: file {file_csv.name} tidak ditemukan.")
        raise SystemExit(1)

    print(f"Berhasil: {len(hasil)} baris data terkonversi.")
    print("\nIsi file JSON hasil konversi:")
    print(json.dumps(hasil, indent=2, ensure_ascii=False))
