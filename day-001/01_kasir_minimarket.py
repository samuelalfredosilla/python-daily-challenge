# inisialkan inputan
jumlah_barang_yang_dibeli = int(input("Masukan Jumlah barang yang dibeli: "))
harga_satuan_barang = int(input("Masukkan harga satuan barang: "))
jumlah_uang_yang_dibayarkan = int(input("Masukkan jumlah uang yang dibayarkan: "))

if jumlah_barang_yang_dibeli <= 0:
    print("Jumlah barang yang dibeli harus lebih dari 0")
    
elif harga_satuan_barang <= 0:
    print("Harga satuan barang harus lebih dari 0")
elif jumlah_uang_yang_dibayarkan <= 0:
    print("Jumlah uang yang dibayarkan harus lebih dari 0")
else:
    total_harga =  jumlah_barang_yang_dibeli * harga_satuan_barang
    kembalian = jumlah_uang_yang_dibayarkan - total_harga

    print("Total Belanja: Rp", total_harga)
        
    if kembalian < 0:
        print("Uang kurang Rp", abs(kembalian))
    elif kembalian == 0:
        print("Uang pas")
    else:
        print("Kembalian: Rp", kembalian)
    