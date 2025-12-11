angka = int(input("Masukkan angka: "))
eksponen = int(input("Masukkan Eksponen(Pangkat): "))
hasil = 1
i = 0
while i < eksponen:
    hasil *= angka
    i += 1
print(f"{angka} pangkat {eksponen} = {hasil}")
