import random
n = int(input("Geef het aantal rijen in: "))

pos = 0
for _ in range(n):
    if random.randint(0, 1) == 0:
        pos -= 1
    else:
        pos += 1
        
plaats = pos // 2 + (n // 2)

print(f"De bal komt terecht in vak {plaats}")
