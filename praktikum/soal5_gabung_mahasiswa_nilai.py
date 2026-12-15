"""
Soal Praktik 5: Gabung data mahasiswa + data nilai berdasarkan NIM.

Membaca data_mahasiswa.csv dan data_nilai.csv, menggabungkan data
berdasarkan NIM, lalu menyimpan hasil penggabungan ke file JSON.
Dilengkapi validasi data dan error handling yang lengkap.
"""

import csv
import json
from pathlib import Path

FOLDER = Path(__file__).resolve().parent
FILE_MAHASISWA = FOLDER / "data_mahasiswa.csv"
FILE_NILAI = FOLDER / "data_nilai.csv"
FILE_HASIL = FOLDER / "hasil_gabungan.json"


def baca_csv(path):
    with open(path, "r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def gabung_data(path_mahasiswa, path_nilai):
    """
    Menggabungkan mahasiswa dan nilai berdasarkan NIM.

    Returns:
        tuple: (hasil: list, peringatan: list)
    """
    peringatan = []

    # --- Baca & validasi data mahasiswa ---
    mahasiswa = {}
    for baris in baca_csv(path_mahasiswa):
        nim = (baris.get("NIM") or "").strip()
        nama = (baris.get("Nama") or "").strip()
        if not nim or not nama:
            peringatan.append(f"Baris mahasiswa tidak lengkap, dilewati: {baris}")
            continue
        if nim in mahasiswa:
            peringatan.append(f"NIM duplikat {nim}, data pertama dipertahankan")
            continue
        mahasiswa[nim] = {
            "nim": nim,
            "nama": nama,
            "jurusan": (baris.get("Jurusan") or "").strip(),
            "nilai": [],
        }

    # --- Baca, validasi & gabungkan data nilai ---
    for baris in baca_csv(path_nilai):
        nim = (baris.get("NIM") or "").strip()
        mata_kuliah = (baris.get("MataKuliah") or "").strip()
        try:
            nilai = float(baris.get("Nilai"))
        except (TypeError, ValueError):
            peringatan.append(f"Nilai tidak valid untuk NIM {nim}, dilewati: {baris}")
            continue
        if not 0 <= nilai <= 100:
            peringatan.append(
                f"Nilai {nilai} di luar rentang 0-100 (NIM {nim}), dilewati"
            )
            continue
        if nim not in mahasiswa:
            peringatan.append(
                f"Nilai {mata_kuliah} untuk NIM {nim} tidak ada "
                "di data mahasiswa, dilewati"
            )
            continue
        mahasiswa[nim]["nilai"].append({"mata_kuliah": mata_kuliah, "nilai": nilai})

    # --- Hitung rata-rata nilai tiap mahasiswa ---
    hasil = []
    for nim in sorted(mahasiswa):
        data = mahasiswa[nim]
        daftar_nilai = [n["nilai"] for n in data["nilai"]]
        data["rata_rata_nilai"] = (
            round(sum(daftar_nilai) / len(daftar_nilai), 2) if daftar_nilai else None
        )
        hasil.append(data)

    return hasil, peringatan


if __name__ == "__main__":
    print("=== Soal 5: Gabung Data Mahasiswa + Nilai (NIM) ===")
    print(f"Membaca {FILE_MAHASISWA.name} dan {FILE_NILAI.name}...\n")

    try:
        hasil, peringatan = gabung_data(FILE_MAHASISWA, FILE_NILAI)
    except FileNotFoundError as e:
        print(f"Error: file tidak ditemukan -> {e.filename}")
        raise SystemExit(1)
    except csv.Error as e:
        print(f"Error: format CSV tidak valid -> {e}")
        raise SystemExit(1)

    if peringatan:
        print("Peringatan validasi:")
        for pesan in peringatan:
            print(f"  - {pesan}")
        print()

    with open(FILE_HASIL, "w", encoding="utf-8") as f:
        json.dump(hasil, f, indent=2, ensure_ascii=False)

    print(f"Berhasil menggabungkan {len(hasil)} mahasiswa.")
    print(f"Hasil disimpan ke: {FILE_HASIL.name}\n")
    print(json.dumps(hasil, indent=2, ensure_ascii=False))
