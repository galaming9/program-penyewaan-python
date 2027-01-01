# Program Penyewaan Kamera (LensaKita)

Aplikasi CLI Python sederhana untuk mengelola penyewaan kamera dan perlengkapan foto. Program ini mendukung pengelolaan stok otomatis, diskon member, proses pengembalian beserta denda keterlambatan, dan pencatatan riwayat transaksi selama sesi berjalan.

## Cara Menjalankan

Pastikan Python 3 sudah terpasang, lalu jalankan salah satu perintah berikut di terminal:

```bash
python penyewaan_kamera.py
```

Atau di Windows jika menggunakan Python Launcher:

```bash
py penyewaan_kamera.py
```

## Fitur

1. **Lihat Katalog & Stok** — menampilkan daftar kamera dan perlengkapan foto (kode `K1`–`K4`), tarif sewa per hari, dan sisa stok.
2. **Sewa Alat** — memvalidasi stok dan tanggal (`DD-MM-YYYY`), menghitung durasi sewa serta **diskon member 10%**, mengurangi stok otomatis, membuat ID transaksi (`SW-001`, dst.), dan mencetak struk.
3. **Pengembalian Alat** — mencari transaksi berdasarkan ID, memvalidasi tanggal kembali aktual, menghitung **denda keterlambatan Rp 25.000/hari per unit**, dan mengembalikan stok alat.
4. **Riwayat Transaksi** — menampilkan seluruh transaksi lengkap dengan durasi, total biaya, denda, dan status (`Dipinjam` / `Selesai`).
5. **Keluar** — menutup aplikasi.
