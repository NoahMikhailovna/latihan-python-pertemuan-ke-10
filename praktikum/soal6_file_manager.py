"""
Soal Praktik 6: Kelas FileManager.

Utilitas operasi file dengan metode: read_csv(), write_csv(),
read_json(), write_json(), backup(), dan restore().
Menggunakan pathlib dan best practice: encoding utf-8 eksplisit,
context manager (with), error handling, dan fail-fast validasi.
"""

import csv
import json
import shutil
from datetime import date
from pathlib import Path

FOLDER = Path(__file__).resolve().parent
FOLDER_DATA = FOLDER / "data_soal6"
FOLDER_BACKUP = FOLDER_DATA / "backup"


class FileManager:
    """Kumpulan utilitas baca/tulis CSV & JSON, backup, dan restore."""

    def __init__(self, folder_backup=FOLDER_BACKUP):
        self.folder_backup = Path(folder_backup)
        self.folder_backup.mkdir(parents=True, exist_ok=True)

    # ---------- CSV ----------
    def read_csv(self, path):
        """Membaca CSV menjadi list of dictionary (header = key)."""
        path = Path(path)
        if not path.exists():
            raise FileNotFoundError(f"File tidak ditemukan: {path.name}")
        with open(path, "r", encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))

    def write_csv(self, path, data, fieldnames=None):
        """Menulis list of dictionary ke file CSV."""
        path = Path(path)
        if not data:
            raise ValueError("Data kosong, tidak ada yang ditulis")
        fieldnames = fieldnames or list(data[0].keys())
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)
        return path

    # ---------- JSON ----------
    def read_json(self, path):
        """Membaca file JSON menjadi objek Python."""
        path = Path(path)
        if not path.exists():
            raise FileNotFoundError(f"File tidak ditemukan: {path.name}")
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)  # JSONDecodeError diteruskan ke pemanggil

    def write_json(self, path, data):
        """Menulis objek Python ke file JSON (ensure_ascii=False)."""
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return path

    # ---------- Backup & Restore ----------
    def backup(self, path):
        """Membuat salinan cadangan file ke folder backup (per tanggal)."""
        path = Path(path)
        if not path.exists():
            raise FileNotFoundError(f"File tidak ditemukan: {path.name}")
        tujuan = self.folder_backup / f"{path.stem}_backup_{date.today():%Y%m%d}{path.suffix}"
        shutil.copy2(path, tujuan)
        return tujuan

    def restore(self, path_backup, path_tujuan):
        """Memulihkan file dari salinan cadangan."""
        path_backup = Path(path_backup)
        if not path_backup.exists():
            raise FileNotFoundError(f"File backup tidak ditemukan: {path_backup.name}")
        path_tujuan = Path(path_tujuan)
        path_tujuan.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path_backup, path_tujuan)
        return path_tujuan


if __name__ == "__main__":
    print("=== Soal 6: Kelas FileManager (pathlib) ===")
    fm = FileManager()
    FOLDER_DATA.mkdir(parents=True, exist_ok=True)

    data = [
        {"NIM": "20241320038", "Nama": "Fakhry Ahmad Fauzan", "IPK": "3.75"},
        {"NIM": "20241320039", "Nama": "Ani Rahmawati", "IPK": "3.90"},
        {"NIM": "20241320040", "Nama": "Budi Santoso", "IPK": "3.40"},
    ]
    file_csv = FOLDER_DATA / "mahasiswa.csv"
    file_json = FOLDER_DATA / "mahasiswa.json"

    print("\n1) write_csv()  ->", fm.write_csv(file_csv, data).name)
    print("2) read_csv()   ->", fm.read_csv(file_csv))

    print("\n3) write_json() ->", fm.write_json(file_json, data).name)
    print("4) read_json()  ->", fm.read_json(file_json))

    file_backup = fm.backup(file_json)
    print(f"\n5) backup()     -> {file_backup.parent.name}/{file_backup.name}")

    # Simulasi file utama rusak/terhapus, lalu dipulihkan dari backup
    file_json.unlink()
    print(f"   File {file_json.name} dihapus (simulasi), ada? {file_json.exists()}")
    fm.restore(file_backup, file_json)
    print(f"6) restore()    -> {file_json.name} dipulihkan, ada? {file_json.exists()}")
    print("   Isi setelah restore:", fm.read_json(file_json))

    print("\n7) Error handling file tidak ada:")
    try:
        fm.read_csv(FOLDER_DATA / "tidak_ada.csv")
    except FileNotFoundError as e:
        print("  FileNotFoundError:", e)
