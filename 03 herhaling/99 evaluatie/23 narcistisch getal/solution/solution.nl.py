getal = int(input("Geef een startgetal in: "))
kopie = getal

# kan ook via log10, maar hier voorwaardelijk het aantal cijfers bepalen
aantal = 0
while getal > 0:
    aantal += 1
    getal //= 10

# som bepalen
getal = kopie
som = 0
while getal > 0:
    som += (getal % 10) ** aantal
    getal //= 10

# print
getal = kopie
if som == getal:
    label = "een"
else:
    label = "geen"
print()
print(f"{getal} is {label} narcistisch getal.")
