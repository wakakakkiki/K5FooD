
# ==================================================
# K5FooD - QUEUE OPTIMIZER
# Sistem Pengaturan Antrean Pesanan
#
# Algoritma:
# 1. FIFO (First In, First Out)
# 2. SJF (Shortest Job First)
# 3. Priority Scheduling
# ==================================================


# ==================================================
# BAGIAN 1 - DATA PESANAN
# ==================================================
from algorithms.time_estimator import tampilkan_estimasi
pesanan = [
    {"id": "A001", "waktu_masuk": 0, "durasi": 20, "prioritas": 2},
    {"id": "A002", "waktu_masuk": 0, "durasi": 5, "prioritas": 1},
    {"id": "A003", "waktu_masuk": 0, "durasi": 10, "prioritas": 3},
]


# Data tambahan untuk pengujian
pesanan_uji = [
    {"id": "B001", "waktu_masuk": 0, "durasi": 15, "prioritas": 3},
    {"id": "B002", "waktu_masuk": 2, "durasi": 5, "prioritas": 1},
    {"id": "B003", "waktu_masuk": 4, "durasi": 10, "prioritas": 2},
    {"id": "B004", "waktu_masuk": 25, "durasi": 8, "prioritas": 1},
]


# ==================================================
# BAGIAN 2 - ALGORITMA FIFO
# ==================================================

def fifo(pesanan):
    return sorted(
        pesanan,
        key=lambda order: order["waktu_masuk"]
    )


# ==================================================
# BAGIAN 3 - ALGORITMA SJF
# ==================================================

def sjf(pesanan):
    daftar = pesanan.copy()
    antrean = []
    waktu = 0

    while daftar:
        tersedia = [
            order for order in daftar
            if order["waktu_masuk"] <= waktu
        ]

        if not tersedia:
            waktu = min(
                order["waktu_masuk"]
                for order in daftar
            )
            continue

        terpilih = min(
            tersedia,
            key=lambda order: (
                order["durasi"],
                order["waktu_masuk"]
            )
        )

        antrean.append(terpilih)

        waktu = max(
            waktu,
            terpilih["waktu_masuk"]
        ) + terpilih["durasi"]

        daftar.remove(terpilih)

    return antrean


# ==================================================
# BAGIAN 4 - ALGORITMA PRIORITY SCHEDULING
# ==================================================

def priority_scheduling(pesanan):
    daftar = pesanan.copy()
    antrean = []
    waktu = 0

    while daftar:
        tersedia = [
            order for order in daftar
            if order["waktu_masuk"] <= waktu
        ]

        if not tersedia:
            waktu = min(
                order["waktu_masuk"]
                for order in daftar
            )
            continue

        terpilih = min(
            tersedia,
            key=lambda order: (
                order["prioritas"],
                order["waktu_masuk"]
            )
        )

        antrean.append(terpilih)

        waktu = max(
            waktu,
            terpilih["waktu_masuk"]
        ) + terpilih["durasi"]

        daftar.remove(terpilih)

    return antrean


# ==================================================
# BAGIAN 5 - EVALUASI PERFORMA ALGORITMA
# ==================================================

def evaluasi(antrean):
    waktu_selesai = 0
    total_tunggu = 0
    total_turnaround = 0
    maksimal = 0

    for order in antrean:
        waktu_mulai = max(
            waktu_selesai,
            order["waktu_masuk"]
        )

        waktu_tunggu = (
            waktu_mulai - order["waktu_masuk"]
        )

        waktu_selesai = (
            waktu_mulai + order["durasi"]
        )

        turnaround = (
            waktu_selesai - order["waktu_masuk"]
        )

        total_tunggu += waktu_tunggu
        total_turnaround += turnaround

        maksimal = max(
            maksimal,
            waktu_tunggu
        )

    if not antrean:
        return 0, 0, 0

    jumlah = len(antrean)

    rata_tunggu = total_tunggu / jumlah
    rata_turnaround = total_turnaround / jumlah

    return rata_tunggu, rata_turnaround, maksimal


# ==================================================
# BAGIAN 6 - MENAMPILKAN HASIL ALGORITMA
# ==================================================

def tampilkan_hasil(nama, antrean):
    print("\n======================================")
    print("ALGORITMA:", nama)
    print("======================================")

    print("Urutan pesanan:")

    for order in antrean:
        print(
            order["id"],
            "| Masuk:", order["waktu_masuk"],
            "| Durasi:", order["durasi"],
            "| Prioritas:", order["prioritas"]
        )

    rata_tunggu, rata_turnaround, maksimal = evaluasi(antrean)

    print("\nHasil evaluasi:")
    print("Rata-rata waktu tunggu:", round(rata_tunggu, 2), "menit")
    print("Rata-rata turnaround:", round(rata_turnaround, 2), "menit")
    print("Waktu tunggu terlama:", maksimal, "menit")


# ==================================================
# BAGIAN 7 - MENJALANKAN TIGA ALGORITMA
# ==================================================


def jalankan_semua(pesanan, judul):
    print("\n\n######################################")
    print(judul)
    print("######################################")

    # Periksa data sebelum diproses
    try:
        validasi_pesanan(pesanan)
    except ValueError as error:
        print("Data pesanan tidak valid:", error)
        return

    # Jalankan tiga algoritma
    hasil_fifo = fifo(pesanan)
    hasil_sjf = sjf(pesanan)
    hasil_priority = priority_scheduling(pesanan)

    # Tampilkan hasil dan estimasi waktu
    tampilkan_hasil("FIFO", hasil_fifo)
    tampilkan_estimasi(hasil_fifo)

    tampilkan_hasil("SJF", hasil_sjf)
    tampilkan_estimasi(hasil_sjf)

    tampilkan_hasil("PRIORITY SCHEDULING", hasil_priority)
    tampilkan_estimasi(hasil_priority)


# ==================================================
# BAGIAN 7.5 - VALIDASI DATA PESANAN
# ==================================================

def validasi_pesanan(pesanan):
    for order in pesanan:

        kolom_wajib = [
            "id",
            "waktu_masuk",
            "durasi",
            "prioritas"
        ]

        for kolom in kolom_wajib:
            if kolom not in order:
                raise ValueError(
                    f"Pesanan tidak memiliki kolom: {kolom}"
                )

        if order["durasi"] <= 0:
            raise ValueError("Durasi harus lebih dari 0")

        if order["waktu_masuk"] < 0:
            raise ValueError("Waktu masuk tidak boleh negatif")

        if order["prioritas"] < 1:
            raise ValueError("Prioritas minimal 1")

    return True

# ==================================================
# BAGIAN 8 - PROGRAM UTAMA
# ==================================================
def proses_antrean(pesanan, metode):
    validasi_pesanan(pesanan)

    if metode == "FIFO":
        return fifo(pesanan)

    elif metode == "SJF":
        return sjf(pesanan)

    elif metode == "PRIORITY":
        return priority_scheduling(pesanan)

    else:
        raise ValueError("Metode antrean tidak dikenal")
if __name__ == "__main__":

    # Pengujian data utama
    jalankan_semua(
        pesanan,
        "PENGUJIAN DATA UTAMA"
    )

    # Pengujian data tambahan
    jalankan_semua(
        pesanan_uji,
        "PENGUJIAN DATA TAMBAHAN"
    )

    print("\n\n======================================")
    print("PENGUJIAN SELESAI")
    print("======================================")
