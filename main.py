ism = input("O'quvchining ismi: ")
familiya = input("O'quvchining familiyasi: ")
yosh = int(input("Maktab o'quvchisining yoshi: "))

if yosh > 18:
    print("Siz maktabni bitirgansiz.")
elif yosh == 18:
    print("11-sinfni bitirayapsiz.")
elif yosh >= 7:
    print("Siz maktab o'quvchisisiz.")
else:
    print("Siz hali maktab yoshiga yetmagansiz.")

uzunlik = len(ism)

if uzunlik == 6:
    print("Ismingiz 6 ta harfdan iborat.")
elif uzunlik < 6:
    print("Ismingiz qisqa.")
else:
    print("Ismingiz uzun.")

sinf = int(input("Nechanchi sinfda o'qiysiz: "))

if sinf == 11:
    print("Siz bitiruvchisiz.")
elif sinf >= 1:
    print("Siz maktabda o'qiysiz.")
else:
    print("Sinf xato kiritildi.")

fanlar = ["Matematika", "Ingliz tili"]
yangi_fan = input("Yangi fan qo'shing: ")
fanlar.append(yangi_fan)

print("Fanlar:", fanlar)

baho = int(input("Oxirgi olgan bahoyingiz: "))

if baho == 5:
    print("A'lo baho!")
elif baho == 4:
    print("Yaxshi baho.")
elif baho == 3:
    print("Qoniqarli baho.")
else:
    print("Ko'proq harakat qiling.")

maktab = input("Qaysi maktabda o'qiysiz: ")
shahar = input("Qaysi shaharda yashaysiz: ")
sevimli_fan = input("Sevimli faningiz: ")

print("Ism:", ism)
print("Familiya:", familiya)
print("Maktab:", maktab)
print("Shahar:", shahar)
print("Sevimli fan:", sevimli_fan)