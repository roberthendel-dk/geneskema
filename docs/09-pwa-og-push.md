# PWA og push

Status 15.12.2026, version 1.3.0. Push er udsat. Appen er forberedt, så push kan tilføjes uden at ændre det, der virker i dag.

## Det er på plads

| Del | Indhold |
|---|---|
| Manifest (`manifest.webmanifest`) | Navn, ikoner (også maskable), farver, `id`, kategorier, `launch_handler` (genbruger et åbent vindue) og fire genveje: Registrér i dag, Start arbejdstid, Kalender og Opret lønbilag |
| Service worker (`sw.js`) | Offlinecache af appens egne filer, netværk først for siden selv, kontrolleret opdatering (`SKIP_WAITING`), samt håndtering af `push` og `notificationclick` |
| Installation | Knappen "Installér appen" på siden Datafil. Chrome og Edge installerer direkte. iPhone/iPad og Safari på Mac får en vejledning |
| Opdatering | Når en ny version er klar, vises "Der er en ny version af appen" med knappen "Opdatér nu". Ikke-gemte ændringer gemmes først |
| Genveje | `?genvej=idag`, `start`, `kalender`, `indberetning`, `ferie` og `arbejdstid` udføres, når arbejdstidsfilen er åben |
| Afprøvning | Kortet "App og notifikationer" viser, om appen er installeret, virker offline, har lov til notifikationer og er klar til push, og kan vise en prøvenotifikation |

## Det mangler for at sende push

Push sendes udefra, også når appen er lukket. Det kræver en afsender med en hemmelig nøgle, og den kan ikke ligge på GitHub Pages.

1. **Afsender:** en Cloudflare Worker med Cron Trigger og KV-lager (gratis forbrugsniveau rækker). Den gemmer abonnementer og planlagte påmindelser og sender dem på tidspunktet.
2. **VAPID-nøglepar:** den offentlige nøgle i appen, den hemmelige som secret i workeren (`wrangler secret put VAPID_PRIVATE`).
3. **I appen:** knappen "Slå påmindelser til" (skal udløses af et tryk), `pushManager.subscribe({ userVisibleOnly: true, applicationServerKey })`, og afsendelse af abonnement og planlagte påmindelser til workeren, hver gang appen åbnes eller data ændres.
4. **I `sw.js`:** findes allerede (`push`, `notificationclick`). `pushsubscriptionchange` skal sende det nye abonnement til workeren.
5. **Afmelding:** knap, der sletter abonnementet i browseren og hos workeren.

## Privatliv

Workeren må ikke kende arbejdstid, løn eller navne. Appen beregner selv påmindelserne og sender kun:

```json
{ "abonnement": { "endpoint": "…", "keys": { "p256dh": "…", "auth": "…" } },
  "påmindelser": [ { "tid": "2027-01-15T08:00:00+01:00", "titel": "Frist nærmer sig", "tekst": "3 genetillæg skal indberettes inden 20.1.", "url": "./?genvej=indberetning", "tag": "frist" } ] }
```

Hver gang appen sender listen, erstatter den den gamle. Lukkes appen i flere uger, kommer der kun de påmindelser, der allerede var planlagt.

## Mulige påmindelser

| Påmindelse | Hvornår | Åbner |
|---|---|---|
| Glemt at stoppe tidsregistreringen | Efter fx 12 timer | Overblik |
| Tillæg nærmer sig fristen | 14 dage før | Indberetning |
| Lønbilag eksporteret, men ikke sendt | 2 dage efter eksport | Historik |
| Månedens udgang | Sidste hverdag kl. 9 | Indberetning |
| Ferie skal holdes | 1. oktober og 1. december | Ferie |

## Platformsforhold

- **iPhone og iPad:** push kræver iOS 16.4 eller nyere, og appen skal være føjet til hjemmeskærmen og åbnet derfra. Tilladelsen kan kun bedes om ved et tryk, og et "Tillad ikke" kan kun ændres under Indstillinger → Notifikationer. Notifikationerne kan ikke vise billeder eller knapper.
- **EU:** Afprøv på en dansk iPhone, før afsenderen bygges. Kortet "App og notifikationer" skal vise "Klar til push: Ja", når appen er åbnet fra hjemmeskærmen, og prøvenotifikationen skal dukke op.
- **Android, Windows og Mac:** Chrome og Edge understøtter push, også uden installation. Firefox understøtter push, men ikke installation.

## Test før push bygges

1. Åbn appen på iPhone i Safari, vælg Del → Føj til hjemmeskærm, og åbn den fra ikonet.
2. Åbn arbejdstidsfilen (via Dropbox), gå til Datafil og se kortet "App og notifikationer".
3. Tryk "Vis en prøvenotifikation" og tillad notifikationer.
4. Notér: iOS-version, "Klar til push", og om notifikationen kom.
