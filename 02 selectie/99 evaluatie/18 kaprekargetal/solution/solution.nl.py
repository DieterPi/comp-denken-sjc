getal = int(input("Geef een getal van 2 cijfers in: "))

kwadraat = getal ** 2
deel1 = kwadraat // 100
deel2 = kwadraat % 100

if deel1 + deel2 == getal:
    label = "een"
else:
    label = "geen"
print()
print(f"{getal} is {label} Kaprekargetal.")
