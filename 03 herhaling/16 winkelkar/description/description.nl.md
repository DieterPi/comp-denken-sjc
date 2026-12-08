Een zekere supermarkt heeft op zijn parking drie verzamelpunten (punten A en B dicht bij de supermarkt en punt C achteraan op de parking).

Elke dag gebruiken de bezoekers de winkelkarren en men simuleert (beschrijft) dit als volgt:

- Het totale aantal winkelkarretjes **blijft constant**.
- Elke dag verliest punt A 12 % van zijn winkelkarretjes, maar krijgt het 12 % van de winkelkarretjes van punt B en 2 % van van punt C.
- Elke dag verliest punt B 12 % van zijn winkelkarretjes, maar krijgt het 12 % van de winkelkarretjes van punt A en 2 % van van punt C.
- Elke dag verliest punt C 4 % van zijn winkelkarretjes.

![Winkelkarren bij een supermarkt. Afbeelding door Gemini (2026).](media/parking.png "Winkelkarren bij een supermarkt. Afbeelding door Gemini (2026)."){:data-caption="Winkelkarren bij een supermarkt. Afbeelding door Gemini (2026)." height="400px"}

## Opgave
Schrijf een programma dat aan de gebruiker het totale aantal winkelkarretjes bij punt A, B en punt C vraagt.

Vraag vervolgens naar het aantal dagen dat je wenst te simuleren. Toon uiteindelijk het aantal winkelkarretjes bij punt A, B en C.

{: .callout.callout-warning}
> #### Opgelet ⚠️
> Bij het wegnemen van winkelkarretjes kan je enkel met **natuurlijke waarden** werken. Rond daarbij altijd af naar onder. Neem met andere woorden geen 4,8 winkelkarretjes weg, maar 4 winkelkarretjes.

#### Voorbeelden
Bij `80` winkelkarretjes bij punt A, `60` bij punt B en `40` bij punt C evolueet de situatie na `3` dagen als volgt:
```
Aantal bij punt A: 74
Aantal bij punt B: 66
Aantal bij punt C: 40
```

Bij `80` winkelkarretjes bij punt A, `60` bij punt B en `40` bij punt C evolueet de situatie na `100` dagen als volgt:
```
Aantal bij punt A: 73
Aantal bij punt B: 67
Aantal bij punt C: 40
```
