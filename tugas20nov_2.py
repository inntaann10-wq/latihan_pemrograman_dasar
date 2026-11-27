# A. Membuat 2 set
hari_pertama = {"keju", "tepung", "garam", "gula", "coklat"}
hari_kedua = {"garam", "gula", "coklat", "kecap"}
# B. Menambahkan keju pada hari kedua
hari_kedua.add("keju")
# C. Mencari baranng yang sama 
print("Barang yang sama:", hari_pertama.intersection(hari_kedua))
# D. Mencari barang yanng dibeli di hari pertama tetapi tidak dibeli di hari kedua
print("Barang hari pertama saja:", hari_pertama.difference(hari_kedua))
# E. Hapus "garam" di pembelian kedua
hari_pertama.remove("garam")
# F. Mencari Barang yang di beli di hari kedua tetapi tidak di hari pertama
print("Barang hari kedua saja:", hari_kedua.difference(hari_pertama))
# G. Mencari barang yang tidak sama 
print("Barang yang tidak sama:", hari_pertama.symmetric_difference(hari_kedua))
# H. Barang yang dibeli hari pertama
print("Belanja hari pertama:", hari_pertama)
# I. Barang yang dibeli hari kedua
print("Belanja hari kedua:", hari_kedua)




