# Jawaban Soal Teori — Pertemuan 10
## File Processing dan Serialisasi Data (CSV, JSON)

**Nama:** Fakhry Ahmad Fauzan — **NPM:** 20241320038

---

## 1. Perbedaan Mode Akses File `r`, `w`, dan `a`

Mode akses menentukan apa yang boleh dilakukan terhadap file dan, yang paling penting, **apa yang terjadi pada isi file yang sudah ada** saat file dibuka.

| Mode | Arti | Isi file lama | Jika file belum ada |
|---|---|---|---|
| `r` | read (baca saja) | Tetap utuh, hanya dibaca | Error `FileNotFoundError` |
| `w` | write (tulis) | **Dihapus seluruhnya (truncate)**, file dikosongkan sebelum ditulis | File baru dibuat |
| `a` | append (tambah di akhir) | Tetap utuh, data baru ditambahkan di akhir file | File baru dibuat |

Jadi mode yang paling berbahaya adalah `w`: membuka file yang sudah berisi data dengan mode `w` akan langsung mengosongkan isinya, bahkan sebelum ada data baru yang ditulis. Mode `w` cocok untuk membuat file baru atau menulis ulang dari awal, sedangkan `a` cocok untuk menambah catatan, misalnya menulis log aktivitas yang tidak boleh menghapus log sebelumnya. Mode `r` adalah yang paling aman karena tidak mengubah file sama sekali.

---

## 2. Mengapa Context Manager (`with`) Lebih Direkomendasikan

Dengan `open()` dan `close()` manual, programmer bertanggung jawab menutup file sendiri. Masalahnya, jika di antara `open()` dan `close()` terjadi exception, baris `close()` tidak akan pernah dijalankan dan file tetap terbuka.

Context manager `with` menjamin file **selalu ditutup secara otomatis** saat blok `with` selesai, baik selesai normal maupun karena exception:

```python
with open("data.txt", "r", encoding="utf-8") as f:
    isi = f.read()
# di sini file sudah pasti tertutup
```

**Contoh skenario masalah:** program menulis data transaksi ke file, lalu di tengah proses terjadi error (misalnya data tidak valid). Tanpa `with`, file tidak tertutup sehingga data yang sudah ditulis di buffer bisa tidak ter-flush ke disk dan hilang, file terkunci (*file lock*) sehingga program lain tidak bisa mengaksesnya, dan sumber daya sistem (file descriptor) bocor. Pada program yang berjalan lama, kebocoran ini menumpuk sampai program gagal membuka file baru. Dengan `with`, file tetap ditutup dan buffer di-flush meskipun terjadi exception.

---

## 3. Perbedaan `read()`, `readline()`, dan `readlines()`

| Metode | Hasil | Keterangan |
|---|---|---|
| `read()` | Seluruh isi file sebagai satu string | Membaca semua sekaligus ke memori |
| `readline()` | Satu baris setiap pemanggilan (termasuk `\n`), string kosong `""` jika sudah habis | Membaca bertahap baris per baris |
| `readlines()` | List berisi semua baris file | Seluruh file dimuat ke memori sebagai list |

Untuk **file berukuran sangat besar**, yang paling direkomendasikan adalah membaca **baris per baris**, baik dengan `readline()` dalam perulangan maupun cara paling Pythonic, yaitu mengiterasi objek file langsung:

```python
with open("data_besar.csv", "r", encoding="utf-8") as f:
    for baris in f:   # satu baris di memori pada satu waktu
        proses(baris)
```

Alasannya: `read()` dan `readlines()` memuat seluruh isi file ke RAM sekaligus, sehingga file berukuran ratusan MB sampai GB bisa membuat memori habis dan program crash. Iterasi baris per baris hanya menyimpan satu baris di memori, jadi pemakaian memorinya tetap kecil berapa pun ukuran filenya.

---

## 4. Perbedaan `csv.reader` dan `csv.DictReader`

`csv.reader` mengembalikan setiap baris sebagai **list**, diakses dengan indeks angka. `csv.DictReader` mengembalikan setiap baris sebagai **dictionary**, diakses dengan nama kolom dari baris header.

```python
# csv.reader -> list
for baris in csv.reader(f):
    nama = baris[1]        # harus hafal urutan kolom

# csv.DictReader -> dict
for baris in csv.DictReader(f):
    nama = baris["Nama"]   # jelas dari nama kolomnya
```

`DictReader` lebih menguntungkan ketika file CSV memiliki **header dan banyak kolom**, karena kode menjadi jauh lebih mudah dibaca dan tidak rapuh: jika urutan kolom di file berubah, kode dengan `DictReader` tetap benar, sedangkan kode dengan indeks angka pada `csv.reader` akan salah mengambil data secara diam-diam. `DictReader` juga memudahkan konversi ke JSON karena hasilnya sudah berbentuk dictionary. Sebaliknya, `csv.reader` cukup dipakai untuk file sederhana tanpa header atau saat posisi kolom memang tetap dan sedikit.

---

## 5. Fungsi Parameter `ensure_ascii` pada `json.dumps()`

`ensure_ascii` mengontrol bagaimana karakter non-ASCII ditulis ke output JSON:

- `ensure_ascii=True` (default): semua karakter non-ASCII di-escape menjadi urutan `\uXXXX`. Contoh: `"Kafé"` menjadi `"Kaf\u00e9"`.
- `ensure_ascii=False`: karakter non-ASCII ditulis apa adanya. Contoh: `"Kafé"` tetap `"Kafé"`.

Untuk data yang mengandung teks bahasa Indonesia, `ensure_ascii=False` direkomendasikan karena teks Indonesia sering mengandung karakter seperti é, tanda baca khusus, atau nama daerah/orang dengan aksen. Dengan `False`, file JSON tetap **mudah dibaca manusia** saat dibuka dan diinspeksi manual, ukuran file lebih kecil (tidak ada escape yang memperpanjang teks), dan data tidak berubah bentuk. Syaratnya, file harus dibuka dengan `encoding="utf-8"` agar karakter tersebut tersimpan dan terbaca dengan benar. Perlu dicatat, kedua bentuk sama-sama JSON yang valid dan akan terbaca kembali menjadi data yang sama oleh `json.loads()`; perbedaannya hanya pada keterbacaan file.

---

## 6. Perbandingan Keamanan CSV, JSON, dan Pickle

| Format | Keamanan | Alasan |
|---|---|---|
| CSV | Aman | Isinya teks polos berupa baris dan kolom; tidak ada kode yang bisa dieksekusi |
| JSON | Aman | Hanya berisi tipe data sederhana (string, angka, boolean, list, dict, null); tidak bisa membawa kode |
| Pickle | **Berbahaya untuk data tak terpercaya** | Format biner khas Python yang saat di-load dapat menjalankan kode |

`pickle.load()` berbahaya karena pickle bukan sekadar format data: di dalamnya tersimpan instruksi untuk **merekonstruksi objek Python**, dan proses rekonstruksi itu dapat memanggil fungsi apa pun, termasuk menjalankan perintah sistem operasi. Artinya, file pickle yang dibuat penyerang dapat menjalankan kode berbahaya di komputer korban begitu file itu di-`load`, tanpa korban menjalankan program apa pun secara sadar.

Karena itu pickle hanya boleh dipakai untuk data yang dibuat sendiri oleh program yang sama dan berasal dari sumber terpercaya (misalnya cache internal). Untuk pertukaran data antar sistem atau data dari luar, gunakan format aman seperti JSON atau CSV.

---

## 7. Empat Exception Umum pada File Processing

1. **`FileNotFoundError`** — file yang dibuka tidak ditemukan. Contoh: program membaca `data_mahasiswa.csv`, tetapi file belum dibuat atau path-nya salah ketik.
2. **`PermissionError`** — program tidak memiliki izin akses. Contoh: menulis ke file yang bersifat read-only, atau menulis ke folder sistem yang dilindungi tanpa hak akses.
3. **`IsADirectoryError`** — path yang dituju ternyata folder, bukan file. Contoh: membuka `open("data/", "r")` tanpa menyebut nama file di dalamnya.
4. **`UnicodeDecodeError`** — encoding file tidak sesuai dengan encoding saat membaca. Contoh: file tersimpan dalam UTF-16 atau Windows-1252, tetapi dibaca dengan `encoding="utf-8"`, sehingga ada byte yang tidak bisa diterjemahkan.

Selain empat itu, pada serialisasi JSON juga sangat umum terjadi **`json.JSONDecodeError`**, yaitu isi file/string bukan JSON yang valid (misalnya kurung kurawal kurang atau koma berlebih) saat diproses `json.load()` / `json.loads()`.

---

## 8. Keuntungan `pathlib` Dibandingkan `os.path`

`pathlib` memperlakukan path sebagai **objek** (`Path`), bukan string, sehingga operasi path menjadi lebih ringkas, terbaca, dan lintas platform (pemisah folder Windows `\` dan Linux `/` ditangani otomatis).

Contoh operasi yang lebih sederhana dengan `pathlib`:

```python
from pathlib import Path

# Menggabung path: cukup operator /
path = Path("data") / "mahasiswa.csv"

# Membuat folder, memeriksa keberadaan, membaca & menulis file:
path.parent.mkdir(parents=True, exist_ok=True)
if path.exists():
    isi = path.read_text(encoding="utf-8")
print(path.name, path.suffix, path.stem)  # mahasiswa.csv .csv mahasiswa
```

Bandingkan dengan `os.path` yang berbasis fungsi dan string: `os.path.join("data", "mahasiswa.csv")`, `os.path.exists(path)`, `os.makedirs(os.path.dirname(path), exist_ok=True)`, lalu tetap harus `open()` terpisah untuk membaca. Dengan `pathlib`, penggabungan path, pembuatan folder induk, pemeriksaan, sampai baca/tulis teks bisa dilakukan langsung dari objek `Path` dalam kode yang lebih pendek dan jelas maksudnya.

---

## 9. Pentingnya Spesifikasi Encoding Secara Eksplisit

Jika `encoding` tidak disebutkan, Python memakai **encoding default sistem operasi**, yang berbeda-beda: umumnya UTF-8 di Linux/macOS, tetapi sering kali Windows-1252 (cp1252) di Windows. Akibatnya program yang berjalan baik di satu komputer bisa menghasilkan hasil berbeda atau error di komputer lain.

Risiko bergantung pada encoding default:

1. **`UnicodeDecodeError`** — file UTF-8 yang berisi karakter khusus gagal dibaca di sistem dengan default cp1252.
2. **Mojibake (data rusak diam-diam)** — karakter terbaca tetapi berubah menjadi karakter aneh, misalnya `é` menjadi `Ã©`, dan kerusakan ini baru ketahuan jauh setelah data tersimpan.
3. **Perilaku tidak konsisten** antar lingkungan pengembangan, server, dan komputer pengguna.

Menulis `encoding="utf-8"` secara eksplisit membuat perilaku program **pasti dan sama di semua platform**, sesuai standar encoding modern yang mendukung seluruh karakter bahasa Indonesia. Ini termasuk best practice yang selalu diterapkan pada setiap `open()` file teks.

---

## 10. Prinsip Fail-Fast dalam Validasi Data saat Deserialisasi

**Fail-fast** adalah prinsip mendeteksi dan melaporkan kesalahan **sedini mungkin**, yaitu tepat pada saat data dibaca/dideserialisasi, bukan membiarkannya lolos dan baru menimbulkan masalah di bagian program yang jauh.

Dalam praktiknya, setelah data dibaca dari file (CSV/JSON), program langsung memvalidasi: apakah field wajib ada, apakah tipenya benar, dan apakah nilainya berada dalam rentang yang masuk akal (misalnya IPK 0,00–4,00, gaji tidak negatif, NIM tidak kosong). Jika tidak valid, program segera berhenti atau melaporkan error yang jelas pada titik itu juga.

Prinsip ini mencegah **silent failure**, yaitu kegagalan yang tidak terlihat: data invalid lolos tanpa pesan error, tersimpan ke database, lalu menghasilkan laporan yang salah, perhitungan yang meleset, atau keputusan yang keliru — dan sumber kesalahannya sangat sulit dilacak karena gejalanya muncul jauh dari penyebabnya. Dalam Sistem Informasi, data operasional yang salah tetapi terlihat "berhasil diproses" jauh lebih berbahaya daripada program yang berhenti dengan pesan error yang jelas, karena keputusan organisasi diambil berdasarkan data tersebut. Fail-fast membuat kesalahan terlihat di awal, dekat dengan sumbernya, sehingga mudah diperbaiki sebelum data invalid menyebar ke seluruh sistem.
