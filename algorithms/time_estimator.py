
# ==========================================
# K5FooD - TIME ESTIMATOR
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

        waktu_selesai = waktu_mulai + order["durasi"]
        waktu_tunggu = waktu_mulai - order["waktu_masuk"]

        hasil.append({
            "id": order["id"],
            "waktu_mulai": waktu_mulai,
            "waktu_selesai": waktu_selesai,
            "waktu_tunggu": waktu_tunggu
        })

        waktu_selesai_sebelumnya = waktu_selesai

    return hasil


def tampilkan_estimasi(antrean):
    hasil = estimasi_waktu(antrean)

    print("\n===== ESTIMASI WAKTU PESANAN =====")

    for order in hasil:
        print(
            order["id"],
            "| Mulai:", order["waktu_mulai"], "menit",
            "| Selesai:", order["waktu_selesai"], "menit",
            "| Tunggu:", order["waktu_tunggu"], "menit"
        )

    return hasil
