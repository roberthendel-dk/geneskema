# Deployment og drift

Appen er en statisk hjemmeside uden server, database eller byggetrin. Den kræver kun, at filerne serveres via https. Der er ingen løbende udgifter.

## Filer, der skal online

| Fil | Indhold |
|---|---|
| `index.html` | Hele appen, inkl. den indlejrede lønbilagsskabelon |
| `sw.js` | Service worker til offlinebrug |
| `manifest.webmanifest`, `icon.svg`, `icon-180.png`, `icon-192.png`, `icon-512.png`, `icon-maskable-512.png` | Installation som app |
| `robots.txt` | Beder søgemaskiner holde sig væk |

`test.html`, `tests/`, `docs/`, `tools/`, `mockups/` og `skabelon/` må gerne ligge online. De bruges ikke af appen.

## 1. GitHub Pages (nuværende)

Appen kører på https://roberthendel-dk.github.io/geneskema/ fra grenen `main`, mappen `/`.

1. Læg ændringer på `main` (direkte eller via pull request).
2. GitHub bygger siden på 1–2 minutter (Settings → Pages viser status).
3. Åbne faner får besked om den nye version, når service workeren har hentet den. Genindlæs siden.

## 2. Cloudflare Pages (alternativ)

1. dash.cloudflare.com → Workers & Pages → Create → Pages → Connect to Git → vælg `roberthendel-dk/geneskema`.
2. Framework preset: None. Build command: tom. Build output directory: `/`.
3. Deploy. Adressen bliver `https://geneskema.pages.dev` (eller dit eget domæne under Custom domains, fx `tools.roberthendel.dk`).

## 3. Eget webhotel (fx tools.roberthendel.dk/arbejdstid/)

1. Upload filerne i tabellen ovenfor til en mappe via FTP/SFTP.
2. Kontrollér, at siden åbner via **https** (krævet af filadgang, Dropbox-login og service worker).
3. Sørg for, at `sw.js` ikke caches af serveren (fx `Cache-Control: no-cache` for `sw.js` og `index.html`). På Apache i `.htaccess`:

   ```
   <FilesMatch "^(sw\.js|index\.html)$">
     Header set Cache-Control "no-cache"
   </FilesMatch>
   AddType application/manifest+json .webmanifest
   ```

## Når adressen ændres

- **Dropbox:** Tilføj den nye adresse som Redirect URI i Dropbox-appen (Settings → OAuth 2), præcis som appen viser den i login-dialogen, fx `https://geneskema.pages.dev/`.
- **Filadgang og login gemmes pr. adresse.** På en ny adresse skal arbejdstidsfilen vælges igen, og der skal logges ind på Dropbox igen. Arbejdstidsfilen selv påvirkes ikke.

## Ny version

1. Ret `APP_VERSION` i `index.html` og `CACHE` i `sw.js` (begge skal ændres, ellers kan gamle filer blive hængende i offlinecachen).
2. Kør testene: `python3 -m http.server 8765` og åbn `http://127.0.0.1:8765/test.html` (eller `python3 tools/koer-tests.py`).
3. Kør sammenligningen med LibreOffice, hvis beregning eller lønbilag er ændret: `python3 tools/sammenlign-libreoffice.py`.
4. Opdatér versionshistorikken i `LAESMIG.md`.

## Ny lønbilagsskabelon

En ny skabelonversion fra lønningsbogholderiet må ikke bare lægges ind. Kortlægningen (celler, formler, beskyttelse) skal kontrolleres først, jf. `docs/01-skabelon.md`:

1. Læg den nye fil i `skabelon/` under et nyt navn.
2. Gennemgå celler, formler, datavalidering og beskyttelse og opdatér `docs/01-skabelon.md`.
3. Opdatér `SKABELON_B64`, `HASH`, `VERSION`, `HVERDAG`, `WEEKEND` og `WHITELIST` i `index.html`, og genskab formelsimuleringen, hvis formlerne er ændret.
4. Kør alle tests og sammenligningen med LibreOffice, og test i Excel (`docs/06-manuel-test.md`, afsnit 1).

Indtil da afviser appen at lave lønbilag med en ukendt skabelon. Tidligere lønbilag kan stadig hentes fra historikken.

## Sikkerhed og privatliv

- Alle data ligger i brugerens egen Excel-fil. Appen sender intet til en server. Den eneste eksterne forbindelse er Dropbox, når brugeren selv logger ind.
- Content-Security-Policy i `index.html` tillader kun forbindelser til appens egen adresse og Dropbox' API.
- `robots.txt` og `noindex` holder siden ude af søgemaskiner. Siden er alligevel offentlig, men indeholder ingen data.
- Under Indstillinger → Dine data kan browserens lokale data ryddes uden at røre arbejdstidsfilen.
