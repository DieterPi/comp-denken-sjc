Bij IKEA schrijf je in de toonzaal op welke producten je wil kopen. Grote meubels haal je daarna zelf op in het zelfbedieningsmagazijn. Elk product heeft een artikelnummer van de vorm `123.456.78`, en op het kaartje bij het product staat in welke gang en welk vak je het kan ophalen.

![Tekening gegenereerd met behulp van ChatGPT (dec 2026).](media/ikea_light.png "Tekening gegenereerd met behulp van ChatGPT (dec 2026)."){:data-caption="Tekening gegenereerd met behulp van ChatGPT (dec 2026)." .light-only height="240px"}

![Tekening gegenereerd met behulp van ChatGPT (dec 2026).](media/ikea_dark.png "Tekening gegenereerd met behulp van ChatGPT (dec 2026)."){:data-caption="Tekening gegenereerd met behulp van ChatGPT (dec 2026)." .dark-only height="240px"}

## Opgave

Schrijf een programma dat een afhaalbriefje maakt. Vraag **in volgorde** naar de **productnaam**, het **artikelnummer**, de **gang** en het **vak**.

Geef daarna het afhaalbriefje weer op twee regels, zoals in onderstaande voorbeelden.

#### Voorbeelden

Voor product `BORKHOLM` met artikelnummer `802.758.87`, uit gang `A` en vak `14` verschijnt:
```
BORKHOLM (art. 802.758.87)
Op te halen bij A14.
```

Voor product `SKOGLIDEN` met artikelnummer `491.305.62`, uit gang `K` en vak `7` verschijnt:
```
SKOGLIDEN (art. 491.305.62)
Op te halen bij K7.
```