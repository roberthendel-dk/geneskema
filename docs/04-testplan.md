# 04 – Testplan

Tre slags tests:

- **A – Automatiske** i `test.html` (kører i browseren mod koden i `index.html`).
- **L – LibreOffice** via `tools/genberegn.py` (efterregning af rigtige lønbilag).
- **M – Manuelle** med fremgangsmåde (Excel, Dropbox, telefoner).

Hver test registreres i `docs/05-testrapport.md` som bestået, ikke bestået eller ikke gennemført, med årsag.

## A1 Tid og arbejdstid

| Test | Forventet |
|---|---|
| 09:00–17:30, 30 min ubetalt pause | 480 min |
| To perioder samme dag | Summeres, overlap markeres |
| 22:00–06:00 | 480 min, fordelt på to datoer i statistik, én registrering |
| 31.12 22:00–01.01 02:00 | Korrekt år- og månedsskifte |
| Natten til sidste søndag i marts 22:00–06:00 | 420 faktiske min, 480 vægurstid, advarsel `tidsskifte` |
| Natten til sidste søndag i oktober 22:00–06:00 | 540 faktiske min, 480 vægurstid, advarsel `tidsskifte` |
| Betalt pause med placering | Trækkes ikke fra |
| Ændring af normtid fra en dato | Tidligere dage uændrede |
| Ændring af startsaldo | Balancen forskydes tilsvarende |
| Registrering med kun varighed | Tæller i arbejdstid, `mangler_tider`, ingen genetid |
| Timer over genindlæsning | Varighed beregnes fra tidsstempler |

## A2 Genetid (motor)

Med reglerne 18–19 (1030), 19–20 (1031), 20–06 (1032) på hverdage:

| Periode | 1030 | 1031 | 1032 |
|---|---:|---:|---:|
| 09–17 | 0 | 0 | 0 |
| 09–18 | 0 | 0 | 0 |
| 17–19 | 1 | 0 | 0 |
| 18–20 | 1 | 1 | 0 |
| 18.30–21.15 | 0,5 | 1 | 1,25 |
| 12–21.30 | 1 | 1 | 1,5 |
| 22–02 | 0 | 0 | 4 |
| 00–04 (B2) | 0 | 0 | 0 eller 4 |
| 04–08 (B2) | 0 | 0 | 0 eller 2 |
| 22–06.30 | 0 | 0 | 8 |
| 12–21.30 med 30 min pause 19.00–19.30 | 1 | 0,5 | 1,5 |
| 12–21.30 med 30 min pause uden placering | – | – | – (advarsel, kræver kontrol) |

Grænser: start og slut præcis kl. 18, 19, 20 og 06. Fredag 20–02 og søndag 22–02 testes efter B1. Helligdage efter B5. Registrering uden tidspunkter giver ingen genetid.

## A3 Skabelonsimulering og eksportrækker

- `simulerSkabelon()` giver samme tal som tabellen i `01-skabelon.md` §5 for alle rækker (også de forkerte).
- Eksportrækken for 09–18 dannes ikke (ingen genetid).
- 22–07 eksporteres som 22:00–06:00, og simuleringen giver 8.
- 12–21.30 eksporteres som 18:00–21:30 og giver 1 + 1 + 1,5.
- 01–04 og 00–04 kan ikke eksporteres (`kan_ikke_overføres`).
- Minuttal 10 blokeres, indtil B8 er besluttet.

## A4 Skabelonmotor

| Test | Forventet |
|---|---|
| Original-hash | `9dfddba8…838dd` |
| Ukendt hash | Eksport stopper |
| Kun B1 og B2 | Kun `sheet1.xml` ændret, kun to `<c>` |
| 1 hverdagsrække, 1 weekendrække, kun konstitution, alt samtidig | Korrekte celler, alt andet identisk |
| 16 og 17 hverdagsrækker | 1 og 2 bilag |
| 10 og 11 weekendrækker | 1 og 2 bilag |
| "Æblegrød på Østerbro & Åen" | Korrekt UTF-8 og XML-escaping |
| Anledning på 200 tegn | Skrives fuldt, advarsel om afkortet visning |
| Anledning "=SUM(A1)" | Skrives som tekst |
| Medarbejdernummer "0123" og "12" | Eksport stopper (B4) |
| Forsøg på at skrive G13 eller A14 | Afvises |
| Del-for-del-sammenligning | Kun tilladte forskelle |
| Formler, mergeCells, dataValidations, sheetProtection, pageSetup, cols, skjulte rækker | Identiske |
| Genskab bilag fra Indberetningsdetaljer | Samme bytes i `sheet1.xml` |

## A5 Helligdage

Påskedag beregnet korrekt for 1900–2100 (stikprøver: 2024-03-31, 2025-04-20, 2026-04-05, 2027-03-28, 2038-04-25). Afledte dage (skærtorsdag −3, langfredag −2, 2. påskedag +1, Kr. himmelfart +39, pinse +49, 2. pinse +50). Store bededag (+26) er helligdag i 2023 og ikke i 2024. Manuel tilsidesættelse, brugerdefineret dag og helligdag i en weekend.

## A6 Konstitution

3, 4 og 5 dage, to perioder samme måned, afbrudt periode, periode over månedsskifte, manuelt antal, tidligere indberettet periode.

## A7 CSV-import

Komma, semikolon og tabulator. UTF-8 med og uden BOM og Windows-1252 (æøå). Danske og engelske overskrifter. `1,5` og `1.5`. `14-12-2026`, `14.12.2026`, `2026-12-14` og `12/14/2026` (tvetydigt `01/02/2026` kræver valg). `9:00`, `09:00:00`. Dubletter, overlap, manglende felter, ugyldige datoer, samme fil to gange og rækker, der allerede er indberettet. Fortrydelse af import.

## A8 Datalager og lagring (mock-adapter)

Opret ny fil, åbn eksisterende, autosave, skrivefejl (ændringer bliver i køen), ekstern ændring (fletning), konflikt i samme række, manglende tilladelse, ingen åben fil, validering af manuelt redigeret fil (manglende kolonne, ukendt ark bevares, dublet-ID), migrering v1→v2, backup og gendannelse.

## L1 LibreOffice-efterregning

`python3 -I tools/genberegn.py skabelon/Genetillaeg-skabelon.xlsx tools/testraekker.json` skal give tabellen i `01-skabelon.md` §5. I fase 4 udvides værktøjet til at efterregne appens eksporterede lønbilag og sammenligne H3:I8 med appens tal.

## Manuelle tests

| ID | Test | Fremgangsmåde |
|---|---|---|
| M1 | Genberegning i Excel uden B3 | Åbn et udfyldt bilag uden ændringer i Excel (Mac og Windows). Notér, om H3:I8 viser 0 eller de rigtige tal, før der trykkes på noget |
| M2 | Genberegning i Excel med B3 | Som M1 med den valgte B3-løsning. H3:I8 skal vise rigtige tal med det samme |
| M3 | Arkbeskyttelse og validering | Forsøg at vælge G13. Indtast 10 i D13. Indtast 50 i B2. Excel skal afvise alle tre |
| M4 | Udskrift | Udskriv til PDF. Én A4-side, samme layout som originalen |
| M5 | Forhåndsvisning i Mail/Quick Look | Vedhæft bilaget i Mail. Notér, hvad aflæsningsområdet viser |
| M6 | Lokal Dropbox-mappe | Åbn og gem i Chrome/Edge på Mac, ret på anden computer, kontrollér konfliktadvarsel |
| M7 | Dropbox API | Log ind, opret fil, gem, ret i Dropbox web, kontrollér konflikt |
| M8 | Mobil | iPhone Safari og Android Chrome: registrér en dag, start/stop, lav lønbilag via Dropbox |
| M9 | Browsere | Chrome, Edge, Firefox og Safari: åbning, gem og tydelig besked om manglende filadgang |
