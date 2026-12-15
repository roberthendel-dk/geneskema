# 00 – Beslutningslog

Denne log går forud for udviklingsprompten og kravspecifikationen. Hver beslutning har et ID, som koden og testene henviser til.

Status: **Fase 0–2 godkendt 14.12.2026. Fase 3 afsluttet.** B1, B2 og B5–B8 er ikke besvaret. De er nu indstillinger under Genetillægsregler, som brugeren skal godkende. B9 og B10 er ikke besvaret: normtid og startsaldo indtastes i appen, og der er ingen feriesaldo (B10 a). Spørgsmålene B1–B10 skal besvares, før fase 3 (tillæg) og fase 4 (lønbilag) kan afsluttes. Fase 1 og 2 kan begynde uden svar.

---

## Brugerens svar (15.12.2026)

| | Svar | Sådan er det lagt ind |
|---|---|---|
| B1 | Lørdag kl. 00.00 til søndag kl. 23.59, rundet op | Weekend fra lørdag 00.00 til mandag 00.00 |
| B2 | Ja | Kl. 00–06 på hverdage giver 1032, også mandag efter en søndag. Rækker, der starter efter midnat, kan skabelonen ikke regne, så de spærres i lønbilaget og skal indberettes på anden vis |
| B3 | Anbefalingen (C) | Korrekte resultater skrives i filen, og Excel regner igen ved åbning |
| B4 | Ja | Medarbejdernummeret skrives som tal 100–9999 |
| B5 | Som weekend | Alle helligdage, overenskomstbestemte fridage og særlige dage giver 1033 |
| B6 | Fra arbejdsdagen | 3 måneder fra arbejdsdagen, bekræftet |
| B7 | Startdato | Konstitutionsperiodens startdato står i D63/D64. Gruppering pr. uge er bevaret |
| B8 | Kvarterer (0, 15, 30, 45) | Afrunding til nærmeste kvarter (retning ikke angivet, kan ændres i genetillægsreglerne) |
| B9 | 37 timer pr. uge, kan ændres for enkelte uger | 7:24 mandag–fredag fra første registrering. Startsaldo 0. Ny funktion: normtid for en enkelt uge |
| B10 | Ja | Ny feriesaldo: 25 dage pr. ferieår (løbende optjening, ferieår fra 1. september, frist 31.12. året efter) og feriefridage pr. ferieår (0 som standard) |

Valgene lægges ind én gang pr. arbejdstidsfil, når den åbnes (indstillingen `brugervalg_anvendt`). Regler, normtid og indstillinger, som brugeren allerede selv har sat, overskrives ikke.

## Del A – Spørgsmål til brugeren

Appen må ikke opfinde overenskomstregler. Hvert spørgsmål har en anbefaling, men intet bliver brugt i et lønbilag, før du har valgt.

### B1 Weekendens grænser

Skabelonens weekendafsnit tæller bare timer. Den ved ikke, hvornår weekenden begynder.

**Spørgsmål:** Hvornår begynder og slutter weekenden i forhold til genetillæg?

- (a) Lørdag kl. 00.00 til søndag kl. 24.00
- (b) Fredag kl. 18.00 til søndag kl. 24.00
- (c) Lørdag kl. 00.00 til mandag kl. 06.00
- (d) Andet

**Følgefejl:** En vagt søndag kl. 22–02 kan ikke deles i en weekend- og en hverdagsrække, fordi en hverdagsrække ikke kan starte kl. 00.00 (se `01-skabelon.md` §5). Ved (a) og (b) må hele vagten derfor enten afregnes som weekend eller som hverdag (dateret søndag), eller den skal håndteres manuelt.

**Anbefaling:** Vælg efter overenskomsten. Indtil da vises weekendtimer kun som "Kræver kontrol" og kan ikke eksporteres.

### B2 Morgentimer på hverdage

Skabelonen kan ikke rumme hverdagsarbejde, der starter mellem kl. 00.00 og 06.00. Det kan kun komme med som fortsættelse af en vagt fra aftenen før.

**Spørgsmål:** Skal arbejde kl. 00.00–06.00 give lønart 1032, når vagten starter efter midnat (fx en morgenvagt kl. 05–13)?

- (a) Nej, kun aften og nat fra kl. 18 tæller
- (b) Ja. Appen beregner og viser timerne, men de kan ikke skrives i skabelonen. De markeres "Kan ikke overføres" og skal indberettes på anden vis
- (c) Andet

**Anbefaling:** Bekræft med lønningsbogholderiet. (b) er sikrest, fordi timerne så ikke forsvinder ubemærket.

### B3 Genberegning af formlerne

Alle formelresultater i skabelonen er gemt som 0. Hvis appen kun udfylder felterne, viser "TIL AFLÆSNING" sandsynligvis 0 i Excel og altid 0 i forhåndsvisninger som Mail og Quick Look. Det kan føre til, at lønbogholderiet aflæser forkerte tal.

At løse det kræver en lille ændring uden for de godkendte felter. Formlerne ændres ikke.

| Mulighed | Hvad ændres | Fordele | Ulemper |
|---|---|---|---|
| (a) `fullCalcOnLoad="1"` | Én attribut på `<calcPr>` i `workbook.xml` | Excel og LibreOffice genberegner ved åbning | Forhåndsvisninger viser stadig 0. Excel spørger om at gemme ved lukning |
| (b) Korrekte cachede værdier | `<v>` i formelcellerne G13:I43, G45:I45, G50:G60, H3:I8 og de skjulte hjælpeceller. Formlerne er uændrede | Alle programmer viser rigtige tal med det samme | Appens simulering skal være præcis. Testes mod LibreOffice ved hver build |
| (c) Både (a) og (b) | Begge | Rigtige tal overalt, og Excel regner selv efter | Mest kode |
| (d) Ingen ændring | Intet | Skabelonen er bit for bit som originalen uden for felterne | Risiko for 0 i aflæsningen |

**Anbefaling:** (c). Eksportvalideringen tillader så præcis disse ændringer og intet andet.

### B4 Medarbejdernummer

Kravspecifikationen siger, at nummeret skal gemmes som tekst. Skabelonens B2 tillader kun hele tal 100–9999.

**Forslag:** Appen gemmer nummeret som tekst i `Arbejdstid.xlsx`, men skriver det som tal i skabelonen. Et nummer med foranstillet nul eller uden for 100–9999 stopper eksporten med en forklaring.

### B5 Helligdage og særlige dage

**Spørgsmål:** Vælg for hver dag, hvordan arbejde afregnes og påvirker normtid:

| Dag | Afregning (hverdag, weekend, særskilt, ingen) | Normtid (normal, 0, andet) |
|---|---|---|
| Nytårsdag, skærtorsdag, langfredag, påskedag, 2. påskedag, Kr. himmelfart, pinsedag, 2. pinsedag, juledag, 2. juledag | ? | ? |
| Juleaftensdag, nytårsaftensdag | ? | ? |
| Grundlovsdag, 1. maj | ? | ? |
| Store bededag (helligdag til og med 2023) | ? | ? |

Ingen dag er forvalgt. Indtil der er valgt, markeres arbejde på dagen "Kræver kontrol".

**Note:** Skabelonen har ikke et særskilt helligdagsafsnit. Vælges "særskilt", kan timerne ikke skrives i skabelonen og skal indberettes på anden vis.

### B6 Indberetningsfrist

Skabelonen siger "inden 3 mdr.", men ikke fra hvornår.

- (a) 3 måneder fra arbejdsdagen (fx 14.12 → 14.03)
- (b) 3 måneder fra udgangen af den måned, arbejdet er udført (fx december → 31.03)
- (c) Andet

**Anbefaling:** (a) er det forsigtigste valg, indtil fristen er bekræftet.

### B7 Konstitutionstillæg

Skabelonen har ét datofelt og ét antal (hele dage) pr. type.

1. Hvilken dato skrives i datofeltet: første dag, sidste dag eller en dato pr. periode?
2. Hvornår er det 1046 (3–4 dage), og hvornår 1047 (5 dage)? Gælder det pr. sammenhængende periode eller pr. kalenderuge?
3. Hvad skal ske ved flere perioder i samme måned, når der kun er ét datofelt?

**Forslag:** Appen foreslår gruppering og lønart, men du godkender altid antallet. Flere perioder af samme type fordeles på flere lønbilag.

### B8 Afrunding til kvarter

Skabelonen accepterer kun minuttal 0, 15, 30 og 45.

- (a) Til nærmeste kvarter
- (b) Altid ned
- (c) Altid op
- (d) Ingen afrunding. Perioder med andre minuttal skal rettes manuelt før eksport

Og hvor: pr. start- og sluttidspunkt eller pr. dag?

**Anbefaling:** (d), indtil reglen er kendt.

### B9 Normtid og lønsatser

Der er ingen standardværdier. Appen beder om din normtid pr. ugedag og gyldighedsdato ved første opstart. Satser i kroner er valgfrie.

**Spørgsmål:** Hvad er din aftalte normtid, og fra hvilken dato skal timebalancen begynde (med startsaldo)?

### B10 Feriesaldo

Kravspecifikationen dækker registrering af ferie og feriefridage, men ikke en saldo.

**Spørgsmål:** Skal appen holde styr på resterende feriedage og feriefridage?

- (a) Nej, kun registrering (som kravspecifikationen)
- (b) Ja, med ferieår 1.9–31.8 (samtidighedsferie), 2,08 dage optjent pr. måned og et antal feriefridage pr. ferieår, som du angiver. Saldoen kan justeres manuelt
- (c) Ja, men kun med en manuel startsaldo og fradrag

**Anbefaling:** (b) i fase 2, hvis du ønsker det. Det kræver to nye ark, `Ferieår` og `Feriesaldo`.

---

## Del B – Tekniske beslutninger

| ID | Beslutning | Begrundelse |
|---|---|---|
| T1 | Én `index.html` uden byggetrin, framework eller eksterne biblioteker. ZIP, XML, CSV og SHA-256 med browserens egne API'er | Samme model som Kildekartotek. Offline, ingen CDN, fuld kontrol over XLSX på byteniveau. Bibliotekerne i §43 er kun forslag |
| T2 | Skabelonen indlejres som base64 (ca. 30 kB) og kontrolleres med SHA-256 ved opstart | Altid tilgængelig, også offline. Krav i §20 |
| T3 | Skabelonens ZIP-dele genbruges byte for byte i komprimeret form. Kun `sheet1.xml` (og ved B3 `workbook.xml`) skrives om | Bevarer alt andet uændret og gør valideringen enkel |
| T4 | Appen indeholder en præcis genskabelse af skabelonens formler (`simulerSkabelon()`), testet mod LibreOffice | Nødvendig for at opdage formelfejl før eksport og for B3(b) |
| T5 | Eksportrækker bruger den tillægsberettigede del af perioden (`max(start,18:00)`–`min(slut,06:00)`) | Undgår fejlene ved kl. 18.00 og kl. 07.00 uden at ændre resultatet |
| T6 | Tid gemmes som lokal dato + `HH:MM` + UTC-offset. Beregning i hele minutter. Skabelonen regner i vægurstid | Tidsskiftenætter kan så både vises korrekt og sammenlignes med skabelonen |
| T7 | Dropbox-integration (App folder, PKCE) er med i 1.0, men i fase 5 | Safari, Firefox og iPhone understøtter ikke File System Access API. Uden Dropbox kan appen ikke bruges på mobil (§47) |
| T8 | IndexedDB bruges som cache og til ikke-gemte ændringer (§37). Excel-filen er autoritativ | Krav i kravspecifikationen. Personlige arbejdstidsdata er mindre følsomme end kildedata i Kildekartotek |
| T9 | Store bededag er officiel helligdag til og med 2023 og en særlig dag fra 2024 | Store bededag blev afskaffet som helligdag ved lov i 2023 med virkning fra 2024 |
| T10 | Udviklingen sker på branches. Fase 0 ligger på `fase-0` | Repoet var tomt. Du kan gøre `fase-0` til `main`, når fasen er godkendt |
| T12 | Hele arbejdstidsfilen skrives ved hvert gem. Formatering i ark, som appen ikke kender, går tabt, men indhold og formler bevares (fase 1) | Enklest og mest robust. Brugeren advares i valideringsrapporten |
| T13 | Klokkeslæt gemmes som tekst `HH:MM` med talformat `@`, så Excel ikke laver dem om til tidsværdier. Appen læser også tidsværdier, hvis brugeren har skrevet dem i Excel | Entydigt og læsbart (fase 1) |
| T14 | Anledninger forudfyldes med de 13 eksempler fra §9 og sorteres efter brug | Krav i §9 (fase 1) |
| T15 | Fraværstyper får standardvirkninger (ferie, sygdom m.fl. nedsætter normtiden, kursus tæller som arbejde, afspadsering bruger af saldoen). De vises som et udgangspunkt, der skal kontrolleres, og kan ændres under Indstillinger | Timebalancen skal kunne beregnes fra start. Det er ikke en overenskomstregel, men en bogføringsregel |
| T16 | Helligdagenes normtid er "ikke valgt", indtil brugeren vælger. Indtil da regnes med normal normtid, og der vises en advarsel. Særlige dage (juleaften m.fl.) følger normal normtid, indtil andet vælges | Appen må ikke antage noget om helligdage (§14) |
| T17 | Timebalancen tæller til og med i dag, hvis der er registreret noget i dag, ellers til og med i går | Undgår et misvisende minus om morgenen |
| T18 | CSV-datoer med punktum eller bindestreg (14.12.2026, 01-02-2026) læses altid som dag-måned-år. Kun datoer med skråstreg kan være tvetydige og skal da bekræftes | Danske systemer bruger punktum og bindestreg. Amerikanske bruger skråstreg |
| T19 | En CSV-række med starttid, men uden sluttid og varighed, er en fejl og importeres ikke. En række med kun varighed importeres og markeres | Appen gætter aldrig tidspunkter (§15) |
| T20 | Skemaversion 2 tilføjer arket `Dagsnoter`. Ældre filer opdateres ved næste gem uden at miste data, og der er taget backup ved åbningen | Krav om bemærkning pr. dag (§11) |
| T21 | Konstitution kan i fase 2 markeres på dage med arbejdstid. Konstitutionsperioder med lønart og antal kommer i fase 3 | Følger faseplanen |
| T22 | Import virker med Excel (.xlsx) på lige fod med CSV. Tal i Excel-celler tolkes ud fra cellens talformat (dato, klokkeslæt, varighed `[h]:mm`, ellers tal). Overskriftsrækken er den første række med mindst to udfyldte celler. Ved flere ark vælges arket med flest rækker, og brugeren kan skifte. Det gamle .xls-format afvises med en forklaring | Brugerens ønske. Talformatet er den eneste pålidelige kilde til, hvad et Excel-tal betyder |
| T23 | En række med start- og slutdato og en samlet arbejdstid (fx ugesummer fra en arbejdstidskladde) bliver en periodesum: én registrering, der tælles på periodens første dag og dækker de øvrige dage, så de ikke meldes som manglende. Appen fordeler ikke timerne på dage | Appen må aldrig gætte (§15). Ugebalancen og den akkumulerede saldo bliver korrekte. Måneds- og dagstal er kun omtrentlige for uger, der krydser et månedsskifte |
| T24 | Kolonnenavne genkendes kun ved hele navne og kendte varianter, ikke ved begyndelsen af et navn | Ellers blev "Pauseregelbrud" tolket som pause |
| T25 | Genetillæg beregnes minut for minut i faktisk tid. Prioritet: helligdagsregel → weekend → hverdagsintervaller. Hvert minut giver højst én lønart | Undgår dobbelttælling (§18) og håndterer midnat, tidsskifte og overgange |
| T26 | Regler gemmes som versionerede regelsæt med gyldighedsdato i arket `Regler`. Kun hverdagsintervallerne fra skabelonen er forudfyldt. Uden godkendt regelsæt står alle tillæg som "Kræver kontrol" | Appen opfinder ingen regler (§17) |
| T27 | Uden valgt weekendregel lægges lørdag og søndag foreløbigt under 1033 med advarsel. Uden helligdagsregel bruges hverdagsreglerne med advarsel. Særlige dage følger hverdagsreglerne, indtil andet vælges | Timerne bliver synlige uden at blive godkendt |
| T28 | Natintervaller (20–06) hører til aftenen før. Timer kl. 00–06 i en vagt, der starter efter midnat, følger reglen for morgentimer (B2) | Svarer til skabelonens logik og gør B2 til et bevidst valg |
| T29 | Tillæg synkroniseres automatisk med arbejdstiden. Eksporterede, indberettede og afregnede tillæg ændres aldrig. De får i stedet advarslen "kan kræve korrektion" | §26 |
| T30 | En korrektion gemmer godkendt værdi, lønart, anledning og bemærkning ved siden af den beregnede værdi. Arbejdstidsregistreringen ændres ikke | §18 |
| T31 | Konstitution: Appen foreslår perioder fra dage markeret med konstitution (pr. kalenderuge eller sammenhængende) og lønart ud fra antal dage (3–4 → 1046, 5 eller flere → 1047, under 3 → ingen). Antallet skal altid godkendes manuelt | §19, B7 |
| T32 | Skemaversion 3 tilføjer kolonnen `manuel_markering` i `Genetillæg` (manuelt tilføjede tillæg) | §18 |
| T33 | Skabelonen er indlejret i `index.html` som base64 og kontrolleres med SHA-256 ved hver eksport. En ny skabelonversion kræver en ny appversion | §20, §21 |
| T34 | Lønbilagsrækker bygges af sammenhængende genetidsperioder (hverdag og weekend hver for sig). En pause deler perioden. Hver række kontrolleres ved at regne skabelonens formler efter i appen og sammenligne med beregningsmotoren. Afvigelse blokerer rækken | §22, §46 |
| T35 | B3 vælges ved første eksport og gemmes i indstillingen `lønbilag_genberegning`. Filkontrollen tillader præcis de ændringer, valget giver (fullCalcOnLoad og/eller cachede formelresultater), og intet andet | §21, B3 |
| T36 | Korrigerede tillæg med andet antal end beregnet, ændret lønart, manuelle tillæg og helligdagstillæg ('H') blokeres i lønbilaget, fordi skabelonen regner ud fra tidspunkter. Fravalgte tillæg (godkendt 0) udelades | §18, §22 |
| T37 | Et lønbilag kan rumme 16 hverdagsrækker, 10 weekendrækker og én periode pr. konstitutionslønart. Ellers deles det i flere filer med `_01`, `_02` | §22 |
| T38 | `Indberetningsdetaljer` gemmer hver skrevet celle, aflæsningen og koblingen til tillæggene. Det er grundlaget for genskabelse, når den oprindelige fil ikke findes | §23 |
| T40 | Normtid for enkelte uger gemmes i indstillingen `normtid_uger` (mandag → normtid pr. ugedag) og går forud for gyldighedsperioderne | B9 |
| T41 | Feriesaldo beregnes af fravær af typen ferie og feriefridag. Delvise dage tæller som minutter/dagens normtid. Holdt ferie trækkes fra ældste ikke-udløbne optjening. Indstillinger i `ferie` (JSON) | B10 |
| T42 | Dropbox: OAuth 2 med PKCE i browseren (ingen app secret, ingen server). Refresh token i IndexedDB ved "husk login", ellers sessionStorage. Upload med `mode: update` og filens rev. Konflikt (409) → hent, flet og prøv igen én gang | §33, §8 |
| T43 | Statistik beregnes ved visning og gemmes ikke. Grafer er simple SVG uden bibliotek. Eksport som CSV (semikolon, decimalkomma, BOM) eller Excel | §29 |
| T44 | Ugenumre ved import: en række uden dato, men med ugenummer, bliver en ugesum mandag–søndag (ISO 8601). Året tages fra ugeværdien, en årskolonne eller et standardår | Brugerønske 15.12.2026 |
| T45 | PWA: service worker cacher kun appens egne filer, netværk først for siden selv. Dropbox og andre tjenester går altid direkte | §43 |
| T46 | Anden normtid gemmes som undtagelser i indstillingen `normtid_undtagelser` (fra, til, procent eller minutter pr. ugedag). Den korteste periode, der dækker dagen, vinder. Ældre ugeændringer (`normtid_uger`) flyttes ind automatisk | Brugerønske 15.12.2026 |
| T47 | Tillæg indberettet uden for appen registreres som en indberetning uden fil (`fil_placering = 'manuel'`) med detaljer pr. tillæg og lønartssummer. Fortryd = annullér, så tillæggene bliver klar igen | Brugerønske 15.12.2026 |
| T39 | Annullering af en eksport, der ikke er sendt, sætter tillæggene tilbage til "klar". Status "indberettet" sættes kun, når brugeren bekræfter, at bilaget er sendt | §24 |
| T11 | `tools/genberegn.py` (Python + LibreOffice headless) bruges til at efterregne lønbilag i testene. Det er ikke en del af appen | Kravet om at sammenligne med skabelonens faktiske resultater (§38) |

---

## Del C – Konflikter i kravspecifikationen

| Konflikt | Løsning |
|---|---|
| §6 medarbejdernummer som tekst ↔ B2 heltal 100–9999 | B4 |
| §21 skriv kun i godkendte felter ↔ §38 korrekt genberegning | B3, forelægges før implementering |
| §14 arbejde på helligdage ↔ skabelonen har intet helligdagsafsnit | B5. Helligdage vises som statistisk kategori og skrives under den lønart, du vælger |
| §33 Dropbox API er valgfri ↔ §47 appen skal virke på mobil | T7 |
| §17 alle minuttal ↔ skabelonen kun kvarterer | B8 |
| §19 flere konstitutionsperioder ↔ ét datofelt pr. type | B7 |
| §43 foreslåede biblioteker ↔ ingen CDN'er og enkel drift | T1 |

---

## Del D – Risici

| Risiko | Konsekvens | Tiltag |
|---|---|---|
| Fejl i skabelonens formler (kl. 18.00, kl. 07.00, start efter midnat) | Forkert løn | T4, T5 og blokering af rækker, der ikke kan repræsenteres |
| Cachede nuller i aflæsningsområdet | Lønbogholderiet aflæser 0 | B3 |
| Lønbogholderiet udsender ny skabelonversion | Eksport stopper | Installation og godkendelse af ny version under Indstillinger (§39) |
| Samtidig redigering på to computere via Dropbox | Datatab | Konfliktkontrol med `rev`, kontrolsum og rækkeversioner |
| Browserdata slettes | Ikke-gemte ændringer tabes | Advarsel, hurtig autosave og backup |
| Usikre overenskomstregler | Forkert løn | Alle regler kræver godkendelse og er versionerede |

---

## Del E – Antagelser

- Én bruger og én medarbejderprofil.
- Lønbilaget sendes som vedhæftet Excel-fil til `loenbilag@sn.dk` (tekst i B8).
- Kravspecifikationens beregningseksempel (kl. 12–21.30 = 1 + 1 + 1,5) stemmer med skabelonen og bruges som referencetest.
- Hverdagsintervallerne 18–19, 19–20 og 20–06 i skabelonen er de gældende. De kan dog konfigureres og versioneres.
