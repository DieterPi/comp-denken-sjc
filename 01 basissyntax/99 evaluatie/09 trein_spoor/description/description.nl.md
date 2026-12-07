In elk Belgisch station hangt een vertrekbord. Daarop staat voor elke trein het type, het treinnummer, de bestemming, het vertrekuur en het spoor. De NMBS gebruikt onder andere deze treintypes:

- `IC`: een intercitytrein, die alleen in grotere stations stopt;
- `L`: een lokale trein, die in bijna elk station stopt;
- `P`: een piekuurtrein, die alleen tijdens de spits rijdt;
- `S`: een voorstadstrein rond de grote steden.

![De NMBS-app.](media/nmbs.png "De NMBS-app."){:data-caption="De NMBS-app." height="150px"}

## Opgave

Schrijf een programma dat een regel van het vertrekbord maakt. Vraag in volgorde naar het **treintype**, het **treinnummer**, het *vertrekuur* en -**minuten** en het **spoor**.

Geef daarna de regel weer zoals in onderstaande voorbeelden.

#### Voorbeelden

Voor een `IC` met nummer `2512` vertrek om `14` uur `27` op spoor `5` verschijnt:
```
IC-2512 vertrekt om 14:27 van spoor 5.
```

Voor een `L` met nummer `3961` vertrek om `13` uur `05` op spoor `12` verschijnt:
```
L-3961 vertrekt om 13:05 van spoor 12.
```
