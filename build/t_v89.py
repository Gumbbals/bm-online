"""bm-v89: campo de fé."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,w in [('en','Evernight Goddess'),('pt','Deusa da Noite Eterna')]:
    pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Caio',path:'Sun',tier:'Low Sequence'}}))")
    pg.goto(B+'ficha.html#build');pg.wait_for_selector('#c4',timeout=15000);pg.wait_for_timeout(300)
    ok(w in pg.locator('#c4').inner_text(),f'[{lang}] igrejas no idioma da ficha')
    pg.select_option('#c4','Evernight Goddess');pg.wait_for_timeout(200)
    ok(pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1')).faith")=='Evernight Goddess',f'[{lang}] fé salva')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
