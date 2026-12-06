"""bm-v61: nome acessível das caixas de Integridade."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,exp,bx in [('en','Integrity: ','Box 2: Lethal'),('pt','Integridade: ','Ponto 2: Fatal')]:
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Caio',path:'Sun',tier:'Low Sequence',dmg:['B','L','L']}}))")
    pg.goto(B+'ficha.html#play');pg.wait_for_selector('.wound .box',timeout=15000);pg.wait_for_timeout(800)
    g=pg.locator('.wound').first.get_attribute('aria-label') or ''
    ok(g.startswith(exp) and ('1' in g and '2' in g),f'[{lang}] grupo de Integridade com resumo',g)
    l=pg.locator('.wound .box').nth(1).get_attribute('aria-label');ok(l==bx,f'[{lang}] caixa com o tipo por extenso',l)
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
