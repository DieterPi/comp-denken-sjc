import math
a = int(input("Geef het aantal winkelkarren bij punt A: "))
b = int(input("Geef het aantal winkelkarren bij punt B: "))
c = int(input("Geef het aantal winkelkarren bij punt C: "))
n = int(input("Geef het aantal simulaties: "))

som = a + b + c

for _ in range(n):
    nieuw_a = math.ceil(a * 0.88) + math.floor(b * 0.12) + math.floor(c * 0.02)
    nieuw_b = math.ceil(b * 0.88) + math.floor(a * 0.12) + math.floor(c * 0.02)
    nieuw_c = som - nieuw_a - nieuw_b

    a = nieuw_a
    b = nieuw_b
    c = nieuw_c

print(f"Aantal bij punt A: {a}")
print(f"Aantal bij punt B: {b}")
print(f"Aantal bij punt C: {c}")
