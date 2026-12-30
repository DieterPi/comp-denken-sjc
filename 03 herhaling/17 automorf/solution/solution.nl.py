getal = int(input("Geef een natuurlijk getal in: "))
kopie = getal
kwadraat = getal ** 2

is_automorf = True
while getal > 0:
    getal_cijfer = getal % 10
    getal //= 10
    
    kwadraat_cijfer = kwadraat % 10
    kwadraat //= 10
    if kwadraat_cijfer != getal_cijfer:
        is_automorf = False

if is_automorf:
    label = "automorf"
else:
    label = "niet automorf"

print(f"{kopie} is {label}.")
