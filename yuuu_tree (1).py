# Input data barang
nama_barang = input("Masukkan nama barang: ")
jumlah = int(input("Masukkan jumlah barang: "))
harga = int(input("Masukkan harga barang: "))

# Hitung total awal
total = jumlah * harga

# Menentukan diskon
if total >= 500000:
    diskon_persen = 0.25
elif total >= 250000:
    diskon_persen = 0.15
elif total >= 100000:
    diskon_persen = 0.10
else:
    diskon_persen = 0

# Hitung diskon
diskon = total * diskon_persen
total_setelah_diskon = total - diskon

# Hitung pajak 11%
pajak = total_setelah_diskon * 0.11

# Total akhir
total_akhir = total_setelah_diskon + pajak

# Output
print("\n===== STRUK PEMBELIAN =====")
print("Nama Barang      :", nama_barang)
print("Jumlah           :", jumlah)
print("Harga Satuan     : Rp", harga)
print("Total Awal       : Rp", total)
print("Diskon           : Rp", diskon)
print("Setelah Diskon   : Rp", total_setelah_diskon)
print("Pajak (11%)      : Rp", pajak)
print("Total Bayar      : Rp", total_akhir)