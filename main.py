yosh = int(input("Maktab o'quvchisining yoshi: "))

if yosh > 18:
    print("Siz maktabni bitirgansiz.")
elif yosh == 18:
    print("11-sinfni bitirayapsiz.")
elif yosh >= 7:
    print("Siz maktab o'quvchisisiz.")
else:
    print("Siz hali maktab yoshiga yetmagansiz.")

ism = input("O'quvchining ismi: ")
uzunlik = len(ism)

if uzunlik == 6:
    print("Ismingiz 6 ta harfdan iborat.")
elif uzunlik < 6:
    print("Ismingiz qisqa.")
else:
    print("Ismingiz uzun.")

fanlar = ["Matematika", "Ingliz tili"]
yangi_fan = input("Yangi fan qo'shing: ")
fanlar.append(yangi_fan)

print("Fanlar:", fanlar)