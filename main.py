sonlar = [1, 2, 3]
i = 0

while i < 5:
    sonlar.append(i + 4)
    i += 1

print("Barcha sonlar:", sonlar)

juft_sonlar = []
toq_sonlar = []

for x in sonlar:
    if x % 2 == 0:
        juft_sonlar.append(x)
    else:
        toq_sonlar.append(x)

print("Juft sonlar:", juft_sonlar)
print("Toq sonlar:", toq_sonlar)

yigindi = 0
for x in sonlar:
    yigindi += x

print("Sonlar yig'indisi:", yigindi)
print("Eng katta son:", max(sonlar))
print("Eng kichik son:", min(sonlar))

userlar = []

for n in range(1, 6):
    userlar.append(f"User {n}")

print("Foydalanuvchilar:", userlar)

for user in userlar:
    print(f"Salom, {user}!")

print("Dastur muvaffaqiyatli yakunlandi.")