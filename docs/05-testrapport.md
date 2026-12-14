# 05 – Testrapport

## Fase 3 – 14.12.2026

### Automatiske tests (`test.html`)

**99 bestået, 0 ikke bestået** (78 fra fase 1–2 og 21 nye).

| Gruppe | Tests | Resultat |
|---|---:|---|
| Genetillæg på hverdage: 12–21.30, alle testtilfælde i §46, grænser kl. 18/19/20/06, morgentimer efter reglen, pause med og uden placering, registrering uden tidspunkter | 6 | Bestået |
| Weekend, helligdage og tidsskifte: fredag og søndag over midnat, weekend fra fredag kl. 18, juledag efter hver regel, juleaften → juledag over midnat, juleaften som særlig dag, vintertidsnat, ingen godkendte regler, regler med gyldighedsdato | 8 | Bestået |
| Lagring og korrektioner: automatisk oprettelse og opdatering, eksporterede tillæg låses, korrektion bevarer beregnet og godkendt værdi, frister og fristfarver, afrunding | 5 | Bestået |
| Konstitution: forslag pr. uge og sammenhængende, foreslået lønart, dækkede dage foreslås ikke igen | 1 | Bestået |

Beregningen giver de samme tal som lønbilagsskabelonen i alle de tilfælde, hvor skabelonen regner rigtigt (se `01-skabelon.md` §5).

### Gennemklik og ydeevne

Et års data (258 registreringer, 159 tillæg): godkendelse af regler, genetillægsoversigt, korrektionsdialog, konstitutionsforslag godkendt med antal, overblik med frister og kalender med markering af genetimer. Ingen JavaScript-fejl. Genberegning efter en ændring tager få millisekunder, fordi kun ændrede registreringer regnes om.

Fundet og rettet: Advarslen "den beregnede værdi er ændret siden korrektionen" forsvandt ved næste genberegning. Nu bliver den stående, indtil korrektionen er gennemset.

## Fase 2 – 14.12.2026

### Automatiske tests (`test.html`)

Kørt i Chrome (headless) mod `index.html`: **78 bestået, 0 ikke bestået** (46 fra fase 1 og 32 nye).

| Gruppe | Tests | Resultat |
|---|---:|---|
| Helligdage (påske 2000–2285, bevægelige helligdage, store bededag før og efter 2024, særlige dage, manuel tilsidesættelse) | 5 | Bestået |
| Normtid og timebalance (gyldighedsperioder, ferie, afspadsering, delvis sygdom, kursus som arbejde, helligdagsregel, startsaldo, ferieuge uden weekend, migrering fra skema 1) | 7 | Bestået |
| CSV-parser (separator, citationstegn og linjeskift, UTF-8 med BOM, Windows-1252, danske og engelske kolonnenavne, datoformater og tvetydighed, varighedsformater) | 6 | Bestået |
| CSV-import (status pr. række, import og genimport som dubletter, opdatering af dublet, fravær og kun varighed, overlap, tvetydige datoer kræver bekræftelse, fortrydelse med ændrede rækker, backup før import) | 8 | Bestået |

| Excel-import (talformater for dato, klokkeslæt og varighed, titelrækker og flere ark, profil og dubletter, dato og tid i samme celle, ugesummer som periodesummer, afvisning af arbejdstidsfilen og .xls) | 6 | Bestået |

Testfilerne ligger i `tests/csv/` og `tests/xlsx/`.

### Brugerens egen Excel-fil

`Arbejdstidskladder-Historik.xlsx` (128 rækker) er kørt gennem importen lokalt og ikke lagt i repoet. Hver række er en hel uge med start- og slutdato og samlet arbejdstid. Alle 128 uger (1.7.2024–13.12.2026) blev importeret som periodesummer uden fejl. Kolonnerne med regelbrud og "Sendt" ignoreres. Kontrol: uge 50 gav 41:00 mod normtid 37:00 = +4:00. `tests/xlsx/ugesummer.xlsx` er en anonymiseret fil med samme opbygning.

### Gennemklik

Normtid og startsaldo under Indstillinger, import af `dansk-semikolon.csv`, ferie, sygdom, konstitution, dagsbemærkning, manuel markering af nytårsaften, kalender (uge, måned, år), dagsvindue, dagsvisning i arbejdstidsoversigten, overblik med timebalance og advarsler samt kalender på mobil. Ingen JavaScript-fejl.

Fundet og rettet under gennemklikket: Normtidsformularen læste ugedagene forkert, fordi felterne blev slået op med tal. Det gav en fejlmeddelelse for søndag, og normtiden blev ikke gemt. Rettet og afprøvet igen.

### Ikke gennemført (manuelle)

Som i fase 1: filvælgeren i Chrome/Edge, Microsoft Excel, Dropbox på to computere, Safari, Firefox og telefoner. Desuden CSV-filer fra dit eget tidsregistreringssystem.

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

## Fase 4 – lønbilag

114 automatiske tests er bestået (15 nye).

| Test | Resultat |
|---|---|
| Den indlejrede skabelon har den kendte kontrolsum | Bestået |
| Appens genberegning af skabelonens formler svarer til LibreOffice, også for de kendte formelfejl | Bestået |
| Udfyldning og filkontrol for alle fire B3-valg (A, B, C, D) | Bestået |
| Filkontrollen opdager en ændret formel og en forkert værdi | Bestået |
| 12.00–21.30 giver én række med 1 + 1 + 1,5 time | Bestået |
| Fredag 22.00–02.00 deles i hverdags- og weekendafsnit | Bestået |
| En placeret pause deler rækken i to | Bestået |
| Minuttal uden for kvarterer blokeres uden afrunding og afrundes med regel | Bestået |
| Morgenvagt 04.00–08.00 (skabelonens formelfejl) blokeres | Bestået |
| 17 hverdagsrækker giver to lønbilag | Bestået |
| Fravalgte tillæg udelades, korrigerede blokeres | Bestået |
| Konstitution skrives i D63/G63 | Bestået |
| Manglende navn og medarbejdernummer med foranstillet nul blokerer | Bestået |
| Eksport opretter indberetning og detaljer, låser tillæggene, genskaber filen og laver e-mailudkast | Bestået |
| Statusforløb: annulleret, indberettet, afregnet og advarsel ved genindberetning | Bestået |
| Eksporteret bilag (B3 = C) genberegnet i LibreOffice: H3:I8 er identisk med appens aflæsning | Bestået |
| Gennemklik: forhåndsvisning, B3-dialog, download, resultat, historik, overblik, indstillinger og mobil uden JavaScript-fejl | Bestået |

Ikke gennemført: åbning i Microsoft Excel (ikke tilgængelig i testmiljøet) og valg af indberetningsmappe med mappevælgeren (kan ikke automatiseres).

## Svar på B1–B10

119 automatiske tests er bestået. Nye tests: valgene lægges ind én gang og overskriver ikke egne valg; weekend, juledag og morgentimer efter valgene; afrunding til nærmeste kvarter i tillæg og lønbilag; normtid for en enkelt uge; feriesaldo med løbende optjening, delvise dage, planlagt ferie og frist; feriefridage.

## Fase 5 – Dropbox og finish

128 automatiske tests er bestået. Nye tests:

| Test | Resultat |
|---|---|
| Ugenumre læses i seks skrivemåder, ugyldige uger og manglende år afvises | Bestået |
| Import af historik pr. ugenummer giver ugesummer, og visningen pr. uge viser arbejdstid og forskel | Bestået |
| Dropbox-argumenter er ren ASCII (æ, ø, å i filnavne) | Bestået |
| Dropbox (simuleret): opret, gem med revision, flet ændringer fra anden enhed, afvis eksisterende filnavn | Bestået |
| Dropbox: samtidig skrivning giver konflikt, appen henter og prøver igen | Bestået |
| Dropbox: lønbilag i Indberetninger/år og backup i Backup | Bestået |
| Dropbox-konfliktkopier genkendes | Bestået |
| Statistik for et år: arbejdsdage, weekend, aften, helligdage, genetimer pr. lønart, konstitution, fravær, CSV og Excel | Bestået |
| Manifest, ikoner og service worker | Bestået |
| Gennemklik: velkomst, statistik, visning pr. uge, indstillinger, mobil, tastaturnavigation (spring til indhold) uden fejl | Bestået |

Ikke gennemført: login på en rigtig Dropbox-konto (kræver din app key og netværk, som testmiljøet ikke har) og installation som app på en telefon.

### Sådan køres testene

```
python3 -m http.server 8000
```

Åbn `http://localhost:8000/test.html`. Testene bruger en separat database i browseren (`geneskema-test`) og rører ikke dine rigtige data.
