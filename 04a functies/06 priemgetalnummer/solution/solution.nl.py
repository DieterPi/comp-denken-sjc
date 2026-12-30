def is_priem(getal):
    priem = getal > 1
    i = 2
    while i <= getal // 2 and priem:
        if getal % i == 0:
            priem = False
        i += 1
    return priem

n = int(input("Geef een priemgetal in: "))
volgnummer = 0
for i in range(2, n + 1):
    if is_priem(i):
        volgnummer += 1

print(f"{n} is het {volgnummer}e priemgetal")
