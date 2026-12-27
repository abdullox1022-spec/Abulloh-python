sonlar = [1, 2, 3]
i = 0

while i < 5:
    sonlar.append(i + 4)
    i += 1

print("Barcha sonlar:", sonlar)
print("Sonlar soni:", len(sonlar))

juft_sonlar = []
toq_sonlar = []
juft_yigindi = 0
toq_yigindi = 0

for x in sonlar:
    if x % 2 == 0:
        juft_sonlar.append(x)
        juft_yigindi += x
    else:
        toq_sonlar.append(x)
        toq_yigindi += x

print("Juft sonlar:", juft_sonlar)
print("Juftlar yig'indisi:", juft_yigindi)
print("Toq sonlar:", toq_sonlar)
print("Toqlar yig'indisi:", toq_yigindi)

yigindi = sum(sonlar)
ortacha = yigindi / len(sonlar)
eng_katta = max(sonlar)
eng_kichik = min(sonlar)

print("Umumiy yig'indi:", yigindi)
print("O'rtacha qiymat:", ortacha)
print("Eng katta son:", eng_katta)
print("Eng kichik son:", eng_kichik)

userlar = []
for n in range(1, 6):
    userlar.append(f"User {n}")

print("Foydalanuvchilar:", userlar)
print("Foydalanuvchilar soni:", len(userlar))

faol_userlar = []
for idx, user in enumerate(userlar, start=1):
    print(f"{idx}. Salom, {user}!")
    if idx % 2 == 1:
        faol_userlar.append(user)

print("Toq tartibli userlar:", faol_userlar)

statistika = {
    "jami_sonlar": len(sonlar),
    "yigindi": yigindi,
    "ortacha": ortacha,
    "max": eng_katta,
    "min": eng_kichik,
    "userlar_soni": len(userlar),
}

for kalit, qiymat in statistika.items():
    print(f"{kalit} -> {qiymat}")

print("Dastur muvaffaqiyatli yakunlandi.")