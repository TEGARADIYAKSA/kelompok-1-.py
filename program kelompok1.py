"""
PROGRAM SISTEM PEMESANAN TIKET BIOSKOP
KELOMPOK 1

Program ini digunakan untuk memesan tiket bioskop,
memilih film, kategori tiket, dan menghitung pembayaran.
"""

# 1. DATA FILM BIOSKOP

film = [
    "Avengers: Doomsday",
    "3726 MDPL",
    "Spider-Man: Brand New Day",
    "Toy Story 5"
]

jadwal = [
    "10:00 - 12:00 WIB",
    "12:30 - 14:30 WIB",
    "15:00 - 17:00 WIB",
    "19:00 - 21:00 WIB"
]

# Harga tiket setiap film

harga_anak = [15000, 10000, 20000, 15000]
harga_reguler = [25000, 20000, 25000, 25000]
harga_vip = [40000, 30000, 35000, 35000]

stok = [100, 80, 90, 70]

# 2. LIST UNTUK MENYIMPAN TRANSAKSI

transaksi = []
daftar_harga = []
pesanan_film = [0, 0, 0, 0]

# 3. TAMPILAN MENU UTAMA

print("=" * 55)
print("          SISTEM PEMESANAN TIKET BIOSKOP")
print("                    KELOMPOK 1")
print("=" * 55)

print("\nDAFTAR FILM BIOSKOP")

for nomor, nama in enumerate(film, start=1):
    print("{}. {}".format(nomor, nama))

print("=" * 55)

# 4. MEMASUKKAN JUMLAH TIKET

while True:
    try:
        jumlah_tiket = int(input("\nMasukkan jumlah tiket: "))

        if jumlah_tiket <= 0:
            print("Jumlah tiket minimal 1!")
            continue

        else:
            break

    except ValueError:
        print("Masukkan jumlah berupa angka!")

# 5. PROSES PEMESANAN TIKET

for nomor in range(1, jumlah_tiket + 1):

    print("\n" + "-" * 50)
    print("PEMESANAN TIKET KE-{}".format(nomor))
    print("-" * 50)

    # Memilih film

    while True:
        try:
            pilihan = int(input("Pilih film (1-4): "))

            if pilihan not in range(1, 5):
                print("Pilihan film tidak tersedia!")
                continue

            index = pilihan - 1

            # Mengecek ketersediaan tiket

            if stok[index] - pesanan_film[index] <= 0:
                print("Maaf, tiket film tersebut sudah habis!")
                continue

            break

        except ValueError:
            print("Masukkan angka yang benar!")

    print("\nFilm       :", film[index])
    print("Jadwal     :", jadwal[index])
    print("Sisa tiket :", stok[index] - pesanan_film[index])

    # Memasukkan usia penonton

    while True:
        try:
            usia = int(input("\nMasukkan usia penonton: "))

            if usia < 1 or usia > 120:
                print("Usia tidak valid!")
                continue

            else:
                break

        except ValueError:
            print("Usia harus berupa angka!")

    # Memilih kategori tiket

    print("\nPILIH KATEGORI TIKET")
    print("1. Reguler   : Rp{:,.0f}".format(harga_reguler[index]))
    print("2. VIP       : Rp{:,.0f}".format(harga_vip[index]))
    print("3. Anak-anak : Rp{:,.0f}".format(harga_anak[index]))

    while True:
        try:
            kategori_pilihan = int(
                input("Pilih kategori (1-3): ")
            )

            if kategori_pilihan not in [1, 2, 3]:
                print("Kategori tidak tersedia!")
                continue

            elif usia <= 12 and kategori_pilihan != 3:
                print("Usia maksimal 12 tahun wajib memilih tiket anak-anak!")
                continue

            elif usia > 12 and kategori_pilihan == 3:
                print("Tiket anak-anak hanya untuk usia maksimal 12 tahun!")
                continue

            else:
                break

        except ValueError:
            print("Masukkan angka 1, 2, atau 3!")

    # Menentukan harga tiket

    if kategori_pilihan == 1:
        kategori = "Reguler"
        harga = harga_reguler[index]

    elif kategori_pilihan == 2:
        kategori = "VIP"
        harga = harga_vip[index]

    else:
        kategori = "Anak-anak"
        harga = harga_anak[index]

    # Menyimpan data transaksi

    transaksi.append([
        nomor,
        film[index],
        jadwal[index],
        usia,
        kategori,
        harga
    ])

    daftar_harga.append(harga)

    # Menambahkan jumlah pesanan film

    pesanan_film[index] += 1

    print("\nTiket berhasil ditambahkan!")
    print("Film     :", film[index])
    print("Kategori :", kategori)
    print("Harga    : Rp{:,.0f}".format(harga))

# 6. MENGHITUNG TOTAL PEMBAYARAN

subtotal = 0

for harga in daftar_harga:
    subtotal += harga

print("\n" + "=" * 55)
print("             PERHITUNGAN PEMBAYARAN")
print("=" * 55)

# Boolean untuk menentukan hari pemesanan

while True:
    hari = input(
        "Pemesanan pada hari kerja? (ya/tidak): "
    ).lower()

    if hari not in ["ya", "tidak"]:
        print("Masukkan ya atau tidak!")
        continue

    else:
        hari_kerja = hari == "ya"
        break

# Menghitung diskon rombongan

diskon = 0.0

if jumlah_tiket >= 5 and hari_kerja:
    diskon = subtotal * 20 / 100
    print("Selamat! Mendapatkan diskon 20%.")

elif jumlah_tiket < 5 or not hari_kerja:
    print("Diskon rombongan tidak berlaku.")

total = subtotal - diskon

# Ternary operator untuk menentukan status

status = "Rombongan" if jumlah_tiket >= 5 else "Individu"

# Menghitung rata-rata harga tiket

rata_rata = subtotal / jumlah_tiket

print("\nSubtotal    : Rp{:,.0f}".format(subtotal))
print("Diskon      : Rp{:,.0f}".format(diskon))
print("Total bayar : Rp{:,.0f}".format(total))
print("Rata-rata   : Rp{:,.0f}".format(rata_rata))

# 7. PROSES PEMBAYARAN

while True:
    try:
        uang = float(input("\nMasukkan uang pembayaran: Rp"))

        if uang < total:
            print("Uang pembayaran kurang!")
            continue

        else:
            break

    except ValueError:
        print("Masukkan nominal yang benar!")

kembalian = uang - total

# Mengurangi stok setelah pembayaran berhasil

for nomor in range(len(stok)):
    stok[nomor] -= pesanan_film[nomor]

# 8. MENAMPILKAN STRUK PEMBAYARAN

print("\n")
print("=" * 55)
print("                 STRUK PEMESANAN")
print("                  TIKET BIOSKOP")
print("=" * 55)

print("Status pemesanan :", status)
print("Jumlah tiket     :", jumlah_tiket)

print("\nDAFTAR TIKET")
print("-" * 55)

for data in transaksi:
    print(
        "No. {} | {} | {} | Usia {} | {} | Rp{:,.0f}".format(
            data[0],
            data[1],
            data[2],
            data[3],
            data[4],
            data[5]
        )
    )

print("-" * 55)

print("Subtotal       : Rp{:,.0f}".format(subtotal))
print("Diskon         : Rp{:,.0f}".format(diskon))
print("Total bayar    : Rp{:,.0f}".format(total))
print("Uang diterima  : Rp{:,.0f}".format(uang))
print("Kembalian      : Rp{:,.0f}".format(kembalian))

# 9. MENGURUTKAN HARGA TIKET

daftar_harga.sort()

print("\nHarga tiket terurut:", daftar_harga)

# 10. MENGECEK KATEGORI TIKET

kategori_data = [data[4] for data in transaksi]

if "VIP" in kategori_data:
    print("Terdapat penonton dengan tiket VIP.")

if "Anak-anak" not in kategori_data:
    print("Tidak terdapat tiket anak-anak.")

# 11. MENAMPILKAN SISA STOK TIKET

print("\nSISA STOK TIKET BIOSKOP")

for nomor, nama in enumerate(film, start=1):
    index = nomor - 1

    if stok[index] == 0:
        print("{}: Tiket habis".format(nama))

    else:
        print("{}: {} tiket".format(nama, stok[index]))

# 12. STATUS AKHIR PEMESANAN

print("\nSTATUS", status, "PEMESANAN",
      sep=" | ", end=" ")

print("- BERHASIL\n")

print("=" * 55)
print("       TERIMA KASIH TELAH MEMESAN")
print("               TIKET BIOSKOP")
print("=" * 55)