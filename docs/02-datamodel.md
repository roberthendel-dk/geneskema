# 02 – Datamodel og Arbejdstid.xlsx

`Arbejdstid.xlsx` er den autoritative datakilde. Hvert objekt i datamodellen (§41) svarer til et ark. Filen skal være læsbar i Excel. Der er overskrift i række 1, autofilter, fastfrosset første række og passende kolonnebredder.

## Konventioner

| Emne | Regel |
|---|---|
| ID | Læsbart præfiks + ULID, fx `arb_01JF…`. Aldrig rækkenumre |
| Fælles kolonner | `id`, `oprettet`, `ændret`, `version`, `slettet`, `import_id` på alle dataark |
| Dato | Excel-dato (serienummer, format `dd-mm-yyyy`) |
| Klokkeslæt | Tekst `HH:MM` (24-timers). Tom, hvis det ikke kendes |
| UTC-offset | Tekst `+01:00` eller `+02:00` ved siden af hvert klokkeslæt |
| Varighed | Hele minutter (heltal) |
| Timer til visning | Kun i brugerfladen og eksporter. Aldrig gemt som decimaltal |
| Tidsstempler | ISO 8601 med offset, fx `2026-12-14T21:54:00+01:00` |
| Tekst | Tekstceller. Værdier, der starter med `=`, `+`, `-`, `@`, tab eller CR, skrives altid som tekst |
| Blød sletning | `slettet` udfyldes med tidspunktet. Rækken bliver i filen |
| Version | Heltal, tælles op ved hver ændring. Bruges til fletning ved konflikter |

## Ark

### Medarbejder (én række)

`navn`, `medarbejdernummer` (tekst), `email_loen` (standard `loenbilag@sn.dk`), `standard_start`, `standard_slut`, `standard_pause_min`, `standard_anledning`.

### Normtid (NormRule)

`id`, `gyldig_fra`, `gyldig_til`, `ugedag` (1 = mandag … 7 = søndag), `normerede_min`, `bemaerkning`.

En regel gælder fra og med `gyldig_fra` til og med `gyldig_til` (tom = uden slutdato). Nye regler afslutter de gamle. Historik genberegnes ikke.

### Arbejdstid (WorkEntry)

`id`, `dato` (arbejdsdatoen, som perioden hører til), `start_dato`, `start_tid`, `start_offset`, `slut_dato`, `slut_tid`, `slut_offset`, `varighed_min` (kun når start og slut mangler), `pause_min` (ubetalt pause uden placering), `effektiv_min` (beregnet, gemt til læsbarhed), `anledning`, `arbejdstype`, `bemaerkning`, `konstitution` (ja/nej), `kilde` (manuel, timer, import), `ekstern_id`, `mangler_tider` (ja/nej) + fælles kolonner.

### Pauser (Break)

`id`, `arbejde_id`, `start_dato`, `start_tid`, `slut_dato`, `slut_tid`, `varighed_min`, `betalt` (ja/nej) + fælles kolonner.

### Timer (aktiv start/stop)

`id`, `startet`, `pauser` (JSON med tidsstempler), `anledning`. Højst én række. Slettes, når registreringen gemmes som arbejdstid.

### Fravær (AbsenceEntry)

`id`, `dato`, `type` (ferie, feriefridag, sygdom, afspadsering, omsorgsdag, kursus, efteruddannelse, fridag, overenskomst_fridag, andet), `hel_dag` (ja/nej), `minutter`, `bemaerkning` + fælles kolonner.

### Fraværstyper

`type`, `navn`, `normtid_effekt` (nul_normtid, normtid_som_arbejde, ingen), `gyldig_fra`. Brugeren styrer, hvordan hver type påvirker normtid og timebalance (§13).

### Helligdage (Holiday)

Kun manuelle helligdage og tilsidesættelser. Automatiske helligdage beregnes i koden.

`id`, `dato`, `navn`, `dagstype` (helligdag, særlig_dag, overenskomst_fridag, tillægsberettiget, almindelig), `kilde` (automatisk_tilsidesat, manuel), `normtid_regel`, `genetillaeg_regel` (hverdag, weekend, særskilt, ingen).

### Regler (AllowanceRule)

`id`, `version`, `gyldig_fra`, `gyldig_til`, `type` (hverdag_1030, hverdag_1031, hverdag_1032, weekend_1033, helligdag, særlig_dag, afrunding, frist, konstitution), `parametre` (JSON), `godkendt` (tidsstempel), `bemaerkning`.

Eksempel: `hverdag_1030` med `{"fra":"18:00","til":"19:00","ugedage":[1,2,3,4,5]}`.

### Genetillæg (AllowanceEntry)

Én række pr. arbejdsperiode og lønart.

`id`, `arbejde_id`, `dato`, `anledning`, `loenart`, `periode_start`, `periode_slut` (den tillægsrelevante del), `beregnet_min`, `godkendt_min`, `korrigeret` (ja/nej), `korrektion_bemaerkning`, `regel_version`, `dagstype`, `helligdag_navn`, `frist`, `status` (ikke_indberettet, kræver_kontrol, klar, eksporteret, indberettet, afregnet), `advarsler` (koder), `eksport_id` + fælles kolonner.

Beregnede rækker genskabes, når arbejdstiden ændres, men kun så længe status er `ikke_indberettet`, `kræver_kontrol` eller `klar`. Senere statusser låses, og ændringer giver advarslen `kan_kræve_korrektion`.

### Konstitution (ActingPeriod)

`id`, `start_dato`, `slut_dato`, `dage` (liste af datoer), `antal_dage`, `funktion`, `loenart` (1046/1047), `foreslaaet_loenart`, `antal_enheder` (godkendt af brugeren), `godkendt`, `bemaerkning`, `status`, `eksport_id` + fælles kolonner.

### Satser

`id`, `loenart`, `sats_kr`, `gyldig_fra`, `gyldig_til`.

### Indberetninger (ExportRecord)

`id` (eks_…), `filnavn`, `periode_fra`, `periode_til`, `eksporteret`, `indberettet`, `afregnet`, `status`, `skabelon_hash`, `skabelon_version`, `bilag_nr` (1, 2 … ved flere bilag), `fil_placering`, `genskabt` (ja/nej), `bemaerkning`.

### Indberetningsdetaljer (ExportRecordDetail)

Én række pr. skrevet celle og én pr. tilknyttet registrering.

`eksport_id`, `celle` (fx `C13`), `vaerdi`, `type` (tal, tekst, dato), `registrering_id`, `loenart`, `antal`.

Det er nok til at genskabe lønbilaget byte for byte fra den indlejrede skabelon med samme hash.

### Importprofiler (ImportProfile) og Importhistorik (ImportRecord)

Profiler: `id`, `navn`, `signatur` (overskrifter i normaliseret form), `separator`, `tegnsaet`, `datoformat`, `tidsformat`, `varighedsformat`, `kolonnematch` (JSON), `standardvaerdier` (JSON).

Historik: `id`, `filnavn`, `fil_hash`, `importeret`, `profil_id`, `nye`, `opdaterede`, `dubletter`, `overlap`, `fejl`, `kontrol`, `fortrudt`.

### Dagsnoter (skemaversion 2)

`id`, `dato`, `tekst` + fælles kolonner. Bemærkning til en dag fra kalenderen.

### Anledninger

`navn`, `antal_brug`, `senest_brugt`, `skjult`.

### Indstillinger (Settings)

Nøgle–værdi: tema, frist-advarselsgrænser (30/14/7 dage), backupfrekvens, startsaldo (minutter), startsaldo_dato, filnavnsmønster for lønbilag, osv.

### Ændringslog

`tidspunkt`, `handling` (opret, ret, slet, import, eksport, status, korrektion), `ark`, `id`, `felter` (navne), `gammel`, `ny`. Gør ændringer og korrektioner sporbare (§26).

### Metadata (FileMetadata)

`skema_version`, `app_version`, `fil_revision` (tælles op ved hver gemning), `senest_gemt`, `senest_gemt_af_enhed`, `kontrolsum_<ark>`.

## Afledte værdier

Disse beregnes i appen og gemmes ikke som autoritative: timebalance, normtid pr. dag (ud fra NormRule, fravær og helligdage), automatiske helligdage og frister. `effektiv_min` gemmes kun for at gøre filen læsbar i Excel. Appen genberegner den ved indlæsning og advarer ved afvigelse.

## Migrering

`skema_version` starter på 1. Version 2 (fase 2) tilføjer `Dagsnoter`. Hver migrering er en navngiven funktion `v1→v2`, som kun tilføjer ark eller kolonner og aldrig sletter data. Der tages backup før kørsel.
