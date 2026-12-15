# Latihan Python Pertemuan ke-10

**Topik:** File Processing dan Serialisasi Data (CSV, JSON) untuk Data Operasional Sistem Informasi

- **Nama:** Fakhry Ahmad Fauzan
- **NPM:** 20241320038

## Isi Repository

### 1. Teori — folder `teori/`
- `Jawaban_Teori.md` — jawaban tertulis 10 soal teori (mode akses file, context manager, read/readline/readlines, csv.reader vs DictReader, ensure_ascii, keamanan CSV/JSON/Pickle, exception file processing, pathlib vs os.path, encoding eksplisit, fail-fast).

### 2. Praktikum — folder `praktikum/`
| Soal | File | Keterangan |
|---|---|---|
| 1 | `soal1_gaji_karyawan.py` | Baca `data_karyawan.csv` dengan `csv.DictReader`, rata-rata gaji per jabatan |
| 2 | `soal2_konfigurasi_json.py` | Baca, modifikasi, simpan kembali `konfigurasi.json` + error handling `FileNotFoundError` & `json.JSONDecodeError` |
| 3 | `soal3_convert_csv_to_json.py` | Fungsi `convert_csv_to_json()`: `data_produk.csv` → `data_produk.json` |
| 4 | `soal4_logging_harian.py` | Logging `[timestamp] [LEVEL] pesan` dengan rotasi file per hari di `logs/` |
| 5 | `soal5_gabung_mahasiswa_nilai.py` | Gabung `data_mahasiswa.csv` + `data_nilai.csv` berdasarkan NIM → `hasil_gabungan.json`, dengan validasi data |
| 6 | `soal6_file_manager.py` | Kelas `FileManager`: `read_csv`, `write_csv`, `read_json`, `write_json`, `backup`, `restore` (pathlib) |

### 3. Screenshot Hasil Praktikum — folder `screenshot_hasil_praktikum/`
Screenshot output saat kode praktikum dijalankan, satu file per soal praktikum (soal 1-6).

## Cara Menjalankan

```bash
python praktikum/soal1_gaji_karyawan.py
python praktikum/soal2_konfigurasi_json.py
python praktikum/soal3_convert_csv_to_json.py
python praktikum/soal4_logging_harian.py
python praktikum/soal5_gabung_mahasiswa_nilai.py
python praktikum/soal6_file_manager.py
```

Semua program hanya memakai standard library Python (csv, json, pathlib, datetime), tidak perlu instalasi tambahan.
