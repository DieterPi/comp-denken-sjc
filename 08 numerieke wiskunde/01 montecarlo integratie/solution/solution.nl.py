import math
import random

a = int(input("Geef de ondergrens in: "))
b = int(input("Geef de bovengrens in: "))
n = int(input("Geef het aantal random keuzes in: "))

som = 0
for _ in range(n):
    x = random.randint(min(a, b) * 100, max(a, b) * 100) / 100
    y = x / math.sqrt(1 + 2 * x)
    som += y

integraal = (b - a) / n * som

print(f"De bepaalde integraal van f van {a} tot {b} bedraagt {round(integraal, 6)}")
