# Udviklingsprompt – Arbejdstid & Genetillæg 1.0.0

## 0. Sådan skal du arbejde

Du er senior frontend-udvikler med erfaring i JavaScript, browserbaserede datalag, OOXML/XLSX på XML-niveau, tidsberegning med tidszoner og administrative værktøjer.

Du skal bygge **Arbejdstid & Genetillæg**: en personlig webapp, hvor brugeren registrerer sin arbejdstid én gang. Appen beregner derefter timebalance, genetillæg og konstitutionstillæg og udfylder den officielle lønbilagsskabelon `Genetillaeg-skabelon.xlsx` uden at ændre dens form eller funktion.

Det er et rigtigt arbejdsredskab, der fører til lønudbetaling. Et forkert lønbilag er værre end intet lønbilag. Du må ikke bruge pseudokode, "kommer snart", hardkodede tal, opfundne overenskomstregler eller opdigtede testresultater. Funktioner, der ikke er bygget endnu, vises ikke i brugerfladen.

### Kilder

Repoet `roberthendel-dk/geneskema`:

1. `docs/00-beslutninger.md`: beslutningsloggen, som du opretter i fase 0. Den går forud for alt andet.
2. Denne prompt.
3. `docs/kravspecifikation.md`: den fulde kravspecifikation (49 afsnit). Den gælder, hvor 1 og 2 ikke siger andet. Afsnitsnumre nedenfor (§) henviser til den.
4. `skabelon/Genetillaeg-skabelon.xlsx`: den originale, uændrede skabelon. Den må aldrig ændres i repoet.

### Prioritering ved konflikter

1. Der eksporteres aldrig et lønbilag med kendte beregningsfejl, og der indberettes aldrig noget to gange uden brugerens aktive valg.
2. Skabelonen bevares uændret. Kun de godkendte celler i afsnit 3 får nye værdier.
3. Intet tavst datatab, hverken ved lagring, konflikter, import, migrering eller manuel redigering af arbejdstidsfilen.
4. Appen viser aldrig "Gemt", "Sendt" eller "Genberegnet", før det faktisk er sket.
5. Hurtig registrering af en almindelig arbejdsdag med få klik.
6. Visuelt design.

**Grundregel:** Appen opfinder ingen regler. Hvor overenskomsten ikke er kendt, er reglen en indstilling, som brugeren skal godkende, før beregningen tæller med i et lønbilag. Kan et krav ikke løses forsvarligt, så byg den sikre del, dokumentér begrænsningen i `LAESMIG.md`, og vis den ærligt i brugerfladen.

### Arbejdsrækkefølge med stop

**Stop efter hver fase** med en kort statusrapport: hvad virker, hvad mangler, kendte begrænsninger og hvilke tests der er grønne. Vent på godkendelse, før du går videre.

- **Fase 0 – Analyse og beslutninger:** Verificér kortlægningen af skabelonen i afsnit 3 mod originalfilen, og skriv den i `docs/01-skabelon.md` (celler, formler, validering, beskyttelse og de dokumenterede formelbegrænsninger med testtabel). Skriv `docs/00-beslutninger.md` med de åbne spørgsmål i afsnit 6 stillet som konkrete valg, `docs/02-datamodel.md`, `docs/03-arkitektur.md` og `docs/04-testplan.md`. Lav statiske HTML-mockups i `mockups/` af seks skærme: overblik, hurtig registrering, start/stop, genetillægsoversigt, forhåndsvisning af lønbilag og kalender på mobil.
- **Fase 1 – Grundfunktioner:** app-skal, designtokens, navigation, arbejdstidsfil (opret, åbn, gem automatisk, lagringsstatus, konfliktkontrol, backup), medarbejderprofil, manuel registrering, start/stop og arbejdstidsoversigt.
- **Fase 2 – Arbejdstidsregnskab:** normtid med gyldighedsperioder, timebalance, fravær og dagstyper, helligdagskalender, kalender, CSV-import og dubletkontrol.
- **Fase 3 – Tillæg:** beregningsmotor, regelopsætning med godkendelse, genetillægsoversigt, manuelle korrektioner, konstitutionstillæg og satser.
- **Fase 4 – Lønbilag:** skabelonmotoren (afsnit 4), forhåndsvisning, flere lønbilag ved pladsmangel, validering af eksport, status, frister, historik og "Klargør e-mail".
- **Fase 5 – Dropbox og finish:** Dropbox-adapter, statistik, PWA/offline, tilgængelighed og mobiltilpasning.
- **Fase 6 – Test og levering:** fuld testkørsel inklusive sammenligning med genberegning i LibreOffice, manuelle Excel-tests, dokumentation og deploymentvejledning.

---

## 1. Afgrænsning af version 1.0

Disse beslutninger gælder, medmindre du i fase 0 påviser en bedre løsning:

- **Én bruger, én medarbejderprofil.** Appen er et personligt værktøj.
- **Lagring:** (A) lokal Excel-fil via File System Access API, også i en lokal Dropbox-mappe, med upload/download som fallback, og (B) direkte Dropbox-integration i fase 5. B er med i 1.0, fordi Safari, Firefox og iPhone ikke understøtter File System Access API, og kravet om mobilbrug (§47) ellers ikke kan opfyldes. B er aldrig en forudsætning for at bruge appen.
- **Statistik:** basisopgørelserne fra §29 med enkle, egne SVG-diagrammer og eksport som CSV eller selvstændig XLSX.
- **E-mail:** kun `mailto:` via "Klargør e-mail". Appen sender intet selv og påstår aldrig, at et bilag er sendt (§25).
- **Store bededag** er ikke officiel helligdag fra og med 2024. Appen kender den som helligdag til og med 2023 og som særlig dag derefter (§14).

---

## 2. Teknisk ramme

- **Én `index.html`** med al HTML, CSS og almindelig JavaScript. Intet byggetrin, ingen Node, intet framework. Koden deles i tydeligt markerede afsnit: tid og kalender, helligdage, beregningsmotor, skabelonmotor, XLSX for arbejdstidsfilen, datalager, lagringsadaptere, gem-flow, backup, CSV-import, eksport, demodata og brugerflade.
- **Ingen eksterne biblioteker eller CDN'er.** Bibliotekerne i §43 er forslag. ZIP håndteres med egen kode (`DecompressionStream`/`CompressionStream` med `deflate-raw`, egen CRC-32), XML med `DOMParser` til læsning og målrettet tekstudskiftning til skrivning i skabelonen, SHA-256 med `crypto.subtle`. CSV-parseren skrives selv. Begrund afvigelser i beslutningsloggen.
- **Skabelonen indlejres** som base64 i `index.html`, så den altid er tilgængelig offline, og dens SHA-256 kontrolleres ved opstart.
- **Hosting:** GitHub Pages fra `roberthendel-dk/geneskema`. Eget domæne senere.
- **Noindex og beskyttelse:** `robots`-meta (`noindex, nofollow, noarchive`), `robots.txt` med `Disallow: /`, Content-Security-Policy som meta-tag (`connect-src` begrænset til Dropbox' API- og indholdsdomæner) og `referrer`-meta `no-referrer`.
- **Ingen betalte tjenester, ingen AI-API'er, ingen analytics, ingen eksterne fonte.**
- **Tid:** Al tid gemmes som lokale datoer og klokkeslæt i Europe/Copenhagen plus den tilsvarende UTC-offset. Beregning sker i hele minutter.
- **Tests:** `test.html` kører testene i browseren mod koden i `index.html`. `tools/` indeholder et script, der genberegner eksporterede lønbilag med LibreOffice headless og sammenligner med appens tal.

---

## 3. Den officielle skabelon – verificeret kortlægning

Kortlægningen nedenfor er lavet direkte fra originalfilen. Den erstatter de foreløbige oplysninger i §21–§22, hvor de afviger. Verificér den igen i fase 0 og stop ved enhver afvigelse.

### Identitet

- SHA-256 af originalfilen: `9dfddba87366a3fc7a21a94951ab5c735ae463222cef7b644772e241141838dd` (22.347 byte).
- Skabelonversion i A8: `V1.7 (16-03-18)`. B8: `Sendes til loenbilag@sn.dk`.
- Ét ark: `Genetillaeg` (`xl/worksheets/sheet1.xml`). Udskriftsområde `Genetillaeg!$A$1:$J$66`, A4 stående, skala 84.
- ZIP-indhold (14 dele): `[Content_Types].xml`, `_rels/.rels`, `docProps/app.xml`, `docProps/core.xml`, `docProps/custom.xml`, `xl/workbook.xml`, `xl/_rels/workbook.xml.rels`, `xl/worksheets/sheet1.xml`, `xl/worksheets/_rels/sheet1.xml.rels`, `xl/styles.xml`, `xl/sharedStrings.xml`, `xl/theme/theme1.xml`, `xl/calcChain.xml`, `xl/printerSettings/printerSettings1.bin`.
- Arkbeskyttelse: `<sheetProtection password="C614" sheet="1" objects="1" scenarios="1" selectLockedCells="1"/>`. Låste celler kan ikke vælges. Beskyttelsen må ikke fjernes, heller ikke midlertidigt.

### Godkendte celler (whitelist)

| Område | Celler | Format i skabelonen | Datavalidering | Skrives som |
|---|---|---|---|---|
| Navn | B1 | Standard | Ingen | Inline-tekst |
| Medarbejdernummer | B2 | Standard | Helt tal 100–9999 | **Tal** (se afsnit 6) |
| Hverdage, 16 pladser | A–F i række 13, 15, 17 … 43 (ulige rækker) | A: `dd/mm/yy`, C–F: `00` | C/E: helt tal 0–23. D/F: liste 0, 15, 30, 45 (fra AA45:AA48) | A: Excel-serienummer. B: inline-tekst. C–F: tal |
| Weekend, 10 pladser | A50:F59 | Som hverdage | Som hverdage | Som hverdage |
| Konstitution 1046 | D63 (flettet D63:F63), G63 | D: `dd/mm/yy` | G: helt tal 0–99, fejltekst "Indtast antal i hele dage." | D: serienummer. G: tal |
| Konstitution 1047 | D64 (flettet D64:F64), G64 | Som 1046 | Som 1046 | Som 1046 |

Alle andre celler er skrivebeskyttede for appen. Det gælder også de lige rækker 14–44: De er ulåste, men **skjulte**, og formlerne i O:Z i de rækker er hjælpeberegninger for rækken ovenover. Appen må ikke skrive i alle ulåste celler (§21).

### Formler, der skal bevares

- **Aflæsningsområdet H1:I8** ("TIL AFLÆSNING"): H3:I8 viser lønart og antal, for eksempel `H3 = IF(G45=0,"",G11)` og `I3 = IF(G45=0,"",G45)`, for 1030, 1031, 1032, 1033, 1046 og 1047.
- **Hverdage:** G/H/I i hver ulige række summerer de skjulte hjælpekolonner O:Z i rækken og rækken under. Totaler i G45, H45 og I45. Lønarter i G11, H11 og I11 (1030, 1031, 1032), intervaller i G12:I12 (18-19, 19-20, 20-06).
- **Weekend:** `G50:G59 = IF(SUM(C:F)>0, L-K, 0)`, hvor L lægger 24 timer til, hvis start er senere end slut. Total i G60, lønart 1033 i G48.
- `xl/calcChain.xml` findes. Alle cachede formelresultater er 0.

### Dokumenterede begrænsninger i skabelonens formler

Beregnet ved at genskabe skabelonens formler præcist. Bekræft med LibreOffice og Excel i fase 0.

| Hverdagsrække | 1030 | 1031 | 1032 | Korrekt efter intervallerne |
|---|---:|---:|---:|---|
| 12:00–21:30 | 1 | 1 | 1,5 | Ja |
| 18:30–21:15 | 0,5 | 1 | 1,25 | Ja |
| 22:00–02:00 | 0 | 0 | 4 | Ja |
| 22:00–06:30 | 0 | 0 | 8 | Ja (06:00–06:30 tæller ikke) |
| 18:00–00:00 | 1 | 1 | 4 | Ja |
| **09:00–18:00** | **18** | 0 | 0 | **Nej.** Slut præcis kl. 18.00 giver 18 timer i 1030 (operatorpræcedens i `$L-O$12*N`) |
| **22:00–07:00** | **−1** | **−1** | **−2** | **Nej.** Slut efter kl. 06.59 næste dag behandles som samme dag |
| **01:00–04:00** | **1** | **1** | **8** | **Nej.** Start mellem 00.00 og 06.00 tælles fra kl. 18 |
| **00:00–04:00** | 0 | 0 | 0 | **Nej.** Start 00:00 opfattes som tom række |
| 04:00–08:00 | 0 | 0 | 0 | Nej, hvis morgentimer skal tælle i 1032 |

Weekendrækken beregner kun varighed (slut − start, over midnat tillagt 24 timer). Den har ingen ugedags- eller klokkeslætsgrænser og kan ikke rumme en vagt på 24 timer eller derover. Minutter kan kun være 0, 15, 30 eller 45.

**Konsekvens:** Appen må aldrig skrive en hverdagsrække, der ender præcis kl. 18.00, starter mellem 00.00 og 05.59 eller ender efter kl. 06.00 næste dag. Brug i stedet den tillægsrelevante del af perioden (afsnit 5). Kan en periode ikke repræsenteres korrekt, blokeres den med forklaring (§22).

---

## 4. Skabelonmotoren

Skabelonen må ikke indlæses i et regnearksbibliotek og skrives igen (§38). Fremgangsmåde:

1. Kontrollér SHA-256 af den indlejrede original. Ved ukendt hash stoppes eksporten. Nye skabelonversioner installeres under Indstillinger, kortlægges og skal godkendes af brugeren. Filnavnet godkender intet (§39).
2. Pak ZIP-filen ud i hukommelsen. Alle dele undtagen dem, der ændres, kopieres byte for byte (komprimerede data, CRC og navne genbruges).
3. I `sheet1.xml` ændres kun `<c>`-elementerne for whitelistede celler. Eksisterende `r` og `s` bevares. Tekst skrives som `t="inlineStr"` med `<is><t xml:space="preserve">…</t></is>`, så `sharedStrings.xml` er uændret. Tal skrives som `<v>`. Datoer skrives som Excel-serienummer (1900-systemet). XML escapes korrekt. Tekst, der starter med `=`, `+`, `-` eller `@`, forbliver tekst.
4. Genberegning: se beslutning B3 i afsnit 6. Implementér ikke en løsning, der rører noget uden for whitelisten, før brugeren har godkendt den.
5. Pak filen igen og valider den med sammenligningen i §39: Pak både original og eksport ud, sammenlign del for del, og kontrollér, at den eneste forskel er de whitelistede celler (plus eventuelt den godkendte genberegningsændring). Kontrollér desuden, at formler, `mergeCells`, `dataValidations`, `sheetProtection`, `pageSetup`, `cols` og skjulte rækker er identiske. Ved enhver anden forskel stoppes eksporten.
6. Appens egen genskabelse af skabelonens formler beregner, hvad H3:I8 vil vise. Forhåndsvisningen viser dette side om side med appens tillægsberegning. Er der forskel, blokeres rækken.

Kapacitet: 16 hverdagsrækker, 10 weekendrækker og ét datofelt og ét antal pr. konstitutionstype. Ved flere registreringer foreslås flere lønbilag (`Genetillæg_2026-12_01.xlsx`, `_02` …) med download enkeltvis eller som ZIP. Ingen registrering må komme med to gange eller falde ud.

---

## 5. Beregningsmotoren

- Arbejdsperioder er intervaller i minutter med faktisk start og slut (dato og klokkeslæt), også over midnat, månedsskifte og årsskifte. Pauser er intervaller (betalte eller ubetalte) eller en varighed uden placering.
- Genetid er en **delmængde** af arbejdstiden og lægges aldrig oven i den. Genetid er ikke overarbejde (§12).
- Hvert tillæg beregnes som overlap mellem arbejdsperioden minus ubetalte pauser og det relevante interval efter den gældende, godkendte regelversion.
- **Eksportrækker** dannes fra den tillægsrelevante del af perioden. Eksempel: 12:00–21:30 kan eksporteres som 12:00–21:30 eller 18:00–21:30. Begge giver samme resultat i skabelonen. En ubetalt pause i genetiden løses ved at dele rækken i flere rækker, når skabelonen så giver det korrekte resultat. Pauser uden placering, der kan påvirke genetiden, markeres "Kræver kontrol" (§22).
- Hver eksportrække kontrolleres med appens genskabelse af skabelonens formler, før den kan vælges.
- **Sommer- og vintertid:** Skabelonen regner i vægurstid. Nætter med tidsskifte vises med både faktiske minutter og vægurstid og markeres "Kræver kontrol".
- **Afrunding** sker kun efter brugerens godkendte regel. Skabelonen accepterer kun minuttal 0, 15, 30 og 45. Indtil en regel er godkendt, kan perioder med andre minuttal ikke eksporteres.
- Beregningsregler, normtid og satser er versionerede med gyldighedsperioder. Ændringer genberegner ikke historik eller tidligere indberetninger.

---

## 6. Regler og beslutninger, brugeren skal godkende i fase 0

Stil hver som et konkret valg med anbefaling i `docs/00-beslutninger.md`. Gæt ikke.

- **B1 Weekend:** Hvornår begynder og slutter weekenden (fx fredag kl. 18 eller lørdag kl. 00 til søndag kl. 24 eller mandag kl. 06)? Hvordan håndteres fredag nat og søndag nat? Søndag 22:00–02:00 kan ikke deles i en weekend- og en hverdagsrække, fordi hverdagsrækker ikke kan starte kl. 00.00.
- **B2 Morgentimer:** Skal arbejde kl. 00.00–06.00 på hverdage give 1032? Skabelonen kan kun rumme det som fortsættelse af en vagt fra aftenen før.
- **B3 Genberegning:** Alle cachede resultater i skabelonen er 0. Uden genberegning viser Excel (og forhåndsvisninger som Mail og Quick Look) 0 i aflæsningsområdet. Muligheder: (a) sæt `fullCalcOnLoad="1"` på `<calcPr>` i `workbook.xml`, (b) skriv de korrekte cachede værdier i formelcellernes `<v>` beregnet med appens genskabelse af formlerne, (c) begge dele eller (d) ingen ændring og en tydelig advarsel. Anbefaling: (c), testet mod LibreOffice og Excel. Beskriv præcist, hvilke bytes der ændres.
- **B4 Medarbejdernummer:** §6 kræver tekst, men B2 validerer et helt tal 100–9999. Forslag: Appen gemmer nummeret som tekst i arbejdstidsfilen og skriver det som tal i skabelonen. Numre med foranstillet nul eller uden for intervallet blokerer eksporten med forklaring.
- **B5 Helligdage:** For hver helligdag og særlig dag: hverdagsregler, weekendregler, særskilt regel eller ingen automatisk beregning, og påvirkning af normtid. Intet er forvalgt (§14).
- **B6 Frist:** Skabelonen siger "Opgørelsen fortaber sin gyldighed, hvis den ikke er indsendt til lønningsbogholderiet inden 3 mdr." Den siger ikke fra hvilken dato. Valg: fra arbejdsdagen, fra månedens udgang eller andet.
- **B7 Konstitution:** Skabelonens validering siger "Indtast antal i hele dage", og der er ét datofelt pr. type. Hvilken dato skrives (første dag, sidste dag eller periodens start)? Hvordan grupperes dage i 3–4 og 5 dage? Antal godkendes altid manuelt (§19).
- **B8 Afrunding:** Hvordan rundes til kvarter, og hvor (pr. periode eller pr. dag)?
- **B9 Lønsatser og normtid:** Ingen standardværdier. Eksemplet med 7,4 timer i §12 må ikke forudfyldes.

---

## 7. Arbejdstidsfilen

`Arbejdstid.xlsx` er den autoritative datakilde (§30). Brug arkstrukturen i §31 og normalisér, hvor det gør løsningen mere robust:

- **Permanente ID'er** med læsbart præfiks og ULID: `arb_…`, `pau_…`, `fra_…`, `gen_…`, `kon_…`, `eks_…`, `imp_…`. Aldrig rækkenumre.
- **Fælles kolonner:** `id`, `oprettet`, `ændret`, `version` (tælles op ved hver ændring), `slettet` (blød sletning) og `import_id`.
- Datoer gemmes som Excel-datoer, klokkeslæt som tekst `HH:MM` og varigheder som hele minutter, så filen er læsbar i Excel og entydig for appen.
- `Indberetningsdetaljer` gemmer de præcise celleværdier, der blev skrevet i hvert lønbilag, plus skabelonens hash og regelversioner. Et lønbilag kan genskabes byte for byte (markeret som genskabt) ud fra dette øjebliksbillede (§28).
- `Metadata`: skemaversion, appversion, filrevision, tidspunkt for seneste skrivning og kontrolsum pr. ark.
- **Manuel redigering i Excel:** Ved indlæsning valideres ark, overskrifter, ID'er, referencer og datatyper. Afvigelser vises i en valideringsrapport på dansk. Ukendte ark og kolonner bevares. Intet rettes stiltiende.
- **Migrering:** versionsnummererede, ikke-destruktive migreringer med backup før kørsel.
- **Formelinjektion:** Værdier, der starter med `=`, `+`, `-`, `@`, tabulator eller CR, skrives altid som tekstceller.

---

## 8. Lagring, konflikter og backup

- **Lokal fil:** Opret eller vælg fil, genbrug filhåndtaget fra IndexedDB ved næste besøg (med fornyet tilladelse). Konfliktkontrol via `lastModified`, filrevision og kontrolsum, før der skrives. Upload/download som fallback, og appen påstår aldrig, at en download er gemt på den oprindelige placering (§32).
- **Dropbox (fase 5):** OAuth 2 med PKCE og adgangstypen *App folder* i en Dropbox-app, der kun bruges til Arbejdstid & Genetillæg. App key indtastes i appen og skjules derefter. "Husk login på denne enhed" er slået til som standard. Skriv med `mode: update` og filens `rev`. Tokens gemmes aldrig i arbejdstidsfilen.
- **Gem-flow:** Ændringer gemmes automatisk efter ca. 1,5 sekunder uden ændringer. Topbjælken viser filnavn, lagringstype, seneste gemmetidspunkt og reel status (§35). Knappen "Gem" findes altid.
- **IndexedDB** er cache og sikkerhedsnet (§37). Ikke-gemte ændringer ligger der med status "Ændringer afventer" og forveksles aldrig med gemte. `beforeunload` advarer.
- **Konflikter:** Er filen ændret udefra, flettes der på rækkeniveau ud fra `id` og `version` med den sidst indlæste fil som fælles basis. Samme række ændret begge steder vises side om side, og brugeren vælger. Der overskrives aldrig tavst (§36). Dropbox-konfliktkopier genkendes og vises.
- **Backup:** automatisk før CSV-import, migrering, gendannelse og masseændringer, desuden efter indstillelig frekvens. Filnavn `Arbejdstid_backup_2026-12-14_2154.xlsx`. Gendannelse tager selv en backup først.
- En igangværende start/stop-registrering gemmes straks i både IndexedDB og arbejdstidsfilen, så den overlever genstart. Varigheden beregnes ud fra tidsstempler, ikke en tæller.

---

## 9. Brugerflade

- Dansk overalt, dansk datoformat, 24-timers ur, decimalkomma, danske ugenumre (ISO 8601) og mandag som første ugedag.
- Kompakt venstremenu med punkterne i §4 på desktop. På mobil en bundmenu (Overblik, Arbejdstid, + Registrér, Genetillæg, Mere). *Udviklet af RH · version 1.0* står nederst i menuen.
- **Hurtig registrering:** Én knap registrerer i dag med standardtider. Dato, start, slut og pause vises som standard. Resten (anledning, arbejdstype, pauser med tidspunkter, konstitution, særlig dag) kan foldes ud. Anledninger foreslås fra tidligere brug.
- **Start/stop** med pause og genoptag, stor tidsvisning og redigering før gem.
- Overblik efter §5 med periodevælger (dag, uge, måned, år, selvvalgt). Advarsler om frister bruger farverne i §27 og står altid også som tekst.
- Mørk marineblå venstremenu (ca. `#0f1e36`), lys neutral baggrund (`#f5f6f8`), hvide flader og blå accent (`#2563eb`). Mørk tilstand følger systemet og kan vælges manuelt. Alle farver ligger som CSS-tokens. Diskrete skygger, afrundede hjørner på 8–12 px og ingen gradienter.
- Tilgængelighed: semantisk HTML, synligt fokus, labels, kontrast efter WCAG AA og `prefers-reduced-motion`.

---

## 10. CSV-import, indberetning og historik

- **CSV-import** følger de ni trin i §15: automatisk genkendelse af separator og tegnsæt (UTF-8 med og uden BOM, Windows-1252), danske og engelske kolonnenavne, tvetydige formater godkendes af brugeren, og importprofiler genkendes ved næste import. Rækker med kun varighed importeres uden start og slut og markeres "Mangler tidspunkter". Appen gætter aldrig tidspunkter.
- **Dubletkontrol** efter §16 med valgene spring over, opdater eller behold begge. Allerede indberettede registreringer overskrives aldrig. Hver import får en importrapport og kan fortrydes for rækker, der ikke er ændret siden.
- **Status** efter §26: Ikke indberettet → Kræver kontrol → Klar → Eksporteret → Indberettet (brugeren bekræfter) → Afregnet. Redigering af en indberettet periode markerer "Kan kræve korrektion" og ændrer aldrig det historiske lønbilag.
- **Frister** efter §27 og beslutning B6. Overskredne tillæg slettes aldrig automatisk.
- **"Klargør e-mail"** åbner `mailto:` til adressen fra indstillingerne (forvalgt `loenbilag@sn.dk` fra B8) med emne og tekst efter §25. Brugeren vedhæfter selv filen.

---

## 11. Demodata

Lever `demo/arbejdstid-demo.xlsx` og en generator, der kan genskabe den: en fiktiv medarbejder (navn "Demo Medarbejder", nummer 1234), tre måneders registreringer med aftenmøder, nattevagter, weekendvagter, jul og påske, fravær, én konstitutionsperiode og et par eksporterede og indberettede lønbilag. Alle demorækker får `import_id = demo`, så de kan slettes uden at røre brugerens egne data.

---

## 12. Test

- **`test.html`** dækker alle testtilfælde i §46: arbejdstid, genetillæg (inklusive grænserne kl. 18, 19, 20 og 06), helligdage (påskeberegning for mindst 1900–2100 og store bededag før og efter 2024), konstitution, CSV-import og lokal lagring med en mock-adapter, der kan simulere skrivefejl, eksterne ændringer og manglende tilladelser.
- **Skabelonen:** Test hver række i tabellen i afsnit 3. Test kapacitet med 16 og 17 hverdagsrækker og 10 og 11 weekendrækker, danske tegn, lange anledninger, tekst der starter med `=`, og medarbejdernumre uden for 100–9999. Del-for-del-sammenligningen fra afsnit 4 skal være grøn for hver eksport.
- **Genberegning:** `tools/` genberegner eksporterne med LibreOffice headless og sammenligner H3:I8 med appens tal. Excel på Mac og Windows testes manuelt efter en præcis fremgangsmåde i `docs/04-testplan.md`, inklusive kontrol af arkbeskyttelse, datavalidering og udskrift.
- Dropbox, rigtige telefoner og Excel markeres som **manuelle** tests med fremgangsmåde.
- Hver test dokumenteres som bestået, ikke bestået eller ikke gennemført, med årsag. **Påstå aldrig, at noget er testet, hvis det ikke er.**

---

## 13. Leverancer

1. `index.html`, `test.html` og `robots.txt`, klar til GitHub Pages uden byggetrin.
2. `skabelon/Genetillaeg-skabelon.xlsx` uændret (samme SHA-256 som i afsnit 3).
3. `demo/arbejdstid-demo.xlsx`, en tom `Arbejdstid.xlsx`, CSV-testfiler og `tools/`.
4. `docs/`: beslutninger, skabelonkortlægning med celleplaceringer og formelbegrænsninger, beregningsregler, datamodel, arkitektur, testplan og testrapport.
5. `LAESMIG.md` på dansk: installation, hosting på GitHub Pages, opsætning af Dropbox-app trin for trin, kort brugervejledning ("Sådan registrerer du en dag", "Sådan laver du månedens lønbilag", "Sådan installerer du en ny skabelonversion"), kendte begrænsninger og versionshistorik.

Version: **1.0.0**. Al tekst i brugerfladen og alle fejlbeskeder er på dansk og fortæller, hvad brugeren kan gøre.

Start med fase 0.
