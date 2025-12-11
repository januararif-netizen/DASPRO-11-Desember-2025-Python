J = int(input("Masukkan jumlah deret: "))
a, b = 0, 1
for i in range(J):
    print(a, end=" ")
    a, b = b, a + b
print("\n")