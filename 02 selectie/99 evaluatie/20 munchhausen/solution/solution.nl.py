getal = int(input("Geef een getal van vier cijfers in: "))

D = getal // 1000
H = (getal // 100) % 10
T = (getal // 10) % 10
E = getal % 10

som = D ** D
if H != 0:
    som += H ** H
if T != 0:
    som += T ** T
if E != 0:
    som += E ** E

print(f"De Münchhausensom is {som}")
