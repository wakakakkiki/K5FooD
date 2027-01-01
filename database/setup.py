
from database.connection import get_connection, DATABASE_PATH


def setup_database():
    connection = get_connection()

    try:
        connection.executescript("""

        -- 1. TABEL KATEGORI
        CREATE TABLE IF NOT EXISTS kategori (
            id_kategori INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_kategori TEXT NOT NULL
        );


        -- 2. TABEL PENGGUNA
        CREATE TABLE IF NOT EXISTS pengguna (
            id_pengguna INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_pengguna TEXT NOT NULL,
            no_hp TEXT NOT NULL,
            tipe_pengguna TEXT NOT NULL
        );


        -- 3. TABEL MENU
        CREATE TABLE IF NOT EXISTS menu (
            id_menu INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_menu TEXT NOT NULL,
            harga INTEGER NOT NULL CHECK (harga >= 0),
            id_kategori INTEGER NOT NULL,

            FOREIGN KEY (id_kategori)
            REFERENCES kategori(id_kategori)
        );


        -- 4. TABEL PESANAN
        CREATE TABLE IF NOT EXISTS pesanan (
            id_pesanan INTEGER PRIMARY KEY AUTOINCREMENT,
            id_pengguna INTEGER,
            waktu_pesan TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            sumber_pesanan TEXT NOT NULL,
            prioritas INTEGER DEFAULT 0,
            status_pesanan TEXT NOT NULL DEFAULT 'menunggu',
            total_harga INTEGER NOT NULL DEFAULT 0,

            FOREIGN KEY (id_pengguna)
            REFERENCES pengguna(id_pengguna)
        );


        -- 5. TABEL DETAIL PESANAN
        CREATE TABLE IF NOT EXISTS detail_pesanan (
            id_detail INTEGER PRIMARY KEY AUTOINCREMENT,
            id_pesanan INTEGER NOT NULL,
            id_menu INTEGER NOT NULL,
            jumlah INTEGER NOT NULL CHECK (jumlah > 0),
            subtotal INTEGER NOT NULL CHECK (subtotal >= 0),

            FOREIGN KEY (id_pesanan)
            REFERENCES pesanan(id_pesanan),

            FOREIGN KEY (id_menu)
            REFERENCES menu(id_menu)
        );


        -- 6. TABEL PEMBAYARAN
        CREATE TABLE IF NOT EXISTS pembayaran (
            id_pembayaran INTEGER PRIMARY KEY AUTOINCREMENT,
            id_pesanan INTEGER NOT NULL UNIQUE,
            metode_pembayaran TEXT NOT NULL,
            status_pembayaran TEXT NOT NULL DEFAULT 'menunggu',
            jumlah_bayar INTEGER NOT NULL CHECK (jumlah_bayar >= 0),

            FOREIGN KEY (id_pesanan)
            REFERENCES pesanan(id_pesanan)
        );

        """)

        connection.commit()

        print("Semua tabel K5FooD berhasil dibuat!")
        print(f"Lokasi database: {DATABASE_PATH}")

        # Memeriksa tabel yang berhasil dibuat
        cursor = connection.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            AND name NOT LIKE 'sqlite_%'
        """)

        print("\nDaftar tabel:")
        for table in cursor.fetchall():
            print("-", table["name"])

    except Exception as error:
        print("Terjadi kesalahan:", error)
        connection.rollback()

    finally:
        connection.close()


if __name__ == "__main__":
    setup_database()
