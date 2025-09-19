tinggi = int(input("Masukkan tinggi badan Anda: "))

if tinggi >= 200:
    print("Kategori: Sangat tinggi")
elif tinggi >= 180:
    print("Kategori: Tinggi")
elif tinggi >= 160:
    print("Kategori: Sedang")
else:
    print("Kategori: Pendek")