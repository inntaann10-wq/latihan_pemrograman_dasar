
# 1. Dictionary hasil ujian hari pertama
hasil_ujian = {
    "Mady" : 8,
    "Roger": 5,
    "Paul": 5,
    "Lucy" : 7
}

# 2. Dictionary hasil ujian susulan hari kedua
ujian_susulan = {
    "Ken": 8,
    "Andrea": 7,
    "Smith": 6
}

# 3. Menggabungkan dictionary
hasil_ujian.update(ujian_susulan)

print("Hasil Ujian:")
for nama, nilai in hasil_ujian.items():
    print(nama, "=", nilai)

# 4. Mengubah nilai setelah remedial
hasil_ujian["Roger"] = 8
hasil_ujian["Paul"] = 8
hasil_ujian["Smith"] = 8

print("Hasil Setelah Remedial:")
for nama, nilai in hasil_ujian.items():
    print(nama, "=", nilai)

# 5. Menampilkan nilai lebih dari sama dengan 8
print("Mahasiswa dengan Nilai >= 8:")
for nama, nilai in hasil_ujian.items():
    if nilai >= 8:
        print(nama, "=", nilai)
        

