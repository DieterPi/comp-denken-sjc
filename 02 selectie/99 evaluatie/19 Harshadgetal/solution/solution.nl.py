getal = int(input("Geef een getal van 4 cijfers in: "))

D = getal // 1000
H = (getal // 100) % 10
T = (getal // 10) % 10
E = getal % 10

som = D + H + T + E

if getal % som == 0:
    label = "een"
else:
    label = "geen"
print()    
print(f"{getal} is {label} harshadgetal.")
