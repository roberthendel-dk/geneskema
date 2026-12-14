# Arbejdstid & Genetillæg

Personlig webapp til arbejdstidsregistrering, timebalance, genetillæg og konstitutionstillæg. Appen udfylder den officielle lønbilagsskabelon `Genetillaeg-skabelon.xlsx` uden at ændre dens form eller funktion. Alle data ligger i én Excel-fil, `Arbejdstid.xlsx`, lokalt eller på Dropbox.

**Status: fase 0 (analyse og beslutninger).** Der er ingen kørende app endnu.

## Indhold

| Sti | Indhold |
|---|---|
| `docs/kravspecifikation.md` | Den fulde kravspecifikation |
| `docs/udviklingsprompt-1.0.md` | Udviklingsprompten |
| `docs/00-beslutninger.md` | Beslutningslog og åbne spørgsmål (B1–B10) |
| `docs/01-skabelon.md` | Verificeret kortlægning af skabelonen, formler og formelbegrænsninger |
| `docs/02-datamodel.md` | Arkene i `Arbejdstid.xlsx` |
| `docs/03-arkitektur.md` | Opbygning, dataflow, skabelonmotor og lagring |
| `docs/04-testplan.md` | Automatiske, LibreOffice- og manuelle tests |
| `skabelon/Genetillaeg-skabelon.xlsx` | Originalen, uændret (SHA-256 `9dfddba8…838dd`) |
| `mockups/` | Seks statiske skærmskitser. Åbn `mockups/index.html` |
| `tools/genberegn.py` | Udfylder skabelonen og genberegner den med LibreOffice |

## Efterregning af skabelonen

Kræver Python 3 med `openpyxl` og LibreOffice (`soffice`):

```
python3 -I tools/genberegn.py skabelon/Genetillaeg-skabelon.xlsx tools/testraekker.json /tmp/genberegn
```

## Versionshistorik

- 14.12.2026 – Fase 0: analyse, beslutningslog, datamodel, arkitektur, testplan og mockups.
