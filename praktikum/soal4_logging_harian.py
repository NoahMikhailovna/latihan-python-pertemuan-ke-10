"""
Soal Praktik 4: Sistem logging sederhana dengan rotasi harian.

Log aktivitas ditulis ke file dengan format: [timestamp] [LEVEL] pesan
Rotasi sederhana: file log baru dibuat setiap hari berdasarkan tanggal,
dengan nama aktivitas_YYYY-MM-DD.log di folder logs/.
"""

from datetime import date, datetime, timedelta
from pathlib import Path

FOLDER = Path(__file__).resolve().parent
FOLDER_LOG = FOLDER / "logs"


class LoggerHarian:
    """Logger sederhana: satu file log untuk setiap tanggal."""

    def __init__(self, folder_log=FOLDER_LOG):
        self.folder_log = Path(folder_log)
        self.folder_log.mkdir(parents=True, exist_ok=True)

    def _path_log(self, tanggal):
        return self.folder_log / f"aktivitas_{tanggal.isoformat()}.log"

    def tulis_log(self, level, pesan, tanggal=None):
        """
        Menulis satu baris log. File tujuan ditentukan dari tanggal
        (default hari ini), sehingga log otomatis berotasi setiap hari.
        Parameter tanggal disediakan untuk keperluan pengujian/demo.
        """
        tanggal = tanggal or date.today()
        timestamp = datetime.combine(tanggal, datetime.now().time()).strftime(
            "%Y-%m-%d %H:%M:%S"
        )
        baris = f"[{timestamp}] [{level}] {pesan}"
        # Mode 'a' (append): log lama di hari yang sama tidak terhapus
        with open(self._path_log(tanggal), "a", encoding="utf-8") as f:
            f.write(baris + "\n")
        return baris

    def info(self, pesan, tanggal=None):
        return self.tulis_log("INFO", pesan, tanggal)

    def warning(self, pesan, tanggal=None):
        return self.tulis_log("WARNING", pesan, tanggal)

    def error(self, pesan, tanggal=None):
        return self.tulis_log("ERROR", pesan, tanggal)


if __name__ == "__main__":
    print("=== Soal 4: Logging Harian (Rotasi per Tanggal) ===")
    logger = LoggerHarian()
    hari_ini = date.today()
    kemarin = hari_ini - timedelta(days=1)

    # Demo rotasi: log kemarin dan log hari ini masuk file berbeda
    print(f"\nMenulis log tanggal {kemarin} (demo rotasi):")
    print(" ", logger.info("Aplikasi dimulai", tanggal=kemarin))
    print(" ", logger.info("Pengguna Fakhry login", tanggal=kemarin))

    print(f"\nMenulis log hari ini ({hari_ini}):")
    print(" ", logger.info("Aplikasi dimulai"))
    print(" ", logger.info("Data mahasiswa dimuat: 4 baris"))
    print(" ", logger.warning("Stok produk P005 menipis"))
    print(" ", logger.error("Gagal terhubung ke server cadangan"))

    print("\nFile log di folder logs/ (satu file per hari):")
    for file_log in sorted(FOLDER_LOG.glob("aktivitas_*.log")):
        jumlah_baris = len(file_log.read_text(encoding="utf-8").splitlines())
        print(f"  {file_log.name} ({jumlah_baris} baris)")

    print(f"\nIsi log hari ini (aktivitas_{hari_ini.isoformat()}.log):")
    print((FOLDER_LOG / f"aktivitas_{hari_ini.isoformat()}.log").read_text(encoding="utf-8"))
