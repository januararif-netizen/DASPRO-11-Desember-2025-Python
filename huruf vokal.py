teks = input("Masukkan teks: ")
vokal = "aeiouAEIOU"
jumlah = 0

for huruf in teks:
    if huruf in vokal:
        jumlah += 1

print(f"Jumlah huruf vokal: {jumlah}")