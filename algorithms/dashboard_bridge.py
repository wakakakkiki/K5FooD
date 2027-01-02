import csv
import os
import random
from datetime import datetime, timedelta

from algorithms.queue_optimizer import evaluasi, pesanan as pesanan_default, proses_antrean
from algorithms.time_estimator import (
    dynamic_estimation,
    estimasi_waktu,
    item_based_estimation,
    static_estimation,
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

METODE_OPTIONS = [
    ("FIFO", "FIFO", "Datang duluan"),
    ("SJF", "SJF", "Durasi tercepat"),
    ("LPT", "LPT", "Durasi terlama"),
    ("PRIORITY", "Priority", "Prioritas tertinggi"),
    ("WEIGHTED_PRIORITY", "Weighted", "Prioritas + tunggu"),
]
METODE_VALID = tuple(item[0] for item in METODE_OPTIONS)
LABEL_METODE = {kode: label for kode, label, _ in METODE_OPTIONS}

SKENARIO_SIMULASI = [
    {
        "id": "kasus_a",
        "label": "Studi Kasus A",
        "deskripsi": "Simulasi alur pesanan kafe (dominan minuman cepat & manual brew).",
        "defaults": {
            "jumlah_pesanan": 120,
            "persen_ojol": 35,
            "batas_toleransi": 25,
            "seed": 42,
        },
    },
    {
        "id": "kasus_b",
        "label": "Studi Kasus B",
        "deskripsi": "Simulasi alur kedai makanan/dimsum (durasi masak lebih berat).",
        "defaults": {
            "jumlah_pesanan": 80,
            "persen_ojol": 50,
            "batas_toleransi": 20,
            "seed": 7,
        },
    },
    {
        "id": "sintetis",
        "label": "Sintetis",
        "deskripsi": "Skenario acak campuran dengan variasi durasi dan prioritas lebih lebar.",
        "defaults": {
            "jumlah_pesanan": 150,
            "persen_ojol": 40,
            "batas_toleransi": 30,
            "seed": 99,
        },
    },
]
SKENARIO_MAP = {item["id"]: item for item in SKENARIO_SIMULASI}

_JAM_AWAL = datetime(2027, 1, 1, 17, 56)


def _format_jam_masuk(waktu_masuk_menit: int) -> str:
    waktu = _JAM_AWAL + timedelta(minutes=int(waktu_masuk_menit))
    return waktu.strftime("%H:%M")


def buat_data_pesanan_awal() -> list[dict]:
    meta_awal = [
        {
            "channel": "online",
            "status": "baru",
            "jumlah_item": 2,
            "items": [
                {"nama": "Nasi Goreng Spesial", "qty": 1, "harga": 25000},
                {"nama": "Es Kopi Susu", "qty": 1, "harga": 18000},
            ],
        },
        {
            "channel": "offline",
            "status": "dimasak",
            "jumlah_item": 1,
            "items": [
                {"nama": "Mie Ayam Bakso", "qty": 1, "harga": 27000},
            ],
        },
        {
            "channel": "online",
            "status": "baru",
            "jumlah_item": 3,
            "items": [
                {"nama": "Nasi Goreng Spesial", "qty": 1, "harga": 25000},
                {"nama": "Mie Ayam Bakso", "qty": 1, "harga": 27000},
                {"nama": "Soto Ayam", "qty": 1, "harga": 30000},
            ],
        },
    ]
    hasil = []
    for idx, item in enumerate(pesanan_default):
        order = dict(item)
        meta = meta_awal[idx] if idx < len(meta_awal) else {}
        order.setdefault("id", f"A{idx + 1:03d}")
        order.setdefault("waktu_masuk", 0)
        order.setdefault("durasi", 5)
        order.setdefault("prioritas", 2)
        order.setdefault("channel", meta.get("channel", "online"))
        order.setdefault("status", meta.get("status", "baru"))
        order.setdefault("jenis_item", "minuman")
        order.setdefault("jumlah_item", meta.get("jumlah_item", 1))
        order.setdefault("jam_masuk", _format_jam_masuk(order["waktu_masuk"]))

        is_online = str(order["channel"]).lower() == "online"
        items_default = meta.get("items") or [
            {
                "nama": "Nasi Goreng Spesial",
                "qty": order["jumlah_item"],
                "harga": 25000,
            }
        ]
        order.setdefault("items", [dict(it) for it in items_default])
        order.setdefault(
            "total_harga",
            sum(int(it["harga"]) * int(it["qty"]) for it in order["items"]),
        )
        order.setdefault("metode_bayar", "QRIS" if is_online else "Tunai")
        order.setdefault("ongkos_kirim", 8000 if is_online else 0)
        order.setdefault("catatan", "")
        order.setdefault("riwayat_waktu", {"baru": order["jam_masuk"]})
        hasil.append(order)
    return hasil


def _normalisasi_pesanan(raw_list: list[dict] | None) -> list[dict]:
    sumber = raw_list if raw_list is not None else buat_data_pesanan_awal()
    hasil = []
    for idx, item in enumerate(sumber, start=1):
        order = dict(item)
        order.setdefault("id", f"A{idx:03d}")
        order.setdefault("waktu_masuk", 0)
        order.setdefault("durasi", 5)
        order.setdefault("prioritas", 2)
        order.setdefault("channel", "online")
        order.setdefault("status", "baru")
        order.setdefault("jenis_item", "minuman")
        order.setdefault("jumlah_item", 1)
        order.setdefault("jam_masuk", _format_jam_masuk(order["waktu_masuk"]))
        hasil.append(order)
    return hasil


def hitung_ringkasan_penjual(
    raw_pesanan: list[dict] | None = None,
    metode: str = "FIFO",
    status_filter: str | None = None,
) -> dict:
    metode_bersih = (metode or "FIFO").upper()
    if metode_bersih not in METODE_VALID:
        metode_bersih = "FIFO"

    data = _normalisasi_pesanan(raw_pesanan)

    if data:
        antrean_urut = proses_antrean(data, metode_bersih)
        rata_tunggu_menit, rata_turnaround_menit, maksimal_menit, terlambat, mae = evaluasi(
            antrean_urut
        )
        estimasi_list = estimasi_waktu(antrean_urut)
        static_list = static_estimation(antrean_urut)
        item_list = item_based_estimation(antrean_urut)
        dynamic_list = dynamic_estimation(antrean_urut)
    else:
        antrean_urut = []
        rata_tunggu_menit = 0
        rata_turnaround_menit = 0
        maksimal_menit = 0
        terlambat = 0
        mae = None
        estimasi_list = []
        static_list = []
        item_list = []
        dynamic_list = []

    antrean_detail = []
    for idx, (order, est) in enumerate(zip(antrean_urut, estimasi_list), start=1):
        batas = order.get("batas_waktu")
        is_terlambat = batas is not None and est["waktu_selesai"] > batas
        detail = dict(order)
        detail["nomor_urut"] = idx
        detail["waktu_mulai"] = est["waktu_mulai"]
        detail["waktu_selesai"] = est["waktu_selesai"]
        detail["waktu_tunggu"] = est["waktu_tunggu"]
        detail["is_terlambat"] = is_terlambat
        antrean_detail.append(detail)

    total_online = sum(1 for o in data if o.get("channel") == "online")
    total_offline = sum(1 for o in data if o.get("channel") == "offline")
    total_aktif = sum(1 for o in data if o.get("status") != "selesai")

    counts_status = {
        "baru": 0,
        "dimasak": 0,
        "siap": 0,
        "selesai": 0,
        "diambil": 0,
        "dibatalkan": 0,
    }
    for o in data:
        st = o.get("status", "baru")
        if st in counts_status:
            counts_status[st] += 1

    if not data:
        fifo_avg = 0.0
        trend_label = "Belum ada data"
        trend_arah = "baseline"
    elif metode_bersih == "FIFO":
        fifo_avg = rata_tunggu_menit
        trend_label = "Baseline FIFO"
        trend_arah = "baseline"
    else:
        fifo_avg = evaluasi(proses_antrean(data, "FIFO"))[0]
        if fifo_avg <= 0:
            trend_label = "Setara FIFO"
            trend_arah = "baseline"
        else:
            selisih_persen = round(((fifo_avg - rata_tunggu_menit) / fifo_avg) * 100)
            if selisih_persen > 0:
                trend_label = f"{selisih_persen}% lebih cepat"
                trend_arah = "lebih_cepat"
            elif selisih_persen < 0:
                trend_label = f"{abs(selisih_persen)}% lebih lambat"
                trend_arah = "lebih_lambat"
            else:
                trend_label = "Setara FIFO"
                trend_arah = "baseline"

    return {
        "metode": metode_bersih,
        "total": len(data),
        "aktif": total_aktif,
        "online": total_online,
        "offline": total_offline,
        "terlambat": terlambat,
        "avg_tunggu_menit": round(rata_tunggu_menit, 2),
        "avg_tunggu_detik": int(round(rata_tunggu_menit * 60)),
        "fifo_avg_tunggu_menit": round(fifo_avg, 2),
        "trend_label": trend_label,
        "trend_arah": trend_arah,
        "avg_turnaround_menit": round(rata_turnaround_menit, 2),
        "max_tunggu_menit": maksimal_menit,
        "mae": round(mae, 2) if mae is not None else None,
        "counts_status": counts_status,
        "antrean": antrean_urut,
        "antrean_detail": antrean_detail,
        "estimasi_waktu": estimasi_list,
        "estimasi_metode": {
            "static": static_list,
            "item_based": item_list,
            "dynamic": dynamic_list,
        },
    }


def generate_pesanan_simulasi(
    skenario_id: str,
    jumlah_pesanan: int,
    persen_ojol: int,
    batas_toleransi: int,
    seed: int,
) -> list[dict]:
    rng = random.Random(seed)
    peluang_ojol = max(0, min(100, persen_ojol)) / 100.0
    waktu_masuk = 0
    daftar = []

    for idx in range(1, jumlah_pesanan + 1):
        if idx > 1:
            if skenario_id == "kasus_a":
                step = rng.choices(
                    [0, 1, 2, 3, 5, 7, 9, 12, 16],
                    weights=[20, 10, 10, 9, 9, 9, 10, 11, 12],
                )[0]
            elif skenario_id == "kasus_b":
                step = rng.choices(
                    [0, 1, 2, 4, 6, 9, 13, 17, 22],
                    weights=[20, 10, 8, 9, 9, 11, 11, 11, 11],
                )[0]
            else:
                step = rng.choices(
                    [0, 1, 2, 4, 7, 10, 14, 18, 24],
                    weights=[22, 8, 8, 9, 9, 10, 11, 11, 12],
                )[0]
            waktu_masuk += step

        if skenario_id == "kasus_a":
            jenis = rng.choices(
                ["minuman", "manual_brew", "makanan"],
                weights=[55, 25, 20],
            )[0]
            if jenis == "minuman":
                durasi = rng.choice([2, 3, 4, 5])
            elif jenis == "manual_brew":
                durasi = rng.choice([5, 6, 7])
            else:
                durasi = rng.choice([6, 7, 8, 9])
        elif skenario_id == "kasus_b":
            jenis = rng.choices(
                ["makanan", "minuman"],
                weights=[70, 30],
            )[0]
            durasi = rng.choice([5, 6, 8, 10, 12]) if jenis == "makanan" else rng.choice([2, 3, 4])
        else:
            jenis = rng.choice(["minuman", "manual_brew", "makanan"])
            durasi = rng.choice([2, 3, 4, 5, 6, 8, 10, 12, 14])

        channel = "online" if rng.random() < peluang_ojol else "offline"

        if channel == "online":
            prioritas = rng.choices([1, 2, 3], weights=[45, 40, 15])[0]
        else:
            prioritas = rng.choices([2, 3, 4], weights=[35, 45, 20])[0]

        estimasi_durasi = max(1, durasi + rng.randint(-2, 2))
        jumlah_item = rng.choices([1, 2, 3, 4], weights=[30, 38, 22, 10])[0]

        daftar.append(
            {
                "id": f"S{idx:03d}",
                "waktu_masuk": waktu_masuk,
                "durasi": durasi,
                "prioritas": prioritas,
                "batas_waktu": waktu_masuk + batas_toleransi,
                "estimasi_durasi": estimasi_durasi,
                "durasi_aktual": durasi,
                "channel": channel,
                "jenis_item": jenis,
                "jumlah_item": jumlah_item,
            }
        )

    return daftar


def jalankan_simulasi_skenario(
    skenario_id: str = "kasus_a",
    jumlah_pesanan: int = 120,
    persen_ojol: int = 35,
    batas_toleransi: int = 25,
    seed: int = 42,
) -> dict:
    skenario = SKENARIO_MAP.get(skenario_id, SKENARIO_SIMULASI[0])
    data_sim = generate_pesanan_simulasi(
        skenario["id"],
        jumlah_pesanan=jumlah_pesanan,
        persen_ojol=persen_ojol,
        batas_toleransi=batas_toleransi,
        seed=seed,
    )

    hasil_metode = []
    for kode, label, _ in METODE_OPTIONS:
        antrean_urut = proses_antrean(data_sim, kode)
        rata_tunggu, rata_turnaround, maksimal, terlambat, mae = evaluasi(antrean_urut)
        hasil_metode.append(
            {
                "kode": kode,
                "label": label,
                "avg_tunggu": round(rata_tunggu, 1),
                "avg_turnaround": round(rata_turnaround, 1),
                "max_tunggu": round(maksimal, 1),
                "terlambat": terlambat,
                "mae": round(mae, 2) if mae is not None else None,
                "is_best": False,
            }
        )

    terbaik = min(
        hasil_metode,
        key=lambda item: (item["avg_tunggu"], item["terlambat"], item["max_tunggu"]),
    )
    terbaik["is_best"] = True

    return {
        "skenario_id": skenario["id"],
        "skenario_label": skenario["label"],
        "skenario_deskripsi": skenario["deskripsi"],
        "parameter": {
            "jumlah_pesanan": jumlah_pesanan,
            "persen_ojol": persen_ojol,
            "batas_toleransi": batas_toleransi,
            "seed": seed,
        },
        "hasil": hasil_metode,
        "strategi_terbaik": terbaik["label"],
        "catatan": "Hasil simulasi berdasarkan asumsi, bukan data lapangan.",
    }


def ekspor_simulasi_csv(simulasi_result: dict, folder_output: str | None = None) -> str:
    target_dir = folder_output or os.path.join(BASE_DIR, "exports")
    os.makedirs(target_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    skenario_id = simulasi_result.get("skenario_id", "simulasi")
    filename = f"hasil_simulasi_{skenario_id}_{timestamp}.csv"
    file_path = os.path.join(target_dir, filename)

    param = simulasi_result.get("parameter", {})
    with open(file_path, mode="w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                "Skenario",
                "Jumlah Pesanan",
                "Persen Ojol (%)",
                "Batas Toleransi (mnt)",
                "Seed",
                "Strategi",
                "Rata-rata Tunggu (mnt)",
                "Rata-rata Turnaround (mnt)",
                "Tunggu Maks (mnt)",
                "Terlambat",
                "MAE (mnt)",
                "Terbaik",
            ]
        )
        for row in simulasi_result.get("hasil", []):
            writer.writerow(
                [
                    simulasi_result.get("skenario_label", ""),
                    param.get("jumlah_pesanan", ""),
                    param.get("persen_ojol", ""),
                    param.get("batas_toleransi", ""),
                    param.get("seed", ""),
                    row.get("label", ""),
                    row.get("avg_tunggu", ""),
                    row.get("avg_turnaround", ""),
                    row.get("max_tunggu", ""),
                    row.get("terlambat", ""),
                    row.get("mae", ""),
                    "Ya" if row.get("is_best") else "Tidak",
                ]
            )

    return file_path