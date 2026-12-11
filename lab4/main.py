import math
import matplotlib.pyplot as grafik

# зчит. з файлу
x = []
y = []

file = open("DS5.txt", "r")

for line in file:
    numbers = line.split()

    if len(numbers) == 2:
        x.append(int(numbers[0]))
        y.append(int(numbers[1]))

file.close()

# остання цифра логіну
n = 5

# кут повороту
alpha = 10 * (n + 1)

# переведення градусів у радіани
rad = math.radians(alpha)

# коеф. масштаб.
s = 1

# центр обертання
centrx = 480
centry = 480

# нові координати
x_new = []
y_new = []

# афінне перетворення 
for i in range(len(x)):
    xq = (s * math.cos(rad)) * x[i] + (s * math.sin(rad)) * y[i] - s * (centrx * math.cos(rad) + centry * math.sin(rad)) + centrx
    yq = (-s * math.sin(rad)) * x[i] + (s * math.cos(rad)) * y[i] + s * (centrx * math.sin(rad) - centry * math.cos(rad)) + centry

    x_new.append(xq)
    y_new.append(yq)

#960х960
grafik.figure(figsize=(9.6, 9.6), dpi=100)

#точки після перетвор.
grafik.scatter(x_new, y_new, color="blue", s=10)

# координатна площина
grafik.xlim(0, 960)
grafik.ylim(0, 960)

grafik.xticks([0, 200, 400, 600, 800, 960])
grafik.yticks([0, 200, 400, 600, 800, 960])

#назви осей
grafik.xlabel("X")
grafik.ylabel("Y")

# назв.
grafik.title("Афінне перетворення точок")

#сіра сітка
grafik.grid(color="grey")

#Збереж. зображ.
grafik.savefig("result.png", dpi=100)

#графік
grafik.show()

print("Роботу завершено!")
