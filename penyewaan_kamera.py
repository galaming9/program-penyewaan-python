from datetime import datetime

katalog = {
    "K1": {"nama": "Canon EOS 200D (DSLR)", "harga": 150000, "stok": 4},
    "K2": {"nama": "Sony A6400 (Mirrorless)", "harga": 220000, "stok": 3},
    "K3": {"nama": "GoPro Hero 12 (Action Cam)", "harga": 100000, "stok": 5},
    "K4": {"nama": "Paket Tripod + Ring Light", "harga": 75000, "stok": 6},
}

riwayat = []
DENDA_PER_HARI = 25000
DISKON_MEMBER = 10


def format_rp(nominal):
    return f"Rp {nominal:,}".replace(",", ".")


def parse_tgl(teks):
    return datetime.strptime(teks.strip(), "%d-%m-%Y")


def tampilkan_katalog():
    print("\n--- KATALOG ALAT LENSAKITA ---")
    for kode, item in katalog.items():
        print(
            f"{kode} | {item['nama']:<28} | {format_rp(item['harga'])}/hari | Stok: {item['stok']}"
        )


while True:
    print("\n=== LENSAKITA - PENYEWAAN KAMERA ===")
    print("1. Lihat Katalog & Stok")
    print("2. Sewa Alat")
    print("3. Pengembalian Alat")
    print("4. Riwayat Transaksi")
    print("5. Keluar")

    menu = input("Pilih menu (1-5): ").strip()

    if menu == "1":
        tampilkan_katalog()

    elif menu == "2":
        tampilkan_katalog()
        kode = input("\nMasukkan kode alat (K1-K4) : ").strip().upper()
        if kode not in katalog:
            print("Kode alat tidak ditemukan.")
            continue

        item = katalog[kode]
        if item["stok"] == 0:
            print("Maaf, stok alat ini sedang habis.")
            continue

        try:
            jumlah = int(input(f"Jumlah unit (maks {item['stok']})     : "))
            if jumlah < 1 or jumlah > item["stok"]:
                print("Jumlah unit tidak valid.")
                continue
            tgl_pinjam = parse_tgl(input("Tanggal pinjam (DD-MM-YYYY) : "))
            tgl_kembali = parse_tgl(input("Rencana kembali (DD-MM-YYYY): "))
        except ValueError:
            print("Input angka atau format tanggal tidak valid (gunakan DD-MM-YYYY).")
            continue

        durasi = (tgl_kembali - tgl_pinjam).days
        if durasi <= 0:
            print("Tanggal kembali harus setelah tanggal pinjam.")
            continue

        nama = input("Nama penyewa                : ").strip()
        if not nama:
            print("Nama penyewa tidak boleh kosong.")
            continue

        member = input("Kartu member? (y/t)         : ").strip().lower() == "y"
        subtotal = item["harga"] * jumlah * durasi
        potongan = subtotal * DISKON_MEMBER // 100 if member else 0
        total_bayar = subtotal - potongan

        item["stok"] -= jumlah
        kode_trx = f"SW-{len(riwayat) + 1:03d}"
        riwayat.append(
            {
                "id": kode_trx,
                "nama": nama,
                "kode": kode,
                "alat": item["nama"],
                "jumlah": jumlah,
                "tgl_pinjam": tgl_pinjam,
                "tgl_kembali": tgl_kembali,
                "durasi": durasi,
                "total": total_bayar,
                "denda": 0,
                "status": "Dipinjam",
            }
        )

        print("\n---------- STRUK PENYEWAAN ----------")
        print(f"ID Transaksi : {kode_trx}")
        print(f"Penyewa      : {nama} ({'Member' if member else 'Reguler'})")
        print(f"Alat         : {item['nama']} x{jumlah}")
        print(f"Durasi       : {durasi} hari")
        print(f"Subtotal     : {format_rp(subtotal)}")
        print(f"Diskon       : -{format_rp(potongan)}")
        print(f"Total Bayar  : {format_rp(total_bayar)}")
        print("-------------------------------------")

    elif menu == "3":
        kode_trx = input("\nMasukkan ID Transaksi (contoh SW-001): ").strip().upper()
        trx = next((r for r in riwayat if r["id"] == kode_trx), None)
        if not trx:
            print("ID transaksi tidak ditemukan.")
            continue
        if trx["status"] == "Selesai":
            print("Transaksi ini sudah dikembalikan sebelumnya.")
            continue

        try:
            tgl_aktual = parse_tgl(input("Tanggal kembali aktual (DD-MM-YYYY): "))
        except ValueError:
            print("Format tanggal tidak valid (gunakan DD-MM-YYYY).")
            continue

        if tgl_aktual < trx["tgl_pinjam"]:
            print("Tanggal pengembalian tidak boleh sebelum tanggal pinjam.")
            continue

        telat = max(0, (tgl_aktual - trx["tgl_kembali"]).days)
        denda = telat * DENDA_PER_HARI * trx["jumlah"]
        trx["denda"] = denda
        trx["status"] = "Selesai"
        katalog[trx["kode"]]["stok"] += trx["jumlah"]

        print(f"\nPengembalian {kode_trx} berhasil.")
        print(f"Keterlambatan : {telat} hari")
        print(f"Denda         : {format_rp(denda)}")

    elif menu == "4":
        if not riwayat:
            print("\nBelum ada transaksi.")
        else:
            print("\n--- RIWAYAT TRANSAKSI ---")
            for r in riwayat:
                print(
                    f"{r['id']} | {r['nama']} | {r['alat']} x{r['jumlah']} | "
                    f"{r['durasi']} hr | Total: {format_rp(r['total'])} | "
                    f"Denda: {format_rp(r['denda'])} | {r['status']}"
                )

    elif menu == "5":
        print("Terima kasih telah menggunakan LensaKita.")
        break

    else:
        print("Pilihan tidak valid, masukkan angka 1-5.")
