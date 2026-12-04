
# A. Membuat List Penumpang
penumpang = ["Anderson", "Budi", "Citra", "Dimas", "Eka"]

print("Daftar penumpang awal:")
print(penumpang)


# B. Menambahkan Jones pada tempat duduk nomor 6
penumpang.insert(5, "Jones")

print("\nSetelah Jones ditambahkan:")
print(penumpang)


# C. Mengganti nama Anderson menjadi Grace   
indeks = penumpang.index("Anderson")
penumpang[indeks] = "Grace"

print("\nSetelah Anderson diganti menjadi Grace:")
print(penumpang)


# D. Mengecek apakah Thompson ada dalam List
print("\nApakah Thompson ada dalam daftar penumpang?")
print("Thompson" in penumpang)


# E. Mengurutkan nama penumpang secara alfabetis
penumpang.sort()

print("\nDaftar penumpang setelah diurutkan:")
print(penumpang)


# F. Menampilkan 6 penumpang menggunakan perulangan For
print("\nDaftar 6 penumpang yang berangkat ke Yogyakarta:")

for nama in penumpang:
    print(nama)


# G. Mengosongkan seluruh List setelah penumpang turun
penumpang.clear()

print("\nDaftar penumpang setelah semua turun:")
print(penumpang)
