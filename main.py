sonlar = [1, 2, 3]
i = 0

while i < 5:
    sonlar.append(i + 4)
    i += 1

print(sonlar)

juft_sonlar = []

for x in sonlar:
    if x % 2 == 0:
        juft_sonlar.append(x)

print("Juft sonlar:", juft_sonlar)

userlar = []

for n in range(1, 4):
    userlar.append(f"User {n}")

print(userlar)