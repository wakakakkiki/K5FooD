
import sqlite3
from pathlib import Path

# Menentukan lokasi file database
DATABASE_PATH = Path(__file__).resolve().parent / "k5food.db"


# Membuat koneksi ke database
def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)

    # Mengaktifkan akses data menggunakan nama kolom
    connection.row_factory = sqlite3.Row

    # Mengaktifkan Foreign Key
    connection.execute("PRAGMA foreign_keys = ON")

    return connection
