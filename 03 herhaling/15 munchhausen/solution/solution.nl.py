getal = int(input("Geef een natuurlijk getal in: "))
kopie = getal

som = 0
while getal > 0:
    eenheid = getal % 10
    if eenheid != 0:
        som += eenheid ** eenheid
    getal //= 10

print(f"Münchhausensom: {som}")
if som == kopie:
    print("Dit is een Münchhausengetal!")
