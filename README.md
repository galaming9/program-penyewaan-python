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
