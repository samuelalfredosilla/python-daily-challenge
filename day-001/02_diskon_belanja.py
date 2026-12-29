total_belanja_pelanggan = int(input("Masukkan total belanja pelanggan: "))

if total_belanja_pelanggan <= 0:
    print("Total belanja pelanggan harus lebih dari 0")
    raise SystemExit
elif total_belanja_pelanggan < 100000:
    diskon_persen = 0
elif total_belanja_pelanggan < 250000:
    diskon_persen = 5
elif total_belanja_pelanggan < 500000:
    diskon_persen = 10
elif total_belanja_pelanggan < 1000000:
    diskon_persen = 15
else:
    diskon_persen = 20

# menghitung potongan harga
potongan_harga = total_belanja_pelanggan * diskon_persen // 100

# menghitung total pembayaran
total_pembayaran = total_belanja_pelanggan - potongan_harga

# menampilkan hasil
print("Total belanja: Rp", total_belanja_pelanggan)
print(f"Diskon: {diskon_persen}%")
print("Potongan Harga: Rp.", potongan_harga)
print("Total pembayaran: Rp.", total_pembayaran)

# if total_belanja_pelanggan < 100000:
#         diskon_persen = 0
#         potongan_harga = total_belanja_pelanggan * (diskon_persen // 100)
#         total_pembayaran = total_belanja_pelanggan - potongan_harga
#         print("Total belanja: Rp", total_belanja_pelanggan)
#         print("Diskon: ", diskon_persen)
#         print("Potongan Harga: Rp.0")
#         print("Total pembayaran: Rp.", total_pembayaran)
#     elif total_belanja_pelanggan >= 100000 and total_belanja_pelanggan < 250000:
#         diskon_persen = 5
#         potongan_harga = total_belanja_pelanggan * (diskon_persen // 100)
#         total_pembayaran = total_belanja_pelanggan - potongan_harga
#         print("Total belanja: Rp", total_belanja_pelanggan)
#         print(f"Diskon: {diskon_persen}%")
#         print("Potongan Harga: Rp", potongan_harga)
#         print("Total pembayaran: Rp.", total_pembayaran)
#     elif total_belanja_pelanggan >= 250000 and total_belanja_pelanggan < 500000:
#         diskon_persen = 10
#         potongan_harga = total_belanja_pelanggan * (diskon_persen // 100)
#         total_pembayaran = total_belanja_pelanggan - potongan_harga
#         print("Total belanja: Rp", total_belanja_pelanggan)
#         print(f"Diskon: {diskon_persen}%")
#         print("Potongan Harga: Rp", potongan_harga)
#         print("Total pembayaran: Rp.", total_pembayaran)
#     elif total_belanja_pelanggan >= 500000 and total_belanja_pelanggan < 1000000:
#         diskon_persen = 15
#         potongan_harga = total_belanja_pelanggan * (diskon_persen // 100)
#         total_pembayaran = total_belanja_pelanggan - potongan_harga
#         print("Total belanja: Rp", total_belanja_pelanggan)
#         print(f"Diskon: {diskon_persen}%")
#         print("Potongan Harga: Rp", potongan_harga)
#         print("Total pembayaran: Rp.", total_pembayaran)
#     else:
#         total_belanja_pelanggan > 1000000
#         diskon_persen = 20
#         potongan_harga = total_belanja_pelanggan * (diskon_persen // 100)
#         total_pembayaran = total_belanja_pelanggan - potongan_harga
#         print("Total belanja: Rp", total_belanja_pelanggan)
#         print(f"Diskon: {diskon_persen}%")
#         print("Potongan Harga: Rp", potongan_harga)
#         print("Total pembayaran: Rp.", total_pembayaran)
    