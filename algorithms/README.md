
# K5FooD - Modul Algoritma

## Deskripsi
Modul ini digunakan untuk mengatur antrean pesanan toko atau kafe, baik pesanan dine-in maupun online.

## Algoritma yang digunakan

1. FIFO (First In First Out)
   - Pesanan diproses berdasarkan waktu kedatangan.

2. SJF (Shortest Job First)
   - Pesanan dengan durasi pengerjaan paling singkat diprioritaskan.

3. Priority Scheduling
   - Pesanan dengan nilai prioritas terkecil diproses lebih dahulu.
   - Prioritas 1 merupakan prioritas tertinggi.

## Fitur
- Pengurutan antrean pesanan.
- Perhitungan waktu tunggu.
- Perhitungan turnaround time.
- Perhitungan rata-rata waktu tunggu.
- Perhitungan rata-rata turnaround time.
- Validasi data pesanan.
- Pemilihan metode algoritma melalui fungsi utama.

## File
- queue_optimizer.py: implementasi algoritma.
- time_estimator.py: modul estimasi waktu.
- test_queue_optimizer.py: pengujian algoritma.
- __init__.py: pengaturan import modul.

## Fungsi utama

    proses_antrean(pesanan, metode)

Metode yang tersedia:
- FIFO
- SJF
- PRIORITY
