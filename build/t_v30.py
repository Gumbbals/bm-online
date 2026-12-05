"""bm-v30: busca no inventário."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[];pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  inv=[{'n':f'Item {i}','q':1,'s':0} for i in range(14)]+[{'n':'Revolver','q':1,'s':1}]
  pg.goto(B+'robots.txt');pg.evaluate("s=>{localStorage.clear();localStorage.setItem('bm-sheet-lang','en');localStorage.setItem('bm-sheet-v1',JSON.stringify(s))}",dict(sv=2,name='Ana',tier='Low Sequence',path='Fool',inv=inv))
  pg.goto(B+'ficha.html#gear');pg.wait_for_selector('#invq',timeout=15000)
  pg.fill('#invq','revol');pg.wait_for_timeout(300);ok(pg.locator('.invr:not([hidden])').count()==1,'busca no inventário filtra',pg.locator('.invr:not([hidden])').count())
  pg.fill('#invq','');pg.wait_for_timeout(200);ok(pg.locator('.invr:not([hidden])').count()==15,'limpar mostra todos')
  ok(not errs,'sem erros',errs[:2]);b.close()
