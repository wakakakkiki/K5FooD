# K5FooD - Modul Algoritma

## Deskripsi
Modul ini digunakan untuk mengelola dan mengoptimalkan antrean pesanan pada UMKM kuliner, baik pesanan dine-in maupun online.

## Algoritma yang Digunakan

1. **FIFO (First In First Out)**
   - Pesanan diproses berdasarkan urutan waktu kedatangan.

2. **SJF (Shortest Job First)**
   - Pesanan dengan durasi pengerjaan paling singkat diprioritaskan.

3. **LPT (Longest Processing Time)**
   - Pesanan dengan durasi pengerjaan paling lama diprioritaskan.

4. **Priority Scheduling**
   - Pesanan diproses berdasarkan tingkat prioritas.
   - Prioritas 1 merupakan prioritas tertinggi.

5. **Weighted Priority**
   - Menggabungkan tingkat prioritas dan lama waktu menunggu.
   - Pesanan mendapatkan skor berdasarkan bobot prioritas dan waktu tunggu.

## Fitur

- Pengurutan antrean pesanan.
- Perhitungan waktu tunggu.
- Perhitungan turnaround time.
- Perhitungan rata-rata waktu tunggu.
- Perhitungan rata-rata turnaround time.
- Perhitungan waktu tunggu maksimal.
- Identifikasi pesanan terlambat.
- Evaluasi kesalahan estimasi menggunakan MAE.
- Validasi data pesanan.
- Pemilihan metode algoritma melalui fungsi utama.
- Estimasi waktu persiapan pesanan.

## File

- `queue_optimizer.py`: Implementasi algoritma optimasi antrean.
- `time_estimator.py`: Modul estimasi waktu persiapan pesanan.
- `test_queue_optimizer.py`: Pengujian algoritma antrean.
- `__init__.py`: Pengaturan package dan import modul.

## Fungsi Utama

```python
proses_antrean(pesanan, metode)
```

### Metode yang Tersedia

- `FIFO`
- `SJF`
- `LPT`
- `PRIORITY`
- `WEIGHTED_PRIORITY`

## Tujuan Pengembangan

Membandingkan beberapa metode penjadwalan antrean untuk membantu UMKM kuliner mengelola pesanan secara lebih efisien serta memahami performa setiap algoritma berdasarkan metrik evaluasi.