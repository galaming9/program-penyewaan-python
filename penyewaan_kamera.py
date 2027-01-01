# Mengimpor kelas datetime untuk mengubah teks tanggal menjadi objek tanggal dan menghitung selisih hari
from datetime import datetime

# Menyimpan daftar paket sewa dalam dictionary: nomor -> (nama paket, harga per hari, perlengkapan)
paket = {
    1: ("Paket Vlog", 175000, "Kamera mirrorless, mic clip-on, mini tripod"),
    2: ("Paket Foto", 250000, "Kamera DSLR, lensa 50mm, tas kamera, 2 baterai"),
    3: ("Paket Studio", 400000, "Kamera full-frame, 2 lighting LED, tripod pro"),
}

# Menampilkan judul program dan daftar paket ke layar
print("=== PENYEWAAN KAMERA LENSAKITA ===")
for k, v in paket.items():  # Mengulang setiap isi dictionary paket (k = nomor, v = tuple data paket)
    print(f"{k}. {v[0]} - Rp {v[1]:,} ({v[2]})")  # Menampilkan nomor, nama, harga berformat ribuan, dan perlengkapan

# Menerima input data dari pengguna
nama      = input("\nNama Penyewa                  : ")  # Menyimpan nama penyewa (teks/str)
pilih     = int(input("Pilih Paket (1-3)             : "))  # Menyimpan nomor paket dan mengubahnya ke angka bulat (int)
tgl_mulai = input("Tanggal Pinjam (DD-MM-YYYY)   : ")  # Menyimpan tanggal mulai sewa (format DD-MM-YYYY)
tgl_akhir = input("Tanggal Kembali (DD-MM-YYYY)  : ")  # Menyimpan tanggal kembali (format DD-MM-YYYY)

# Memvalidasi apakah nomor paket yang dipilih ada di dalam dictionary paket
if pilih not in paket:
    print("Paket tidak tersedia!")  # Menampilkan pesan kesalahan jika pilihan bukan 1, 2, atau 3
    exit()  # Menghentikan program

# Mengambil data paket terpilih lalu memecahnya ke tiga variabel (unpacking)
nama_paket, harga, perlengkapan = paket[pilih]

# Mengubah teks tanggal menjadi objek datetime, lalu menghitung selisih harinya (.days)
lama = (datetime.strptime(tgl_akhir, "%d-%m-%Y") - datetime.strptime(tgl_mulai, "%d-%m-%Y")).days

# Memastikan tanggal kembali berada setelah tanggal pinjam (minimal 1 hari)
if lama <= 0:
    print("Tanggal kembali harus setelah tanggal pinjam!")  # Pesan error jika selisih hari 0 atau negatif
    exit()  # Menghentikan program

# Menghitung rincian biaya, diskon, bonus, dan total pembayaran akhir
total    = harga * lama  # Total biaya kotor = harga per hari dikali lama sewa
diskon   = 20 if lama >= 5 else 10 if lama >= 2 else 0  # Diskon 20% (>=5 hari), 10% (2-4 hari), 0% (1 hari)
potongan = total * diskon // 100  # Menghitung nominal potongan rupiah dengan pembagian bulat (//) agar tanpa koma
bonus    = "Gratis SD Card 64GB" if lama >= 5 and pilih in (2, 3) else "Tidak ada"  # Bonus khusus >=5 hari untuk Paket 2 & 3
bayar    = total - potongan  # Total akhir yang harus dibayar setelah dikurangi diskon

# Menampilkan struk rincian transaksi penyewaan dengan f-string
print("\n============ RINCIAN PENYEWAAN ============")
print(f"Nama Penyewa  : {nama}")  # Menampilkan nama penyewa
print(f"Paket         : {nama_paket} ({perlengkapan})")  # Menampilkan paket dan perlengkapan
print(f"Tanggal Sewa  : {tgl_mulai} s/d {tgl_akhir} ({lama} hari)")  # Menampilkan rentang tanggal dan durasi sewa
print(f"Total Biaya   : Rp {total:,}")  # Menampilkan total biaya sebelum diskon (format ribuan)
print(f"Diskon        : {diskon}% (Rp {potongan:,})")  # Menampilkan persentase dan nominal potongan diskon
print(f"Bonus         : {bonus}")  # Menampilkan bonus yang didapat
print(f"Total Bayar   : Rp {bayar:,}")  # Menampilkan total pembayaran akhir
print("===========================================")
