
# ==================================================
# K5FooD - TEST QUEUE OPTIMIZER
# Pengujian FIFO, SJF, dan Priority Scheduling
# ==================================================

from algorithms.queue_optimizer import (
    fifo,
    sjf,
    lpt,
    priority_scheduling,
    weighted_priority,
    evaluasi,
    validasi_pesanan,
    pesanan_uji,
    proses_antrean
)

# Data untuk pengujian
pesanan = [
    {"id": "T001", "waktu_masuk": 0, "durasi": 20, "prioritas": 2},
    {"id": "T002", "waktu_masuk": 0, "durasi": 5, "prioritas": 1},
    {"id": "T003", "waktu_masuk": 0, "durasi": 10, "prioritas": 3},
]


# Menguji urutan FIFO
hasil_fifo = fifo(pesanan)

assert [x["id"] for x in hasil_fifo] == [
    "T001", "T002", "T003"
]


# Menguji urutan SJF
hasil_sjf = sjf(pesanan)

assert [x["id"] for x in hasil_sjf] == [
    "T002", "T003", "T001"
]


# Menguji urutan Priority
hasil_priority = priority_scheduling(pesanan)

assert [x["id"] for x in hasil_priority] == [
    "T002", "T001", "T003"
]

# Menguji urutan LPT
hasil_lpt = lpt(pesanan)

assert [x["id"] for x in hasil_lpt] == [
    "T001", "T003", "T002"
]


# Menguji Weighted Priority
hasil_weighted = weighted_priority(pesanan)

assert len(hasil_weighted) == len(pesanan)


# Menguji evaluasi
rata_tunggu, rata_turnaround, maksimal, pesanan_terlambat, mae = evaluasi(hasil_sjf)

assert round(rata_tunggu, 2) == 6.67
assert round(rata_turnaround, 2) == 18.33
assert maksimal == 15


print("================================")
print("SEMUA PENGUJIAN BERHASIL!")
print("================================")
print("FIFO: LULUS")
print("SJF: LULUS")
print("Priority Scheduling: LULUS")
print("Evaluasi: LULUS")

# ==========================================
# PENGUJIAN DATA TIDAK VALID
# ==========================================

print("\n===== PENGUJIAN DATA TIDAK VALID =====")

data_salah = [
    {
        "id": "X001",
        "waktu_masuk": 0,
        "durasi": 0,
        "prioritas": 1
    }
]

try:
    validasi_pesanan(data_salah)
    print("GAGAL: Data tidak valid diterima.")

except ValueError as error:
    print("BERHASIL: Data tidak valid berhasil ditolak.")
    print("Keterangan:", error)
from algorithms.queue_optimizer import proses_antrean

print("\n===== PENGUJIAN FUNGSI UTAMA =====")

hasil = proses_antrean(pesanan_uji, "SJF")

assert hasil[0]["id"] == "B001"
assert len(hasil) == len(pesanan_uji)

print("Fungsi utama: LULUS")

# Menguji Weighted Priority melalui fungsi utama
hasil_weighted = proses_antrean(pesanan, "WEIGHTED_PRIORITY")

assert len(hasil_weighted) == len(pesanan)

print("Weighted Priority: LULUS")