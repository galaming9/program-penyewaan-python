# Program Penyewaan Kamera (LensaKita)

Aplikasi CLI Python singkat untuk menghitung biaya penyewaan paket kamera dan perlengkapan foto berdasarkan selisih tanggal pinjam dan tanggal kembali menggunakan `datetime`.

## Daftar Paket

1. **Paket Vlog** — `Rp 175,000`/hari (`Kamera mirrorless, mic clip-on, mini tripod`)
2. **Paket Foto** — `Rp 250,000`/hari (`Kamera DSLR, lensa 50mm, tas kamera, 2 baterai`)
3. **Paket Studio** — `Rp 400,000`/hari (`Kamera full-frame, 2 lighting LED, tripod pro`)

## Ketentuan Diskon & Bonus

- **1 hari:** diskon `0%`
- **2–4 hari:** diskon `10%`
- **5 hari atau lebih:** diskon `20%` (bonus **Gratis SD Card 64GB** untuk Paket Foto dan Paket Studio)

## Cara Menjalankan

```bash
python penyewaan_kamera.py
```

Atau di Windows dengan Python Launcher:

```bash
py penyewaan_kamera.py
```

## Penjelasan Kode

1. **`from datetime import datetime`** — Mengimpor kelas `datetime` agar teks tanggal bisa diubah menjadi objek tanggal dan langsung dihitung selisih harinya.
2. **`paket = {...}`** — Dictionary yang memetakan nomor paket (`1`–`3`) ke tuple `(nama paket, harga per hari, perlengkapan)` sehingga tidak memerlukan percabangan `if/elif` panjang.
3. **`for k, v in paket.items():`** — Melakukan perulangan pada seluruh isi dictionary `paket` untuk menampilkan daftar menu (`k` adalah nomor paket, `v[0]` nama, `v[1]` harga, `v[2]` perlengkapan).
4. **`input(...)` & `int(...)`** — Membaca input nama penyewa (`str`), nomor paket yang dikonversi ke bilangan bulat (`int`), serta tanggal pinjam dan tanggal kembali berformat `DD-MM-YYYY`.
5. **`if pilih not in paket:`** — Memastikan nomor paket tersedia (`1`, `2`, atau `3`). Jika tidak valid, program menampilkan pesan kesalahan lalu berhenti dengan `exit()`.
6. **`nama_paket, harga, perlengkapan = paket[pilih]`** — Memecah (*unpacking*) tuple data paket terpilih ke tiga variabel terpisah agar lebih mudah dipakai di perhitungan dan output.
7. **`datetime.strptime(...)` & `.days` + `if lama <= 0:`** — Mengubah teks `tgl_akhir` dan `tgl_mulai` menjadi objek tanggal (`%d-%m-%Y`), menghitung selisih hari via `.days` (sudah otomatis menangani beda bulan, beda tahun, dan tahun kabisat), serta menolak jika tanggal kembali tidak lebih besar dari tanggal pinjam.
8. **Perhitungan biaya (`total`, `diskon`, `potongan`, `bonus`, `bayar`)** —
   - `total = harga * lama`: total biaya kotor sebelum potongan.
   - `diskon = 20 if lama >= 5 else 10 if lama >= 2 else 0`: *ternary* bertingkat untuk menentukan persen diskon berdasarkan durasi.
   - `potongan = total * diskon // 100`: nominal potongan rupiah memakai pembagian bulat (`//`) agar tidak muncul desimal.
   - `bonus = "Gratis SD Card 64GB" if lama >= 5 and pilih in (2, 3) else "Tidak ada"`: memberikan bonus hanya untuk Paket 2 & 3 dengan lama sewa minimal 5 hari.
   - `bayar = total - potongan`: total akhir yang harus dibayar penyewa.
9. **Output struk (`print(f"...")`)** — Menampilkan ringkasan transaksi lengkap memakai *f-string*; penanda `{:,}` otomatis menambahkan pemisah ribuan pada angka rupiah.

---

## 2. Penjualan & Rental Gaming (PixelGear)

File: `penjualan_rental_gaming.py`

Aplikasi CLI Python singkat untuk 2 produk penjualan barang dan 1 layanan rental dengan tanggal transaksi otomatis dari sistem, satuan dinamis (`unit` / `hari`), serta satu rumus diskon bertingkat dari *dictionary*.

### Daftar Produk & Ketentuan Promo

1. **Headset Gaming** — `Rp 180,000` / `unit` (`>= 5` unit: diskon `8%`; `>= 15` unit: diskon `15%` + bonus **1 Stand Headset**)
2. **Keyboard Mechanical** — `Rp 350,000` / `unit` (`>= 4` unit: diskon `6%`; `>= 10` unit: diskon `12%` + bonus **1 Keycap Puller**)
3. **Sewa Console PS5** — `Rp 120,000` / `hari` (`>= 2` hari: diskon `10%`; `>= 5` hari: diskon `20%` + bonus **Gratis 1 Stik Tambahan**)

### Cara Menjalankan

```bash
python penjualan_rental_gaming.py
```

Atau di Windows dengan Python Launcher:

```bash
py penjualan_rental_gaming.py
```

### Penjelasan Kode

1. **`from datetime import datetime`** — Mengimpor `datetime` untuk mengambil tanggal transaksi hari ini secara otomatis (`datetime.now().strftime("%d-%m-%Y")`).
2. **`produk = {...}`** — Dictionary yang memetakan nomor pilihan (`1`–`3`) ke tuple 8 elemen `(nama, satuan, harga, min1, d1, min2, d2, hadiah)` agar seluruh aturan harga, diskon, dan bonus terpusat di satu struktur.
3. **`for k, v in produk.items():`** — Menampilkan seluruh katalog dengan perataan nama `{v[0]:<20}` dan format ribuan `{v[2]:,}`.
4. **Input & Validasi (`nama`, `pilih`, `jumlah`)** — Membaca nama pelanggan dan pilihan produk; jika pilihan tidak ada di `produk`, program berhenti dengan `exit()`. Setelah *unpacking*, prompt input otomatis menyesuaikan satuan (`unit` atau `hari`) dan menolak angka `<= 0`.
5. **Perhitungan & Struk** — Menghitung `total = harga * jumlah`, memilih tier diskon (`d2`, `d1`, atau `0`), potongan bulat `total * diskon // 100`, bonus saat `jumlah >= min2`, serta `bayar = total - potongan`, lalu mencetak struk memakai *f-string*.
