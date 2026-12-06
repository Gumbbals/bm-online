"""bm-v95: a conta dos pontos de customização."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,w in [('en','Spent: Determination 2'),('pt','Gastos: Determinação 2')]:
    pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Caio',path:'Sun',tier:'Low Sequence',det:3,detT:3}}))")
    pg.goto(B+'ficha.html#build');pg.wait_for_selector('.spentl',timeout=15000);pg.wait_for_timeout(300)
    ok(w in pg.locator('.spentl').inner_text(),f'[{lang}] conta dos pontos',pg.locator('.spentl').inner_text())
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
