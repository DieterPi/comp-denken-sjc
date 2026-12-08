getal = int(input("Geef een getal in: "))
kopie = getal

som = 0
while getal > 0:
    som += getal % 10
    getal //= 10
    
if kopie % som == 0:
    label = "een"
else:
    label = "geen"

print(f"{kopie} is {label} harshadgetal.")
