getal = int(input("Geef een getal van 3 cijfers in: "))

H = getal // 100
T = (getal // 10) % 10
E = getal % 10

som = H ** 3 + T ** 3 + E ** 3

if som == getal:
    label = "narcistisch"
else:
    label = "niet narcistisch"
print()
print(f"{getal} is {label}.")
