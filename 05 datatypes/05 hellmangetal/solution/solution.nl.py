def hellman(temperaturen):
    som = 0
    for temp in temperaturen:
        if temp < 0:
            som += temp
    return round(abs(som), 1)


lijst = list(map(float, input("Geef de temperaturen in, gescheiden door een spatie: ").split()))
h = hellman(lijst)

if h > 300:
    label = "strenge"
elif h > 100:
    label = "koude"
elif h > 20:
    label = "milde"
else:
    label = "zachte"

print(f"Het Hellmangetal bedraagt: {h}")
print(f"Dit is een {label} winter.")
