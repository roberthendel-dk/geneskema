"""Sammenligner appens lønbilag med LibreOffice' genberegning af den officielle skabelon.

Kør en lokal webserver i repo-mappen (python3 -m http.server 8765) og derefter:
    python3 tools/sammenlign-libreoffice.py
Kræver Playwright (pip install playwright, playwright install chromium), openpyxl og LibreOffice (soffice).
Hver arbejdsperiode lægges i sit eget lønbilag og genberegnes. Resultatet skrives til /tmp/lo/resultat.json.
"""
import sys, json, base64, os, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
import genberegn, openpyxl
CASES = [("2026-11-02","09:00","17:00"),("2026-11-03","09:00","18:00"),("2026-11-04","17:00","19:00"),("2026-11-05","18:00","20:00"),
 ("2026-11-06","18:30","21:15"),("2026-11-09","12:00","21:30"),("2026-11-10","22:00","02:00"),("2026-11-12","00:00","04:00"),
 ("2026-11-13","04:00","08:00"),("2026-11-16","22:00","06:30"),("2026-11-20","20:00","01:00"),("2026-11-22","20:00","01:00"),
 ("2026-11-21","10:00","18:00"),("2026-11-23","19:00","23:45"),("2026-11-24","18:15","19:45"),("2026-11-25","17:00","20:10"),
 ("2026-12-25","10:00","14:00"),("2026-12-24","15:00","21:00"),("2026-12-05","00:00","23:45"),("2026-12-07","20:00","06:00"),
 ("2026-12-08","23:00","05:00"),("2026-12-09","18:00","18:45"),("2026-12-10","05:00","07:00"),("2026-12-14","18:00","00:00")]
JS = """async (cases) => {
  const {DATA, FIL, MockAdapter, BRUGERVALG, GENE, LØNBILAG, SKABELON, U} = GS;
  const m = DATA.nyModel({navn:'Test Testesen', medarbejdernummer:'1234'}); DATA.tabeller=m.tabeller; DATA.meta=m.meta;
  const {bytes}=await DATA.tilBytes(); DATA.tabeller=null; const a=new MockAdapter(bytes,'A.xlsx'); await FIL.åbnBytes(bytes,a,(await a.laes()).meta);
  BRUGERVALG.anvend();
  for (const [d,s,e] of cases) DATA.opret('Arbejdstid',{dato:d,start_dato:d,start_tid:s,slut_dato:e<=s?U.datoPlus(d,1):d,slut_tid:e,anledning:'Test '+d});
  GENE.synk();
  const r = LØNBILAG.byg();
  const ud = [];
  const enkelt = [];
  for (const sp of r.spans.filter(x => !x.fejl.length)) {
    const rk = sp.afsnit === 'hverdag' ? 13 : 50, c = { B1: 'Test', B2: 1234, ['A'+rk]: 46000, ['C'+rk]: sp.celler.C, ['D'+rk]: sp.celler.D, ['E'+rk]: sp.celler.E, ['F'+rk]: sp.celler.F };
    const by = await SKABELON.udfyld(c, 'a'); let s=''; for (let i=0;i<by.length;i+=8192) s+=String.fromCharCode(...by.subarray(i,i+8192));
    enkelt.push({ række: [sp.dato, sp.start, sp.slut], b64: btoa(s), forventet: Object.fromEntries(Object.entries(sp.forventet).filter(([k,v])=>v).map(([k,v])=>[k, v/60])) });
  }
  for (const b of r.bilag) for (const b3 of ['a','c']) { const by = await SKABELON.udfyld(b.celler, b3); let s=''; for (let i=0;i<by.length;i+=8192) s+=String.fromCharCode(...by.subarray(i,i+8192)); ud.push({nr:b.nr, b3, b64:btoa(s), afl:b.aflæsning, rækker:[...b.hverdag,...b.weekend].map(x=>[x.dato,x.start,x.slut])}); }
  return {ud, enkelt, blokeret: r.spans.filter(s=>s.fejl.length).map(s=>[s.dato,s.start,s.slut,s.fejl[0].slice(0,90)])};
}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get("CHROME") or None); pg=b.new_page()
    pg.goto((os.environ.get("APP_URL") or "http://127.0.0.1:8765/") + "index.html?test"); pg.wait_for_timeout(500)
    res=pg.evaluate(JS, CASES); b.close()
shutil.rmtree('/tmp/lo', ignore_errors=True); os.makedirs('/tmp/lo/ud')
fejl=0; rapport=[]
for x in res['ud']:
    f=f"/tmp/lo/bilag{x['nr']}_{x['b3']}.xlsx"; open(f,'wb').write(base64.b64decode(x['b64']))
    genberegn.genberegn(f,'/tmp/lo/ud')
    ws=openpyxl.load_workbook('/tmp/lo/ud/'+os.path.basename(f),data_only=True).active
    lo={}
    for r in range(3,9):
        h,i=ws[f'H{r}'].value, ws[f'I{r}'].value
        if h not in (None,''): lo[str(int(h))]=round(float(i or 0),4)
    app={a['loenart']:round(a['antal'],4) for a in x['afl'] if a['antal']}
    ok = lo==app; fejl+= not ok
    rapport.append((x['nr'],x['b3'],ok,app,lo,len(x['rækker'])))
for i,x in enumerate(res['enkelt']):
    f=f"/tmp/lo/raekke{i:02d}.xlsx"; open(f,'wb').write(base64.b64decode(x['b64'])); genberegn.genberegn(f,'/tmp/lo/ud')
    ws=openpyxl.load_workbook('/tmp/lo/ud/'+os.path.basename(f),data_only=True).active
    lo={str(int(ws[f'H{r}'].value)):round(float(ws[f'I{r}'].value or 0),4) for r in range(3,9) if ws[f'H{r}'].value not in (None,'') and ws[f'I{r}'].value}
    app={k:round(v,4) for k,v in x['forventet'].items()}
    ok=lo==app; fejl+=not ok; rapport.append(('række',x['række'],ok,app,lo))
for r in rapport: print(r)
print("blokeret:"); [print(" ",b) for b in res['blokeret']]
print("AFVIGELSER:",fejl)
json.dump({'rapport':rapport,'blokeret':res['blokeret'],'cases':CASES},open('/tmp/lo/resultat.json','w'),ensure_ascii=False)
