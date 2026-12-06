"""bm-v87: contagem de palavras escondida no Diário."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,w in [('en','5 words'),('pt','5 palavras')]:
    pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Caio',path:'Sun',tier:'Low Sequence',jr:[{{t:'S1',x:'um dois três'}},{{t:'S2',x:'quatro cinco'}}]}}))")
    pg.goto(B+'ficha.html#journal');pg.wait_for_selector('.jrwc',timeout=15000);pg.wait_for_timeout(300)
    ok(not pg.locator('.jrwc').get_attribute('open'),f'[{lang}] contagem fechada por padrão')
    pg.locator('.jrwc summary').click();ok(w in pg.locator('.jrwc').inner_text(),f'[{lang}] conta as palavras',pg.locator('.jrwc').inner_text())
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
