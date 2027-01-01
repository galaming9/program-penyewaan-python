# Mengimpor kelas datetime untuk mengambil tanggal transaksi otomatis hari ini
from datetime import datetime

# Menyimpan katalog produk dalam dictionary:
# nomor -> (nama, satuan, harga, batas_diskon1, persen1, batas_diskon2, persen2, bonus_maks)
produk = {
    1: ("Headset Gaming",      "unit", 180000,  5,  8, 15, 15, "1 Stand Headset"),
    2: ("Keyboard Mechanical", "unit", 350000,  4,  6, 10, 12, "1 Keycap Puller"),
    3: ("Sewa Console PS5",    "hari", 120000,  2, 10,  5, 20, "Gratis 1 Stik Tambahan"),
}

# Menampilkan header dan seluruh daftar produk/layanan ke layar
print("=== PIXELGEAR - PENJUALAN & RENTAL GAMING ===")
for k, v in produk.items():  # Mengulang isi dictionary (k = nomor, v = tuple data produk)
    print(f"{k}. {v[0]:<20} - Rp {v[2]:,} / {v[1]}")  # Menampilkan nomor, nama rata kiri 20 karakter, harga, dan satuan

# Mengambil tanggal transaksi otomatis dari sistem dengan format DD-MM-YYYY
tanggal = datetime.now().strftime("%d-%m-%Y")

# Menerima input nama pelanggan dan nomor pilihan produk
nama  = input("\nNama Pelanggan     : ")  # Menyimpan nama pelanggan sebagai teks (str)
pilih = int(input("Pilih Produk (1-3) : "))  # Menyimpan nomor pilihan dan mengubahnya ke angka bulat (int)

# Memvalidasi apakah nomor produk tersedia di dalam dictionary produk
if pilih not in produk:
    print("Produk tidak tersedia!")  # Pesan kesalahan jika pilihan bukan 1, 2, atau 3
    exit()  # Menghentikan program

# Memecah (unpacking) data produk terpilih ke variabel masing-masing
nama_produk, satuan, harga, min1, d1, min2, d2, hadiah = produk[pilih]

# Meminta jumlah pembelian/lama sewa menyesuaikan satuan produk ("unit" atau "hari")
jumlah = int(input(f"Jumlah ({satuan})      : "))  # Mengubah input jumlah unit atau lama hari menjadi angka bulat (int)
if jumlah <= 0:
    print(f"Jumlah {satuan} harus lebih dari 0!")  # Pesan error jika jumlah 0 atau negatif
    exit()  # Menghentikan program

# Menghitung total harga, diskon, potongan, bonus, dan total akhir
total    = harga * jumlah  # Total harga kotor = harga satuan dikali jumlah unit/hari
diskon   = d2 if jumlah >= min2 else d1 if jumlah >= min1 else 0  # Memilih persen diskon sesuai tier batas jumlah
potongan = total * diskon // 100  # Menghitung nominal diskon rupiah dengan pembagian bulat (//) agar tanpa desimal
bonus    = hadiah if jumlah >= min2 else "Tidak ada"  # Memberikan bonus jika memenuhi syarat tier tertinggi
bayar    = total - potongan  # Total akhir yang harus dibayar setelah dikurangi diskon

# Menampilkan struk rincian transaksi dengan f-string
print("\n============= RINCIAN TRANSAKSI =============")
print(f"Tanggal       : {tanggal}")  # Menampilkan tanggal transaksi otomatis
print(f"Pelanggan     : {nama}")  # Menampilkan nama pelanggan
print(f"Produk        : {nama_produk}")  # Menampilkan nama produk atau layanan
print(f"Harga Satuan  : Rp {harga:,} / {satuan}")  # Menampilkan tarif per unit/hari berformat ribuan
print(f"Jumlah        : {jumlah} {satuan}")  # Menampilkan jumlah unit dibeli atau lama hari sewa
print(f"Total Harga   : Rp {total:,}")  # Menampilkan total biaya kotor sebelum diskon
print(f"Diskon        : {diskon}% (Rp {potongan:,})")  # Menampilkan persen dan nominal potongan diskon
print(f"Bonus         : {bonus}")  # Menampilkan bonus yang diperoleh
print(f"Total Bayar   : Rp {bayar:,}")  # Menampilkan total pembayaran akhir
print("=============================================")
