# Acceptkriterier (kravspecifikationen §47)

Status 15.12.2026, version 1.0.0. "Automatisk" henviser til `test.html` (139 tests). "Manuel" henviser til `docs/06-manuel-test.md`.

| Krav | Status | Dokumentation |
|---|---|---|
| Registrere arbejdstid manuelt | Opfyldt | Automatisk: Registreringsformular, Effektiv arbejdstid |
| Start- og stopfunktion | Opfyldt | Gennemklik fase 1, timer i IndexedDB og fil |
| Importere en CSV-fil | Opfyldt (også Excel og ugenumre) | Automatisk: CSV-parser, CSV-import, Excel-import, Ugenumre |
| Identificere dubletter | Opfyldt | Automatisk: CSV-import, §46 Import af indberettede |
| Beregne effektiv arbejdstid | Opfyldt | Automatisk: Effektiv arbejdstid, Tid i Europe/Copenhagen |
| Normtid og timebalance | Opfyldt (også pr. uge) | Automatisk: Normtid og timebalance, Normtid for en enkelt uge |
| Identificere danske helligdage | Opfyldt | Automatisk: Helligdage, §46 Helligdage |
| Oprette og markere særlige dage | Opfyldt | Automatisk: Manuel markering, Brugerdefineret helligdag |
| Registrere arbejde på helligdage | Opfyldt | Automatisk: Helligdag efter regel, Helligdag i weekenden |
| Forskellige helligdagsregler | Opfyldt (weekend, særskilt, ingen, hverdag) | Automatisk: §46 Helligdage |
| Identificere genetimer | Opfyldt | Automatisk: Genetillæg (alle §46-tilfælde), LibreOffice-sammenligning |
| Genetimer fordelt på lønarter | Opfyldt | Genetillægsoversigt, Statistik |
| Registrere konstitutionstillæg | Opfyldt | Automatisk: Konstitution, §46 Konstitution |
| Medarbejderoplysninger gemmes og genbruges | Opfyldt | Arket Medarbejder, lønbilagets B1/B2 |
| Data i separat Excel-fil | Opfyldt | Automatisk: ZIP og XLSX, Lagring |
| Arbejdstidsfilen kan åbnes i Excel | Opfyldt i LibreOffice og openpyxl. Excel: afventer manuel test | Manuel 2.1–2.6 |
| Filen kan placeres lokalt | Opfyldt (Chrome/Edge). Safari/Firefox: upload/download | Manuel 3, 5.1 |
| Filen kan ligge i en lokal Dropbox-mappe | Opfyldt (Chrome/Edge). Direkte Dropbox som ekstra | Manuel 3 og 4 |
| Genåbne seneste fil | Opfyldt, når browseren tillader det | Gennemklik, Manuel 3.2 |
| Gemme automatisk | Opfyldt | Automatisk: Lagring med test-adapter, Dropbox |
| Opdage og håndtere filkonflikter | Opfyldt (fletning pr. række, valg ved konflikt, Dropbox-konfliktkopier) | Automatisk: Fletning, Dropbox |
| Udfylde genetillægsskabelonen | Opfyldt | Automatisk: Lønbilag. LibreOffice: 0 afvigelser |
| Skabelonens formler bevares | Opfyldt | Automatisk: §46 Excel-eksport (antal formler, kontrol del for del) |
| Skabelonens udformning bevares | Opfyldt (beskyttelse, validering, flettede celler, udskrift) | Automatisk: §46 Excel-eksport. Excel: manuel 1.4–1.6 |
| Flere lønbilag ved pladsmangel | Opfyldt (16 hverdage, 10 weekend, 1 pr. konstitutionslønart) | Automatisk: §46 Excel-eksport |
| Kontrollere oplysninger før eksport | Opfyldt | Forhåndsvisning på siden Indberetning |
| Indberetningsstatus | Opfyldt | Automatisk: Status sendt/afregnet/annulleret |
| Advarsel om dobbeltindberetning | Opfyldt | Automatisk: Status, genindberetning |
| Advarsel om indberetningsfrister | Opfyldt | Automatisk: Frister. Overblik og genetillægsoversigt |
| Se tidligere indberetninger | Opfyldt | Siden Historik, genskabelse |
| Backup og gendannelse | Opfyldt | Automatisk: Backup, Dropbox-backup |
| Desktop og mobil | Opfyldt i Chrome (desktop og mobilvisning). Telefoner: afventer manuel test | Manuel 5 |
| Ingen løbende driftsudgifter | Opfyldt (statisk side på GitHub Pages, Dropbox valgfri og gratis) | `docs/07-deployment.md` |

## Kendte afgrænsninger

- Skabelonens egne formler regner forkert ved visse tider (start mellem 00 og 06, slut præcis 18.00, slut efter 06.59 næste dag). Sådanne rækker spærres i lønbilaget med forklaring og skal indberettes på anden vis. Det gælder fx morgenvagter og mandag kl. 00–06 efter en søndagsvagt (B2).
- Helligdagstillæg efter særskilt regel og manuelt korrigerede antal kan ikke skrives i skabelonen, som regner ud fra tidspunkter.
- Det er ikke valgt, hvordan helligdage påvirker normtiden. Indtil da regnes med normal normtid.
- Feriesaldo kender ikke overførsler, udbetalinger og særlige aftaler, før de registreres i startsaldoen.
