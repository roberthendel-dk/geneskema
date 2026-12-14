# Udviklingsprompt – Arbejdstid & Genetillæg

## 1. Rolle og opgave

Du er en erfaren softwareudvikler med speciale i brugervenlige webapps, arbejdstidsregistrering, CSV-import, Excel-integration, lokal datalagring og automatisering af administrative arbejdsopgaver.

Du skal udvikle en komplet, fungerende webapp til personlig arbejdstidsregistrering og automatisk indberetning af genetillæg og konstitutionstillæg.

Appen skal anvende den vedhæftede Excel-fil `Genetillaeg-skabelon.xlsx` som fast skabelon til lønindberetning.

Appen skal hedde **Arbejdstid & Genetillæg**.

Løsningen skal være enkel, hurtig, driftssikker og gratis at anvende. Den må ikke kræve betalte API'er, abonnementer eller en ekstern serverdatabase.

## 2. Formål

Appen skal gøre det muligt at:

- Registrere arbejdstid manuelt.
- Registrere arbejdstid med en start- og stopfunktion.
- Importere arbejdstidsregistreringer fra CSV-filer.
- Registrere ferie, fridage, sygdom og afspadsering.
- Registrere og identificere helligdage, eksempelvis jul og påske.
- Beregne faktisk arbejdstid og normeret arbejdstid.
- Holde styr på timebalance.
- Beregne genetillæg på hverdage.
- Beregne genetillæg i weekender.
- Håndtere genetillæg på helligdage.
- Registrere konstitutionstillæg for 3-4 dage og 5 dage.
- Holde styr på tidligere indberetninger.
- Undgå dobbeltindberetninger.
- Advare om kommende indberetningsfrister.
- Automatisk udfylde den eksisterende Excel-skabelon.
- Eksportere et færdigt lønbilag.
- Gemme alle arbejdstidsdata i en separat Excel-fil lokalt eller på Dropbox.

Grundprincippet er, at brugeren kun skal registrere sin arbejdstid én gang.

Appen skal derefter så vidt muligt automatisere resten.

## 3. Overordnede krav til Excel-filer

Appen skal arbejde med to fundamentalt forskellige typer Excel-filer.

### Arbejdstid.xlsx

Denne fil fungerer som appens permanente database.

Den skal indeholde alle arbejdstidsregistreringer, medarbejderoplysninger, normtidsregler, fravær, helligdage, genetillæg, konstitutionstillæg, indberetningshistorik og brugerindstillinger.

Filen skal kunne ligge:

- Lokalt på brugerens computer.
- I en lokal, synkroniseret Dropbox-mappe.
- På Dropbox via en eventuel direkte Dropbox-integration.

Appen må administrere denne fils struktur, faneblade, tabeller og formatering.

### Genetillaeg-skabelon.xlsx

Dette er den eksisterende officielle Excel-skabelon til lønindberetning.

Skabelonen må aldrig ændres i sin form, struktur eller funktionalitet.

Appen skal altid tage en kopi af originalskabelonen og udelukkende udfylde de godkendte datafelter.

Originalfilen må aldrig overskrives.

Arbejdstidsregistreringer og brugerindstillinger må aldrig gemmes i denne skabelon.

## 4. Navigation

Appen skal have en kompakt venstremenu med følgende menupunkter:

- Overblik
- Arbejdstid
- Kalender
- Genetillæg
- Konstitutionstillæg
- Indberetning
- Import
- Historik
- Statistik
- Indstillinger

På mobil skal menuen tilpasses skærmstørrelsen.

De mest anvendte funktioner skal være tilgængelige direkte fra forsiden.

## 5. Dashboard

Forsiden skal give brugeren et hurtigt og overskueligt indblik i arbejdstid, timebalance og optjente tillæg.

### Arbejdstid

Vis følgende nøgletal:

- Arbejdstid i dag.
- Arbejdstid i indeværende uge.
- Arbejdstid i indeværende måned.
- Arbejdstid i indeværende år.
- Normeret arbejdstid.
- Difference mellem faktisk og normeret arbejdstid.
- Akkumuleret timebalance.

### Genetillæg

Vis:

- Genetimer på hverdage.
- Genetimer i weekender.
- Genetimer på helligdage.
- Genetimer fordelt på lønart.
- Samlede optjente genetimer.
- Ikke-indberettede genetimer.
- Indberettede genetimer.
- Afregnede genetimer.
- Eventuelt estimeret beløb i kroner.

### Konstitutionstillæg

Vis:

- Antal konstitutionsdage.
- Antal konstitutionsperioder.
- Konstitutionstillæg 3-4 dage.
- Konstitutionstillæg 5 dage.
- Ikke-indberettede konstitutionstillæg.
- Indberettede konstitutionstillæg.

### Advarsler

Vis relevante advarsler om:

- Manglende arbejdstidsregistreringer.
- Overlappende arbejdsperioder.
- Ufuldstændige registreringer.
- Manglende beregningsregler.
- Tillæg, der kræver manuel kontrol.
- Kommende indberetningsfrister.
- Overskredne indberetningsfrister.
- Ændringer, der endnu ikke er gemt i Excel-filen.
- Eventuelle filkonflikter.

### Genvejsknapper

Tilføj genvejsknapper til:

- Registrér arbejdstid.
- Start arbejdstid.
- Importér CSV.
- Registrér konstitution.
- Registrér fravær.
- Opret lønbilag.

Brugeren skal kunne skifte mellem dag, uge, måned, år og en selvvalgt periode.

## 6. Medarbejderprofil

Brugeren skal kunne oprette en personlig medarbejderprofil.

Under indstillinger skal følgende oplysninger kunne registreres:

- Fulde navn.
- Medarbejdernummer.
- Ugentlig normeret arbejdstid.
- Normeret arbejdstid fordelt på ugedage.
- Standardstarttidspunkt.
- Standardsluttidspunkt.
- Standardpause.
- E-mailadresse til lønningsbogholderiet.

Medarbejdernummeret skal gemmes som tekst, så eventuelle foranstillede nuller ikke forsvinder.

Navn og medarbejdernummer skal automatisk overføres til Excel-skabelonen ved eksport.

Brugeren skal kun skulle indtaste medarbejderoplysningerne én gang.

## 7. Manuel arbejdstidsregistrering

Brugeren skal kunne registrere arbejdstid manuelt.

### Påkrævede felter

- Dato.
- Starttidspunkt.
- Sluttidspunkt.

### Valgfrie felter

- Pause.
- Anledning.
- Bemærkning.
- Arbejdstype.
- Konstitution.
- Helligdag eller særlig dag.

Appen skal automatisk beregne den effektive arbejdstid.

Eksempel:

- Start: 09.00
- Slut: 17.30
- Ubetalt pause: 30 minutter
- Effektiv arbejdstid: 8 timer

### Funktioner

Brugeren skal kunne:

- Oprette registreringer.
- Redigere registreringer.
- Slette registreringer.
- Duplikere registreringer.
- Registrere flere arbejdsperioder på samme dag.
- Registrere arbejde hen over midnat.
- Registrere arbejde hen over månedsskifte og årsskifte.
- Registrere betalte og ubetalte pauser.
- Registrere pauser med konkrete start- og sluttidspunkter.
- Kopiere arbejdstider fra en tidligere dag.
- Registrere samme arbejdstid på flere dage.
- Markere dage med konstitution.
- Markere arbejde på helligdage.

Brugeren skal hurtigt kunne registrere en almindelig arbejdsdag med sine standardindstillinger.

Vis kun de mest nødvendige felter som standard. Avancerede felter skal kunne foldes ud efter behov.

## 8. Start- og stopfunktion

Appen skal indeholde en simpel funktion til løbende tidsregistrering.

Brugeren skal kunne:

- Starte arbejdstiden.
- Sætte arbejdstiden på pause.
- Genoptage arbejdstiden.
- Stoppe arbejdstiden.

Vis den aktuelle arbejdsperiodes varighed.

Når timeren stopper, skal brugeren kunne redigere registreringen, før den gemmes.

Det skal blandt andet være muligt at ændre starttidspunkt, sluttidspunkt, pauser, anledning og bemærkning.

En igangværende tidsregistrering skal bevares ved genindlæsning eller genstart af browseren.

Timeren skal beregne varighed ud fra faktiske tidspunkter og må ikke være afhængig af, at browserfanen er aktiv.

## 9. Anledning og arbejdstype

Brugeren skal kunne angive, hvad arbejdstiden vedrører.

Eksempler:

- Almindelig arbejdsdag.
- Byrådsmøde.
- Udvalgsmøde.
- Aftenarbejde.
- Weekendvagt.
- Reportage.
- Fotografering.
- Arrangement.
- Valgdækning.
- Redaktørvagt.
- Kursus.
- Efteruddannelse.
- Andet.

Brugeren skal kunne oprette, redigere og slette egne forslag.

Tidligere anvendte anledninger skal automatisk kunne genbruges.

Anledning er særlig relevant, fordi den eksisterende Excel-skabelon indeholder et felt til dette.

Ved manglende anledning skal appen give mulighed for at udfylde feltet inden indberetning.

## 10. Arbejdstidsoversigt

Opret en redigerbar tabel med følgende kolonner:

- Dato.
- Ugedag.
- Dagstype.
- Starttidspunkt.
- Sluttidspunkt.
- Pause.
- Effektiv arbejdstid.
- Normeret arbejdstid.
- Timebalance.
- Anledning.
- Genetimer.
- Konstitution.
- Indberetningsstatus.
- Rediger.

Brugeren skal kunne sortere, søge og filtrere registreringerne.

Understøt filtrering på:

- Periode.
- Ugedag.
- Arbejdstype.
- Fraværstype.
- Helligdag.
- Genetillægstype.
- Konstitution.
- Indberetningsstatus.

Vis samlede timer nederst i oversigten.

Understøt masseændringer, hvor dette kan ske sikkert.

## 11. Kalender

Appen skal indeholde:

- Ugekalender.
- Månedskalender.
- Årsoversigt.

Kalenderen skal tydeligt markere:

- Arbejdsdage.
- Fridage.
- Ferie.
- Sygdom.
- Afspadsering.
- Helligdage.
- Særlige dage.
- Dage med genetimer.
- Dage med konstitution.

Vis den samlede arbejdstid for hver dag.

Brugeren skal kunne klikke på en dato og:

- Se dagens registreringer.
- Registrere arbejdstid.
- Redigere arbejdstid.
- Registrere fravær.
- Registrere konstitution.
- Markere en helligdag.
- Tilføje en bemærkning.

Vis danske ugenumre og anvend mandag som ugens første dag.

## 12. Normtid og timebalance

Brugeren skal kunne konfigurere sin ugentlige normerede arbejdstid.

Normtiden skal kunne fordeles individuelt på ugens dage.

Eksempel:

| Ugedag | Normtid |
|---|---:|
| Mandag | 7,4 timer |
| Tirsdag | 7,4 timer |
| Onsdag | 7,4 timer |
| Torsdag | 7,4 timer |
| Fredag | 7,4 timer |
| Lørdag | 0 timer |
| Søndag | 0 timer |

Eksemplet er vejledende og må ikke automatisk antages at være brugerens aftalte normtid.

Appen skal beregne:

- Faktisk arbejdstid.
- Normeret arbejdstid.
- Daglig difference.
- Ugentlig difference.
- Månedlig difference.
- Årlig difference.
- Akkumuleret timebalance.

Brugeren skal kunne angive en startsaldo for timebalancen.

Normtidsregler skal kunne have gyldighedsperioder.

Hvis brugeren ændrer sin normtid, må historiske registreringer ikke utilsigtet blive genberegnet efter de nye regler.

Genetimer er en delmængde af arbejdstiden og må ikke lægges oven i den effektive arbejdstid.

Genetimer må heller ikke automatisk behandles som overarbejde.

## 13. Ferie, fravær og dagstyper

Brugeren skal kunne registrere følgende dagstyper:

- Arbejdsdag.
- Fridag.
- Ferie.
- Feriefridag.
- Sygdom.
- Afspadsering.
- Omsorgsdag.
- Kursus.
- Efteruddannelse.
- Helligdag.
- Overenskomstbestemt fridag.
- Andet fravær.

Det skal være muligt at registrere både hele og delvise fraværsdage.

Brugeren skal kunne konfigurere, hvordan de enkelte fraværstyper påvirker normtid og timebalance.

Fravær må ikke automatisk udløse genetillæg.

En dato skal kunne have flere egenskaber samtidigt.

Eksempelvis skal en dato både kunne være helligdag og arbejdsdag eller indeholde delvis ferie og delvis arbejdstid.

## 14. Helligdagskalender

Appen skal indeholde en automatisk dansk helligdagskalender, som fungerer på tværs af kalenderår.

Følgende helligdage skal identificeres automatisk:

- Nytårsdag.
- Skærtorsdag.
- Langfredag.
- Påskedag.
- Anden påskedag.
- Kristi himmelfartsdag.
- Pinsedag.
- Anden pinsedag.
- Juledag.
- Anden juledag.

Bevægelige helligdage skal beregnes automatisk ud fra kalenderåret.

Helligdagskalenderen skal fungere offline uden eksterne API'er.

Reglerne skal tage højde for historiske ændringer i danske helligdage.

### Særlige dage

Appen skal også understøtte:

- Juleaftensdag.
- Nytårsaftensdag.
- Grundlovsdag.
- 1. maj.
- Store bededag.
- Andre overenskomstbestemte dage.
- Brugerdefinerede særlige dage.

Disse dage må ikke automatisk behandles som officielle helligdage i alle kalenderår.

### Manuel markering

Brugeren skal kunne markere en hvilken som helst dato som:

- Helligdag.
- Overenskomstbestemt fridag.
- Særlig tillægsberettiget dag.
- Almindelig arbejdsdag.

Brugeren skal kunne tilsidesætte den automatiske kalender.

Manuelle ændringer skal gemmes i arbejdstidsfilen.

### Arbejde på helligdage

Brugeren skal eksempelvis kunne registrere:

- Arbejde juleaftensdag.
- Arbejde juledag.
- Arbejde anden juledag.
- Arbejde skærtorsdag.
- Arbejde langfredag.
- Arbejde påskedag.

For hver helligdag eller særlig dag skal brugeren kunne vælge:

- Almindelige hverdagsregler.
- Weekendregler.
- Særskilte genetillægsregler.
- Ingen automatisk beregning.

Brugeren skal også kunne angive, hvordan dagen påvirker normeret arbejdstid.

Appen må ikke automatisk antage, at arbejde på en helligdag udløser weekendgenetillæg.

Dette skal afhænge af den relevante overenskomst eller lokalaftale.

Hvis et helligdagstillæg ikke kan repræsenteres korrekt i Excel-skabelonen, skal appen advare brugeren.

## 15. CSV-import

Appen skal kunne importere arbejdstidsregistreringer fra CSV-filer.

Importen må ikke være afhængig af en bestemt leverandør.

### Importproces

1. Brugeren vælger en CSV-fil.
2. Appen analyserer filens struktur.
3. Appen identificerer relevante kolonner.
4. Brugeren kan justere kolonnematch manuelt.
5. Appen viser en forhåndsvisning.
6. Appen identificerer fejl, dubletter og overlap.
7. Brugeren godkender importen.
8. Registreringerne gemmes i arbejdstidsfilen.
9. Relevante genetillæg beregnes automatisk.

### Understøttede oplysninger

Importen skal kunne håndtere:

- Dato.
- Startdato.
- Slutdato.
- Starttidspunkt.
- Sluttidspunkt.
- Samlet arbejdstid.
- Pause.
- Aktivitet.
- Beskrivelse.
- Anledning.
- Bemærkning.
- Arbejdstype.
- Fravær.
- Helligdag.
- Konstitution.

Understøt danske og engelske kolonnenavne.

Eksempler:

- Date
- Start Date
- Start Time
- End Date
- End Time
- Duration
- Break
- Description
- Notes
- Dato
- Starttid
- Sluttid
- Varighed
- Arbejdstid

### Filformater

Understøt:

- Kommaseparerede CSV-filer.
- Semikolonseparerede CSV-filer.
- Tabulatorseparerede filer.
- UTF-8.
- Almindelige danske tegnsæt.
- Danske decimaltal.
- Internationale decimaltal.
- Forskellige datoformater.
- Tidspunkter med og uden sekunder.

Tvetydige dato- og tidsformater skal godkendes af brugeren.

### Importprofiler

Brugeren skal kunne gemme en importprofil med:

- Profilnavn.
- Kolonnematch.
- Separator.
- Datoformat.
- Tidsformat.
- Varighedsformat.
- Eventuelle standardværdier.

Ved fremtidig import fra samme system skal appen kunne genkende formatet og anvende den tidligere gemte profil.

### Manglende tidspunkter

Hvis en CSV-fil kun indeholder samlet arbejdstid uden konkrete start- og sluttidspunkter, skal arbejdstiden stadig kunne importeres.

Appen skal dog tydeligt markere, at der mangler oplysninger til automatisk beregning af genetillæg.

Brugeren skal kunne supplere de manglende oplysninger manuelt.

Appen må aldrig gætte start- eller sluttidspunkter.

## 16. Dubletkontrol

Appen skal forhindre utilsigtede dubletter.

Ved CSV-import skal registreringerne sammenlignes med eksisterende data.

Anvend blandt andet:

- Eventuelt eksternt registrerings-ID.
- Dato.
- Starttidspunkt.
- Sluttidspunkt.
- Varighed.
- Anledning.

Ved dubletter skal brugeren kunne vælge:

- Spring dubletter over.
- Opdater eksisterende registrering.
- Behold begge efter manuel godkendelse.

Overlappende arbejdsperioder skal markeres særskilt.

Registreringer, der allerede er indberettet, må ikke utilsigtet overskrives.

Vis en samlet importrapport med:

- Nye registreringer.
- Opdaterede registreringer.
- Dubletter.
- Overlap.
- Fejl.
- Registreringer, der kræver manuel kontrol.

## 17. Beregning af genetillæg

Appen skal tage udgangspunkt i den eksisterende Excel-skabelons lønarter og beregningsintervaller.

| Lønart | Beskrivelse |
|---|---|
| 1030 | Genetillæg på hverdage kl. 18-19 |
| 1031 | Genetillæg på hverdage kl. 19-20 |
| 1032 | Genetillæg på hverdage kl. 20-06 |
| 1033 | Genetillæg i weekenden |
| 1046 | Konstitutionstillæg 3-4 dage |
| 1047 | Konstitutionstillæg 5 dage |

Lønarter og tidsintervaller skal verificeres direkte mod den vedhæftede Excel-skabelon.

Appen skal automatisk identificere arbejdsperioder, der kan udløse genetillæg.

Excel-skabelonens overskrifter må ikke alene betragtes som en komplet overenskomst.

### Beregningseksempel

En medarbejder arbejder på en almindelig hverdag fra kl. 12.00 til 21.30 uden ubetalte pauser i genetidsperioden.

Appen skal ved de angivne tidsintervaller beregne:

- Lønart 1030: 1 time.
- Lønart 1031: 1 time.
- Lønart 1032: 1,5 timer.
- Samlet genetid: 3,5 timer.

Den samlede arbejdstid er fortsat 9,5 timer.

### Beregningsmotor

Beregn internt arbejdstid og genetid i minutter eller en mere præcis tidsenhed.

Beregn hvert tillæg ud fra det faktiske overlap mellem arbejdsperioden og det relevante genetidsinterval.

Håndtér:

- Arbejde hen over midnat.
- Arbejde tidligt om morgenen.
- Overgang mellem hverdag og weekend.
- Helligdage og særlige dage.
- Månedsskifte.
- Årsskifte.
- Flere arbejdsperioder på samme dag.
- Betalte og ubetalte pauser.
- Sommer- og vintertid.
- Overlappende tillægsregler.
- Ændrede overenskomstregler.

Afrund kun efter brugerens godkendte regler.

### Konfigurerbare beregningsregler

Brugeren skal kunne angive:

- Start- og sluttidspunkt for genetillæg.
- Relevante ugedage.
- Weekendens starttidspunkt.
- Weekendens sluttidspunkt.
- Regler for helligdage.
- Regler for særlige dage.
- Afrundingsmetode.
- Minimumsvarighed.
- Prioritet mellem overlappende regler.
- Om forskellige tillæg må kombineres.
- Gyldighedsperiode.

Appen må ikke selv opfinde overenskomstregler.

## 18. Genetillægsoversigt

Opret et særskilt modul til genetillæg.

Vis følgende kolonner:

- Dato.
- Ugedag.
- Dagstype.
- Anledning.
- Arbejdsperiodens start.
- Arbejdsperiodens slut.
- Genetidsperiodens start.
- Genetidsperiodens slut.
- Lønart.
- Antal genetimer.
- Indberetningsfrist.
- Indberetningsstatus.
- Eventuelle advarsler.

Vis samlede genetimer fordelt på:

- Hverdage kl. 18-19.
- Hverdage kl. 19-20.
- Hverdage kl. 20-06.
- Weekend.
- Helligdage.
- Samlet antal genetimer.

Helligdage skal fremgå som en særskilt statistisk kategori, selv hvis de afregnes under lønart 1033 eller en anden eksisterende lønart.

De samme timer må ikke tælles dobbelt.

Brugeren skal kunne filtrere mellem:

- Alle.
- Ikke indberettet.
- Kræver kontrol.
- Klar til indberetning.
- Eksporteret.
- Indberettet.
- Afregnet.

### Manuel korrektion

Brugeren skal kunne:

- Fravælge en arbejdsperiode til genetillæg.
- Markere en arbejdsperiode som tillægsberettiget.
- Justere de indberetningsrelevante tidsintervaller.
- Ændre lønart efter manuel godkendelse.
- Ændre anledning.
- Tilføje en korrektionsbemærkning.

Den oprindelige arbejdstidsregistrering må ikke ændres automatisk som følge af en korrektion af genetillægget.

Gem både den oprindelige beregning og den korrigerede værdi.

### Lønsatser

Brugeren skal valgfrit kunne indtaste en sats i kroner for hver lønart.

Hvis satserne er udfyldt, kan appen vise:

- Estimeret optjent beløb.
- Estimeret ikke-indberettet beløb.
- Estimeret indberettet beløb.
- Eventuelt afregnet beløb.

Satser skal kunne have gyldighedsperioder.

Appen må ikke selv opfinde lønsatser.

## 19. Konstitutionstillæg

Opret et selvstændigt modul til konstitutionstillæg.

Modulet skal eksempelvis kunne anvendes, når brugeren fungerer som redaktør.

### Tillægstyper

- Lønart 1046: Konstitutionstillæg 3-4 dage.
- Lønart 1047: Konstitutionstillæg 5 dage.

### Registreringsfelter

- Startdato.
- Slutdato.
- Konkrete dage med konstitution.
- Antal konstitutionsdage.
- Funktion.
- Bemærkning.
- Lønart.
- Antal indberetningsenheder.
- Indberetningsstatus.

Brugeren skal kunne:

- Markere en enkelt arbejdsdag som konstitution.
- Markere flere arbejdsdage som konstitution.
- Oprette en sammenhængende konstitutionsperiode.
- Oprette et konstitutionstillæg uafhængigt af arbejdstidsregistreringen.
- Redigere konstitutionsperioder.
- Slette konstitutionsperioder.
- Indtaste lønart og antal manuelt.

Appen skal kunne foreslå gruppering af konstitutionsdage og en relevant lønart.

Reglerne for sammenhængende dage, arbejdsuger, afbrudte perioder og indberetningsenheder skal kunne konfigureres.

Appen må ikke antage, at fem konstitutionsdage automatisk giver fem indberetningsenheder.

Brugeren skal godkende det antal, der skal indberettes.

### Oversigt

Vis:

- Konstitutionsperioder.
- Antal konstitutionsdage.
- Tillægstype.
- Antal godkendte indberetningsenheder.
- Ikke-indberettede tillæg.
- Indberettede tillæg.
- Afregnede tillæg.

## 20. Den officielle Excel-skabelon

Den vedhæftede fil `Genetillaeg-skabelon.xlsx` skal anvendes som officiel skabelon til indberetning.

Skabelonen indeholder eksisterende formler, formatering, hjælpeberegninger og arkbeskyttelse.

### Ufravigeligt krav

Excel-skabelonen må ikke ændres i sin form, struktur eller funktionalitet.

Kun specifikt godkendte datafelter må udfyldes.

Appen skal altid arbejde med en kopi af originalskabelonen.

Originalfilen må aldrig overskrives.

### Følgende skal bevares uændret

- Eksisterende formler.
- Celleformatering.
- Skrifttyper.
- Skriftstørrelser.
- Farver.
- Cellekanter.
- Baggrundsfarver.
- Kolonnebredder.
- Rækkehøjder.
- Sammenflettede celler.
- Faneblade.
- Fanebladenes navne.
- Fanebladenes rækkefølge.
- Arkbeskyttelse.
- Datavalidering.
- Betinget formatering.
- Udskriftsområder.
- Sideopsætning.
- Sidehoved og sidefod.
- Skjulte rækker og kolonner.
- Hjælpeberegninger.
- Eksisterende tekster og overskrifter.
- Billeder og logoer.
- Øvrige eksisterende Excel-funktioner.

Appen må ikke rekonstruere skabelonen eller oprette et nyt lønbilag fra bunden.

Skabelonen skal være inkluderet i appen, så brugeren ikke behøver at uploade den ved hver indberetning.

## 21. Celleplaceringer i Excel-skabelonen

Nedenstående celleplaceringer er udviklingsgrundlaget. Alle placeringer, celletyper, formler og sammenfletninger skal verificeres direkte mod den vedhæftede originalfil inden implementering.

### Medarbejderoplysninger

| Oplysning | Celle |
|---|---|
| Navn | B1 |
| Medarbejdernummer | B2 |

### Genetillæg på hverdage

Skabelonen har efter den foreløbige kortlægning 16 beregningsbærende registreringspladser til hverdagsgenetillæg.

Anvend følgende rækker, når de er verificeret:

13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41 og 43.

For hver registrering skal følgende kolonner udfyldes:

| Kolonne | Indhold |
|---|---|
| A | Dato |
| B | Anledning |
| C | Starttime |
| D | Startminut |
| E | Sluttime |
| F | Slutminut |

Eksempel:

| Celle | Værdi |
|---|---|
| A13 | 08-12-2026 |
| B13 | Byrådsmøde |
| C13 | 12 |
| D13 | 0 |
| E13 | 21 |
| F13 | 30 |

Kolonnerne G, H og I indeholder eksisterende beregninger og må ikke overskrives.

De mellemliggende rækker må ikke anvendes som selvstændige registreringspladser uden særskilt dokumentation for, at dette fungerer korrekt.

Følgende totalceller skal bevares:

- G45: Lønart 1030.
- H45: Lønart 1031.
- I45: Lønart 1032.

### Genetillæg i weekenden

Skabelonen har efter den foreløbige kortlægning ti registreringspladser i række 50 til 59.

Anvend følgende kolonner:

| Kolonne | Indhold |
|---|---|
| A | Dato |
| B | Anledning |
| C | Starttime |
| D | Startminut |
| E | Sluttime |
| F | Slutminut |

Kolonne G indeholder eksisterende beregninger og må ikke overskrives.

G60 indeholder efter den foreløbige kortlægning summen for lønart 1033 og må ikke overskrives.

Arbejde på helligdage må kun placeres i weekendafsnittet, hvis brugerens godkendte regler foreskriver, at dette arbejde skal afregnes som weekendgenetillæg.

### Konstitutionstillæg

| Oplysning | Celle |
|---|---|
| Lønart 1046 – dato | D63 |
| Lønart 1046 – antal | G63 |
| Lønart 1047 – dato | D64 |
| Lønart 1047 – antal | G64 |

Kontrollér de eksisterende sammenflettede datoområder D63:F63 og D64:F64.

Appen skal skrive i den korrekte hovedcelle og bevare sammenfletningen.

Lønarter og beskrivelser er allerede angivet i skabelonen og må ikke ændres.

### Aflæsningsområde

Kontrollér det eksisterende aflæsningsområde i H1:I8.

Området må ikke ændres eller overskrives.

### Tilladte celler

Implementér en eksplicit liste over de celler, appen har tilladelse til at udfylde.

Den foreløbige liste er:

- B1 og B2.
- A:F på de 16 godkendte hverdagsrækker.
- A50:F59.
- D63.
- G63.
- D64.
- G64.

Alle øvrige celler skal behandles som skrivebeskyttede.

Appen må ikke automatisk skrive i alle ulåste celler.

Hvis kortlægningen afviger fra originalfilen, skal afvigelsen dokumenteres, inden eksportfunktionen implementeres.

## 22. Begrænsninger i Excel-skabelonen

Den foreløbige kortlægning viser følgende kapacitet:

- 16 arbejdsperioder med hverdagsgenetillæg.
- 10 arbejdsperioder med weekendgenetillæg.
- Ét datoområde og ét antalsfelt til hver konstitutionstillægstype.

Appen må ikke indsætte nye rækker eller udvide skabelonen.

Hvis brugeren har flere registreringer, end skabelonen kan rumme, skal appen foreslå flere lønbilag.

Eksempel:

- Genetillæg_2026-12_01.xlsx
- Genetillæg_2026-12_02.xlsx

Brugeren skal kunne downloade filerne enkeltvis eller samlet i en ZIP-fil.

Ingen registreringer må gå tabt eller medtages flere gange.

### Pauser

Excel-skabelonen indeholder efter den foreløbige kortlægning ikke et selvstændigt pausefelt.

Hvis en ubetalt pause ligger i en genetidsperiode, skal appen undersøge, om arbejdsperioden kan opdeles i flere registreringer uden at ændre det korrekte tillæg.

Hvis pausens placering er ukendt og har betydning for genetillægget, skal registreringen markeres til manuel kontrol.

### Arbejde om natten

Den eksisterende skabelons formler skal testes særskilt ved:

- Arbejde, der begynder kl. 00.00.
- Arbejde, der begynder tidligt om morgenen.
- Arbejde, der slutter kl. 06.00.
- Arbejde, der slutter mellem kl. 06.00 og 07.00.
- Arbejde hen over midnat.
- Arbejde hen over grænsen mellem hverdag og weekend.
- Arbejde hen over grænsen mellem en almindelig dag og en helligdag.

Skabelonens formler må ikke ændres, selv hvis de viser sig at have begrænsninger.

Hvis en arbejdsperiode ikke kan overføres korrekt til skabelonen, skal appen advare brugeren og forhindre eksport af den problematiske registrering.

Appen må ikke eksportere et lønbilag med kendte beregningsfejl.

## 23. Indberetningsmodul

Opret et selvstændigt modul til oprettelse af lønbilag.

Brugeren skal kunne vælge:

- Indeværende måned.
- Foregående måned.
- Selvvalgt periode.
- Alle ikke-indberettede tillæg.
- Enkelte registreringer.

Som udgangspunkt skal appen foreslå alle godkendte, ikke-indberettede tillæg i den valgte periode.

Allerede eksporterede, men endnu ikke indberettede registreringer, skal vises særskilt, så brugeren kan genbruge det tidligere lønbilag eller bevidst oprette et nyt.

Almindelige arbejdsperioder uden genetillæg skal ikke overføres til lønbilaget.

### Forhåndsvisning

Inden eksport skal brugeren kunne kontrollere:

**Medarbejderoplysninger**

- Navn.
- Medarbejdernummer.

**Genetillæg på hverdage**

- Dato.
- Anledning.
- Starttidspunkt.
- Sluttidspunkt.
- Beregnede genetimer.

**Genetillæg i weekenden**

- Dato.
- Anledning.
- Starttidspunkt.
- Sluttidspunkt.
- Beregnede genetimer.

**Helligdage**

- Dato.
- Helligdagens navn.
- Valgt beregningsregel.
- Relevant lønart.
- Beregnede genetimer.

**Konstitutionstillæg**

- Dato eller periode.
- Lønart.
- Antal indberetningsenheder.

**Samlet lønartsoversigt**

- 1030.
- 1031.
- 1032.
- 1033.
- 1046.
- 1047.

Brugeren skal kunne fravælge enkelte registreringer inden eksport.

Vis eventuelle advarsler og uafklarede registreringer.

## 24. Eksport til Excel

Eksporten skal fungere således:

1. Brugeren vælger en periode.
2. Appen identificerer relevante tillæg.
3. Appen kontrollerer indberetningsstatus.
4. Appen kontrollerer beregningsregler.
5. Appen viser en forhåndsvisning.
6. Brugeren godkender oplysningerne.
7. Appen tager en kopi af originalskabelonen.
8. Appen udfylder udelukkende godkendte datafelter.
9. Appen validerer den færdige Excel-fil.
10. Brugeren downloader eller gemmer lønbilaget.
11. Appen opdaterer eksporthistorikken i arbejdstidsfilen.

Eksempel på filnavn:

Genetillæg_2026-12_Medarbejdernummer.xlsx

Brugeren skal kunne ændre filnavnet.

Hvis appen har adgang til en godkendt lokal mappe, skal brugeren kunne gemme lønbilaget direkte i mappen.

Ellers skal filen kunne downloades som en almindelig Excel-fil.

Eksporten må ikke tilføje nye faneblade, kommentarer, tabeller eller andet indhold til den officielle skabelon.

## 25. E-mail til lønningsbogholderiet

Anvend som udgangspunkt den e-mailadresse, der fremgår af den officielle Excel-skabelon.

Den tidligere kortlagte adresse er:

loenbilag@sn.dk

Adressen skal verificeres og kunne ændres under indstillinger.

Appen skal have en knap med teksten "Klargør e-mail".

Knappen skal åbne brugerens almindelige e-mailprogram med:

- Modtager.
- Emne.
- Forslag til e-mailtekst.

Eksempel:

Emne: Genetillæg for december 2026

Hej

Vedhæftet er mit lønbilag med genetillæg og eventuelle konstitutionstillæg for december.

Venlig hilsen

[Medarbejdernavn]

Brugeren skal selv vedhæfte Excel-filen og sende e-mailen, medmindre en egentlig integration med e-mailprogrammet implementeres.

Appen må ikke påstå, at lønbilaget er sendt, blot fordi e-mailprogrammet er åbnet.

## 26. Indberetningsstatus

Alle relevante tillæg skal have en status.

Understøt:

- Ikke indberettet.
- Kræver kontrol.
- Klar til indberetning.
- Eksporteret.
- Indberettet.
- Afregnet.

### Statuslogik

Når en Excel-fil eksporteres, skal registreringerne markeres som eksporterede.

Brugeren skal selv bekræfte, når lønbilaget er sendt til lønningsbogholderiet.

Først derefter ændres status til indberettet.

Brugeren skal efterfølgende kunne markere tillæg som afregnede, når de fremgår af lønsedlen.

### Dobbeltindberetning

Appen skal som udgangspunkt ikke medtage allerede indberettede tillæg i nye lønbilag.

Hvis brugeren aktivt vælger at genindberette en registrering, skal appen vise en tydelig advarsel.

Hvis en tidligere indberettet arbejdsperiode redigeres, skal appen markere, at der kan være behov for en korrektion.

Tidligere indberetninger må ikke ændres automatisk.

Alle ændringer og korrektioner skal kunne spores.

## 27. Indberetningsfrist

Appen skal holde øje med indberetningsfristen.

Den tidligere kortlægning af Excel-skabelonen angiver en indberetningsfrist på tre måneder.

Kontrollér fristens ordlyd direkte i skabelonen.

Fristen skal kunne konfigureres under indstillinger.

Som foreløbig beregningsmodel kan appen anvende tre kalendermåneder fra optjeningsdatoen, men brugeren skal bekræfte den præcise fristregel.

Appen må ikke uden bekræftelse antage, om fristen beregnes fra arbejdsdagen, månedens afslutning eller en anden dato.

### Visuelle advarsler

- Grøn: God tid inden fristen.
- Gul: 30 dage eller mindre til fristen.
- Orange: 14 dage eller mindre til fristen.
- Rød: 7 dage eller mindre til fristen.
- Mørkerød: Fristen er overskredet.

På dashboardet skal brugeren kunne se:

- Ældste ikke-indberettede tillæg.
- Næste indberetningsfrist.
- Antal tillæg, der nærmer sig fristen.
- Antal tillæg med overskredet frist.

Registreringer med overskredet frist må ikke slettes automatisk.

Brugeren skal kunne håndtere dem manuelt.

## 28. Historik

Gem historik over:

- Arbejdstidsregistreringer.
- CSV-importer.
- Genetillæg.
- Konstitutionstillæg.
- Excel-eksporter.
- Indberetninger.
- Afregninger.
- Manuelle korrektioner.

For hver eksport skal følgende oplysninger gemmes:

- Unikt eksport-ID.
- Eksportdato.
- Filnavn.
- Valgt periode.
- Medarbejderoplysninger.
- Medtagne registreringer.
- Genetimer fordelt på lønart.
- Konstitutionstillæg.
- Skabelonversion.
- Skabelonens kontrolsum.
- Indberetningsstatus.
- Indberetningsdato.
- Afregningsdato.
- Eventuelle bemærkninger.

Brugeren skal kunne:

- Se tidligere indberetninger.
- Søge efter tidligere indberetninger.
- Åbne tidligere lønbilag.
- Downloade tidligere lønbilag igen.
- Markere indberetninger som sendt.
- Markere indberetninger som afregnet.
- Registrere korrektioner.

Tidligere lønbilag skal fungere som historiske øjebliksbilleder.

De må ikke automatisk ændres, hvis arbejdstidsregistreringerne efterfølgende redigeres.

Gem om muligt den oprindelige eksporterede fil i brugerens indberetningsmappe.

Hvis filen ikke længere er tilgængelig, skal appen oplyse dette og eventuelt tilbyde at genskabe bilaget ud fra det historiske øjebliksbillede og den relevante skabelonversion.

En genskabt fil skal markeres som sådan.

## 29. Statistik

Opret et enkelt statistikmodul.

### Arbejdstid

Vis:

- Arbejdstid pr. dag.
- Arbejdstid pr. uge.
- Arbejdstid pr. måned.
- Arbejdstid pr. år.
- Gennemsnitlig ugentlig arbejdstid.
- Faktisk arbejdstid sammenlignet med normtid.
- Timebalance over tid.
- Antal arbejdsdage.
- Antal weekendvagter.
- Antal dage med aftenarbejde.
- Antal arbejdsdage på helligdage.

### Genetillæg

Vis:

- Genetimer pr. måned.
- Genetimer pr. år.
- Genetimer fordelt på lønart.
- Genetimer på helligdage.
- Ikke-indberettede genetimer.
- Indberettede genetimer.
- Afregnede genetimer.
- Eventuelle estimerede beløb.

### Konstitution

Vis:

- Antal konstitutionsdage.
- Antal konstitutionsperioder.
- Antal tillæg fordelt på lønart.
- Ikke-indberettede konstitutionstillæg.
- Indberettede konstitutionstillæg.
- Afregnede konstitutionstillæg.

### Fravær

Vis:

- Feriedage.
- Sygdomsdage.
- Afspadsering.
- Fridage.
- Kursus- og efteruddannelsesdage.
- Øvrigt fravær.

Anvend enkle grafer og tabeller.

Brugeren skal kunne eksportere statistikken som CSV eller en selvstændig Excel-fil.

Statistikken må aldrig tilføjes som ekstra faneblade i den officielle genetillægsskabelon.

## 30. Permanent datalagring i separat Excel-fil

Appens primære og autoritative datakilde skal være en separat Excel-fil.

Standardnavn:

Arbejdstid.xlsx

Brugeren skal kunne:

- Oprette en ny arbejdstidsfil.
- Åbne en eksisterende arbejdstidsfil.
- Gemme ændringer i arbejdstidsfilen.
- Åbne den senest anvendte arbejdstidsfil.
- Skifte mellem forskellige arbejdstidsfiler.
- Oprette en sikkerhedskopi.
- Gendanne data fra en sikkerhedskopi.

Arbejdstidsfilen skal kunne indeholde registreringer fra flere kalenderår.

Der skal ikke oprettes en ny arbejdstidsfil ved hvert årsskifte.

## 31. Struktur i arbejdstidsfilen

Appen skal oprette og administrere følgende faneblade i Arbejdstid.xlsx.

### Medarbejder

- Navn.
- Medarbejdernummer.
- Ugentlig normtid.
- Daglig normtid.
- Standardarbejdstid.
- Standardpause.
- E-mail til lønningsbogholderiet.

### Arbejdstid

- Unikt registrerings-ID.
- Dato.
- Startdato.
- Starttidspunkt.
- Slutdato.
- Sluttidspunkt.
- Pause.
- Effektiv arbejdstid.
- Normeret arbejdstid.
- Anledning.
- Bemærkning.
- Arbejdstype.
- Konstitution.
- Registreringskilde.
- Oprettelsestidspunkt.
- Seneste ændring.

### Pauser

- Pause-ID.
- Arbejdstidsregistreringens ID.
- Starttidspunkt.
- Sluttidspunkt.
- Varighed.
- Betalt eller ubetalt pause.

### Normtid

- Regel-ID.
- Gyldig fra.
- Gyldig til.
- Ugedag.
- Normerede minutter.
- Eventuel bemærkning.

### Genetillæg

- Tillægs-ID.
- Arbejdstidsregistreringens ID.
- Dato.
- Anledning.
- Starttidspunkt.
- Sluttidspunkt.
- Lønart.
- Beregnede genetimer.
- Godkendte genetimer.
- Manuel korrektion.
- Korrektionsbemærkning.
- Beregningsregelversion.
- Indberetningsfrist.
- Indberetningsstatus.
- Eksport-ID.

### Konstitution

- Registrerings-ID.
- Startdato.
- Slutdato.
- Konkrete konstitutionsdage.
- Antal konstitutionsdage.
- Funktion.
- Lønart.
- Antal indberetningsenheder.
- Bemærkning.
- Indberetningsstatus.
- Eksport-ID.

### Fravær

- Registrerings-ID.
- Dato.
- Fraværstype.
- Antal timer.
- Bemærkning.

### Helligdage

- Dato.
- Navn.
- Dagstype.
- Automatisk eller manuelt oprettet.
- Normtidsregel.
- Genetillægsregel.
- Eventuel manuel tilsidesættelse.

### Indberetninger

- Eksport-ID.
- Filnavn.
- Periode.
- Eksportdato.
- Indberetningsdato.
- Afregningsdato.
- Lønart.
- Antal timer eller enheder.
- Tilknyttede registrerings-ID'er.
- Status.
- Skabelonversion.
- Eventuel filplacering.

### Indberetningsdetaljer

Gem de konkrete værdier, der blev anvendt ved eksport.

Dette skal gøre det muligt at dokumentere tidligere indberetninger, selv hvis arbejdstidsregistreringerne efterfølgende ændres.

### Importhistorik

- Import-ID.
- Filnavn.
- Importdato.
- Antal importerede registreringer.
- Antal opdaterede registreringer.
- Antal dubletter.
- Antal fejl.

### Indstillinger

- Beregningsregler.
- Afrundingsregler.
- Helligdagsregler.
- Normtidsregler.
- Konstitutionsregler.
- Lønsatser.
- CSV-importprofiler.
- Indberetningsregler.
- Startsaldobalance.
- Databaseskemaversion.
- Seneste ændring.
- Filrevision.

Arbejdstidsfilen skal være læsbar og overskuelig, hvis brugeren åbner den direkte i Microsoft Excel.

Appen må gerne anvende tabeller, filtre, formatering og passende kolonnebredder i denne fil.

Kravet om fuldstændig bevarelse af den eksisterende udformning gælder alene den officielle genetillægsskabelon.

## 32. Lokal lagring

Brugeren skal selv kunne vælge, hvor arbejdstidsfilen gemmes.

Arbejdstidsfilen skal kunne placeres i en almindelig lokal mappe på brugerens computer.

Eksempel:

Dokumenter/Arbejdstid/Arbejdstid.xlsx

Appen skal understøtte direkte læsning og skrivning af Excel-filen i browsere, der understøtter File System Access API.

I browsere, der ikke understøtter denne funktion, skal appen tilbyde manuel åbning og download af den opdaterede Excel-fil.

Appen må ikke påstå, at en fil er gemt på sin oprindelige placering, hvis browseren alene har downloadet en ny kopi.

## 33. Dropbox

Appen skal understøtte lagring af arbejdstidsfilen på Dropbox.

### Primær løsning: Lokal Dropbox-mappe

Brugeren skal kunne vælge en Excel-fil i en lokal Dropbox-mappe.

Eksempel:

Dropbox/Arbejdstid/Arbejdstid.xlsx

Appen skal behandle filen som en almindelig lokal Excel-fil.

Dropbox' eget synkroniseringsprogram står for synkroniseringen mellem brugerens enheder.

Denne løsning må ikke kræve Dropbox API, en Dropbox-appregistrering eller særskilt OAuth-integration.

### Valgfri løsning: Direkte Dropbox-integration

Appens arkitektur skal gøre det muligt senere at tilføje direkte Dropbox-integration.

Hvis funktionen implementeres, skal brugeren kunne:

- Logge ind med Dropbox.
- Vælge en arbejdstidsfil.
- Oprette en arbejdstidsfil på Dropbox.
- Åbne den senest anvendte Dropbox-fil.
- Gemme ændringer direkte på Dropbox.
- Gemme lønbilag på Dropbox.
- Oprette sikkerhedskopier på Dropbox.

Anvend officielle Dropbox API'er og OAuth med PKCE, hvor det er relevant.

Direkte Dropbox-integration må ikke være en forudsætning for at anvende appen.

Dropbox-adgangen skal begrænses til de nødvendige filer og mapper.

Adgangstokens og andre følsomme oplysninger må aldrig gemmes i arbejdstidsfilen.

Ingen Dropbox-integration må kræve en betalt tredjepartstjeneste.

## 34. Mappestruktur

Brugeren skal kunne anvende følgende mappestruktur lokalt eller på Dropbox:

Arbejdstid/

- Arbejdstid.xlsx
- Skabeloner/
  - Genetillaeg-skabelon.xlsx
- Indberetninger/
  - 2026/
    - Genetillæg_2026-11.xlsx
    - Genetillæg_2026-12.xlsx
  - 2027/
- Backup/
- Import/

Brugeren skal ikke være tvunget til at anvende denne mappestruktur.

Hvis browseren understøtter adgang til mapper, skal appen kunne administrere relevante undermapper efter brugerens godkendelse.

## 35. Åbning og automatisk lagring

Når appen åbner, skal den forsøge at genåbne den senest anvendte arbejdstidsfil, hvis browseren og brugerens tilladelser understøtter dette.

Hvis automatisk åbning ikke er mulig, skal brugeren kunne vælge:

- Åbn seneste arbejdstidsfil.
- Åbn anden arbejdstidsfil.
- Opret ny arbejdstidsfil.

Appen må ikke tillade almindelige permanente registreringer, før en gyldig arbejdstidsfil er åbnet eller oprettet.

Når brugeren opretter, redigerer eller sletter en registrering, skal appen automatisk forsøge at gemme ændringen.

Vis følgende oplysninger i topbjælken:

- Navn på aktiv Excel-fil.
- Lagringstype.
- Seneste gemmetidspunkt.
- Filstatus.

Eksempler på filstatus:

- Excel-fil åbnet.
- Gemmer ændringer.
- Alle ændringer gemt.
- Ændringer ikke gemt.
- Manglende adgang til fil.
- Filen er ændret eksternt.
- Mulig synkroniseringskonflikt.

Tilføj en manuel knap med teksten "Gem".

Vis kun en succesmeddelelse, når skrivningen til den valgte fil eller lagringstjeneste er gennemført.

Det skal være muligt at lukke gemmemeddelelser.

## 36. Konflikthåndtering

Arbejdstidsfilen kan potentielt blive åbnet på flere computere.

Appen skal kontrollere, om filen er ændret siden seneste indlæsning, inden den gemmer nye data.

Anvend blandt andet:

- Filrevision.
- Ændringstidspunkt.
- Kontrolsum.
- Unikke registrerings-ID'er.
- Tidspunkt for seneste ændring af den enkelte registrering.

Ved direkte Dropbox-integration skal appen anvende Dropbox' filrevisioner til konfliktkontrol.

Hvis filen er ændret på en anden computer, skal appen advare brugeren og forhindre, at nyere data overskrives ubemærket.

Brugeren skal kunne:

- Genindlæse den seneste fil.
- Beholde en lokal sikkerhedskopi.
- Sammenligne ændringer.
- Sammenflette registreringer, hvor dette kan ske sikkert.
- Løse konflikter manuelt.

Appen skal som udgangspunkt designes til én aktiv skribent ad gangen.

Dropbox-synkronisering må ikke behandles som en garanti for sikker samtidig redigering.

Appen kan ikke nødvendigvis opdage ændringer på en anden computer, som Dropbox endnu ikke har synkroniseret.

Ingen kendte konflikter må håndteres ved ukritisk overskrivning.

## 37. Lokal cache og backup

IndexedDB skal anvendes som lokal cache og sikkerhedsnet.

Den separate Excel-fil skal fortsat være den primære og autoritative datakilde.

Hvis en ændring ikke kan gemmes i Excel-filen, skal appen midlertidigt bevare ændringen lokalt og tydeligt advare brugeren.

Lokale, ikke-gemte ændringer må ikke forveksles med ændringer, der er gemt i Excel-filen.

### Backupfunktioner

Understøt:

- Manuel backup.
- Automatisk lokal backup.
- Backup før større CSV-importer.
- Backup før ændringer i databasestrukturen.
- Gendannelse af tidligere backup.
- Eksport af alle data.
- Eksport af historiske lønbilag.

Brugeren skal kunne angive, hvor sikkerhedskopier placeres, hvis browseren understøtter dette.

Eksempel på filnavn:

Arbejdstid_backup_2026-12-14_2154.xlsx

Vis datoen for seneste backup.

Brugeren skal advares om, at browserens lokale data kan gå tabt, hvis browserdata slettes.

## 38. Teknisk håndtering af genetillægsskabelonen

Dette er et kritisk krav.

En XLSX-fil er en ZIP-container med blandt andet XML-filer, relationer, typografier og regnearksdefinitioner.

Den officielle Excel-skabelon må ikke indlæses og derefter genskabes som en ny projektmappe, hvis dette risikerer at ændre eksisterende funktioner eller formatering.

Prioritér målrettet redigering af de eksisterende celledata i XLSX-containeren.

### Fremgangsmåde

1. Indlæs den originale XLSX-fil som binære data.
2. Opret en kopi.
3. Åbn XLSX-containeren med eksempelvis JSZip.
4. Identificér det relevante faneblad via projektmappens relationer.
5. Identificér de godkendte celler.
6. Udfyld udelukkende værdierne i disse celler.
7. Bevar eksisterende celletypografier og stilreferencer.
8. Bevar eksisterende formler.
9. Bevar øvrige komponenter i XLSX-containeren.
10. Pak filen igen som en gyldig XLSX-fil.
11. Validér resultatet.

Anvend korrekte datatyper til datoer, tekst, heltal og decimaltal.

Datoer skal gemmes i det format, som Excel-skabelonen forventer.

Medarbejdernumre og andre tekstfelter skal gemmes som tekst.

Importerede tekster, som begynder med eksempelvis lighedstegn, må ikke fortolkes som formler.

Anvend om muligt inline-tekststrenge, hvis dette gør det muligt at udfylde godkendte tekstfelter uden at ændre projektmappens fælles tekststrengstabel.

Bevar eksisterende arkbeskyttelse.

Appen må ikke fjerne beskyttelsen af andre celler.

### Genberegning

Excel-skabelonen indeholder eksisterende formler.

Appen skal kontrollere, at formlerne kan genberegnes korrekt, når filen åbnes i Microsoft Excel.

Kontrollér:

- Eksisterende beregningsindstillinger.
- Cachede formelresultater.
- Excel-datoformater.
- Excel-tidsværdier.
- Eksisterende formelafhængigheder.

Appen må ikke ændre formlerne.

Hvis korrekt genberegning kræver en teknisk ændring uden for de godkendte datafelter, skal dette dokumenteres og forelægges brugeren, inden løsningen implementeres.

Appens beregninger skal sammenlignes med Excel-skabelonens faktiske beregnede resultater under kvalitetssikringen.

Hvis der er forskel, skal den relevante registrering markeres til kontrol, og eksport af kendte fejl skal forhindres.

Appen må ikke påstå, at en browserbaseret eksport har genberegnet Microsoft Excels formler, medmindre dette faktisk er gennemført.

## 39. Validering af Excel-skabelonen

Inden eksport skal appen kontrollere:

- At det forventede faneblad findes.
- At godkendte indtastningsceller findes.
- At eksisterende formler findes.
- At lønarterne stemmer overens.
- At skabelonversionen er understøttet.
- At skabelonen ikke er beskadiget.

Brug eksempelvis en SHA-256-kontrolsum til at identificere originalskabelonen.

Ved en ukendt skabelonversion skal appen stoppe eksporten og bede brugeren kontrollere den nye skabelon.

Brugeren skal under indstillinger kunne installere en nyere version af skabelonen.

En ny skabelonversion må ikke automatisk godkendes alene på baggrund af filnavnet.

### Kontrol af eksporteret Excel-fil

Sammenlign originalskabelonen med den eksporterede fil.

Kontrollér:

- At kun godkendte celledata er ændret.
- At ingen formler er ændret.
- At ingen nye faneblade er oprettet.
- At ingen faneblade er fjernet.
- At formateringen er bevaret.
- At arkbeskyttelsen er bevaret.
- At datavalideringen er bevaret.
- At sideopsætningen er bevaret.
- At sammenflettede celler er bevaret.
- At øvrige ZIP-komponenter har uændret indhold.
- At Excel-filen fortsat er gyldig.

Sammenlign de enkelte komponenters indhold frem for blot kontrolsummen for den samlede ZIP-fil, da komprimeringen kan ændre sig.

Ved fejl skal eksporten stoppes.

## 40. Teknisk håndtering af arbejdstidsfilen

Arbejdstidsfilen må administreres med et almindeligt Excel-bibliotek.

Appen skal kunne:

- Oprette projektmappen.
- Oprette faneblade.
- Læse eksisterende data.
- Tilføje registreringer.
- Opdatere registreringer.
- Slette registreringer.
- Validere data.
- Migrere ældre databaseskemaversioner.

Anvend stabile registrerings-ID'er frem for alene rækkenumre.

Datoer, klokkeslæt og varigheder skal gemmes konsekvent.

Gem de oplysninger, der er nødvendige for at rekonstruere korrekte arbejdsperioder og beregningsresultater.

Hvis brugeren har redigeret arbejdstidsfilen direkte i Excel, skal appen validere ændringerne ved næste åbning.

Appen må ikke uden advarsel overskrive ukendte faneblade, formler eller brugeroprettede data.

Ved større ændringer i filstrukturen skal appen først oprette en sikkerhedskopi.

## 41. Datamodel

Implementér en struktureret datamodel med følgende centrale objekter:

- EmployeeProfile.
- WorkEntry.
- Break.
- NormRule.
- AbsenceEntry.
- Holiday.
- AllowanceEntry.
- AllowanceRule.
- ActingPeriod.
- ExportRecord.
- ExportRecordDetail.
- ImportProfile.
- ImportRecord.
- Settings.
- FileMetadata.

Alle relevante registreringer skal have unikke ID'er.

Relationerne mellem arbejdstid, genetillæg, konstitution og indberetninger skal bevares.

Beregningsregler skal versionsstyres.

Historiske indberetninger skal indeholde et øjebliksbillede af de anvendte oplysninger og regler.

Datamodellen skal kunne håndtere registreringer, der alene indeholder en samlet varighed og derfor endnu ikke har et start- eller sluttidspunkt.

## 42. Brugerflade og design

Designet skal være enkelt, moderne og professionelt.

Prioritér funktionalitet frem for dekorative elementer.

Anvend:

- Kompakt venstremenu.
- Overskuelig topbjælke.
- Enkle tabeller.
- Tydelige knapper.
- Letlæselig typografi.
- Diskrete statusfarver.
- Responsivt layout.
- Lys og mørk tilstand.

Appen skal fungere på desktop, tablet og mobil.

Brugerfladen skal være på dansk.

Understøt:

- Dansk datoformat.
- 24-timers ur.
- Dansk decimalformat.
- Danske ugenumre.
- Tidszonen Europe/Copenhagen.
- Mandag som ugens første dag.

Brugeren skal kunne registrere en almindelig arbejdsdag med ganske få klik.

Undgå store formularer, hvor brugeren bliver præsenteret for alle avancerede indstillinger ved hver registrering.

Vis kun de nødvendige felter som standard.

Anvend progressive visninger med mulighed for at åbne avancerede indstillinger.

## 43. Tekniske krav

Byg appen som en selvstændig webapp med:

- HTML.
- CSS.
- JavaScript eller TypeScript.
- IndexedDB.
- File System Access API, hvor dette understøttes.
- Gratis open source-biblioteker.

Appen skal kunne hostes som en statisk hjemmeside på eksempelvis Cloudflare Pages eller et almindeligt webhotel.

Der skal som udgangspunkt ikke være behov for:

- Backend.
- Serverdatabase.
- Betalte API'er.
- Ekstern autentifikation.
- AI-integration.
- Abonnementer.

Appen skal fungere i nyere versioner af Chrome, Edge, Firefox og Safari med tydelig information om eventuelle forskelle i understøttelse af lokal filadgang.

Prioritér fuld lokal filfunktionalitet i browsere, der understøtter File System Access API.

Implementér gerne appen som Progressive Web App, så den kan installeres og anvendes offline.

Alle nødvendige biblioteker bør distribueres sammen med appen, så centrale funktioner ikke er afhængige af eksterne CDN'er.

### Foreslåede biblioteker

- Papa Parse til CSV-import.
- JSZip til målrettet manipulation af genetillægsskabelonen og ZIP-filer.
- SheetJS eller et andet egnet Excel-bibliotek til administration af arbejdstidsfilen.
- Dexie.js til IndexedDB.
- Chart.js til statistiske grafer.

Brug kun biblioteker, der reelt er nødvendige.

Kontrollér licensvilkår og understøttede funktioner inden implementering.

## 44. Datasikkerhed og privatliv

Appen håndterer personlige oplysninger og arbejdstidsdata.

Derfor skal:

- Alle beregninger som udgangspunkt foregå lokalt.
- Personlige oplysninger ikke sendes til eksterne tjenester uden brugerens aktive valg.
- Eksterne analyse- og trackingtjenester undgås.
- Importerede data valideres.
- CSV- og Excel-formelinjektion forebygges.
- Dropbox-tokens holdes adskilt fra arbejdstidsfilen.
- Lokale filrettigheder respekteres.
- Fejl ikke føre til tab af data.

Brugeren skal kunne eksportere alle sine data.

Brugeren skal kunne rydde appens lokale cache uden at slette den permanente Excel-fil.

Sletning af permanente data skal kræve særskilt godkendelse.

## 45. Fejlhåndtering

Appen skal give forståelige fejlmeddelelser på dansk.

Eksempler:

- Denne arbejdsperiode overlapper en eksisterende registrering.
- Registreringen mangler et sluttidspunkt.
- Pausens placering skal afklares, før genetillægget kan beregnes.
- Denne registrering er allerede indberettet.
- Der er ikke valgt en regel for arbejde på denne helligdag.
- Konstitutionstillæggets antal skal godkendes.
- Excel-skabelonen har ikke plads til alle registreringerne. Der foreslås flere lønbilag.
- Denne arbejdsperiode kan ikke overføres korrekt til den eksisterende Excel-skabelon.
- Excel-skabelonen kunne ikke valideres. Eksporten er stoppet.
- Indberetningsfristen nærmer sig.
- Arbejdstidsfilen er ændret på en anden enhed.
- Ændringerne er bevaret lokalt, men er endnu ikke gemt i Excel-filen.
- Appen har ikke længere adgang til den valgte fil.

Fejl må ikke føre til tab af data.

Brugeren skal så vidt muligt få en konkret forklaring på, hvordan problemet kan løses.

## 46. Test og kvalitetssikring

Udvikl automatiske tests for beregningsmotoren, CSV-importen, datalagringen og Excel-eksporten.

### Arbejdstid

Test:

- Almindelig arbejdsdag.
- Flere arbejdsperioder samme dag.
- Arbejde hen over midnat.
- Betalte pauser.
- Ubetalte pauser.
- Overlappende registreringer.
- Månedsskifte.
- Årsskifte.
- Sommer- og vintertid.
- Ændring af normtid.
- Ændring af startsaldo.

### Genetillæg

Test:

- Arbejde kl. 09-17.
- Arbejde kl. 09-18.
- Arbejde kl. 17-19.
- Arbejde kl. 18-20.
- Arbejde kl. 18.30-21.15.
- Arbejde kl. 12-21.30.
- Arbejde kl. 22-02.
- Arbejde kl. 00-04.
- Arbejde kl. 04-08.
- Arbejde kl. 22-06.30.
- Arbejde fredag aften hen over midnat.
- Arbejde søndag aften hen over midnat.
- Weekendvagt.
- Arbejde med pause i genetidsperioden.
- Registrering uden start- eller sluttidspunkt.

Test grænsetidspunkter ved præcis kl. 18, 19, 20 og 06.

Sammenlign appens beregnede resultater med den originale Excel-skabelons resultater i Microsoft Excel.

### Helligdage

Test:

- Nytårsdag.
- Juleaftensdag.
- Juledag.
- Anden juledag.
- Skærtorsdag.
- Langfredag.
- Påskedag.
- Anden påskedag.
- Bevægelige helligdage i forskellige kalenderår.
- Arbejde hen over midnat til en helligdag.
- Helligdag i weekenden.
- Brugerdefinerede helligdage.
- Manuel tilsidesættelse af en helligdag.
- Forskellige normtidsregler.
- Helligdage, der følger weekendregler.
- Helligdage, der følger særskilte regler.
- Historiske ændringer i danske helligdage.

### Konstitutionstillæg

Test:

- Konstitution i tre dage.
- Konstitution i fire dage.
- Konstitution i fem dage.
- Flere konstitutionsperioder i samme måned.
- Afbrudte konstitutionsperioder.
- Perioder hen over månedsskifte.
- Manuelt valgte indberetningsenheder.
- Tidligere indberettede konstitutionstillæg.

### CSV-import

Test:

- Danske kolonnenavne.
- Engelske kolonnenavne.
- Komma som separator.
- Semikolon som separator.
- Tabulator som separator.
- Danske decimaltal.
- Forskellige datoformater.
- Dubletter.
- Overlappende arbejdsperioder.
- Manglende felter.
- Ugyldige datoer.
- Import af samme fil flere gange.
- Import af registreringer, der allerede er indberettet.

### Lokal datalagring

Test:

- Oprettelse af ny arbejdstidsfil.
- Åbning af eksisterende arbejdstidsfil.
- Automatisk genåbning.
- Automatisk lagring.
- Manglende filrettigheder.
- Ændringer uden aktiv arbejdstidsfil.
- Browsergenstart.
- Ekstern redigering i Excel.
- Filkonflikter.
- Backup.
- Gendannelse.
- Migrering af databaseskema.

### Dropbox

Test:

- Åbning af Excel-fil i lokal Dropbox-mappe.
- Lagring i lokal Dropbox-mappe.
- Eksternt ændret fil.
- Mulig synkroniseringskonflikt.
- Manglende synkronisering.
- Konfliktkopier.
- Direkte Dropbox API-integration, hvis funktionen implementeres.

### Excel-eksport

Test:

- Kun medarbejderoplysninger.
- Ét hverdagsgenetillæg.
- Ét weekendgenetillæg.
- Helligdagstillæg efter godkendt regel.
- Konstitutionstillæg alene.
- Alle tillægstyper samtidigt.
- 16 hverdagsregistreringer.
- 17 hverdagsregistreringer.
- 10 weekendregistreringer.
- 11 weekendregistreringer.
- Flere lønbilag i samme eksport.
- Danske specialtegn.
- Lange anledninger.
- Medarbejdernummer med foranstillede nuller.
- Bevarelse af formler.
- Bevarelse af arkbeskyttelse.
- Bevarelse af datavalidering.
- Bevarelse af udskriftslayout.
- Genberegning i Microsoft Excel.

Tilpas kapacitetstestene, hvis den verificerede originalskabelon har en anden kapacitet end den foreløbige kortlægning.

## 47. Acceptkriterier

Appen er først klar til brug, når følgende krav er opfyldt:

- Brugeren kan registrere arbejdstid manuelt.
- Brugeren kan anvende en start- og stopfunktion.
- Brugeren kan importere en CSV-fil.
- Appen kan identificere dubletter.
- Appen kan beregne effektiv arbejdstid.
- Appen kan beregne normtid og timebalance.
- Appen kan identificere danske helligdage.
- Brugeren kan oprette og markere særlige dage.
- Brugeren kan registrere arbejde på helligdage.
- Appen kan håndtere forskellige helligdagsregler.
- Appen kan identificere relevante genetimer.
- Appen kan vise genetimer fordelt på lønarter.
- Brugeren kan registrere konstitutionstillæg.
- Medarbejderoplysninger gemmes og genbruges.
- Arbejdstidsdata gemmes i en separat Excel-fil.
- Arbejdstidsfilen kan åbnes direkte i Microsoft Excel.
- Arbejdstidsfilen kan placeres lokalt.
- Arbejdstidsfilen kan placeres i en lokal Dropbox-mappe.
- Appen kan genåbne den senest anvendte arbejdstidsfil, når browseren tillader det.
- Appen kan gemme ændringer automatisk, når browseren tillader det.
- Appen kan opdage og håndtere kendte filkonflikter.
- Appen kan udfylde den vedhæftede genetillægsskabelon.
- Genetillægsskabelonens eksisterende formler bevares.
- Genetillægsskabelonens eksisterende udformning bevares.
- Appen kan håndtere flere lønbilag ved pladsmangel.
- Brugeren kan kontrollere oplysningerne inden eksport.
- Appen holder styr på indberetningsstatus.
- Appen advarer om dobbeltindberetning.
- Appen advarer om indberetningsfrister.
- Brugeren kan se tidligere indberetninger.
- Brugeren kan tage backup og gendanne data.
- Appen fungerer på desktop og mobil.
- Appen har ingen nødvendige løbende driftsudgifter.

## 48. Udviklingsrækkefølge

Udvikl appen i følgende rækkefølge.

### Fase 1 – Grundfunktioner

- Analyse af den originale Excel-skabelon.
- Grundlæggende brugerflade.
- Medarbejderprofil.
- Oprettelse og åbning af arbejdstidsfil.
- Manuel arbejdstidsregistrering.
- Automatisk lagring.
- Arbejdstidsoversigt.

### Fase 2 – Arbejdstidsregnskab

- Normtid.
- Timebalance.
- Kalender.
- Ferie og fravær.
- Helligdagskalender.
- CSV-import.
- Dubletkontrol.

### Fase 3 – Tillæg

- Beregningsmotor.
- Genetillægsoversigt.
- Konstitutionstillæg.
- Konfigurerbare regler.
- Manuelle korrektioner.

### Fase 4 – Excel-indberetning

- Forhåndsvisning.
- Målrettet udfyldelse af Excel-skabelonen.
- Validering af eksport.
- Flere lønbilag ved pladsmangel.
- Indberetningsstatus.
- Indberetningshistorik.
- Indberetningsfrister.

### Fase 5 – Kvalitetssikring

- Statistik.
- Backup.
- Konflikthåndtering.
- Mobiltilpasning.
- Offlinefunktionalitet.
- Automatiske tests.
- Dokumentation.

Direkte Dropbox API-integration kan implementeres som en efterfølgende, valgfri udvidelse.

## 49. Leverance

Lever en komplet, fungerende webapp.

Lever følgende:

- Alle nødvendige kildekodefiler.
- Den originale, uændrede Excel-skabelon.
- Funktion til oprettelse af arbejdstidsfil.
- Funktion til lokal Excel-lagring.
- Understøttelse af lokal Dropbox-mappe.
- Fungerende CSV-import.
- Fungerende Excel-eksport.
- Beregningsmotor.
- Helligdagskalender.
- Konstitutionsmodul.
- Indberetningshistorik.
- Backupfunktion.
- Testfiler.
- Dokumentation af beregningsregler.
- Dokumentation af Excel-celleplaceringer.
- Dokumentation af kendte begrænsninger.
- Installationsvejledning.
- Kort brugervejledning.

Start med at analysere den vedhæftede fil Genetillaeg-skabelon.xlsx og dokumentere dens struktur, formler, indtastningsfelter og begrænsninger.

Opfind ikke overenskomstregler, lønsatser, weekendafgrænsninger, helligdagstillæg eller betydningen af konstitutionstillæggenes antalsfelter.

Hvis konkrete regler mangler, skal de kunne konfigureres og godkendes af brugeren.

Lever ikke blot en mockup, prototype eller beskrivelse. Alle centrale funktioner skal fungere.

Dokumentér, hvilke funktioner der er implementeret og testet, og hvilke der eventuelt kræver yderligere afklaring.

Prioritér korrekt arbejdstidsregistrering, driftssikkerhed, enkel betjening, sikkert ejerskab over brugerens data og fuldstændig bevarelse af den officielle Excel-skabelon.