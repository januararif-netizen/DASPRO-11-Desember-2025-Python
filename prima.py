bilangan = int(input("Masukkan bilangan: "))
if bilangan < 2:
    print(f"{bilangan} bukan bilangan PRIMA")
else:
    prima = True
    for pembagi in range(2, bilangan // 2 + 1):
        if bilangan % pembagi == 0:
            prima = False
            break
    
    if prima:
        print(f"{bilangan} adalah bilangan PRIMA")
    else:
        print(f"{bilangan} bukan bilangan PRIMA")