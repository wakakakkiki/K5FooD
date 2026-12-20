
# ==========================================
# K5FooD - TIME ESTIMATOR
# ==========================================

import math


# ==========================================
# 1. STATIC ESTIMATION
# Waktu persiapan menggunakan angka tetap
# ==========================================

def static_estimation(antrean, waktu_tetap=10):
    hasil = []

    for order in antrean:
        hasil.append({
            "id": order["id"],
            "estimasi": waktu_tetap
        })

    return hasil


# ==========================================
# 2. ITEM-BASED ESTIMATION
# Berdasarkan jenis dan jumlah item
# ==========================================

def item_based_estimation(antrean):
    waktu_item = {
        "minuman": 3,
        "makanan": 8,
        "manual_brew": 6
    }

    hasil = []

    for order in antrean:
        jenis = order.get("jenis_item", "minuman")
        jumlah = order.get("jumlah_item", 1)

        waktu_per_item = waktu_item.get(jenis, 3)
        estimasi = waktu_per_item * jumlah

        hasil.append({
            "id": order["id"],
            "jenis_item": jenis,
            "jumlah_item": jumlah,
            "estimasi": estimasi
        })

    return hasil


# ==========================================
# 3. DYNAMIC ESTIMATION
# Berdasarkan antrean aktif dan kapasitas alat
# ==========================================

def dynamic_estimation(antrean, kapasitas_alat=2):
    if kapasitas_alat < 1:
        raise ValueError("Kapasitas alat minimal 1")

    hasil = []
    total_durasi = 0

    for order in antrean:
        total_durasi += order["durasi"]

        estimasi = math.ceil(
            total_durasi / kapasitas_alat
        )

        hasil.append({
            "id": order["id"],
            "estimasi": estimasi
        })

    return hasil


# ==========================================
# 4. ESTIMASI WAKTU ANTREAN
# ==========================================

def estimasi_waktu(antrean):
    if not antrean:
        print("Tidak ada pesanan.")
        return []

    waktu_selesai_sebelumnya = 0
    hasil = []

    for order in antrean:
        waktu_mulai = max(
            waktu_selesai_sebelumnya,
            order["waktu_masuk"]
        )

        waktu_selesai = (
            waktu_mulai + order["durasi"]
        )

        waktu_tunggu = (
            waktu_mulai - order["waktu_masuk"]
        )

        hasil.append({
            "id": order["id"],
            "waktu_mulai": waktu_mulai,
            "waktu_selesai": waktu_selesai,
            "waktu_tunggu": waktu_tunggu
        })

        waktu_selesai_sebelumnya = waktu_selesai

    return hasil


# ==========================================
# 5. MENAMPILKAN SEMUA ESTIMASI
# ==========================================

def tampilkan_estimasi(antrean):
    hasil = estimasi_waktu(antrean)

    if not hasil:
        return []

    static = static_estimation(antrean)
    item_based = item_based_estimation(antrean)
    dynamic = dynamic_estimation(antrean)

    print("\n===== ESTIMASI WAKTU PESANAN =====")

    for order in hasil:
        print(
            order["id"],
            "| Mulai:", order["waktu_mulai"], "menit",
            "| Selesai:", order["waktu_selesai"], "menit",
            "| Tunggu:", order["waktu_tunggu"], "menit"
        )

    print("\n===== PERBANDINGAN METODE ESTIMASI =====")

    for i, order in enumerate(antrean):
        print("\nPesanan:", order["id"])
        print("Static Estimation:", static[i]["estimasi"], "menit")
        print("Item-Based Estimation:", item_based[i]["estimasi"], "menit")
        print("Dynamic Estimation:", dynamic[i]["estimasi"], "menit")

    return hasil
