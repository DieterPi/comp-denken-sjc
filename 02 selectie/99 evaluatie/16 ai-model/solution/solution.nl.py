invoer = float(input("Geef het aantal miljoen input-tokens: "))
uitvoer = float(input("Geef het aantal miljoen output-tokens: "))

gpt = 5.0 * invoer + 15.0 * uitvoer
claude = 4.0 * invoer + 20.0 * uitvoer

if gpt < claude:
    goedkoopst = gpt
    label = "OpenAI GPT-5.4"
else:
    goedkoopst = claude
    label = "Claude Opus 5.6"

print(f"Het goedkoopste model is {label}.")
print(f"Dit kost {round(goedkoopst, 2)} dollars.")
