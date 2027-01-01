
from database.connection import get_connection


# ==================================
# CREATE: MENAMBAHKAN KATEGORI
# ==================================

def tambah_kategori(nama_kategori):
    connection = get_connection()

    try:
        connection.execute(
            "INSERT INTO kategori (nama_kategori) VALUES (?)",
            (nama_kategori,)
        )
        connection.commit()
        print("Kategori berhasil ditambahkan!")

    finally:
        connection.close()


# ==================================
# READ: MELIHAT KATEGORI
# ==================================

def tampilkan_kategori():
    connection = get_connection()

    try:
        cursor = connection.execute(
            "SELECT * FROM kategori"
        )

        data = cursor.fetchall()

        print("\n=== DAFTAR KATEGORI ===")

        for kategori in data:
            print(
                f"ID: {kategori['id_kategori']} | "
                f"Nama: {kategori['nama_kategori']}"
            )

        if not data:
            print("Belum ada kategori.")

    finally:
        connection.close()


# ==================================
# CREATE: MENAMBAHKAN MENU
# ==================================

def tambah_menu(nama_menu, harga, id_kategori):
    connection = get_connection()

    try:
        connection.execute(
            """
            INSERT INTO menu (nama_menu, harga, id_kategori)
            VALUES (?, ?, ?)
            """,
            (nama_menu, harga, id_kategori)
        )

        connection.commit()
        print("Menu berhasil ditambahkan!")

    finally:
        connection.close()


# ==================================
# READ: MELIHAT SEMUA MENU
# ==================================

def tampilkan_menu():
    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            SELECT
                menu.id_menu,
                menu.nama_menu,
                menu.harga,
                kategori.nama_kategori
            FROM menu
            JOIN kategori
            ON menu.id_kategori = kategori.id_kategori
            ORDER BY menu.id_menu
            """
        )

        data = cursor.fetchall()

        print("\n=== DAFTAR MENU K5FooD ===")

        for menu in data:
            print(
                f"ID: {menu['id_menu']} | "
                f"Menu: {menu['nama_menu']} | "
                f"Harga: Rp{menu['harga']:,} | "
                f"Kategori: {menu['nama_kategori']}"
            )

        if not data:
            print("Belum ada menu.")

    finally:
        connection.close()


# ==================================
# UPDATE: MENGUBAH HARGA MENU
# ==================================

def ubah_harga_menu(id_menu, harga_baru):
    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            UPDATE menu
            SET harga = ?
            WHERE id_menu = ?
            """,
            (harga_baru, id_menu)
        )

        connection.commit()

        if cursor.rowcount > 0:
            print("Harga menu berhasil diubah!")
        else:
            print("Menu tidak ditemukan.")

    finally:
        connection.close()


# ==================================
# DELETE: MENGHAPUS MENU
# ==================================

def hapus_menu(id_menu):
    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            DELETE FROM menu
            WHERE id_menu = ?
            """,
            (id_menu,)
        )

        connection.commit()

        if cursor.rowcount > 0:
            print("Menu berhasil dihapus!")
        else:
            print("Menu tidak ditemukan.")

    finally:
        connection.close()


# ==================================
# DELETE: MENGHAPUS KATEGORI
# ==================================

def hapus_kategori(id_kategori):
    connection = get_connection()

    try:
        # Cek apakah kategori masih dipakai menu
        jumlah_menu = connection.execute(
            "SELECT COUNT(*) FROM menu WHERE id_kategori = ?",
            (id_kategori,)
        ).fetchone()[0]

        if jumlah_menu > 0:
            print(
                f"Kategori ID {id_kategori} tidak bisa dihapus, "
                f"masih dipakai {jumlah_menu} menu."
            )
            return

        cursor = connection.execute(
            "DELETE FROM kategori WHERE id_kategori = ?",
            (id_kategori,)
        )
        connection.commit()

        if cursor.rowcount > 0:
            print(f"Kategori ID {id_kategori} berhasil dihapus!")
        else:
            print(f"Kategori ID {id_kategori} tidak ditemukan.")

    finally:
        connection.close()


# ==================================
# PROGRAM UTAMA
# ==================================

def main():

    while True:
        print("\n===== DATABASE K5FooD =====")
        print("1. Tambah kategori")
        print("2. Lihat kategori")
        print("3. Tambah menu")
        print("4. Lihat menu")
        print("5. Ubah harga menu")
        print("6. Hapus menu")
        print("7. Hapus kategori")
        print("0. Keluar")

        pilihan = input("Pilih menu: ")

        try:
            if pilihan == "1":
                nama = input("Nama kategori: ").strip()

                if not nama:
                    print("Nama kategori tidak boleh kosong.")
                    continue

                tambah_kategori(nama)

            elif pilihan == "2":
                tampilkan_kategori()

            elif pilihan == "3":
                tampilkan_kategori()

                nama = input("Nama makanan: ").strip()
                harga = int(input("Harga makanan: "))
                id_kategori = int(input("ID kategori: "))

                if not nama or harga < 0:
                    print("Nama atau harga tidak valid.")
                    continue

                tambah_menu(nama, harga, id_kategori)

            elif pilihan == "4":
                tampilkan_menu()

            elif pilihan == "5":
                id_menu = int(input("ID menu: "))
                harga = int(input("Harga baru: "))

                if harga < 0:
                    print("Harga tidak boleh negatif.")
                    continue

                ubah_harga_menu(id_menu, harga)

            elif pilihan == "6":
                id_menu = int(input("ID menu yang dihapus: "))
                hapus_menu(id_menu)

            elif pilihan == "7":
                tampilkan_kategori()

                teks = input("ID kategori yang dihapus (pisahkan dengan koma): ")
                daftar_id = [int(x) for x in teks.split(",")]

                for id_kategori in daftar_id:
                    hapus_kategori(id_kategori)

            elif pilihan == "0":
                print("Program selesai.")
                break

            else:
                print("Pilihan tidak tersedia.")

        except ValueError:
            print("Input harus berupa angka jika diminta angka.")

        except Exception as error:
            print("Terjadi kesalahan:", error)


if __name__ == "__main__":
    main()
