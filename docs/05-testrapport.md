# 05 – Testrapport

## Fase 1 – 14.12.2026

### Automatiske tests (`test.html`)

Kørt i Chrome (headless) mod `index.html`: **46 bestået, 0 ikke bestået.**

| Gruppe | Tests | Resultat |
|---|---:|---|
| Hjælpefunktioner (tidstolkning, datoer, ISO-uger, ULID) | 6 | Bestået |
| Tid i Europe/Copenhagen (sommer-/vintertid, nætter med tidsskifte) | 4 | Bestået |
| Effektiv arbejdstid (pauser, midnat, årsskifte, kun varighed, overlap) | 6 | Bestået |
| Registreringsformular (næste dag, fejl, pauser, kun varighed) | 5 | Bestået |
| ZIP og XLSX (rundtur, lønbilagsskabelonen, formelinjektion) | 4 | Bestået |
| Validering af fil redigeret i Excel (delte strenge, klokkeslæt som brøk, ukendte ark og kolonner, manglende og dobbelte id'er, nyere skema) | 4 | Bestået |
| Fletning ved ændringer på flere enheder | 6 | Bestået |
| Lagring med test-adapter (autosave, skrivefejl, ekstern ændring, konflikt, genindlæsning, arbejdskopi, id-rettelse) | 7 | Bestået |
| Backup (dubletter, maks. 15, gendannelse) | 2 | Bestået |
| Datalager (version, ændringslog, ingen fil) | 2 | Bestået |

### Øvrige kontroller

| Kontrol | Resultat |
|---|---|
| Genereret `Arbejdstid.xlsx` åbnes i openpyxl: 20 ark, datoer som rigtige datoer, klokkeslæt som tekst, frosset første række, autofilter | Bestået |
| Samme fil konverteres af LibreOffice uden fejl | Bestået |
| Gennemklik i brugerfladen (registrering med pause, nattevagt, kun varighed, overlap, timer, oversigt, indstillinger, mobil, mørk tilstand) uden JavaScript-fejl | Bestået |

### Ikke gennemført (manuelle)

| Test | Årsag |
|---|---|
| Åbn og gem via filvælgeren i Chrome/Edge (File System Access API) | Filvælgere kan ikke automatiseres. Logikken er testet med test-adapteren |
| Fil i lokal Dropbox-mappe, ændret på anden computer (M6) | Kræver to computere |
| Åbning af `Arbejdstid.xlsx` i Microsoft Excel og redigering der | Excel er ikke tilgængelig i testmiljøet |
| Safari og Firefox (upload/download) | Kun Chrome er tilgængelig i testmiljøet |
| Telefoner (M8) | Kun mobilvisning i Chrome er afprøvet |

### Sådan køres testene

```
python3 -m http.server 8000
```

Åbn `http://localhost:8000/test.html`. Testene bruger en separat database i browseren (`geneskema-test`) og rører ikke dine rigtige data.
