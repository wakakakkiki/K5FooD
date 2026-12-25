
# ==================================================
# K5FooD - QUEUE OPTIMIZER
# Sistem Pengaturan Antrean Pesanan
#
# Algoritma:
# 1. FIFO
# 2. SJF
# 3. LPT
# 4. Priority Scheduling
# ==================================================

from algorithms.time_estimator import tampilkan_estimasi


# ==================================================
# BAGIAN 1 - DATA PESANAN
# ==================================================

pesanan = [
    {
        "id": "A001",
        "waktu_masuk": 0,
        "durasi": 20,
        "prioritas": 2,
        "batas_waktu": 25,
        "estimasi_durasi": 18,
        "durasi_aktual": 20
    },
    {
        "id": "A002",
        "waktu_masuk": 0,
        "durasi": 5,
        "prioritas": 1,
        "batas_waktu": 10,
        "estimasi_durasi": 6,
        "durasi_aktual": 5
    },
    {
        "id": "A003",
        "waktu_masuk": 0,
        "durasi": 10,
        "prioritas": 3,
        "batas_waktu": 30,
        "estimasi_durasi": 8,
        "durasi_aktual": 10
    },
]

pesanan_uji = [
    {
        "id": "B001",
        "waktu_masuk": 0,
        "durasi": 15,
        "prioritas": 3,
        "batas_waktu": 20,
        "estimasi_durasi": 12,
        "durasi_aktual": 15
    },
    {
        "id": "B002",
        "waktu_masuk": 2,
        "durasi": 5,
        "prioritas": 1,
        "batas_waktu": 12,
        "estimasi_durasi": 6,
        "durasi_aktual": 5
    },
    {
        "id": "B003",
        "waktu_masuk": 4,
        "durasi": 10,
        "prioritas": 2,
        "batas_waktu": 25,
        "estimasi_durasi": 8,
        "durasi_aktual": 10
    },
    {
        "id": "B004",
        "waktu_masuk": 25,
        "durasi": 8,
        "prioritas": 1,
        "batas_waktu": 35,
        "estimasi_durasi": 10,
        "durasi_aktual": 8
    },
]
# ==================================================
# BAGIAN 2 - VALIDASI DATA
# ==================================================

def validasi_pesanan(pesanan):
    kolom_wajib = [
        "id", "waktu_masuk", "durasi", "prioritas"
    ]

    for order in pesanan:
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
# BAGIAN 3 - ALGORITMA FIFO
# ==================================================

def fifo(pesanan):
    return sorted(
        pesanan,
        key=lambda order: order["waktu_masuk"]
    )


# ==================================================
# BAGIAN 4 - ALGORITMA SJF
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
                order["waktu_masuk"] for order in daftar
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
            waktu, terpilih["waktu_masuk"]
        ) + terpilih["durasi"]

        daftar.remove(terpilih)

    return antrean


# ==================================================
# BAGIAN 5 - ALGORITMA LPT
# ==================================================

def lpt(pesanan):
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
                order["waktu_masuk"] for order in daftar
            )
            continue

        terpilih = max(
            tersedia,
            key=lambda order: (
                order["durasi"],
                -order["waktu_masuk"]
            )
        )

        antrean.append(terpilih)

        waktu = max(
            waktu, terpilih["waktu_masuk"]
        ) + terpilih["durasi"]

        daftar.remove(terpilih)

    return antrean


# ==================================================
# BAGIAN 6 - PRIORITY SCHEDULING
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
                order["waktu_masuk"] for order in daftar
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
            waktu, terpilih["waktu_masuk"]
        ) + terpilih["durasi"]

        daftar.remove(terpilih)

    return antrean

# ==================================================
# WEIGHTED PRIORITY
# ==================================================

def weighted_priority(pesanan, waktu_sekarang=0):
    daftar = pesanan.copy()
    antrean = []
    waktu = waktu_sekarang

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

        def hitung_skor(order):
            lama_menunggu = waktu - order["waktu_masuk"]

            skor_prioritas = (
                (5 - order["prioritas"]) * 10
            )

            skor_menunggu = lama_menunggu * 0.5

            skor = skor_prioritas + skor_menunggu

            return skor

        terpilih = max(
            tersedia,
            key=lambda order: (
                hitung_skor(order),
                -order["waktu_masuk"]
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
# BAGIAN 7 - EVALUASI PERFORMA
# ==================================================

def evaluasi(antrean):
    waktu_selesai = 0
    total_tunggu = 0
    total_turnaround = 0
    maksimal = 0
    pesanan_terlambat = 0

    total_error = 0
    jumlah_mae = 0

    for order in antrean:
        waktu_mulai = max(
            waktu_selesai,
            order["waktu_masuk"]
        )

        waktu_tunggu = waktu_mulai - order["waktu_masuk"]

        waktu_selesai = waktu_mulai + order["durasi"]

        turnaround = waktu_selesai - order["waktu_masuk"]

        total_tunggu += waktu_tunggu
        total_turnaround += turnaround
        maksimal = max(maksimal, waktu_tunggu)

        # Menghitung pesanan terlambat
        if "batas_waktu" in order:
            if waktu_selesai > order["batas_waktu"]:
                pesanan_terlambat += 1

        # Menghitung MAE jika data aktual tersedia
        if "estimasi_durasi" in order and "durasi_aktual" in order:
            error = abs(
                order["estimasi_durasi"] - order["durasi_aktual"]
            )
            total_error += error
            jumlah_mae += 1

    if not antrean:
        return 0, 0, 0, 0, None

    jumlah = len(antrean)

    rata_tunggu = total_tunggu / jumlah
    rata_turnaround = total_turnaround / jumlah

    mae = total_error / jumlah_mae if jumlah_mae > 0 else None

    return (
        rata_tunggu,
        rata_turnaround,
        maksimal,
        pesanan_terlambat,
        mae
    )


# ==================================================
# BAGIAN 8 - MENAMPILKAN HASIL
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

    (
        rata_tunggu,
        rata_turnaround,
        maksimal,
        terlambat,
        mae
    ) = evaluasi(antrean)

    print("\nHasil evaluasi:")
    print("Rata-rata waktu tunggu:", round(rata_tunggu, 2), "menit")
    print("Rata-rata turnaround:", round(rata_turnaround, 2), "menit")
    print("Waktu tunggu terlama:", maksimal, "menit")
    print("Jumlah pesanan terlambat:", terlambat)

    if mae is not None:
        print("MAE:", round(mae, 2), "menit")
    else:
        print("MAE: Belum tersedia data waktu aktual")

# ==================================================
# BAGIAN 9 - PROSES ANTREAN
# ==================================================

def proses_antrean(pesanan, metode):
    validasi_pesanan(pesanan)
    metode = metode.upper()

    if metode == "FIFO":
        return fifo(pesanan)

    elif metode == "SJF":
        return sjf(pesanan)

    elif metode == "LPT":
        return lpt(pesanan)

    elif metode == "PRIORITY":
        return priority_scheduling(pesanan)

    elif metode == "WEIGHTED_PRIORITY":
        return weighted_priority(pesanan)

    else:
        raise ValueError("Metode antrean tidak dikenal")


# ==================================================
# BAGIAN 10 - MENJALANKAN SEMUA ALGORITMA
# ==================================================

def jalankan_semua(pesanan, judul):
    print("\n\n######################################")
    print(judul)
    print("######################################")

    try:
        validasi_pesanan(pesanan)
    except ValueError as error:
        print("Data pesanan tidak valid:", error)
        return

    metode = [
    ("FIFO", fifo(pesanan)),
    ("SJF", sjf(pesanan)),
    ("LPT", lpt(pesanan)),
    ("PRIORITY SCHEDULING", priority_scheduling(pesanan)),
    ("WEIGHTED PRIORITY", weighted_priority(pesanan))
]

    for nama, hasil in metode:
        tampilkan_hasil(nama, hasil)
        tampilkan_estimasi(hasil)


# ==================================================
# BAGIAN 11 - PROGRAM UTAMA
# ==================================================

if __name__ == "__main__":

    jalankan_semua(
        pesanan,
        "PENGUJIAN DATA UTAMA"
    )

    jalankan_semua(
        pesanan_uji,
        "PENGUJIAN DATA TAMBAHAN"
    )

    print("\n\n======================================")
    print("PENGUJIAN SELESAI")
    print("======================================")
