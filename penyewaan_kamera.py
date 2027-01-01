from datetime import datetime

paket = {
    1: ("Paket Vlog", 175000, "Kamera mirrorless, mic clip-on, mini tripod"),
    2: ("Paket Foto", 250000, "Kamera DSLR, lensa 50mm, tas kamera, 2 baterai"),
    3: ("Paket Studio", 400000, "Kamera full-frame, 2 lighting LED, tripod pro"),
}

print("=== PENYEWAAN KAMERA LENSAKITA ===")
for k, v in paket.items():
    print(f"{k}. {v[0]} - Rp {v[1]:,} ({v[2]})")

nama      = input("\nNama Penyewa                  : ")
pilih     = int(input("Pilih Paket (1-3)             : "))
tgl_mulai = input("Tanggal Pinjam (DD-MM-YYYY)   : ")
tgl_akhir = input("Tanggal Kembali (DD-MM-YYYY)  : ")

if pilih not in paket:
    print("Paket tidak tersedia!")
    exit()

nama_paket, harga, perlengkapan = paket[pilih]
lama = (datetime.strptime(tgl_akhir, "%d-%m-%Y") - datetime.strptime(tgl_mulai, "%d-%m-%Y")).days
if lama <= 0:
    print("Tanggal kembali harus setelah tanggal pinjam!")
    exit()

total    = harga * lama
diskon   = 20 if lama >= 5 else 10 if lama >= 2 else 0
potongan = total * diskon // 100
bonus    = "Gratis SD Card 64GB" if lama >= 5 and pilih in (2, 3) else "Tidak ada"
bayar    = total - potongan

print("\n============ RINCIAN PENYEWAAN ============")
print(f"Nama Penyewa  : {nama}")
print(f"Paket         : {nama_paket} ({perlengkapan})")
print(f"Tanggal Sewa  : {tgl_mulai} s/d {tgl_akhir} ({lama} hari)")
print(f"Total Biaya   : Rp {total:,}")
print(f"Diskon        : {diskon}% (Rp {potongan:,})")
print(f"Bonus         : {bonus}")
print(f"Total Bayar   : Rp {bayar:,}")
print("===========================================")
