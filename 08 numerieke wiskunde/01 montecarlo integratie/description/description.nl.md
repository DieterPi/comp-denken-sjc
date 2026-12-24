Binnen de statistiek en numerieke wiskunde gebruikt men vaak Monte-Carlo technieken. Dit is een techniek waarbij men complexe berekening vermijdt door een groot aantal keren een proces uit te voeren.

Zo bestaat er een **Monte-Carlo integratietechniek**, waarmee je bepaalde integralen kan berekenen. Beschouw bijvoorbeeld de functie 
$$\mathsf{f: x \mapsto \dfrac{x}{\sqrt{1+2x}}}$$ en de bepaalde integraal:

$$
\mathsf{I = \int_a^b f(x) \text{d}x}
$$

In plaats van de <a href="https://nl.wikipedia.org/wiki/Hoofdstelling_van_de_integraalrekening" target="_blank">hoofdstelling van de integraalrekening</a> toe te passen, kan je numeriek te werk gaan. Men kiest binnen het interval [a, b] een groot aantal willekeurige waarden $$\mathsf{x_i}$$ en men benadert de integraal vervolgens via de volgende formule. In deze formule berekent men eigenlijk de gemiddelde oppervlakte van een deel rechthoeken.

$$
\mathsf{I \approx \dfrac{1}{n}\cdot \sum_{i=1}^n (b-a)\cdot f(x_i)}
$$

![Een bepaalde integraal benaderen.](media/image.png "Een bepaalde integraal benaderen."){:data-caption="Een bepaalde integraal benaderen." .light-only height="300px"}

![Een bepaalde integraal benaderen.](media/image_dark.png "Een bepaalde integraal benaderen."){:data-caption="Een bepaalde integraal benaderen." .dark-only height="300px"}
## Opgave

Vraag aan de gebruiker (in volgorde) naar de **onder-** en **bovengrens** van de integraal. Vraag daarna naar het **aantal willekeurige waarden** die gekozen moeten worden uit dit interval. Bereken tot slot de benaderende waarde van de bepaalde integraal over dit interval.

Rond je resultaat af op 6 decimalen.

#### Voorbeelden
Bij invoer `0`, `1` en `100` willekeurige waarden, bekomt men *bijvoorbeeld*:

```
De bepaalde integraal van f van 0 tot 1 bedraagt 0.331456
```

Bij invoer `0`, `1` en `10000` willekeurige waarden, bekomt men *bijvoorbeeld*:

```
De bepaalde integraal van f van 0 tot 1 bedraagt 0.333659
```

{: .callout.callout-info}
>#### Tips
>* Gebruik `random.randint(onder * 100, boven * 100) / 100` om een willekeurig kommagetal uit het interval [`onder`, `boven`] te verkrijgen.
>* Vergeet niet om de `random` en `math` modules eerst te importeren.