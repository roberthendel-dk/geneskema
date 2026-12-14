# 01 – Kortlægning af Genetillaeg-skabelon.xlsx

Status: verificeret 14.12.2026 mod originalfilen i `skabelon/` og genberegnet i LibreOffice 7 headless. Excel er ikke testet endnu (se `04-testplan.md`, manuelle tests M1–M4).

Kortlægningen erstatter de foreløbige oplysninger i kravspecifikationen §21–§22. Afvigelser fra den foreløbige kortlægning er markeret med **Afvigelse**.

## 1. Identitet

| Egenskab | Værdi |
|---|---|
| SHA-256 | `9dfddba87366a3fc7a21a94951ab5c735ae463222cef7b644772e241141838dd` |
| Størrelse | 22.347 byte |
| Version i A8 | `V1.7 (16-03-18)` |
| Tekst i B8 | `Sendes til loenbilag@sn.dk` |
| Ark | Ét ark, `Genetillaeg` (`xl/worksheets/sheet1.xml`, codeName `Ark1`) |
| Udskriftsområde | `Genetillaeg!$A$1:$J$66` |
| Sideopsætning | A4 (paperSize 9), stående, skala 84 %, margener 1,3/1,3/0,5/1,0 cm |
| Beregning | `<calcPr calcId="191029"/>` (automatisk), `calcChain.xml` findes |
| Cachede resultater | Alle formelceller har cachet værdi 0 eller tom tekst |

ZIP-containeren har 14 dele, alle deflate-komprimeret:

```
[Content_Types].xml            xl/workbook.xml
_rels/.rels                    xl/_rels/workbook.xml.rels
docProps/app.xml               xl/worksheets/sheet1.xml
docProps/core.xml              xl/worksheets/_rels/sheet1.xml.rels
docProps/custom.xml            xl/styles.xml
xl/sharedStrings.xml           xl/theme/theme1.xml
xl/calcChain.xml               xl/printerSettings/printerSettings1.bin
```

Der er ingen billeder, logoer, kommentarer, betinget formatering, sidehoved eller sidefod (`<headerFooter alignWithMargins="0"/>` er tom).

## 2. Beskyttelse og layout

- Arkbeskyttelse: `<sheetProtection password="C614" sheet="1" objects="1" scenarios="1" selectLockedCells="1"/>`. Låste celler kan ikke vælges. Kun ulåste celler kan redigeres i Excel.
- Flettede celler (9): `H1:I1`, `C11:D11`, `E11:F11`, `C48:D48`, `E48:F48`, `B62:D62`, `E62:F62`, `D63:F63`, `D64:F64`.
- Skjulte kolonner: K til XFD (K–N og O–Z indeholder hjælpeberegninger, AA45:AA48 er listen 0/15/30/45).
- Skjulte rækker: 14, 16, 18 … 44 (de lige rækker i hverdagsafsnittet).
- Kolonnebredder: A 9,8 · B 26,7 · C–F 4,7 · G 7,2 · H–I 8,7 · J 0,7.
- Arkvisning: zoom 167 %, øverste celle A33, markering D64:F64. Bevares uændret.

## 3. Godkendte celler (whitelist)

Appen må kun skrive i disse 168 celler:

| Område | Celler | Talformat | Datavalidering | Skrives som |
|---|---|---|---|---|
| Navn | B1 | Standard | Ingen | Inline-tekst |
| Medarbejdernummer | B2 | Standard | Helt tal 100–9999, fejltekst "Dit medarbejdernummer ligger i intervallet 100 - 9999." | Tal |
| Hverdage | A, B, C, D, E, F i rækkerne 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43 | A `dd/mm/yy`, B standard, C–F `00` | C og E: helt tal 0–23. D og F: liste 0, 15, 30, 45 | A serienummer, B inline-tekst, C–F tal |
| Weekend | A50:F59 | Som hverdage | Som hverdage | Som hverdage |
| Konstitution 1046 | D63 (hovedcelle i D63:F63), G63 | D `dd/mm/yy`, G standard | G: helt tal 0–99, fejltekst "Indtast antal i hele dage." | D serienummer, G tal |
| Konstitution 1047 | D64 (hovedcelle i D64:F64), G64 | Som 1046 | Som 1046 | Som 1046 |

**Afvigelse:** B2 er et heltalsfelt, ikke et tekstfelt (se beslutning B4).

**Afvigelse:** Minutfelterne accepterer kun 0, 15, 30 og 45 (se beslutning B8).

Ulåste celler, der ikke er på listen: de skjulte lige rækker A14:F44, samt E63, F63, E64 og F64 (resten af de flettede datofelter). De må ikke bruges.

Kapacitet: 16 hverdagsrækker, 10 weekendrækker, ét datofelt og ét antal pr. konstitutionstype. Det stemmer med den foreløbige kortlægning.

## 4. Formler

### Aflæsningsområdet H1:I8 ("TIL AFLÆSNING")

| Række | H (lønart) | I (antal) |
|---|---|---|
| 3 | `IF(G45=0,"",G11)` → 1030 | `IF(G45=0,"",G45)` |
| 4 | `IF(H45=0,"",H11)` → 1031 | `IF(H45=0,"",H45)` |
| 5 | `IF(I45=0,"",I11)` → 1032 | `IF(I45=0,"",I45)` |
| 6 | `IF(G60=0,"",G48)` → 1033 | `IF(G60=0,"",G60)` |
| 7 | `IF(G63=0,"",A63)` → 1046 | `IF(G63=0,"",G63)` |
| 8 | `IF(G64=0,"",A64)` → 1047 | `IF(G64=0,"",G64)` |

I3:I8 har talformatet `#,##0.00`.

### Hverdage (række r = 13, 15 … 43)

Synlige celler:

- `G r = SUM(O r : O r+1)` → lønart 1030 (kl. 18–19)
- `H r = SUM(P r : P r+1)` → lønart 1031 (kl. 19–20)
- `I r = SUM(Q r : Z r+1)` → lønart 1032 (kl. 20–06)
- Totaler: `G45 = SUM(G13:G43)`, `H45 = SUM(H13:H43)`, `I45 = SUM(I13:I43)`

Skjulte hjælpeceller (O12:Z12 er timerne 18, 19 … 29):

- `K r = IF(SUM(C:D)=0, 0, C + D/60)` – start i timer
- `L r = IF(SUM(C:D)=0, 0, IF(SUM(E:F)=0, 24, IF(E<=6, E+24+F/60, E+F/60)))` – slut i timer, hvor slut kl. 00.00–06.59 tolkes som næste dag
- `N r = IF(L>18, 1, 0)`
- `O r = IF(L >= O12+1, 1, IF(L-O12 < 0, 0, L - O12*N))` og for P…Z tilsvarende med forrige kolonne som faktor, fx `P r = IF(L >= P12+1, 1, IF(L-P12 < 0, 0, L - P12*O r))`
- `O r+1 … Z r+1 = IF(K > timen, IF(K - timen > 1, -1, -K + timen), 0)` – fratrækker timer før start

Hverdagsrækkerne tæller altså kl. 18.00–06.00 fra startdatoens aften ud fra vægurstid.

### Weekend (række 50–59)

- `K r = IF(SUM(C:D)=0, 0, C + D/60)`
- `L r = IF(SUM(C:F)=0, 0, IF(C+D/60 > E+F/60, E+F/60+24, E+F/60))`
- `G r = IF(SUM(C:F)>0, L-K, 0)` → lønart 1033
- `G60 = SUM(G50:G59)`

Weekendrækken beregner kun varigheden. Den kender ikke ugedage eller klokkeslætsgrænser.

## 5. Formelbegrænsninger

Genberegnet med `tools/genberegn.py` i LibreOffice. Simuleringen i appen skal give de samme tal.

### Hverdagsrækker

| Start–slut | 1030 | 1031 | 1032 | Vurdering |
|---|---:|---:|---:|---|
| 09:00–17:00 | 0 | 0 | 0 | Korrekt |
| **09:00–18:00** | **18** | 0 | 0 | **Fejl:** slut præcis kl. 18.00 giver 18 timer |
| **17:00–18:00** | **18** | 0 | 0 | **Fejl:** samme årsag |
| 08:00–18:15 | 0,25 | 0 | 0 | Korrekt |
| 17:00–19:00 | 1 | 0 | 0 | Korrekt |
| 18:00–19:00 | 1 | 0 | 0 | Korrekt |
| 19:00–20:00 | 0 | 1 | 0 | Korrekt |
| 20:00–21:00 | 0 | 0 | 1 | Korrekt |
| 18:00–20:00 | 1 | 1 | 0 | Korrekt |
| 18:30–21:15 | 0,5 | 1 | 1,25 | Korrekt |
| 12:00–21:30 | 1 | 1 | 1,5 | Korrekt (kravspecifikationens eksempel) |
| 18:00–00:00 | 1 | 1 | 4 | Korrekt |
| 22:00–02:00 | 0 | 0 | 4 | Korrekt |
| 23:00–01:00 | 0 | 0 | 2 | Korrekt |
| 18:00–06:00 | 1 | 1 | 10 | Korrekt |
| 22:00–06:30 | 0 | 0 | 8 | Korrekt (06.00–06.30 er uden for intervallet) |
| **22:00–07:00** | **−1** | **−1** | **−2** | **Fejl:** slut kl. 07.00 eller senere tolkes som samme dag |
| **01:00–04:00** | **1** | **1** | **8** | **Fejl:** start efter midnat tælles fra kl. 18 |
| **00:00–04:00** | 0 | 0 | 0 | **Fejl:** start 00:00 opfattes som tom række |
| 04:00–08:00 | 0 | 0 | 0 | Kan ikke repræsentere morgentimer (beslutning B2) |

Årsag til fejlen ved kl. 18.00: I `L - O12*N` beregnes `O12*N` først. Når L er præcis 18, er N = 0, og resultatet bliver L = 18.

### Weekendrækker

| Start–slut | 1033 | Vurdering |
|---|---:|---|
| 09:00–17:00 | 8 | Korrekt |
| 10:15–14:45 | 4,5 | Korrekt |
| 22:00–02:00 | 4 | Korrekt |
| 00:00–02:00 | 2 | Korrekt |
| 22:00–00:00 | 2 | Korrekt |
| **08:00–08:00** | **0** | **Fejl:** 24-timersvagt giver 0 |

### Regler, appen skal håndhæve for eksportrækker

En hverdagsrække må kun skrives, hvis:

1. start ligger mellem kl. 06.00 og 23.45 (i praksis bruges start ≥ 18.00, se nedenfor),
2. slut ikke er præcis 18:00,
3. slut enten ligger senere samme dag eller kl. 00.00–06.45 næste dag,
4. minutter er 0, 15, 30 eller 45, og
5. appens simulering af formlerne giver præcis appens egen beregning.

En weekendrække må kun skrives, hvis varigheden er over 0 og under 24 timer, og minutter er 0, 15, 30 eller 45.

Anbefalet praksis: Appen skriver den tillægsberettigede del af perioden. For hverdage betyder det `max(start, 18:00)` til `min(slut, 06:00 næste dag)`. Det giver samme resultat i skabelonen og undgår fejlene med kl. 18.00 og kl. 07.00. Den oprindelige registrering ændres ikke. Brugeren ser både den oprindelige periode og den eksporterede række i forhåndsvisningen.

## 6. Genberegning

Alle cachede resultater i skabelonen er 0. Når appen kun skriver inputcellerne, står der stadig 0 i formelcellerne, indtil et program genberegner.

- LibreOffice genberegner kun, hvis det er indstillet til det (standard for OOXML er at spørge, og headless spørger ikke).
- Excel genberegner sandsynligvis ikke automatisk ved åbning, fordi filens `calcId` svarer til nuværende Excel, og cellerne ikke er markeret som ændrede. **Skal bekræftes i Excel (M1).**
- Forhåndsvisninger (Mail, Quick Look, Outlook-forhåndsvisning) genberegner aldrig og viser 0 i aflæsningsområdet.

Det er beslutning B3.

## 7. Tekster i skabelonen

- A65: "Opgørelsen fortaber sin gyldighed, hvis den ikke er indsendt til lønningsbogholderiet inden 3 mdr." Teksten siger ikke, hvornår de 3 måneder begynder (beslutning B6).
- G62 "Antal" og datavalideringen på G63:G64 siger "Indtast antal i hele dage." Antallet for konstitution er altså hele dage (beslutning B7).
- E62 "Dato" står over ét flettet datofelt pr. konstitutionstype.

## 8. Skriveprincip (bevist i `tools/genberegn.py`)

1. Kun `<c>`-elementer for whitelistede celler i `sheet1.xml` ændres. Attributterne `r` og `s` bevares, `t` sættes efter typen.
2. Tekst skrives som `t="inlineStr"`, så `sharedStrings.xml` er uændret.
3. En celle med `<f>` afvises.
4. Alle andre dele kopieres med uændret indhold. I appen kopieres de også byte for byte i komprimeret form.
