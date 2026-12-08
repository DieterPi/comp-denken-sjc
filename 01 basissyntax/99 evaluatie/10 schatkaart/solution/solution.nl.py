import math

zijde = int(input("Geef het aantal vierkantjes in één zijde: "))
totaal = zijde ** 2

aantal = math.ceil(math.log2(totaal))

print(f"Na {aantal} goede vragen kan je zeker zeggen waar de schat ligt.")
