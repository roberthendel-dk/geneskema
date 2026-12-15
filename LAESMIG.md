# Arbejdstid & Genetillæg

Personlig webapp til arbejdstidsregistrering, timebalance, genetillæg og konstitutionstillæg. Appen udfylder den officielle lønbilagsskabelon `Genetillaeg-skabelon.xlsx` uden at ændre dens form eller funktion. Alle data ligger i én Excel-fil, `Arbejdstid.xlsx`, lokalt eller i en Dropbox-mappe.

**Status: version 1.0.0 er færdig.** Alle 139 automatiske tests er bestået, og lønbilaget er sammenlignet med LibreOffice uden afvigelser. Det, der kræver Microsoft Excel eller en telefon, står i `docs/06-manuel-test.md`.

Appen ligger på https://roberthendel-dk.github.io/geneskema/ (brug Chrome eller Edge for at gemme direkte i filen).

## Det kan appen nu

- Oprette en ny arbejdstidsfil eller åbne en eksisterende og genåbne den seneste automatisk (Chrome og Edge).
- Registrere arbejdstid manuelt: over midnat, flere perioder samme dag, ubetalte pauser som minutter eller med tidspunkt, betalte pauser, kun samlet varighed, samme tid på flere datoer, kopi fra en anden dag.
- Start/stop med pause og genoptag. Timeren overlever genindlæsning og genstart, og registreringen kan rettes, før den gemmes.
- Vise arbejdstidsoversigten med sortering, søgning, filtre (periode, ugedag, arbejdstype, konstitution), totaler og masseændringer.
- Gemme automatisk ca. 1,5 sekunder efter hver ændring og vise status i topbjælken.
- Opdage, når filen er ændret på en anden enhed, og flette ændringerne ind. Hvis den samme registrering er ændret begge steder, vælger du selv.
- Bevare ikke-gemte ændringer i browseren og tilbyde dem igen, når filen åbnes.
- Tage backup automatisk ved hver åbning og manuelt til en mappe eller som download. Backups kan gendannes.
- Validere en fil, der er redigeret direkte i Excel. Ukendte ark og kolonner bevares.
- Beregne normtid med gyldighedsperioder, så ændringer ikke påvirker tidligere dage, og timebalance pr. dag, uge, måned og år med startsaldo.
- Registrere ferie, sygdom, afspadsering og andre fraværstyper som hele eller delvise dage og for perioder. Du vælger selv, hvordan hver type påvirker normtiden.
- Kende danske helligdage automatisk for alle år, også store bededag før 2024, og lade dig markere enhver dato som helligdag, overenskomstbestemt fridag, særlig dag eller almindelig arbejdsdag.
- Vise kalenderen som uge, måned og år med ugenumre, fravær, helligdage, konstitution og bemærkninger. Klik på en dag for at registrere eller rette.
- Beregne genetillæg automatisk (1030, 1031, 1032, 1033) ud fra versionerede regler, du selv godkender: hverdagsintervaller fra lønbilagsskabelonen, weekendens grænser, morgentimer, helligdage, afrunding og frist.
- Vise genetillæg med status, frister i farver, estimerede beløb (hvis du angiver satser) og helligdage som særskilt kategori. Du kan korrigere eller fravælge et tillæg og tilføje et manuelt. Den beregnede værdi bevares altid.
- Registrere konstitutionsperioder med forslag fra markerede dage og foreslået lønart (1046/1047). Antallet godkender du selv.
- Gemme direkte på Dropbox (valgfrit) i browsere uden lokal filadgang, fx Safari og iPhone: log ind, vælg eller opret fil, automatisk lagring med Dropbox' revision, fletning af ændringer fra andre enheder, lønbilag i `Indberetninger/<år>/` og daglig backup i `Backup/` ved siden af filen og advarsel om Dropbox-konfliktkopier.
- Vise statistik pr. år for arbejdstid, timebalance, genetimer, konstitution og fravær med enkle grafer og eksport som CSV eller Excel.
- Vise arbejdstiden grupperet pr. ugenummer og importere historik med ugenummer (fx "Uge 23 2024" eller en kolonne med uge og en med år) som ugesummer.
- Installeres som app (PWA) og bruges offline.
- Vise feriesaldo: optjent ferie pr. ferieår, holdt og planlagt ferie, frister og feriefridage.
- Give en periode, en uge eller en enkelt dag en anden normtid, fx nedsat tid i en periode, uden at ændre den almindelige normtid.
- Oprette lønbilag i den officielle skabelon med forhåndsvisning af rækker, aflæsningsområde, kontrolliste og filnavn. Rækker, som skabelonens formler ikke kan regne korrekt (fx morgenvagter og minuttal uden for kvarterer), blokeres med forklaring. Over 16 hverdags- eller 10 weekendrækker deles i flere bilag.
- Kontrollere den færdige fil del for del mod originalen, før den gemmes, og gemme den i en valgt indberetningsmappe (med undermappe pr. år) eller som download.
- Føre historik over lønbilag med status (eksporteret, indberettet, afregnet, annulleret), korrektionsnoter, ny download eller genskabelse fra øjebliksbillede og en klargjort e-mail til lønningsbogholderiet. Appen sender aldrig selv.
- Importere Excel- (.xlsx) og CSV-filer fra andre systemer med forhåndsvisning, dubletkontrol, importprofiler, backup før import og mulighed for at fortryde. Ugesummer (start- og slutdato med samlet arbejdstid) bliver periodesummer, der tæller i uge- og timebalancen uden at fordele timerne på dage.

## Kom i gang

Appen er én fil, `index.html`, uden byggetrin.

1. **GitHub Pages:** Gå til *Settings → Pages* i repoet, og vælg branchen og mappen `/ (root)`. Appen ligger derefter på `https://roberthendel-dk.github.io/geneskema/`.
2. **Lokalt:** Kør `python3 -m http.server 8000` i repoets mappe, og åbn `http://localhost:8000/`.
3. Klik på **Opret ny arbejdstidsfil**, og gem filen fx i `Dropbox/Arbejdstid/Arbejdstid.xlsx`.

Brug Chrome eller Edge på en computer for at gemme direkte i filen. Safari og Firefox kan kun åbne filen og gemme ændringer som en ny download. Direkte Dropbox-adgang, som også virker på iPhone, kommer i fase 5.

## Indhold

| Sti | Indhold |
|---|---|
| `index.html` | Appen |
| `test.html` | Automatiske tests (kør via en lokal webserver) |
| `docs/kravspecifikation.md` | Den fulde kravspecifikation |
| `docs/udviklingsprompt-1.0.md` | Udviklingsprompten |
| `docs/00-beslutninger.md` | Beslutningslog og åbne spørgsmål (B1–B10) |
| `docs/01-skabelon.md` | Verificeret kortlægning af lønbilagsskabelonen |
| `docs/02-datamodel.md` | Arkene i `Arbejdstid.xlsx` |
| `docs/03-arkitektur.md` | Opbygning, dataflow og lagring |
| `docs/04-testplan.md` | Testplan |
| `docs/05-testrapport.md` | Testresultater, inkl. sammenligning med LibreOffice |
| `docs/06-manuel-test.md` | Tjekliste til test i Excel, Dropbox og på telefon |
| `docs/07-deployment.md` | Sådan lægges appen online, opdateres og flyttes |
| `docs/08-acceptkriterier.md` | Status for kravspecifikationens acceptkriterier |
| `docs/09-pwa-og-push.md` | Hvad der er klar til PWA og push, og hvad der mangler |
| `sw.js`, `manifest.webmanifest`, `icon*` | Offlinebrug og installation som app |
| `tests/csv/` | CSV-testfiler (dansk, engelsk, tabulator, Windows-tegnsæt, tvetydige datoer, ugenumre) |
| `tests/xlsx/` | Excel-testfiler (dagsregistreringer, dato og tid i samme celle, ugesummer) |
| `skabelon/Genetillaeg-skabelon.xlsx` | Originalen, uændret (SHA-256 `9dfddba8…838dd`) |
| `mockups/` | Skærmskitser fra fase 0 |
| `tools/genberegn.py` | Udfylder skabelonen og genberegner den med LibreOffice |
| `tools/sammenlign-libreoffice.py` | Sammenligner appens lønbilag med LibreOffice' genberegning |
| `tools/koer-tests.py` | Kører `test.html` uden skærm |

## Dropbox (valgfrit)

Ligger arbejdstidsfilen i den lokale Dropbox-mappe på en computer med Chrome eller Edge, er der intet at sætte op. Direkte integration kræver en gratis Dropbox-app:

1. Gå til dropbox.com/developers/apps og vælg Create app → Scoped access → App folder.
2. Under Permissions: slå `files.metadata.read`, `files.content.read` og `files.content.write` til, og klik Submit.
3. Under Settings → OAuth 2 → Redirect URIs: tilføj `https://roberthendel-dk.github.io/geneskema/`.
4. Kopiér App key ind i appen (Log ind på Dropbox). App secret bruges ikke.

Login gemmes kun i browseren, aldrig i arbejdstidsfilen. Har Dropbox-appen adgang til hele Dropbox (Full Dropbox), virker det også: vælg mappen, fx `Arbejdstid`, hvor filen skal ligge. Lønbilag og backup lægges i `Indberetninger/<år>/` og `Backup/` ved siden af filen.

## Kendte begrænsninger

- Uden File System Access API (Safari, Firefox, iPhone) gemmes ændringer som download, ikke i den oprindelige fil.
- Appen kan ikke se ændringer fra en anden computer, som Dropbox endnu ikke har synkroniseret. Brug én computer ad gangen.
- Formatering i ark, som brugeren selv har tilføjet i Excel, går tabt ved næste gem. Indhold og formler bevares.
- Browserens kopier (ikke-gemte ændringer og backups) forsvinder, hvis browserdata slettes. Tag backup til en mappe.
- Skabelonens formler regner forkert ved slut præcis kl. 18.00, slut efter 06.59 næste dag, start mellem 00 og 06 og weekendvagter på 24 timer. Sådanne rækker blokeres i lønbilaget og skal indberettes på anden vis.
- Manuelt tilføjede og korrigerede tillæg (andet antal end beregnet) kan ikke skrives i skabelonen, som regner ud fra tidspunkter. Ret i stedet arbejdstiden.
- Periodesummer (fx importerede ugesummer) tælles på periodens første dag. Uge- og timebalancen er korrekt, men måneds- og dagstal er kun omtrentlige for uger, der krydser et månedsskifte. Periodesummer giver ikke genetillæg, fordi tidspunkterne mangler.

## Versionshistorik

- 15.12.2026 – Version 1.6.0: flere intervaller samme dag i registreringsformularen (fx 9.30–10.00 og 13.30–21.00). Hvert interval bliver en registrering, overlap afvises, og "Kopiér tider fra en anden dag" henter alle dagens intervaller. 145 automatiske tests.
- 15.12.2026 – Version 1.5.0: tillæg kan markeres som indberettet eller afregnet uden for appen (fx ældre data). Markeringen står i historikken og kan fortrydes. 143 automatiske tests.
- 15.12.2026 – Version 1.4.0: anden normtid i perioder, uger og på enkelte dage (fx nedsat tid), som procent af normal normtid eller timer pr. ugedag. Den mest specifikke ændring vinder. Vises i kalenderen og i dagens vindue, hvor normtiden også kan rettes. 141 automatiske tests.
- 15.12.2026 – Version 1.3.0: PWA forberedt til push. Knap til installation (vejledning til iPhone og Safari), besked med "Opdatér nu" ved ny version, genveje fra hjemmeskærm og dock, kortet "App og notifikationer" med prøvenotifikation, og service worker, der kan vise pushbeskeder. Selve push er udsat, se `docs/09-pwa-og-push.md`.
- 15.12.2026 – Version 1.2.0: nyt design. Mørk petrol menu med grupperne Tid, Tillæg og løn og Data, flade kort med kant, større og rolige tal, timebalancen som sidens markante element med farvekant for plus og minus, faste farver for lønarterne (aften lys blå, nat mørk blå, weekend rav) i grafer og kalender, og kalenderfarver, der også virker i systemets mørke tilstand.
- 15.12.2026 – Version 1.1.0: ny side **Datafil** i menuen med fil, lagring, Dropbox, validering, backup og eksport. Profil, startsaldo og feriesaldo gemmes automatisk, når et felt forlades. Filnavnet i topbjælken fører til Datafil.
- 15.12.2026 – Version 1.0.2: Dropbox-filvælgeren viser én mappe ad gangen i stedet for at læse hele Dropbox igennem. Lønbilag og backup lægges i `Indberetninger/` og `Backup/` ved siden af arbejdstidsfilen.
- 15.12.2026 – Version 1.0.1: Dropbox-vinduet viser hvert trin, kan annulleres og giver op efter 20 sekunder i stedet for at hænge.
- 15.12.2026 – Version 1.0.0: fuld testkørsel (139 tests), sammenligning med LibreOffice, tjekliste til manuel test, deploymentvejledning og status for acceptkriterierne.
- 15.12.2026 – Fase 5: direkte Dropbox-integration, statistik med eksport, arbejdstid pr. ugenummer og import af ugenumre, PWA/offline, spring-til-indhold og eksport/rydning af lokale data. 128 automatiske tests.
- 15.12.2026 – Svar på B1–B10 lagt ind som godkendte regler, normtid for enkelte uger og feriesaldo. 119 automatiske tests.
- 15.12.2026 – Fase 4: lønbilag i den officielle skabelon (indlejret og kontrolleret med SHA-256), valg af genberegning (B3), opdeling i flere bilag, filkontrol, indberetningsmappe, historik, statusforløb og e-mailudkast. 114 automatiske tests, og eksporterede bilag er genberegnet i LibreOffice med samme resultat som appen.
- 14.12.2026 – Fase 3: beregningsmotor, genetillægsregler, genetillægsoversigt, korrektioner, satser og konstitutionsmodul. 99 automatiske tests.
- 14.12.2026 – Fase 2: normtid, timebalance, fravær, helligdagskalender, kalender, dagsnoter og CSV- og Excel-import med periodesummer. 78 automatiske tests.
- 14.12.2026 – Fase 1: grundfunktioner, arbejdstidsfil, automatisk lagring, konflikthåndtering, backup, registrering, start/stop og oversigt. 46 automatiske tests.
- 14.12.2026 – Fase 0: analyse, beslutningslog, datamodel, arkitektur, testplan og mockups.
