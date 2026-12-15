"""
Soal Praktik 2: Baca, modifikasi, dan simpan kembali konfigurasi JSON.

Membaca konfigurasi.json, mengubah nilai konfigurasi, lalu menyimpan
kembali ke file yang sama. Error handling untuk FileNotFoundError
dan json.JSONDecodeError.
"""

import json
from datetime import datetime
from pathlib import Path

FOLDER = Path(__file__).resolve().parent
FILE_KONFIG = FOLDER / "konfigurasi.json"

KONFIG_DEFAULT = {
    "nama_aplikasi": "Sistem Informasi Akademik",
    "versi": "1.0.0",
    "mode_maintenance": False,
    "batas_maksimal_login": 3,
    "bahasa": "id",
    "terakhir_diubah": "-",
}


def baca_konfigurasi(path):
    """Membaca konfigurasi JSON. Jika file belum ada, buat dari default."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"File {path.name} belum ada, membuat konfigurasi default...")
        simpan_konfigurasi(path, KONFIG_DEFAULT)
        return dict(KONFIG_DEFAULT)
    except json.JSONDecodeError as e:
        print(f"Error: isi {path.name} bukan JSON yang valid ({e}).")
        print("Konfigurasi tidak diubah.")
        return None


def simpan_konfigurasi(path, konfigurasi):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(konfigurasi, f, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    print("=== Soal 2: Modifikasi Konfigurasi JSON ===")

    konfigurasi = baca_konfigurasi(FILE_KONFIG)
    if konfigurasi is not None:
        print("\nKonfigurasi sebelum diubah:")
        print(json.dumps(konfigurasi, indent=2, ensure_ascii=False))

        # Modifikasi nilai konfigurasi
        nilai_lama = konfigurasi.get("batas_maksimal_login")
        konfigurasi["batas_maksimal_login"] = 5
        konfigurasi["terakhir_diubah"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        simpan_konfigurasi(FILE_KONFIG, konfigurasi)

        print(f"\nKonfigurasi sesudah diubah (batas_maksimal_login: {nilai_lama} -> 5):")
        print(json.dumps(baca_konfigurasi(FILE_KONFIG), indent=2, ensure_ascii=False))
        print(f"\nTersimpan kembali ke: {FILE_KONFIG.name}")

    # Demonstrasi error handling: file tidak ditemukan & JSON rusak
    print("\n--- Demo error handling ---")
    print("Baca file yang tidak ada:")
    baca_konfigurasi(FOLDER / "konfigurasi_tidak_ada.json")

    file_rusak = FOLDER / "konfigurasi_rusak.json"
    file_rusak.write_text("{ ini bukan json yang valid", encoding="utf-8")
    print("Baca file JSON yang rusak:")
    baca_konfigurasi(file_rusak)

    # Bersihkan file demo agar folder tetap rapi
    (FOLDER / "konfigurasi_tidak_ada.json").unlink(missing_ok=True)
    file_rusak.unlink(missing_ok=True)
