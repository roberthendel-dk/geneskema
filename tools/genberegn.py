#!/usr/bin/env python3
"""Udfylder en kopi af Genetillaeg-skabelonen med testrækker, genberegner den
med LibreOffice headless og udskriver de beregnede resultater.

Brug:
    python3 -I tools/genberegn.py skabelon/Genetillaeg-skabelon.xlsx tools/testraekker.json [ud-mappe]

testraekker.json er en liste af objekter:
    {"navn": "...", "afsnit": "hverdag"|"weekend", "start": "HH:MM", "slut": "HH:MM"}

Skriveprincippet er det samme, som appen skal bruge: kun whitelistede
<c>-elementer i sheet1.xml ændres, tekst som inlineStr, alle andre
ZIP-dele kopieres uændret.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile

HVERDAG_RAEKKER = list(range(13, 44, 2))   # 13, 15, ..., 43
WEEKEND_RAEKKER = list(range(50, 60))      # 50..59
WHITELIST = {"B1", "B2", "D63", "G63", "D64", "G64"}
for r in HVERDAG_RAEKKER + WEEKEND_RAEKKER:
    for k in "ABCDEF":
        WHITELIST.add(f"{k}{r}")


def xml_escape(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;")
             .replace(">", "&gt;").replace('"', "&quot;"))


def saet_celle(sheet_xml, ref, vaerdi):
    if ref not in WHITELIST:
        raise ValueError(f"{ref} er ikke en godkendt celle")
    m = re.search(r'<c r="%s"( [^>]*?)?(/>|>.*?</c>)' % ref, sheet_xml, re.S)
    if not m:
        raise ValueError(f"{ref} findes ikke i arket")
    attrs = m.group(1) or ""
    if "<f" in m.group(2):
        raise ValueError(f"{ref} indeholder en formel")
    attrs = re.sub(r' t="[^"]*"', "", attrs)
    if isinstance(vaerdi, str):
        ny = f'<c r="{ref}"{attrs} t="inlineStr"><is><t xml:space="preserve">{xml_escape(vaerdi)}</t></is></c>'
    else:
        ny = f'<c r="{ref}"{attrs}><v>{vaerdi}</v></c>'
    return sheet_xml[:m.start()] + ny + sheet_xml[m.end():]


def udfyld(skabelon, ud, celler):
    with zipfile.ZipFile(skabelon) as zin, zipfile.ZipFile(ud, "w") as zout:
        for info in zin.infolist():
            data = zin.read(info.filename)
            if info.filename == "xl/worksheets/sheet1.xml":
                xml = data.decode("utf-8")
                for ref, v in celler.items():
                    xml = saet_celle(xml, ref, v)
                data = xml.encode("utf-8")
            zout.writestr(info, data, compress_type=info.compress_type)


def genberegn(xlsx, udmappe):
    """Konverterer med LibreOffice med en profil, der altid genberegner OOXML."""
    profil = tempfile.mkdtemp(prefix="lo-profil-")
    user = os.path.join(profil, "user")
    os.makedirs(user)
    with open(os.path.join(user, "registrymodifications.xcu"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                '<oor:items xmlns:oor="http://openoffice.org/2001/registry" '
                'xmlns:xs="http://www.w3.org/2001/XMLSchema" '
                'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">\n'
                '<item oor:path="/org.openoffice.Office.Calc/Formula/Load">'
                '<prop oor:name="OOXMLRecalcMode" oor:op="fuse"><value>0</value></prop></item>\n'
                '</oor:items>\n')
    subprocess.run(["soffice", f"-env:UserInstallation=file://{profil}", "--headless",
                    "--convert-to", "xlsx", "--outdir", udmappe, xlsx],
                   check=True, capture_output=True, timeout=180)
    shutil.rmtree(profil, ignore_errors=True)
    return os.path.join(udmappe, os.path.basename(xlsx))


def tid(s):
    h, m = s.split(":")
    return int(h), int(m)


def main():
    skabelon, testfil = sys.argv[1], sys.argv[2]
    udmappe = sys.argv[3] if len(sys.argv) > 3 else tempfile.mkdtemp(prefix="genberegn-")
    os.makedirs(udmappe, exist_ok=True)
    tests = json.load(open(testfil, encoding="utf-8"))
    import openpyxl  # kun til at læse resultatet

    hv = [t for t in tests if t["afsnit"] == "hverdag"]
    we = [t for t in tests if t["afsnit"] == "weekend"]
    resultater = []
    # Én fil pr. 16 hverdagsrækker / 10 weekendrækker
    batch = 0
    while hv or we:
        batch += 1
        celler = {"B1": "Test Testesen", "B2": 1234}
        h_batch, hv = hv[:16], hv[16:]
        w_batch, we = we[:10], we[10:]
        for raekke, t in zip(HVERDAG_RAEKKER, h_batch):
            (c, d), (e, f) = tid(t["start"]), tid(t["slut"])
            celler.update({f"A{raekke}": 46365, f"B{raekke}": t["navn"],
                           f"C{raekke}": c, f"D{raekke}": d, f"E{raekke}": e, f"F{raekke}": f})
            t["_raekke"] = raekke
        for raekke, t in zip(WEEKEND_RAEKKER, w_batch):
            (c, d), (e, f) = tid(t["start"]), tid(t["slut"])
            celler.update({f"A{raekke}": 46368, f"B{raekke}": t["navn"],
                           f"C{raekke}": c, f"D{raekke}": d, f"E{raekke}": e, f"F{raekke}": f})
            t["_raekke"] = raekke
        fil = os.path.join(udmappe, f"test_{batch:02d}.xlsx")
        udfyld(skabelon, fil, celler)
        regnet_mappe = os.path.join(udmappe, "genberegnet")
        os.makedirs(regnet_mappe, exist_ok=True)
        regnet = genberegn(fil, regnet_mappe)
        ws = openpyxl.load_workbook(regnet, data_only=True).active
        for t in h_batch:
            r = t["_raekke"]
            resultater.append({"navn": t["navn"], "afsnit": "hverdag", "start": t["start"], "slut": t["slut"],
                               "1030": ws[f"G{r}"].value, "1031": ws[f"H{r}"].value, "1032": ws[f"I{r}"].value})
        for t in w_batch:
            r = t["_raekke"]
            resultater.append({"navn": t["navn"], "afsnit": "weekend", "start": t["start"], "slut": t["slut"],
                               "1033": ws[f"G{r}"].value})
        aflaes = [(ws[f"H{r}"].value, ws[f"I{r}"].value) for r in range(3, 9)]
        resultater.append({"fil": os.path.basename(fil), "aflaesning_H3_I8": aflaes})
    print(json.dumps(resultater, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
