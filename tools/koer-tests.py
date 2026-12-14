"""Kører test.html i en browser uden skærm. Start først: python3 -m http.server 8765"""
import sys, json, time
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=__import__("os").environ.get("CHROME") or None); pg=b.new_page(); logs=[]
    pg.on("console", lambda m: logs.append(m.type+": "+m.text)); pg.on("pageerror", lambda e: logs.append("pageerror: "+str(e)))
    pg.goto("http://127.0.0.1:8765/test.html")
    t0=time.time(); sidst=None; stille=0
    while time.time()-t0<500:
        r=pg.evaluate("window.TESTRESULTAT||null")
        if r: print(json.dumps(r,ensure_ascii=False,indent=1)); break
        n=pg.evaluate("document.querySelectorAll('#resultater tr').length")
        if n==sidst: stille+=1
        else: stille=0; sidst=n
        if stille>=20:
            print("HÆNGER efter:", pg.evaluate("[...document.querySelectorAll('#resultater tr')].slice(-2).map(r=>r.innerText.slice(0,200))"))
            print(pg.evaluate("(()=>{const W=document.getElementById('app').contentWindow;return {status:W.GS.GEM.status(),ae:W.GS.DATA.aendret,travl:W.GS.GEM.travl(),dialog:!!W.document.querySelector('.dialog'),dtekst:(W.document.querySelector('.dialog')||{}).innerText}})()"))
            for l in logs[-12:]: print(l[:300])
            break
        time.sleep(2)
    b.close()
