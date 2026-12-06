"""bm-v91: o que mudou desde a última visita, no início."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,w in [('pt','Desde sua última visita'),('en','Since your last visit')]:
    pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
    pg.goto(B+'index.html');pg.wait_for_timeout(2000);ok(pg.locator('.nws').count()==0,f'[{lang}] primeira visita sem a lista')
    k=pg.evaluate("Object.keys(localStorage).find(k=>{try{return 'news' in JSON.parse(localStorage.getItem(k)||'{}')}catch(e){return false}})")
    pg.evaluate("k=>{const o=JSON.parse(localStorage.getItem(k));o.news='2026-12-08T20:00';localStorage.setItem(k,JSON.stringify(o))}",k)
    pg.reload();pg.wait_for_selector('.nws',timeout=15000);tx=pg.locator('.nws').inner_text()
    ok(w in tx and any(ch.isdigit() for ch in tx),f'[{lang}] linha com as novidades desde a última visita',tx[:120])
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
