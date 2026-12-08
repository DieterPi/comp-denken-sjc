vellen = int(input("Geef het aantal vellen in: "))

dozen = vellen // (5 * 500)
overschot = vellen % (5 * 500)
riemen = overschot // 500
bladen = overschot % 500

print(f"Aantal dozen: {dozen}")
print(f"Aantal riemen: {riemen}")
print(f"Aantal aparte bladen: {bladen}")
