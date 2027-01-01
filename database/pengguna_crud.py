
from database.connection import get_connection
import sqlite3


# ==================================
# CREATE: TAMBAH PENGGUNA
# ==================================

def tambah_pengguna(nama, no_hp, tipe):
    connection = get_connection()

    try:
        connection.execute(
            """
            INSERT INTO pengguna
            (nama_pengguna, no_hp, tipe_pengguna)
            VALUES (?, ?, ?)
            """,
            (nama, no_hp, tipe)
        )

        connection.commit()
        print("Pengguna berhasil ditambahkan!")

    finally:
        connection.close()


# ==================================
# READ: TAMPILKAN PENGGUNA
# ==================================

def tampilkan_pengguna():
    connection = get_connection()

    try:
        data = connection.execute(
            "SELECT * FROM pengguna ORDER BY id_pengguna"
        ).fetchall()

        print("\n===== DAFTAR PENGGUNA K5FooD =====")

        if not data:
            print("Belum ada pengguna.")
            return

        for pengguna in data:
            print(
                f"ID: {pengguna['id_pengguna']} | "
                f"Nama: {pengguna['nama_pengguna']} | "
                f"No HP: {pengguna['no_hp']} | "
                f"Tipe: {pengguna['tipe_pengguna']}"
            )

    finally:
        connection.close()


# ==================================
# UPDATE: UBAH DATA PENGGUNA
# ==================================

def ubah_pengguna(id_pengguna, nama, no_hp, tipe):
    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            UPDATE pengguna
            SET nama_pengguna = ?,
                no_hp = ?,
                tipe_pengguna = ?
            WHERE id_pengguna = ?
            """,
            (nama, no_hp, tipe, id_pengguna)
        )

        connection.commit()

        if cursor.rowcount > 0:
            print("Data pengguna berhasil diubah!")
        else:
            print("Pengguna tidak ditemukan.")

    finally:
        connection.close()


# ==================================
# DELETE: HAPUS PENGGUNA
# ==================================

def hapus_pengguna(id_pengguna):
    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            DELETE FROM pengguna
            WHERE id_pengguna = ?
            """,
            (id_pengguna,)
        )

        connection.commit()

        if cursor.rowcount > 0:
            print("Pengguna berhasil dihapus!")
        else:
            print("Pengguna tidak ditemukan.")

    except sqlite3.IntegrityError:
        connection.rollback()
        print(
            "Pengguna tidak bisa dihapus karena "
            "masih memiliki pesanan."
        )

    finally:
        connection.close()


# ==================================
# PROGRAM UTAMA
# ==================================

def main():

    while True:
        print("\n===== CRUD PENGGUNA K5FooD =====")
        print("1. Tambah pengguna")
        print("2. Lihat pengguna")
        print("3. Ubah pengguna")
        print("4. Hapus pengguna")
        print("0. Keluar")

        pilihan = input("Pilih menu: ")

        try:
            if pilihan == "1":
                nama = input("Nama pengguna: ").strip()
                no_hp = input("Nomor HP: ").strip()
                tipe = input("Tipe pengguna: ").strip()

                if not nama or not no_hp or not tipe:
                    print("Semua data wajib diisi!")
                    continue

                tambah_pengguna(nama, no_hp, tipe)

            elif pilihan == "2":
                tampilkan_pengguna()

            elif pilihan == "3":
                tampilkan_pengguna()

                id_pengguna = int(input("ID pengguna: "))
                nama = input("Nama baru: ").strip()
                no_hp = input("Nomor HP baru: ").strip()
                tipe = input("Tipe pengguna baru: ").strip()

                if not nama or not no_hp or not tipe:
                    print("Semua data wajib diisi!")
                    continue

                ubah_pengguna(
                    id_pengguna, nama, no_hp, tipe
                )

            elif pilihan == "4":
                tampilkan_pengguna()

                id_pengguna = int(input("ID pengguna yang dihapus: "))
                hapus_pengguna(id_pengguna)

            elif pilihan == "0":
                print("Program selesai.")
                break

            else:
                print("Pilihan tidak tersedia.")

        except ValueError:
            print("ID pengguna harus berupa angka.")

        except Exception as error:
            print("Terjadi kesalahan:", error)


if __name__ == "__main__":
    main()
