# Manuel test – det, der ikke kan automatiseres

Den automatiske test (`test.html`, 139 tests) og sammenligningen med LibreOffice (`tools/sammenlign-libreoffice.py`) dækker beregninger, import, lagring og udfyldning af skabelonen. Punkterne herunder kræver Microsoft Excel, en rigtig Dropbox-konto, flere enheder eller en telefon. Sæt kryds og notér afvigelser.

Brug gerne en kopi af arbejdstidsfilen, mens du tester.

## 1. Lønbilaget i Microsoft Excel (vigtigst)

Opret et lønbilag med mindst én hverdagsrække (fx mandag 12.00–21.30), én weekendrække (fx lørdag 10.00–14.30) og én konstitutionsperiode.

| # | Kontrol | Forventet | OK |
|---|---|---|---|
| 1.1 | Åbn filen i Excel (Windows eller Mac) | Åbner uden besked om reparation eller beskadiget fil | ☐ |
| 1.2 | "TIL AFLÆSNING" (H3:I8) | Samme tal som appens forhåndsvisning, fx 1030: 1, 1031: 1, 1032: 1,5, 1033: 4,5 | ☐ |
| 1.3 | Rediger en starttid i Excel (fx 18 → 19) | Aflæsningen regnes om med det samme | ☐ |
| 1.4 | Arkbeskyttelse | Kun de hvide felter kan redigeres. Formlerne er låst som i originalen | ☐ |
| 1.5 | Datavalidering | Fx minuttal 10 i kolonne D afvises med skabelonens egen besked | ☐ |
| 1.6 | Udskriftsvisning (Ctrl/Cmd + P) | Én side, samme layout og udskriftsområde (A1:J66) som originalen | ☐ |
| 1.7 | Navn med æ, ø, å og en lang anledning | Vises korrekt | ☐ |
| 1.8 | Forhåndsvisning i Mail/Outlook og Quick Look (mellemrum i Finder) | Aflæsningen viser tallene, ikke 0 (B3 = C) | ☐ |
| 1.9 | Gem filen i Excel og åbn den igen | Ingen fejl. (Appen bruger ikke filen igen, når den er sendt.) | ☐ |
| 1.10 | Send en testmail til dig selv med bilaget og åbn vedhæftningen | Som 1.1–1.2 | ☐ |

Hvis 1.2 eller 1.3 afviger, så notér rækken (dato, start, slut) og de to sæt tal. Appen kontrollerer hver række mod skabelonens formler, før den skrives, så en afvigelse vil skyldes Excel-versionen og skal undersøges.

## 2. Arbejdstidsfilen i Microsoft Excel

| # | Kontrol | Forventet | OK |
|---|---|---|---|
| 2.1 | Luk appen, og åbn `Arbejdstid.xlsx` i Excel | Åbner uden reparation. Ark: Arbejdstid, Pauser, Fravær, Genetillæg … | ☐ |
| 2.2 | Ret en sluttid i arket Arbejdstid og gem | – | ☐ |
| 2.3 | Åbn filen i appen | Rettelsen ses. Tillæg genberegnes, eksporterede tillæg får advarsel | ☐ |
| 2.4 | Tilføj en ny række i Excel uden id | Valideringsrapporten tilbyder at give den et id | ☐ |
| 2.5 | Tilføj et eget ark (fx "Noter") | Arket bevares, når appen gemmer | ☐ |
| 2.6 | Hav filen åben i både Excel og appen, ret i begge, gem i Excel og derefter i appen | Appen fletter eller spørger. Intet går tabt | ☐ |

## 3. Lokal Dropbox-mappe (Chrome eller Edge på computer)

| # | Kontrol | Forventet | OK |
|---|---|---|---|
| 3.1 | Opret/åbn filen i `Dropbox/Arbejdstid/` | "Alle ændringer gemt" efter ca. 1,5 sekund | ☐ |
| 3.2 | Luk browseren, åbn appen igen | Filen genåbnes (evt. efter klik på "Giv adgang") | ☐ |
| 3.3 | Ret på computer A, vent på synkronisering, skift til computer B | Ændringen hentes, når fanen får fokus | ☐ |
| 3.4 | Ret samme registrering på A og B uden net, og gå online | Dropbox laver evt. en konfliktkopi. Appen fletter sin egen fil eller beder dig vælge | ☐ |

## 4. Direkte Dropbox (valgfri)

Kræver en Dropbox-app med `files.metadata.read`, `files.content.read` og `files.content.write` og redirect URI `https://roberthendel-dk.github.io/geneskema/` (se LAESMIG).

| # | Kontrol | Forventet | OK |
|---|---|---|---|
| 4.1 | Log ind på Dropbox i Safari eller på iPhone | Du kommer tilbage til appen og ser "Du er logget ind på Dropbox" | ☐ |
| 4.2 | Opret ny arbejdstidsfil på Dropbox | Filen ligger i `Apps/<appnavn>/Arbejdstid.xlsx` | ☐ |
| 4.3 | Registrér arbejdstid | Gemmes automatisk. Filen på Dropbox opdateres | ☐ |
| 4.4 | Ret samme fil på en anden enhed, og ret derefter på den første | Ændringerne flettes | ☐ |
| 4.5 | Opret lønbilag | Ligger i `Indberetninger/<år>/` på Dropbox | ☐ |
| 4.6 | Genåbn appen næste dag | Seneste Dropbox-fil åbnes automatisk, og der tages backup i `Backup/` | ☐ |
| 4.7 | Log ud under Indstillinger | Appen spørger om login næste gang | ☐ |

## 5. Browsere og enheder

| # | Kontrol | Forventet | OK |
|---|---|---|---|
| 5.1 | Safari og Firefox på Mac | Åbn fil (upload) og gem som download fungerer. Tydelig besked om begrænsningen | ☐ |
| 5.2 | iPhone/Android: åbn appen og vælg "Føj til hjemmeskærm" / "Installer" | Appen åbner som selvstændig app med ikon | ☐ |
| 5.3 | Slå flytilstand til og åbn appen | Appen åbner. Lokale ændringer bevares, til der er net | ☐ |
| 5.4 | Mobil: registrér i dag, start/stop, se genetillæg | Bundmenu og formularer kan bruges med én hånd | ☐ |
| 5.5 | Mørk tilstand (systemindstilling) | Al tekst kan læses | ☐ |
| 5.6 | Kun tastatur: Tab gennem menu og formularer | "Spring til indhold" vises, fokus kan ses overalt | ☐ |

## 6. Hvis noget fejler

Notér: browser og version, hvad du gjorde, hvad du forventede, hvad der skete, og evt. et skærmbillede. Fejl i lønbilaget skal altid med tallene fra både appen og Excel.
