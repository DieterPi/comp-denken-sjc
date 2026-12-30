Het koudegetal, ook wel aangeduid als het Hellmanngetal, naar de Duitse meteoroloog <a href="https://nl.wikipedia.org/wiki/Gustav_Hellmann" target="_blank"> Gustav Hellmann</a>, is een maat voor de koude in het tijdvak van 1 november van het voorafgaande jaar tot en met 31 maart van het genoemde jaar.

![Foto door Oleksandr Voloshchenko op Unsplash.](media/oleksandr-voloshchenko.jpg "Foto door Oleksandr Voloshchenko op Unsplash."){:data-caption="Foto door Oleksandr Voloshchenko op Unsplash." height="250px"}

Om dit te berekenen tel je alle temperaturen onder het vriespunt op en laat je nadien het minteken weg.

Bij een waarde hoger dan 300 spreek je van een **strenge** winter, tussen 100 en 300 van een **koude** winter, tussen 20 en 100 is de winter **mild** en minder dan 20 is de winter **zacht**.

## Opgave
Schrijf een functie `hellman(temperaturen)` die gegeven een lijst met alle daggemiddelden dat het Hellmangetal retourneert. Rond dit getal af op één decimaal.

Vul vervolgens het programma aan, zodat indien deze temperaturen ingegeven worden, er wordt weergegeven welke soort winter het was. Het stukje code `list(map(float, input(...)))` zal een opeenvolging van temperaturen (als tekst) omvormen naar een lijst met kommagetallen.

#### Voorbeeld

Bij invoer `-1.0 -2.2 0.4 3.2 2.1 -1.6 -2.8 0.0 -3.1 -4.0 1.5` verschijnt er:

```
Het Hellmangetal bedraagt: 14.7
Dit is een zachte winter.
```