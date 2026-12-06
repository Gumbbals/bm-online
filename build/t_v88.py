"""bm-v88: aviso de crédito no retrato."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,w in [('en','credit the artist'),('pt','dê o crédito ao artista')]:
    pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Caio',path:'Sun',tier:'Low Sequence'}}))")
    pg.goto(B+'ficha.html#build');pg.wait_for_selector('#avb',timeout=15000);pg.click('#avb');pg.wait_for_selector('.pecred',timeout=5000)
    ok(w in pg.locator('.pecred').inner_text(),f'[{lang}] aviso de crédito',pg.locator('.pecred').inner_text())
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
