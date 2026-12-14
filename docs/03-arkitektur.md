# 03 – Arkitektur

## Overblik

```
index.html
├─ tid/          lokal tid, Europe/Copenhagen, ISO-uger, minutintervaller
├─ helligdage/   påskeberegning (Gauss/anonym gregoriansk), faste dage, historik
├─ beregning/    effektiv tid, normtid, timebalance, genetid, konstitutionsforslag
├─ skabelon/     indlejret original, SHA-256, kortlægning, simulerSkabelon(), skriv, valider
├─ xlsx/         læs og skriv Arbejdstid.xlsx (egen ZIP + XML)
├─ datalager/    objekter i hukommelsen, ændringskø, versioner, ændringslog
├─ lagring/      adaptere: lokal fil, upload/download, Dropbox
├─ gem/          autosave, statuslinje, konflikt og fletning, backup
├─ import/       CSV-parser, kolonnematch, profiler, dubletter
├─ eksport/      lønbilag, ZIP med flere bilag, statistik som CSV/XLSX
├─ demodata/
└─ ui/           navigation, skærme, komponenter
test.html        indlæser index.html i en iframe og tester de rene funktioner
tools/           genberegn.py (LibreOffice-efterregning), testrækker
```

Al kode ligger i `index.html`, opdelt i tydeligt markerede afsnit. Afsnittene kommunikerer gennem rene funktioner og ét fælles `store`-objekt. Beregning og skabelon har ingen afhængighed til brugerfladen, så `test.html` kan teste dem direkte.

## Dataflow

1. Ved opstart forsøger appen at genåbne den seneste arbejdstidsfil via filhåndtaget i IndexedDB eller Dropbox-tokenet. Lykkes det ikke, vises valget "Åbn seneste / Åbn anden / Opret ny". Permanente registreringer er ikke mulige uden en åben fil (§35).
2. Filen læses ind i `store`. Valideringen kører og viser en rapport ved afvigelser.
3. Hver handling ændrer `store`, tæller `version` op, skriver i ændringsloggen og lægger ændringen i køen. Køen spejles i IndexedDB.
4. Efter ca. 1,5 sekunder uden nye ændringer gemmes hele filen: kontrollér for eksterne ændringer → skriv → bekræft → tøm kø. Først da vises "Alle ændringer gemt".
5. Afledte værdier (genetillæg, balance, frister) beregnes igen for berørte datoer.

## Beregningsmotoren

- **Intervaller:** Hver arbejdsperiode omsættes til et interval `[startMinut, slutMinut)` på en tidslinje i faktiske minutter (UTC). Ubetalte pauser med placering trækkes fra. Pauser uden placering trækkes fra effektiv tid, men ikke fra genetid, og giver advarslen `pause_uden_placering`, hvis perioden overlapper genetid.
- **Regelintervaller:** For hver dato i perioden ± 1 dag dannes intervaller fra de godkendte regler, fx 18:00–19:00 lokal tid. Weekend- og helligdagsregler har forrang efter den prioritet, brugeren har godkendt (B1, B5).
- **Overlap:** Genetid pr. lønart = summen af overlap. Hvert minut tildeles højst én lønart, så intet tælles dobbelt (§18).
- **Vægurstid:** Ved sommer-/vintertid beregnes også vægurstid, fordi skabelonen bruger den. Forskellen giver advarslen `tidsskifte`.
- **Eksportrækker:** Den tillægsberettigede del af hver periode bliver til en række i hverdags- eller weekendafsnittet (T5). `simulerSkabelon()` beregner, hvad skabelonen vil give. Afviger det fra motorens tal, får rækken advarslen `skabelon_afviger` og kan ikke eksporteres.

## Skabelonmotoren

```
indlejret base64 → Uint8Array → SHA-256-kontrol
→ læs ZIP-katalog (central directory)
→ inflate kun sheet1.xml (+ workbook.xml ved B3a)
→ for hver whitelisted celle: erstat <c r="…" …/> med ny <c> (bevar s)
→ (B3b) skriv cachede værdier fra simulerSkabelon() i formelcellernes <v>
→ deflate de ændrede dele, kopier de andre lokale filposter byte for byte
→ skriv nyt central directory
→ valider: pak begge ud og sammenlign del for del (afsnit 4.5 i prompten)
```

ZIP-skrivning: lokale filhoveder genbruges for uændrede dele. CRC-32, størrelser og offsets beregnes for ændrede dele. Data descriptor-flaget fjernes ikke, hvis det findes (det gør det ikke i originalen).

## Lagringsadaptere

Fælles interface:

```js
{ navn, kanLaese, kanSkrive,
  aabn() → {bytes, meta},           // meta: navn, ændret, rev/hash
  gem(bytes, forventetMeta) → meta,  // fejler med KonfliktFejl ved afvigelse
  harAendringer(meta) → bool,
  backup(bytes, navn) }
```

- **LokalFil** (File System Access API): filhåndtag i IndexedDB, `requestPermission` ved genåbning. Konfliktkontrol med `lastModified` og SHA-256 af filen før skrivning. Kan også pege på en fil i en lokal Dropbox-mappe.
- **Download** (fallback): Åbn via `<input type=file>`, gem som download. Statuslinjen siger "Downloadet – ikke gemt på den oprindelige placering".
- **Dropbox** (fase 5): PKCE, App folder, `files/download` og `files/upload` med `mode: update` og `rev`. Konfliktkopier (`… (konfliktkopi …).xlsx`) genkendes.

Mappestrukturen i §34 (`Indberetninger/ÅÅÅÅ/`, `Backup/`, `Import/`, `Skabeloner/`) oprettes kun efter brugerens godkendelse, når adapteren har adgang til en mappe.

## Konflikter og fletning

Basis er den sidst indlæste fil. Fletning sker pr. række ud fra `id` og `version`:

- kun ændret lokalt → lokal vinder
- kun ændret eksternt → ekstern vinder
- ændret begge steder → vises side om side, brugeren vælger
- slettet ét sted, ændret et andet → vises til brugeren

Låste rækker (status eksporteret eller senere) flettes aldrig automatisk.

## PWA

`manifest.webmanifest` og `sw.js` cacher kun appens egne filer. Data caches aldrig i service workeren. Arbejdstidsdata ligger kun i Excel-filen og i IndexedDB som midlertidig sikkerhedskopi.

## Sikkerhed

- CSP som meta-tag: `default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; connect-src https://api.dropboxapi.com https://content.dropboxapi.com; img-src 'self' data: blob:`.
- `noindex` og `robots.txt`. Noindex er ikke adgangsbeskyttelse, men appen har ingen data på serveren.
- Al tekst escapes ved visning. CSV-felter valideres. Ingen værdi fra import fortolkes som formel eller HTML.
- Dropbox-tokens ligger i localStorage (eller sessionStorage, hvis "Husk login" er slået fra) og aldrig i Excel-filen.
